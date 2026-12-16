# zoeyzhi/DeepSeek-V4.1-Flash-1214-fp16-experts-int2-engram-int4-rescale16-hipep

## Resumen

DeepSeek-V4.1-Flash-1214-fp16-experts-int2-engram-int4-rescale16-hipep es un paquete de validacion en precision mixta derivado del modelo multimodal DeepSeek-V4.1-Flash-1214 de DeepSeek-AI, publicado por el usuario zoeyzhi. No es un modelo entrenado desde cero, sino una exportacion cuantizada y empaquetada para el runtime onnxruntime-genai (OGA), con el objetivo de ejecutar inferencia multimodal (texto e imagen) sobre GPUs AMD mediante el backend HIP.

El paquete combina expertos enrutados en INT2 con granularidad de grupo 64, proyecciones en INT8 con grupo 32 y tablas Engram en INT4 con grupo 32, manteniendo activaciones, logits y caches KV en FP16. El repositorio ocupa 279,5 GB y selecciona el proveedor AMDGPU (`profile: hip`) para las tres sesiones de inferencia, con el fallback a CPU deshabilitado.

Su relevancia es practica: demuestra una via de despliegue de un modelo de gran escala (arquitectura MoE con componente multimodal) en hardware AMD usando cuantizacion agresiva de pesos y un formato de grafo especifico de OGA. La licencia declarada es MIT. No se dispone de datos sobre parametros totales, longitud de contexto, idiomas ni benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (pipeline image-text-to-text; tipo multimodal `gemma3` en OGA), no disponible el detalle completo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados INT2 (grupo 64), proyecciones INT8 (grupo 32), tablas Engram INT4 (grupo 32); activaciones, logits y KV cache en FP16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (onnxruntime-genai), grafo y ficheros de datos asociados |
| Tamano del repositorio | 279,5 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit 1589ebaad349c28fa53ee02584ff0b48c1728522) |
| Backend | AMDGPU con perfil HIP; fallback a CPU deshabilitado |
| Escala residual | 1/16, plegada en los coeficientes post de HC y aplicada en la entrada del decoder y a la contribucion Engram |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un modelo multimodal de tipo mixture-of-experts con un componente Engram (tablas de memoria o embeddings adicionales) y atencion con RoPE. El paquete exportado conserva la topologia del modelo original pero aplica cuantizacion diferenciada por tipo de tensor: los expertos enrutados se almacenan en INT2 con grupo de 64, las proyecciones en INT8 con grupo de 32 y las tablas Engram en INT4 con grupo de 32. Las activaciones, los logits y las caches KV permanecen en FP16.

