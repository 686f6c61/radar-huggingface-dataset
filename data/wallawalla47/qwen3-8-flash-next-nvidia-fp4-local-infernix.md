# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix

## Resumen

Qwen3.8-Flash-Next NVIDIA FP4-Local para Infernix es un artefacto de inferencia empaquetado por el usuario wallawalla47 a partir del checkpoint `nvidia/Qwen3.8-Flash-Next-FP4-Local`, una destilación con conciencia de cuantización del modelo Qwen3.8-Flash-Next. El artefacto no es un modelo nuevo: es una conversión bit-exacta de los pesos NVFP4 (expertos enrutados), MXFP8 (proyecciones de atención y GDN) y la tabla n-gram PLE de NVIDIA, reempaquetada en el formato propietario `.infernix` para el motor C++/CUDA Infernix.

La relevancia del artefacto radica en su estrategia de despliegue: permite ejecutar un modelo MoE multimodal de gran tamaño (48 capas, 512 expertos enrutados por capa, top-10, con drafter MTP y visión) en una única GPU de consumo RTX 5090 con 32 GB de VRAM. Para ello, los 24.576 expertos enrutados residen en RAM del host fijada (pinned), una caché de VRAM mantiene los más calientes, la CPU calcula parte de los fallos de cada capa y la tabla n-gram PLE de 29 GB se lee desde una unidad NVMe en bloques aleatorios de 4 KiB.

El autor declara explícitamente que el artefacto, la receta de conversión, el motor y buena parte de la model card se generaron con ayuda de IA, y que se trata de trabajo de aficionado que probablemente no sea completo ni exacto. La licencia es el NVIDIA Open Model Agreement, con atribución adicional bajo Qwen Community License 1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión) con drafter MTP y tabla n-gram PLE |
| Parámetros totales | no disponible (24.576 expertos enrutados; artefacto de 77,4 GB en pesos + 29,1 GB de tabla n-gram) |
| Parámetros activos | top-10 de 512 expertos enrutados por capa, 48 capas |
| Longitud de contexto | hasta 262.144 tokens (`--max-context 262144` en el ejemplo de ejecución) |
| Tipos de cuantización | NVFP4 (expertos, MLP de visión, tabla n-gram), MXFP8 (atención, GDN, expertos compartidos), BF16 (proyecciones a/b de GDN, atención de visión), FP32 (normas), 2-bit (copias del LM head y proposal head para screened heads) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model Agreement (con atribución Qwen Community License 1.0) |
| Formato de pesos | `.infernix` (3 partes) + volumen `.ngram` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE con 48 capas y 512 expertos enrutados por capa con enrutamiento top-10, lo que da un total de 24.576 expertos. Incorpora un drafter MTP (multi-token prediction) para decodificación especulativa y un codificador de visión, lo que lo convierte en un modelo image-text-to-text. La nomenclatura "GDN" en las proyecciones sugiere componentes de atención lineal o híbrida, aunque la model card no detalla su funcionamiento. El checkpoint de NVIDIA es una destilación con conciencia de cuantización (QAT) que almacena los expertos ya en NVFP4 con escalas de bloque, las proyecciones en MXFP8 y la tabla n-gram en NVFP4.

