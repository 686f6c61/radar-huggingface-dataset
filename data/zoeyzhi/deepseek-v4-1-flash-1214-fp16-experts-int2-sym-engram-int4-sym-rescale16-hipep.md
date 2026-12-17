# zoeyzhi/DeepSeek-V4.1-Flash-1214-fp16-experts-int2-sym-engram-int4-sym-rescale16-hipep

## Resumen

DeepSeek-V4.1-Flash-1214 es un modelo de la familia DeepSeek-V4.1-Flash publicado por DeepSeek-AI, del que aquí se presenta una exportación cuantizada y empaquetada para ONNX Runtime GenAI por el usuario zoeyzhi. La variante concreta combina expertos enrutados en INT2 simétrico con granularidad de grupo 64, proyecciones en INT8 con grupo 32, tablas Engram en INT4 con grupo 32 y escalas en FP16, con el objetivo de reducir el peso del repositorio hasta 274,3 GB y habilitar inferencia en GPUs AMD mediante el proveedor HIP de ONNX Runtime.

El paquete está pensado para despliegue en producción con ONNX Runtime GenAI (`onnxruntime-genai`), con configuración específica para AMDGPU (`profile: hip`) y sin fallback a CPU en la configuración por defecto. Incluye además un pipeline multimodal que reutiliza el tipo `gemma3` de OGA para entrada de imagen, aunque con un procesador propio (`processing_deepseek_v41`). Se distribuye bajo licencia MIT.

La relevancia de esta ficha radica en que documenta una receta de cuantización agresiva (INT2 en expertos, INT4 en Engram) con detalles técnicos poco habituales, como el escalado residual de 1/16 plegado en los coeficientes HC, el uso de estadísticas FP32 en RMSNorm y la omisión de puntos cero explícitos en los nodos QMoE y GatherBlockQuantized.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y tablas Engram; pipeline multimodal tipo `gemma3` en OGA |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Expertos enrutados INT2 simétrico (grupo 64), proyecciones INT8 (grupo 32), tablas Engram INT4 (grupo 32), escalas FP16, activaciones y KV cache FP16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (onnxruntime-genai), con `genai_config.json` y `quant_recipe.json` |
| Tamaño del repositorio | 274,3 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit `1589ebaad349c28fa53ee02584ff0b48c1728522`) |
| Backend por defecto | AMDGPU (HIP), sin fallback a CPU; referencia CPU en `genai_config.cpu.json` |
| Fecha de creación | 2026-12-17 |

## Arquitectura y entrenamiento

La información disponible corresponde únicamente a la exportación cuantizada, no a la arquitectura completa del modelo base ni a su proceso de entrenamiento. Por los metadatos y la model card se deduce que el modelo base es un transformer con mezcla de expertos (MoE) con expertos enrutados, proyecciones densas y un componente denominado Engram, que actúa como tablas de memoria o embedding consultadas durante la inferencia. El paquete ONNX emplea nodos `QMoE` y `GatherBlockQuantized` para los expertos y las tablas Engram respectivamente.

Detalles técnicos destacables de la exportación:

