# P2Enjoy/gemma-4-E4B-it-D1A-GGUF

## Resumen

Gemma 4 E4B-it con decisiones D1A es una distribución en formato GGUF del modelo Gemma 4 E4B-it de Google, combinada con un adaptador específico (D1A) desarrollado por el autor del repositorio (P2Enjoy, sobre el adaptador original de JohnP1). El paquete permite servir dos rutas funcionales desde un mismo backbone residente: una ruta de chat de texto con el decodificador original de Gemma y una ruta de "decisiones tipadas" que activa un adaptador D1A separado y lee una cabeza de puntero en F32. Ambas rutas mantienen prefijos KV reutilizables e independientes.

El modelo resuelve el problema de unificar generación de texto conversacional con la emisión de decisiones estructuradas y tipadas (por ejemplo, respuestas booleanas o de tipo `noul` sobre un estado dado) sin necesidad de cargar dos modelos distintos en memoria. Esto es relevante para pipelines de agentes y sistemas de extracción de decisiones donde la latencia y el coste de VRAM importan.

La arquitectura subyacente es la de Gemma 4 E4B-it (transformer decoder-only), cuantizada a GGUF para su uso con llama.cpp. El repositorio pesa 14,3 GB e incluye variantes Q4_K_M y Q8_0, además del adaptador y la cabeza en F32, un proyector multimodal `mmproj-F16.gguf` y ficheros de configuración y sumas de verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), con adaptador D1A y cabeza de puntero F32 para decisiones |
| Parametros totales | 34.881.536 (según safetensors del modelo base registrado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (por defecto), Q8_0; adaptador y cabeza en F32; proyector multimodal en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E4B-it, un transformer decoder-only de Google, y le añade un adaptador D1A entrenado por separado (según el registro de procedencia `D1A-provenance.json`) que se activa únicamente en la ruta de decisiones. La ruta de chat utiliza el decodificador original sin modificaciones. La ruta de decisiones combina el adaptador con una cabeza de puntero en F32 que produce salidas tipadas (por ejemplo, preguntas de tipo `noul` con instrucciones y respuestas booleanas).

La innovación principal es el modo dual: un mismo backbone residente sirve chat y decisiones con prefijos KV separados y reutilizables, de modo que se puede intercalar una petición de chat entre dos decisiones y seguir reutilizando el prefijo de decisión. La conversión a GGUF preserva el adaptador y la cabeza en F32; los pesos GGUF provienen de la conversión fijada de Unsloth. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO para el adaptador D1A en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno mediante la ruta de chat (decodificador Gemma original).
- Emisión de decisiones tipadas y estructuradas mediante la ruta D1A (por ejemplo, preguntas booleanas sobre un estado textual).
- Reutilización de prefijos KV independientes para chat y decisiones en el mismo servidor.
- Soporte multimodal opcional mediante `mmproj-F16.gguf` (proyector de visión) al arrancar el servidor con `--mmproj`.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`) y endpoint específico `/v1/systemone` para decisiones.
- Estadísticas de caché por petición (`usage.input_tokens_details` con tokens reutilizados y recalculados).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Extracción de decisiones booleanas sobre estados textuales: la ruta D1A permite enviar un estado (por ejemplo, "la factura se pagó dos veces") y una pregunta tipada, obteniendo una respuesta estructurada sin pasar por generación libre.
- Servicio unificado de chat y decisiones en producción: un único servidor llama.cpp atiende ambas rutas, reduciendo el número de procesos y el consumo de VRAM frente a desplegar dos modelos.
- Pipelines de agentes con caché de prefijos: la reutilización de prefijos KV entre peticiones de decisión reduce el coste de cómputo en flujos con contexto repetido.
- Clasificación y enrutamiento en sistemas de atención al cliente: la ruta de decisiones puede determinar condiciones (duplicados, reembolsos, incidencias) antes de derivar a la ruta de chat para la respuesta al usuario.
- Procesamiento multimodal con el proyector F16: al arrancar con `--mmproj`, el modelo puede incorporar entradas de imagen en la ruta de chat para tareas de descripción o análisis.
- Despliegue en hardware de consumo: la variante Q4_K_M permite ejecutar el modelo en GPUs con VRAM moderada mediante llama.cpp, con opción de Q8_0 para mayor fidelidad.
- Validación de integridad en entornos regulados: el repositorio incluye `SHA256SUMS` y `decision-config.json` con revisiones y digests, lo que facilita la verificación de artefactos en despliegues auditables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio remite a un informe de cualificación (`QUALIFICATION.md`) con métricas retenidas, calibración y comportamiento de caché, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 14,3 GB e incluye Q4_K_M y Q8_0, por lo que la VRAM necesaria depende de la variante cargada y del contexto.
- GPU recomendadas: el quickstart está documentado para Linux con NVIDIA CUDA; se requiere driver NVIDIA y toolkit CUDA. No se especifican modelos concretos de GPU.
- GPU de consumo: no se confirma compatibilidad explícita; el uso de Q4_K_M y llama.cpp sugiere que puede caber en GPUs de consumo con VRAM suficiente, pero no se aporta cifra.
- Opciones de despliegue: llama.cpp (fork `martinobettucci/llama.cpp`, rama `dual-mode`, revisión `918d3533727823b33f7b07138cfa3cbda0e5ef7f`), servidor `llama-server` con script `serve-resident.sh`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; el informe de caché (`docs/dual-mode/prefix-cache.md`) contiene mediciones de caché en ambos tamaños (E4B y E2B).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 E4B-it D1A (este) | 34.881.536 | no disponible | Apache 2.0 | GGUF | Chat + decisiones tipadas con prefijos KV separados |
| Gemma 4 E2B-it D1A | no disponible | no disponible | Apache 2.0 | GGUF | Variante menor del mismo paquete dual, referenciada en la model card |
| Gemma 4 E4B-it (base) | 34.881.536 | no disponible | Apache 2.0 | safetensors / GGUF | Modelo base sin adaptador D1A ni ruta de decisiones |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp (rama `dual-mode`) y una revisión fijada; no funciona con llama.cpp upstream sin ese soporte.
- El quickstart está documentado únicamente para Linux con NVIDIA CUDA; no se detalla soporte para otras plataformas o backends.
- La longitud de contexto, los idiomas soportados y el soporte de tool calling no están documentados en la información disponible.
- El adaptador D1A y la cabeza F32 son específicos del paquete; su calidad depende del entrenamiento del adaptador, cuyos datos y receta no se detallan en la información proporcionada.
- Riesgo de alucinación inherente a los modelos generativos; la ruta de decisiones tipadas reduce la superficie de error pero no la elimina.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 y del adaptador original de JohnP1.
- El repositorio incluye sumas de verificación; se recomienda validarlas antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/P2Enjoy/gemma-4-E4B-it-D1A-GGUF
- Modelo base Gemma 4 E4B-it: https://huggingface.co/google/gemma-4-E4B-it
- Adaptador original D1A: https://huggingface.co/JohnP1/d1a-e4b-it
- Variante E2B del paquete: https://huggingface.co/P2Enjoy/gemma-4-E2B-it-D1A-GGUF
- Fork de llama.cpp (rama dual-mode): https://github.com/martinobettucci/llama.cpp/tree/dual-mode
- Revisión cualificada del fork: https://github.com/martinobettucci/llama.cpp/tree/918d3533727823b33f7b07138cfa3cbda0e5ef7f
- Documentación de caché de prefijos: https://github.com/martinobettucci/llama.cpp/blob/918d3533727823b33f7b07138cfa3cbda0e5ef7f/docs/dual-mode/prefix-cache.md
- Conversión GGUF de Unsloth: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF/tree/bfc15c382204943c3a8fff0c750b94ae2364d7a3
