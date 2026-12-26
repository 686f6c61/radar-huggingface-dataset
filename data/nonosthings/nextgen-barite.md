# nonosthings/NextGen-Barite

## Resumen
NextGen Barite es un modelo de lenguaje compacto de 36,2 millones de parámetros desarrollado por nonosthings y entrenado desde cero en PyTorch. Está diseñado para ofrecer respuestas conversacionales instantáneas en dispositivos locales dentro de la aplicación NextGen (app.nonosthings.com/nextgen), sin dependencia de la nube. Se distribuye exclusivamente en formato GGUF F16 dentro del ecosistema llama.cpp.

Su interés radica en su tamaño reducido (~69 MB de pesos) combinado con una ventana de contexto de 65.536 tokens, lo que lo sitúa en la categoría de small language models orientados a ejecución on-device. La arquitectura sigue un transformer estándar con RMSNorm, RoPE, GQA, SwiGLU y embeddings atados, exportado en el layout `llama` de GGUF. Existe un contrapunto experimental con razonamiento denominado nonosthings/NextGen-Onyx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer custom (RMSNorm, RoPE, GQA, SwiGLU, embeddings atados), exportado en layout GGUF `llama` |
| Parametros totales | 36.218.240 (~36,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | F16 (único formato publicado, `Barite.gguf`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | GGUF |

Detalles adicionales de la arquitectura publicados por el autor: 7 capas, dimensión oculta 640, tamaño feed-forward 1.792, 10 cabezas de atención de consulta y 2 cabezas KV (GQA), vocabulario de 8.192 tokens con tokenizador BPE a nivel de byte (`gpt2`).

## Arquitectura y entrenamiento
NextGen Barite es un transformer de 7 capas entrenado desde cero, no un modelo derivado de otro checkpoint. Emplea normalización RMSNorm, codificación posicional rotatoria (RoPE), atención con consultas agrupadas (GQA, 10 Q / 2 KV) y activación SwiGLU en las capas feed-forward. Los embeddings están atados entre entrada y salida. Se exporta en el layout GGUF `llama` con plantilla de chat embebida que usa los tokens de control `<user>`, `<assistant>` y `<end>`.

El modelo aparece identificado como variante `NextGen Barite v3 64K Step 81700`, lo que sugiere un entrenamiento de 81.700 pasos orientado a la ventana de 64K tokens. Los datos proceden del repositorio `nonosthings/NextGen-Training-Data`, que según el autor contiene un subconjunto redistribuible de ejemplos creados por el proyecto; las particiones de evaluación, desarrollo y test no se incluyen. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en inglés con formato de chat multi-turno (`<user>`/`<assistant>`/`<end>`).
- Contexto largo de hasta 65.536 tokens.
- Inferencia on-device mediante llama.cpp y runtimes compatibles con GGUF.
- Uso como endpoint compatible (el repositorio está etiquetado como `endpoints_compatible`).
- Sin capacidades documentadas de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (existe un modelo separado, NextGen-Onyx, para razonamiento experimental).

## Casos de uso
- Chat offline en aplicación de escritorio o móvil: el modelo puede gestionar conversaciones con memoria de contexto extensa (hasta 65.536 tokens) sin conexión, al ocupar menos de 70 MB en F16.
- Asistente embebido en el navegador mediante compilaciones WebAssembly de llama.cpp: su tamaño reducido facilita la carga rápida y la ejecución local.
- Prototipado de pipelines de chat en llama.cpp: útil para validar plantillas de chat y flujos de integración en frameworks compatibles con GGUF antes de escalar a modelos mayores.
- Educación y experimentación docente: permite ilustrar el ciclo completo de entrenamiento desde cero (tokenizador BPE de 8.192 tokens, arquitectura transformer pequeña, exportación GGUF) en entornos de recursos limitados.
- Pruebas de ingeniería de contexto largo: con 65.536 tokens de ventana, sirve para experimentar con técnicas de compactación de prompt en entornos sin GPU dedicada.
- Filtros o clasificadores de intención locales y ligeros: su latencia baja en CPU permite usarlo como primera capa conversacional de enrutamiento antes de delegar a un modelo mayor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 70 MB en F16 solo para pesos; con la caché KV para 65.536 tokens y 2 cabezas KV de 7 capas la memoria adicional es pequeña, por lo que puede ejecutarse cómodamente en menos de 1 GB de RAM/VRAM.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos ~200 MB libres es suficiente para los pesos.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (y en CPU sin aceleración).
- Opciones de despliegue: llama.cpp (`llama-cli -hf nonosthings/NextGen-Barite:Barite.gguf -cnv`), runtimes GGUF compatibles y, según las etiquetas del repositorio, endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NextGen Barite | 36,2 M | 65.536 | no disponible | GGUF F16 | Hugging Face (llama.cpp) |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente en la documentación proporcionada para establecer comparativas cuantitativas con modelos de tamaño o tarea equivalentes.

## Limitaciones y advertencias
- Tamaño muy reducido (36,2 M de parámetros): alta probabilidad de errores factuales y de alucinaciones, especialmente en temas especializados.
- Razonamiento multi-paso limitado: la model card advierte explícitamente de dificultades en tareas complejas.
- Solo soporta inglés; no hay cobertura documentada de otros idiomas.
- Licencia no declarada: la ausencia de licencia explícita impide verificar las condiciones de uso comercial y redistribución; no debe desplegarse en producción sin aclaración legal.
- Único formato publicado (GGUF F16): no hay cuantizaciones oficiales Q4/Q8 ni pesos en safetensors.
- Metadatos de entrenamiento escasos: sin número de tokens, composición de datos ni detalles de alineación (RLHF/DPO), lo que dificulta evaluar sesgos y calidad.
- La ventana de 65.536 tokens es amplia para su tamaño; no hay datos publicados sobre el rendimiento efectivo en contextos largos.

## Enlaces
- Hugging Face: https://huggingface.co/nonosthings/NextGen-Barite
- Modelo hermano de razonamiento experimental: https://huggingface.co/nonosthings/NextGen-Onyx
- Dataset de entrenamiento: https://huggingface.co/datasets/nonosthings/NextGen-Training-Data
- Repositorio del proyecto NextGen: https://github.com/nonosthings/NextGen
- Aplicación NextGen: https://app.nonosthings.com/nextgen/
