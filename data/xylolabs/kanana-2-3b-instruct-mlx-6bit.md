# Xylolabs/kanana-2-3b-instruct-MLX-6bit

## Resumen

kanana-2-3b-instruct-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo kakaocorp/kanana-2-3b-instruct, publicada por Xylolabs. El modelo original es un small language model (SLM) de 3B parámetros desarrollado por Kakao (Corea del Sur) como parte de la segunda generación de su serie Kanana, orientada a despliegue compacto y eficiente. Esta variante concreta está pensada para ejecutarse en hardware Apple Silicon mediante el framework MLX.

El modelo base fue preentrenado desde cero sobre clústeres de TPU y posteriormente ajustado con supervisión (SFT) y aprendizaje por refuerzo para mejorar el seguimiento de instrucciones y el razonamiento. Soporta ventanas de contexto nativas de hasta 32.768 tokens y emplea una arquitectura híbrida de atención con Sliding Window Attention (SWA) en proporción 3:1 respecto a capas de atención completa.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 3B en Mac con un peso de 2,58 GB, manteniendo una divergencia KL media de 0,00652 frente a la referencia en BF16 y un 95,89% de acuerdo top-1, según las mediciones publicadas por el autor de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención híbrida (Sliding Window Attention 3:1 + atención completa con YaRN) |
| Parametros totales | 3B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica también variantes de 8, 4 y 3 bits |
| Idiomas soportados | no disponible (el tokenizador Kanana-2 optimiza coreano; el modelo base no declara lista de idiomas) |
| Licencia | Kanana Open License |
| Formato de pesos | safetensors (formato MLX), repositorio de 2,6 GB |

## Arquitectura y entrenamiento

El modelo base kanana-2-3b-instruct es un transformer decoder-only preentrenado desde cero en clústeres de TPU. Su innovación principal es la atención híbrida con Sliding Window Attention en un esquema 3:1 (tres capas de ventana deslizante de tamaño 1024 por cada capa de atención completa). Las capas de atención completa aplican YaRN y las de ventana deslizante mantienen RoPE, lo que reduce el uso de KV-cache hasta un 72,7% a 32K de contexto frente a un modelo solo de atención completa.

El post-entrenamiento combina supervised fine-tuning y aprendizaje por refuerzo. El tokenizador Kanana-2 mejora la eficiencia de tokenización en coreano más de un 30% respecto a la generación anterior. Esta variante de 6 bits ha sido producida por Xylolabs mediante cuantización MLX y evaluada frente a la referencia en BF16 sobre 80 fragmentos de WikiText-2, 35 de chat sintético y 39 de prosa reservada, a 512 tokens.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones.
- Razonamiento y resolución de problemas, reforzados mediante RL en el post-entrenamiento.
- Contexto largo nativo de hasta 32.768 tokens con KV-cache reducida gracias a SWA.
- Tokenización optimizada para coreano (más de un 30% de mejora de eficiencia).
- Ejecución local en Apple Silicon mediante MLX (`mlx_lm.generate`).
- Capacidades de tool calling, agentes o visión: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno en un portátil Apple Silicon con 2,58 GB de pesos, sin necesidad de GPU dedicada ni conexión a la nube.
- Procesamiento de documentos largos en local: con 32.768 tokens de contexto y KV-cache reducida por SWA, es adecuado para resumir o consultar contratos, informes o artículos extensos en un equipo de escritorio.
- Aplicaciones en coreano: el tokenizador Kanana-2 reduce el número de tokens por texto coreano en más de un 30%, lo que abarata el coste de inferencia en ese idioma.
- Prototipado rápido de aplicaciones de IA generativa: al ejecutarse con `mlx_lm` en un solo comando, sirve para validar prompts y flujos conversacionales antes de migrar a un modelo mayor.
- Chatbot de atención al cliente en dispositivos con recursos limitados: el tamaño de 2,58 GB permite integrarlo en aplicaciones de escritorio o entornos embebidos con memoria restringida.
- Generación de texto en entornos sin conexión: al ser un modelo local sin dependencias de API, es apto para escenarios con requisitos de privacidad o conectividad intermitente.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantización publicados por Xylolabs frente a la referencia BF16 de kakaocorp/kanana-2-3b-instruct (medidos en una NVIDIA H200, 512 tokens):

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 3,38 GB | 0,00296 | 0,00297 | 0,00296 | 0,00296 | 97,42% | 7/7 |
| **MLX-6bit** | 2,58 GB | 0,00645 | 0,00659 | 0,00651 | 0,00652 | 95,89% | 7/7 |
| MLX-4bit | 1,99 GB | 0,04280 | 0,05182 | 0,04911 | 0,04791 | 88,79% | 7/7 |
| MLX-3bit | 1,59 GB | 0,20069 | 0,22717 | 0,20392 | 0,21059 | 77,03% | 6/7 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 2,58 GB de pesos en 6 bits; el pico de memoria debe sumar el KV-cache (reducido por SWA) y el overhead del runtime MLX.
- Hardware objetivo: Apple Silicon (MLX está diseñado para chips M-series de Apple).
- GPU CUDA: el formato MLX no es directamente ejecutable en GPU NVIDIA; para CUDA habría que usar la versión original en safetensors o GGUF.
- Cabe en cualquier Mac con Apple Silicon moderno; el modelo de 3 bits (1,59 GB) está pensado para configuraciones con memoria limitada, según el autor.
- Despliegue: `mlx_lm.generate --model Xylolabs/kanana-2-3b-instruct-MLX-6bit --prompt "Hello"`. No se mencionan otras opciones de despliegue para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-MLX-6bit | 3B | 32.768 | MLX safetensors, 6 bits | Kanana Open License | Cuantización de Xylolabs; Mean KL 0,00652, Top-1 95,89% |
| kakaocorp/kanana-2-3b-instruct | 3B | 32.768 | safetensors (BF16) | Kanana Open License | Modelo base original de Kakao |
| kakaocorp/kanana-2-1.3b-instruct | 1,3B | 32.768 | safetensors | Kanana Open License | Derivado por poda en cascada y destilación; orientado a on-device |
| Xylolabs/kanana-2-3b-instruct-MLX-8bit | 3B | 32.768 | MLX safetensors, 8 bits | Kanana Open License | 3,38 GB; Mean KL 0,00296, Top-1 97,42% |

## Limitaciones y advertencias

- La información disponible no detalla sesgos conocidos del modelo base; conviene evaluarlos antes de uso en producción.
- Riesgo de alucinación inherente a un SLM de 3B; no se han publicado evaluaciones de factualidad.
- La lista de idiomas soportados no está declarada; el tokenizador está optimizado para coreano, pero el rendimiento en otros idiomas no está documentado.
- La licencia Kanana Open License es "other" y no es una licencia estándar de código abierto; es necesario revisar el texto de LICENSE antes de un uso comercial.
- El formato MLX limita la ejecución a hardware Apple Silicon; no es portable a GPU NVIDIA sin reconversión.
- La cuantización de 6 bits introduce una divergencia KL media de 0,00652 y reduce el acuerdo top-1 al 95,89% frente al BF16; para tareas sensibles a la precisión, considerar la variante de 8 bits.
- El recuento de parámetros de 3B procede del nombre del modelo y no está verificado.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-6bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Variante 8 bits: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-3bit
- Colección Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao sobre Kanana-2 SLM: https://tech.kakao.com/posts/826
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de la cuantización: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-6bit/blob/main/BENCHMARKS.md
- Datos de precisión por tamaño: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-6bit/blob/main/accuracy-by-size.csv