Detalles tecnicos relevantes del backend segun la model card: RMSNorm requiere estadisticas en FP32 (`stash_type=1`) y no se debe convertir epsilon a FP16; RoPE usa tablas FP16 indexadas por posiciones enteras; el enrutamiento usa log scores con `QMoE.normalize_routing_weights=1` y mascaras `-inf` preservadas; la escala residual es 1/16 y no debe aplicarse escalado adicional a entradas ni logits por parte del llamador. La salida `dspark_main_hidden` es un diagnostico FP16 escalado que debe ampliarse a FP32 y multiplicarse por 16 para obtener estados ocultos sin escalar; no se incluye modelo draft ni decodificacion especulativa. Se recomienda prefill sin trocear (unchunked) por defecto. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta conversacional multi-turno mediante plantilla de chat.
- Comprension de imagenes (pipeline image-text-to-text), con procesador propio `processing_deepseek_v41` que genera `pixel_values` en FP16.
- Razonamiento y calculo aritmetico basico en la ruta solo texto (el smoke test incluye la consulta "What is 17 * 23?").
- Ejecucion de inferencia sobre GPUs AMD mediante el proveedor HIP de onnxruntime-genai.
- Cuantizacion mixta de pesos para reducir huella de memoria manteniendo activaciones en FP16.
- No se documenta soporte explicito de tool calling, function calling, agentes o modo thinking en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia multimodal sobre GPUs AMD: el paquete permite desplegar un modelo texto-imagen en entornos con aceleracion AMD usando el proveedor HIP de onnxruntime-genai, sin depender de CUDA.
- Validacion de cuantizacion mixta: sirve como referencia para evaluar el impacto de expertos INT2, proyecciones INT8 y Engram INT4 frente a un paquete de precision mixta previo, midiendo por separado creacion de sesion, prefill y decode.
- Asistente conversacional con entrada de imagen: el procesador empaquetado y la plantilla de chat permiten construir un asistente que recibe una o varias imagenes y responde en texto.
- Prototipado de pipelines OGA: el ejemplo de smoke test con `og.Model`, `og.GeneratorParams` y `og.NamedTensors` sirve de base para integrar el modelo en aplicaciones que usen onnxruntime-genai.
- Pruebas de regresion de backend: las notas sobre RMSNorm en FP32, escala residual 1/16 y mascaras `-inf` permiten construir tests que verifiquen la correcta implementacion del grafo en un runtime concreto.
- Evaluacion de rendimiento HIP en el sistema objetivo: la model card indica que el rendimiento y la compatibilidad del execution provider HIP deben validarse en la maquina destino, por lo que el paquete es util para benchmarks de despliegue.
- Ruta solo texto para comprobaciones rapidas: con `images = []` se puede validar la ruta textual sin cargar el procesador de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 279,5 GB, por lo que la huella de pesos en disco es de ese orden y la memoria necesaria en GPU dependera de como se carguen los ficheros de datos.
- GPU recomendadas: no disponible; el paquete esta pensado para GPUs AMD con soporte HIP, y el fallback a CPU esta deshabilitado en `genai_config.json`.
- Compatibilidad con GPU de consumo: no disponible; el tamano del repositorio (279,5 GB) hace inviable su carga en GPUs de consumo con menos memoria que esa cifra.
- Opciones de despliegue: onnxruntime-genai (OGA) con proveedor AMDGPU/HIP; se requiere una build de ORT/OGA con ese proveedor. Para entrada de imagen se necesitan ademas NumPy, Pillow, PyTorch (CPU suficiente) y Transformers.
- Latencia y throughput: no disponible; la model card recomienda medir por separado creacion de sesion, prefill y decode, y usar prefill sin trocear por defecto.
- Nota de integracion: el pipeline OGA usa el tipo multimodal `gemma3`, pero no debe usarse un procesador de imagen de Gemma; hay que emplear el procesador empaquetado `processing_deepseek_v41`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-fp16-experts-int2-engram-int4-rescale16-hipep (este paquete) | no disponible | no disponible | no disponible | MIT | Hugging Face, formato ONNX/OGA, backend AMD HIP |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| Paquete de precision mixta previo del mismo autor (mencionado en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible como enlace directo |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Paquete de validacion, no un modelo autonomo: depende del modelo base DeepSeek-V4.1-Flash-1214 y de un runtime OGA con proveedor HIP; el fallback a CPU esta deshabilitado.
- No mezclar ficheros: la model card advierte de no combinar grafos, ficheros de datos ni el procesador con la exportacion anterior.
- Requiere build especifica de ORT/OGA con soporte AMDGPU (`profile: hip`); el rendimiento y la compatibilidad del execution provider HIP deben validarse en el sistema objetivo.
- Riesgo de error de integracion: usar un procesador de imagen de Gemma en lugar de `processing_deepseek_v41` produce resultados incorrectos.
- Restricciones numericas: no convertir epsilon de RMSNorm a FP16, no aplicar escalado adicional a entradas o logits, y preservar mascaras `-inf` en el enrutamiento.
- `dspark_main_hidden` es una salida diagnostica escalada; consumirla como estados ocultos sin escalar requiere ampliar a FP32 y multiplicar por 16.
- Sin modelo draft incluido: no hay decodificacion especulativa disponible en este paquete.
- Sesgos conocidos, riesgo de alucinacion, limitaciones de contexto e idioma: no disponible en la informacion proporcionada.
- Licencia MIT declarada, pero el modelo base puede tener condiciones propias no reflejadas en esta ficha; conviene revisar la licencia del modelo base antes de uso comercial.
- Repositorio sin descargas ni likes en el momento de la consulta y creado en diciembre de 2026; se trata de un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zoeyzhi/DeepSeek-V4.1-Flash-1214-fp16-experts-int2-engram-int4-rescale16-hipep
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
