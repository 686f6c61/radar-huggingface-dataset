# ToxGl/ToxSB-Gen1-v1.3

## Resumen
ToxSB Gen 1 v1.3 es un modelo de generación de texto de 5,34 mil millones de parámetros especializado en programación de sistemas en C (ISO C17/C23), desarrollado por ToxGL como parte de la familia open-weights ToxSB v1.0 (que abarca de 5,34B a 9,08B). Deriva de Qwen/Qwen3.5-4B (licencia Apache 2.0) mediante fine-tuning, manteniendo intactas las capacidades generales del modelo base mientras mejora específicamente la generación de código en C, C++ y tareas de programación multi-lenguaje.

El modelo está pensado para su uso en pipelines de código asistido por IA, agentes de programación locales y entornos de desarrollo que requieren ejecución en GPUs de gama consumidora (desde 6 GB de VRAM en cuantización INT4). Su relevancia actual radica en la combinación de rendimiento en benchmarks de código específicos (MultiPL-E C++ 75,8%, McEval-C 58,0%) con un footprint reducido y modos de cuantización nativos seleccionados automáticamente según la VRAM disponible.

La arquitectura subyacente es la de Qwen3.5-4B (transformer con soporte de modo thinking), con pesos en formato safetensors y un runtime propio (`toxsb`) que permite servir el modelo como API compatible con OpenAI sin necesidad de compilar C++.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B) |
| Parámetros totales | 5.343.503.440 (5,34B) |
| Parámetros activos | No es MoE (no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, INT8 (W8A16), INT4 g64/g32, INT4 mixed, NVFP4 (legacy) |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (con `custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento
El modelo se basa en Qwen/Qwen3.5-4B, un transformer de 4B parámetros del que hereda la arquitectura base. Según los metadatos del Hub, los pesos completos ascienden a 5,34 mil millones de parámetros, lo que sugiere una posible expansión del vocabulario o de los embeddings respecto al modelo base, aunque no se detalla en la información disponible. El modelo soporta modo thinking mediante las etiquetas think en la plantilla de chat (`enable_thinking=True`).

El entrenamiento consiste en un fine-tuning sobre Qwen3.5-4B orientado a programación de sistemas en ISO C17/C23, con evaluación en McEval-C, xCodeEval-C, MultiPL-E C++, MMLU-Pro (control de conocimiento general) e IFEval (seguimiento de instrucciones). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Los benchmarks se midieron en BF16 puro con presupuestos de tokens específicos (2304t en McEval-C y xCodeEval-C, 1024t en MultiPL-E C++).

## Capacidades
- Generación de código en C (ISO C17/C23) y C++, con especial orientación a programación de sistemas.
- Soporte de modo thinking (razonamiento extendido) activable mediante la plantilla de chat.
- Generación de texto general y conversación multi-turno.
- Capacidades de programación multi-lenguaje evaluadas en xCodeEval y McEval.
- Tool calling y function calling no documentados explícitamente en la información disponible.
- Capacidades de agentes y multi-step reasoning no documentadas explícitamente, aunque la integración con harnesses de agentes (Hermes, OpenCode, Cline, Roo, Continue, Aider) está soportada vía `toxsb config`.
- Capacidades multilingües limitadas a inglés y ruso.
- No se documentan capacidades de visión o audio.

## Casos de uso
- Desarrollo de código de sistemas en C: el modelo puede generar implementaciones de estructuras de datos de bajo nivel (ring buffers lock-free, asignadores de memoria, drivers) en ISO C17/C23 gracias a su especialización y al modo thinking activable.
- Asistencia en entornos de desarrollo integrados: se integra con Aider, Continue, Cline, Roo, Hermes y OpenCode mediante `toxsb config`, sirviendo como backend local de completado y generación de código.
- Servidor local compatible con OpenAI: `toxsb serve gen1` expone una API OpenAI-compatible en local, permitiendo sustituir llamadas a la nube por inferencia local en GPUs de 6-24 GB con cuantización automática según la VRAM.
- Pipelines de CI/CD para generación de código C/C++: el modelo puede generar código y tests en C++ (75,8% en MultiPL-E C++) en entornos automatizados sin depender de servicios externos.
- Investigación en code generation multilingüe: evaluación e investigación sobre generación de código en C y C++ con modelos de tamaño compacto (5,34B) ejecutables en una sola GPU consumidora.
- Desarrollo en entornos con requisitos de privacidad: al ejecutarse localmente con pesos abiertos y licencia Apache 2.0, permite procesar código propietario sin enviar datos a APIs externas.
- Prototipado de agentes de programación: la integración con harnesses de agentes (aunque no documentada en detalle) permite usar el modelo como cerebro de agentes locales de codificación.

## Benchmarks y rendimiento
| Benchmark | Qwen3.5-4B (base) | ToxSB Gen 1 v1.3 | Notas |
|---|---:|---:|---|
| McEval-C (50) (2304t) | 22/50 (44,0%) | 29/50 (58,0%) | +7 vs base (64,0% a 4096t en Gen 4) |
| xCodeEval-C (120) (2304t) | 2/120 think / 35/120 NT | 45/120 (37,5%) | +10 vs non-think, 22,5x vs think |
| MultiPL-E C++ (161) (1024t) | No disponible | 122/161 (75,8%) | JSONL por tarea verificado |
| MMLU-Pro (control general) | Baseline | -0,15 pp | Conocimiento general preservado |
| IFEval (control general) | Baseline | +0,0 a +0,6 pp | Seguimiento de instrucciones preservado |

Rendimiento de decodificación en RTX 3080 10GB (Windows nativo, HTTP SSE, modelo Gen 4 como referencia; Gen 1 igual o más rápido con 2,4-7,5 GB menos de VRAM):
- INT4 g64: 86,5-97,8+ tok/s (~3,9 GB)
- INT4 g32: ~80-90+ tok/s (~4,2 GB)
- INT4 mixed: 70,3-75,2+ tok/s (~5,1 GB)
- INT8 W8A16: ~55-75+ tok/s (~6,4 GB)
- BF16: throughput nativo CUDA-Graph (~10,7 GB)

## Requisitos de hardware
- VRAM para inferencia (modos de cuantización nativos, seleccionados automáticamente con `--quant auto`):
  - INT4 g64: ~3,9 GB (GPUs de 6 GB como 3060 / 4050 Laptop)
  - INT4 g32: ~4,2 GB (GPUs de 8 GB como RTX 3070 / 4060 8G)
  - INT4 mixed: ~5,1 GB (GPUs de 10-12 GB como RTX 3080 10G / 3060 12G / 4070 12G)
  - INT8 W8A16: ~6,4 GB (GPUs de 16 GB como RTX 4060 Ti 16G / 4080 / 5080)
  - BF16: ~10,7 GB (GPUs de 24+ GB como RTX 3090 / 4090 / 5090, A100)
- Compatibilidad con GPU consumidoras: sí, desde 6 GB de VRAM con INT4.
- GPUs legacy (sm < 8,0, RTX 20xx): requieren `pip install 'toxsb[legacy-gpu]'` para habilitar `--quant nf4` (~3,9 GB).
- Opciones de despliegue: `toxsb serve` (API OpenAI-compatible), `transformers` con `trust_remote_code=True`. No compatible aún con GGUF, llama.cpp ni Ollama.
- Plataformas verificadas: NVIDIA CUDA (Windows nativo sin WSL y Linux). AMD ROCm y Apple Silicon MPS son experimentales.
- Latencia y throughput: 86,5-97,8+ tok/s en INT4 g64 y 70,3-75,2+ tok/s en INT4 mixed sobre RTX 3080 10GB (datos medidos en Gen 4, referencia para Gen 1).

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas de rendimiento |
|---|---:|---|---|---|---|
| ToxSB Gen 1 v1.3 | 5,34B | No disponible | Apache 2.0 | Hugging Face, safetensors | MultiPL-E C++ 75,8%, McEval-C 58,0% |
| Qwen3.5-4B (base) | ~4B | No disponible | Apache 2.0 | Hugging Face | McEval-C 44,0%, xCodeEval-C 35/120 non-think |
| ToxSB Gen 4 (familia) | 9,08B | No disponible | Apache 2.0 | Hugging Face | McEval-C 64,0% a 4096t (referencia en benchmarks) |

## Limitaciones y advertencias
- Techo de conocimiento general: el conocimiento del mundo no relacionado con código permanece cercano a Qwen/Qwen3.5-4B, por lo que no debe esperarse mejora en tareas generales fuera de programación.
- Formato de runtime: no es compatible con GGUF, llama.cpp ni Ollama; requiere `toxsb serve` o `transformers` con `trust_remote_code=True`.
- Alcance de plataforma: verificado físicamente en NVIDIA CUDA (Windows nativo y Linux); AMD ROCm y Apple Silicon MPS son experimentales y pueden presentar problemas.
- Idiomas limitados a inglés y ruso; no se garantiza calidad en otros idiomas.
- El nombre "ToxSB" está reservado exclusivamente para lanzamientos oficiales de ToxGL; los derivados deben usar un nombre distinto y pueden indicar "based on ToxSB".
- Aunque la licencia Apache 2.0 no impone restricciones adicionales, el autor realiza una petición ética de no usar el modelo para malware, exploits o herramientas de intrusión no autorizada.
- No se dispone de datos sobre longitud de contexto, sesgos conocidos ni tasas de alucinación específicas.

## Enlaces
- Hugging Face: https://huggingface.co/ToxGl/ToxSB-Gen1-v1.3
- Repositorio del motor y logs de evaluación: https://github.com/ToxGL/toxsb
- Logs de benchmarks: https://github.com/ToxGL/toxsb/tree/main/benchmarks
- Familia de modelos: https://huggingface.co/ToxGl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