- Los expertos enrutados usan cuantización INT2 simétrica con grupo 64 y sin puntos cero explícitos: los códigos sin signo se desempaquetan como `(code - 2) * scale`.
- Las tablas Engram usan INT4 simétrico con grupo 32 y sin puntos cero explícitos: `(code - 8) * scale`.
- Las escalas son FP16 y pueden tener signo positivo o negativo.
- El enrutamiento usa log scores con `QMoE.normalize_routing_weights=1` y requiere preservar las máscaras `-inf`.
- La escala residual es 1/16, plegada en los coeficientes HC post y aplicada en la entrada del decodificador y a la contribución de Engram; el llamador no debe aplicar escalado adicional a entradas ni logits.
- RMSNorm requiere estadísticas en FP32 (`stash_type=1`); el epsilon no debe convertirse a FP16.
- RoPE usa tablas FP16 indexadas por posiciones enteras.
- `dspark_main_hidden` es una salida diagnóstica FP16 escalada; para obtener estados ocultos sin escalar hay que ampliar a FP32 y multiplicar por 16. No se incluye modelo draft ni decodificación especulativa.
- No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva mediante ONNX Runtime GenAI.
- Razonamiento aritmético básico y respuesta a preguntas (el smoke test de la model card incluye la pregunta "What is 17 * 23?").
- Entrada multimodal de imagen: el pipeline OGA usa el tipo `gemma3` y el procesador `processing_deepseek_v41` genera `pixel_values` en FP16; requiere NumPy, Pillow, PyTorch (CPU suficiente) y Transformers.
- Soporte de chat mediante plantilla de conversación (`apply_chat_template`) con roles y contenido tipado (imagen y texto).
- Ejecución con proveedor HIP en GPUs AMD y posibilidad de offload de expertos con un build compatible de HIP EP y constantes respaldadas por fichero.
- Capacidades de tool calling, agentes, modo thinking o audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia multimodal en GPUs AMD: el paquete está configurado por defecto para `profile: hip` y permite desplegar un modelo de visión-lenguaje en hardware AMD sin recompilar el grafo, siempre que el build de ORT/OGA incluya el proveedor HIP.
- Servicio de preguntas y respuestas sobre imágenes: el pipeline `gemma3` con el procesador propio acepta una o varias imágenes locales y genera descripciones o respuestas condicionadas, útil en aplicaciones de análisis documental o inspección visual.
- Despliegue con memoria limitada mediante offload de expertos: al ser un MoE cuantizado a INT2 en expertos, el offload con caché de expertos activa permite ejecutar el modelo cuando el conjunto de pesos no cabe completo en VRAM.
- Evaluación de recetas de cuantización extrema: el paquete incluye `quant_recipe.json` y una variante con puntos cero explícitos, lo que lo hace adecuado para comparar calidad y latencia entre INT2 simétrico y cuantización con zero points en un mismo modelo base.
- Integración en pipelines ONNX Runtime GenAI existentes: al usar la librería `onnxruntime-genai` y un `genai_config.json` estándar, se puede enchufar en aplicaciones que ya consumen modelos OGA sin cambiar la capa de inferencia.
- Referencia para validación en CPU: la configuración `genai_config.cpu.json` permite ejecutar pruebas de humo y validar la corrección numérica del grafo antes de pasar a producción en HIP.
- Diagnóstico de estados ocultos: la salida `dspark_main_hidden` permite inspeccionar representaciones internas (ampliando a FP32 y multiplicando por 16) para depuración o investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 274,3 GB, por lo que el almacenamiento en disco debe superar esa cifra con margen.
- VRAM estimada para inferencia: no disponible de forma explícita; con 274,3 GB de pesos en disco, la carga completa en VRAM requiere GPUs de gran memoria o bien offload de expertos.
- GPU recomendadas: no disponibles en la información proporcionada; el backend por defecto es AMDGPU (HIP), por lo que se orienta a GPUs AMD con soporte ROCm/HIP.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del paquete hace inviable la carga completa en GPUs de consumo sin offload.
- Opciones de despliegue: ONNX Runtime GenAI (`onnxruntime-genai`) con proveedor HIP; configuración de referencia para CPU en `genai_config.cpu.json`; offload de expertos requiere un build compatible de HIP EP y constantes respaldadas por fichero, verificando que la caché de expertos esté activa.
- Latencia y throughput: no disponibles; la model card recomienda medir por separado la creación de sesión, el prefill y el decode, y usar el prefill sin chunking por defecto.
- Dependencias para la ruta multimodal: NumPy, Pillow, PyTorch (CPU suficiente) y Transformers, además de OGA.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento del modelo base DeepSeek-V4.1-Flash-1214.

## Limitaciones y advertencias

- La model card advierte explícitamente de no mezclar grafos, ficheros de datos ni el procesador con la exportación anterior; todos los ficheros deben mantenerse juntos.
- El pipeline OGA usa el tipo multimodal `gemma3`, pero no debe usarse un procesador de imagen de Gemma; hay que emplear `processing_deepseek_v41`.
- El backend por defecto es HIP con fallback a CPU deshabilitado; en entornos sin proveedor HIP la ejecución fallará salvo que se use `genai_config.cpu.json`.
- El rendimiento y la compatibilidad de HIP EP deben validarse en el sistema objetivo.
- El offload de expertos exige un build compatible de HIP EP y constantes respaldadas por fichero; si la caché de expertos no está activa, el comportamiento puede degradarse.
- La cuantización INT2 en expertos y INT4 en Engram es agresiva y puede afectar a la calidad; no se han publicado evaluaciones que cuantifiquen la pérdida.
- El escalado residual de 1/16 está plegado en el grafo; aplicar escalado adicional a entradas o logits produce resultados incorrectos.
- RMSNorm debe ejecutarse con estadísticas FP32 (`stash_type=1`); convertir el epsilon a FP16 rompe la corrección numérica.
- Las máscaras `-inf` del enrutamiento deben preservarse; su eliminación altera la selección de expertos.
- `dspark_main_hidden` está escalada; consumirla sin ampliar a FP32 y multiplicar por 16 da estados ocultos erróneos.
- No se incluye modelo draft, por lo que no hay decodificación especulativa disponible en este paquete.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base DeepSeek-V4.1-Flash-1214, cuyos términos no se detallan en la información disponible.
- No hay datos sobre sesgos, idiomas soportados ni riesgo de alucinación específicos de esta exportación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zoeyzhi/DeepSeek-V4.1-Flash-1214-fp16-experts-int2-sym-engram-int4-sym-rescale16-hipep
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Commit del modelo base referenciado: `1589ebaad349c28fa53ee02584ff0b48c1728522`
- ONNX Runtime GenAI: no se proporciona enlace en la información disponible.
