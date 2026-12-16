# qualcomm/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) desarrollado originalmente por Alibaba Cloud y distribuido en este repositorio por Qualcomm en una version pre-exportada y optimizada para dispositivos con chipsets Snapdragon. Cuenta con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, y combina atencion lineal Gated DeltaNet con atencion dispersa (sparse attention) y un codificador de vision, lo que le permite aceptar texto e imagenes como entrada y generar texto como salida.

Su rasgo mas destacable es una ventana de contexto nativa de 1.048.576 tokens (1 M), poco habitual en modelos desplegables en dispositivo. La version de Qualcomm se apoya en una conversion GGUF dinamica UD-Q4_K_M de Unsloth para el runtime GenieX llama.cpp, pensada para ejecucion on-device en hardware Snapdragon. Es relevante ahora porque ilustra la tendencia de llevar modelos MoE de gran tamano efectivo a portatiles y dispositivos moviles mediante cuantizacion agresiva y kernels optimizados para NPU/CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + sparse attention + capas MoE + codificador de vision |
| Parametros totales | 35B |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido activos por token, sobre 256 expertos) |
| Longitud de contexto | 1.048.576 tokens (1 M) |
| Tipos de cuantizacion | UD-Q4_K_M (GGUF dinamico de Unsloth); otras no disponibles en este repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (runtime GenieX llama.cpp); exportacion personalizada via Qualcomm AI Hub Models |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que sustituye parte de la atencion clasica por Gated DeltaNet, un mecanismo de atencion lineal, combinado con capas de sparse attention y una capa MoE con 256 expertos de los que se activan 8 enrutados mas 1 compartido por token. Esta combinacion busca reducir el coste computacional y de memoria de la atencion a contextos muy largos (hasta 1 M de tokens) manteniendo capacidad de recuperacion de informacion. Incluye ademas un codificador de vision que habilita la entrada multimodal (texto + imagen) con salida de texto.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones de decodificacion especulativa ni otros metodos de aceleracion mas alla del propio runtime GenieX llama.cpp empleado para el despliegue.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 1 M de tokens.
- Entrada multimodal: acepta imagenes junto con texto (pipeline etiquetado como text-generation y tag vlm).
- Razonamiento multi-paso y agentes: la ventana de 1 M facilita tareas de planificacion y recuperacion sobre documentos extensos.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente on-device para portatiles Snapdragon: el modelo se ejecuta con GenieX llama.cpp en Snapdragon X Elite a velocidades medidas de entre 6 y 21 tokens por segundo segun la longitud de contexto, lo que permite asistentes locales sin conexion.
- Analisis de documentos extensos: con 1 M de tokens de contexto, puede procesar manuales, contratos o bases de codigo completas en una sola pasada sin fragmentacion.
- Procesamiento multimodal en movilidad: al incluir codificador de vision, puede describir imagenes, extraer texto de capturas o responder preguntas sobre fotos directamente en el dispositivo.
- Automatizacion de flujos de trabajo en campo: tecnicos que necesitan consultar documentacion tecnica e imagenes de equipos en entornos sin conectividad.
- Prototipado de agentes locales: la combinacion de contexto largo y MoE de 3B activos permite razonamiento multi-paso con un coste computacional reducido por token.
- Evaluacion y benchmarking en hardware Qualcomm: el repositorio y la libreria AI Hub Models permiten compilar, perfilar y evaluar el modelo en dispositivos concretos para validar despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica tabla de rendimiento proporcionada corresponde a throughput en Snapdragon X Elite con runtime GENIEX_LLAMACPP y precision q4_k_m:

| Modelo | Runtime | Precision | Chipset | Contexto | Tokens/s |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | GENIEX_LLAMACPP | q4_k_m | Snapdragon X Elite | 512 | 21,36 |
| Qwen4-35B-A3B | GENIEX_LLAMACPP | q4_k_m | Snapdragon X Elite | 512 | 6,49 |
| Qwen4-35B-A3B | GENIEX_LLAMACPP | q4_k_m | Snapdragon X Elite | 512 | 8,89 |
| Qwen4-35B-A3B | GENIEX_LLAMACPP | q4_k_m | Snapdragon X Elite | 4096 | 18,13 |
| Qwen4-35B-A3B | GENIEX_LLAMACPP | q4_k_m | Snapdragon X Elite | 4096 | 8,60 |
| Qwen4-35B-A3B | GENIEX_LLAMACPP | q4_k_m | Snapdragon X Elite | 4096 | 8,64 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con cuantizacion UD-Q4_K_M de 35B el peso ronda los 18-20 GB, aunque el repo no confirma la cifra.
- GPU recomendadas: el repositorio esta orientado a chipsets Snapdragon (Snapdragon X Elite medido en la tabla de rendimiento); no se proporcionan recomendaciones para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el formato GGUF permitiria teoricamente llama.cpp en GPUs consumer, pero no hay datos de rendimiento.
- Opciones de despliegue: GenieX llama.cpp (runtime oficial del repo), Qualcomm AI Hub Models para exportacion personalizada, Qualcomm AI Hub Workbench para compilacion y perfilado.
- Latencia y throughput: 6,5 a 21,4 tokens/s en Snapdragon X Elite con contexto de 512 y 4.096 tokens (q4_k_m).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio repositorio apunta al modelo original de Alibaba Cloud (Qwen/Qwen4-35B-A3B), que comparte arquitectura y parametros pero no incluye las optimizaciones para dispositivos Qualcomm.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (Qualcomm) | 35B totales / 3B activos | 1 M | Apache 2.0 | GGUF optimizado para Qualcomm |
| Qwen4-35B-A3B (Alibaba) | 35B totales / 3B activos | 1 M | Apache 2.0 | Repositorio original |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como modelo generativo de gran tamano, debe asumirse riesgo estandar y validar salidas en produccion.
- Limitaciones de contexto o idioma: se soporta hasta 1 M de tokens, pero el rendimiento en contextos largos no esta medido en la informacion disponible; los idiomas soportados no se detallan.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero la model card incluye una lista explicita de usos prohibidos, entre ellos acceso a servicios esenciales, administracion de justicia, reconocimiento biometrico, puntuacion social, aplicaciones policiales, control migratorio, infraestructura critica, manipulacion subliminal y scraping de imagenes faciales.
- Caveats para produccion: el modelo esta optimizado para hardware Qualcomm; el rendimiento fuera de Snapdragon no esta medido. La cuantizacion Q4_K_M puede degradar la calidad frente al modelo original en precision completa. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Uso etico: la lista de aplicaciones prohibidas de la model card debe respetarse en cualquier despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/qwen4_35b_a3b
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/qwen4_35b_a3b
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- GenieX quickstart: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- GGUF UD-Q4_K_M (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/resolve/main/UD-Q4_K_M/Qwen4-35B-A3B-UD-Q4_K_M-00001-of-00002.gguf
- Comunidad Slack AI Hub: https://aihub.qualcomm.com/community/slack
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm en Wikipedia: https://en.wikipedia.org/wiki/Qualcomm