La conversión realizada por wallawalla47 es bit-exacta para los expertos enrutados (códigos NVFP4, escalas de bloque, multiplicadores FP32 y escalas de activación), las proyecciones MXFP8 y la tabla n-gram (320.001.536 filas verificadas sin discrepancias). Solo el drafter MTP se recuantizó (1.556 tensores). Se añadieron un proposal head para el drafter y copias de 2 bits del LM head y del proposal head (273 MB) para los screened heads experimentales de Infernix, que puntúan todas las filas desde la copia y calculan exactamente solo las mejores. La verificación con `python -m tools.flash_next.verify_artifact` confirmó 1.616 tensores sin redondeo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con MLP de visión en NVFP4.
- Razonamiento multi-paso y decodificación especulativa mediante drafter MTP propio o el drafter externo DFlash2.
- Decodificación especulativa con DFlash2: 8-11 % más rápida que el MTP propio con `--draft-tokens auto`, y hasta un 26 % en código muestreado.
- Soporte de contexto largo: hasta 262.144 tokens con KV cache en int8.
- Concurrencia configurable (ejemplo con `--max-concurrency 2`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE grande en una sola RTX 5090: el artefacto permite ejecutar un modelo de 48 capas y 512 expertos por capa en 32 GB de VRAM gracias a la caché de expertos calientes en VRAM, los expertos fríos en RAM pinned y el cálculo parcial en CPU. Adecuado para investigadores que quieran experimentar con modelos de escala grande sin clúster.
- Procesamiento de documentos largos con visión: con 262.144 tokens de contexto y soporte image-text-to-text, se puede usar para analizar informes, contratos o documentación técnica que combine texto extenso e imágenes en una sola pasada.
- Generación de código asistida con decodificación especulativa: el drafter DFlash2 acelera hasta un 26 % en código muestreado, lo que lo hace útil en entornos interactivos de programación donde la latencia importa.
- Investigación en cuantización de precisión mixta: el artefacto conserva bit-exactamente NVFP4, MXFP8 y BF16, y ofrece la opción `--expert-a4-activations` para ejecutar expertos con activaciones de 4 bits a escalas calibradas de NVIDIA, lo que permite comparar el impacto de la precisión de activaciones en la salida.
- Evaluación de motores de inferencia alternativos: al estar empaquetado para Infernix, sirve para comparar el rendimiento de este motor C++/CUDA frente a vLLM, llama.cpp u otros en el mismo checkpoint.
- Despliegue de un asistente multimodal con presupuesto de VRAM ajustado: usando `--vram-past-budget` en Windows y KV cache en int8, se puede mantener una sesión conversacional con imágenes dentro de los 32 GB de una GPU de consumo.
- Reproducción y auditoría de conversiones: el archivo `conversion.json` (883 KB) documenta fuentes, métodos y formatos por objeto, lo que facilita auditar la fidelidad de la conversión respecto al checkpoint original de NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de velocidad relativa del drafter DFlash2 (8-11 % más rápido que el MTP propio; 26 % en código muestreado) y la verificación de integridad de la conversión (1.616 tensores y 320.001.536 filas n-gram sin discrepancias).

## Requisitos de hardware

- VRAM: 32 GB en una RTX 5090; el modelo usa una caché de VRAM para expertos calientes y delega el resto a RAM del host y CPU.
- RAM del host: debe alojar los 24.576 expertos enrutados en memoria pinned; el tamaño exacto no está especificado, pero el artefacto de pesos ocupa 77,4 GB.
- Almacenamiento: la tabla n-gram PLE de 29,1 GB debe residir en una unidad NVMe y pasarse con `--ngram-volume`; se lee en bloques aleatorios de 4 KiB.
- GPU recomendadas: RTX 5090 (32 GB) es el objetivo declarado; no se mencionan A100, H100 ni otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 5090 según el autor; no se confirma para otras GPU de consumo.
- Opciones de despliegue: exclusivamente el motor Infernix (`infernix-serve`), compilado desde GitHub `main` en el commit `51bdd498` o posterior. No hay soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; solo se reportan las ganancias relativas del drafter DFlash2.
- Requisito de compilación: la versión del 2026-10-24 necesita un build de Infernix que ejecute los MLP de visión en NVFP4; builds anteriores deben actualizarse.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next NVIDIA FP4-Local (Infernix) | MoE 48 capas, 512 expertos/capa, top-10, 24.576 expertos | 262.144 tokens | NVIDIA Open Model Agreement | `.infernix` / Infernix | Hugging Face, 271 descargas |
| nvidia/Qwen3.8-Flash-Next-FP4-Local (checkpoint base) | mismos que el anterior | no disponible | NVIDIA Open Model Agreement | checkpoint NVFP4/MXFP8 de NVIDIA | Hugging Face |
| Qwen3.8-Flash-Next-DFlash2-Infernix (drafter) | 776 MB | no disponible | no disponible | `.infernix` / Infernix | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a alternativas de la misma categoría. La comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El autor declara que el artefacto, la receta, el motor y la model card se generaron con ayuda de IA y que es trabajo de aficionado, probablemente incompleto o inexacto.
- Solo funciona con el motor Infernix; no es portable a vLLM, llama.cpp, Ollama, TGI ni transformers sin reconversión.
- Requiere hardware específico: RTX 5090 de 32 GB, RAM del host suficiente para 24.576 expertos pinned y una unidad NVMe para la tabla n-gram de 29 GB.
- La dependencia de lectura aleatoria de 4 KiB desde NVMe para la tabla n-gram puede introducir latencia variable según el almacenamiento.
- El uso de `--expert-a4-activations` cambia la salida respecto a la configuración por defecto de NVIDIA; no es bit-exacto.
- La licencia NVIDIA Open Model Agreement impone restricciones que deben revisarse antes de uso comercial; además hay atribución bajo Qwen Community License 1.0.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.
- El artefacto incluye objetos experimentales (screened heads de 2 bits) que solo lee Infernix y que no deben interpretarse como pesos estándar.
- La fecha de creación (2026-10-22) y la referencia al commit `51bdd498` indican que el ecosistema es muy reciente y puede cambiar sin compatibilidad hacia atrás.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix
- Checkpoint base de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-FP4-Local
- Motor Infernix (GitHub): https://github.com/Wallawalla47/Infernix
- Drafter DFlash2 para Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix
- Drafter DFlash2 original de Inco AI: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Tablas n-gram alternativas: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix#ple-n-gram-tables
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
