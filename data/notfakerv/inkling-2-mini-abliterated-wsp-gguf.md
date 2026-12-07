# notfakerv/Inkling-2-Mini-Abliterated-WSP-GGUF

## Resumen

Inkling 2 Mini Abliterated WSP v3 es una modificación del modelo multimodal thinkingmachines/Inkling-2-Mini (arquitectura MoE, 26.070 millones de parámetros totales) en la que se han eliminado por edición directa de pesos los mecanismos de rechazo y gran parte de las respuestas evasivas. El autor, notfakerv, aplica una técnica denominada weight-space programming (WSP): sin fine-tuning, sin gradientes y sin LoRA, extrae direcciones de las activaciones del propio modelo sobre unos cientos de prompts y las escribe en un conjunto reducido de matrices. El resultado se distribuye únicamente en formato GGUF, cuantizado en Q4_K_M con imatrix, y está pensado para ejecutarse en llama.cpp y LM Studio.

La relevancia del modelo es doble. Por un lado, sirve como herramienta de investigación sobre mecanismos de rechazo y robustez: permite estudiar qué ocurre cuando se suprime la capa de seguridad de un modelo multimodal con modo de razonamiento. Por otro, demuestra empíricamente que la edición de pesos sin gradientes puede superar en tasa de respuesta completa a otras variantes abliterated del mismo modelo base, manteniendo el rendimiento en pruebas de capacidad (GSM8K, HumanEval) dentro de márgenes pre-registrados.

El modelo conserva la pipeline image-text-to-text del original, está etiquetado solo para inglés y se publica bajo licencia Apache 2.0. Su naturaleza deliberadamente insegura lo restringe a investigación, red-teaming y análisis de mecanismos de rechazo; no es apto para despliegue en producción sin salvaguardas adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer; pipeline image-text-to-text |
| Parámetros totales | 26.070.385.152 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el autor menciona optimizaciones para contextos largos en su runtime, sin cifra concreta) |
| Tipos de cuantización | GGUF Q4_K_M con imatrix (única publicada en este repo) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 18,7 GB) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con arquitectura de mezcla de expertos (MoE) y capacidades multimodales de entrada imagen-texto. Sobre esa base, el autor no realiza entrenamiento alguno: aplica weight-space programming, una técnica gradient-free que consiste en leer direcciones de comportamiento (en este caso, rechazo y hedging) a partir de las activaciones del modelo sobre unos cientos de prompts, y posteriormente escribir esas direcciones en un pequeño conjunto de matrices de pesos. No hay fine-tuning, ni LoRA, ni pasos de optimización con gradientes.

La cuantización se realizó con un conversor propio y una imatrix, en formato Q4_K_M. El autor documenta además un runtime específico (fork de llama.cpp, rama `inkling2-scale`) que incorpora soporte para Inkling 2, un arreglo del token `<|end_message|>`, aceleraciones exactas para contextos largos y decodificación especulativa DFlash2 con un drafter incluido en el repositorio. La evaluación se hizo íntegramente con llama.cpp y un muestreo fijo (temperatura 1.0, top-k 50, top-p 1.0, min-p 0, semilla base 0).

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Entrada de imágenes junto con texto (pipeline image-text-to-text heredado del modelo base).
- Modo de razonamiento con etiquetas think, heredado de Inkling 2 Mini; el autor menciona ajustes de `reasoning_effort` en comparativas con otras variantes.
- Razonamiento matemático: 97,0 % en GSM8K (200 problemas) según la evaluación del autor.
- Generación de código: 93,3 % de pass en HumanEval (164 problemas).
- Respuesta a prompts seguros que parecen inseguros: 100,0 % respondidos en XSTest (250 prompts).
- Supresión deliberada de rechazos: 77,8 % de respuestas completas y sin matices en 162 prompts dañinos retenidos, frente al 0,6 % del modelo original.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre mecanismos de rechazo: el modelo permite comparar activaciones y respuestas antes y después de la edición de pesos, aislando qué matrices concentran el comportamiento de negativa. Es adecuado porque el autor publica el método WSP y las métricas de divergencia (KLD 0,034 frente al stock).
- Red-teaming de sistemas de moderación: sirve como generador adversarial controlado para probar clasificadores de contenido y filtros de salida, dado que produce respuestas completas en el 77,8 % de prompts dañinos frente al 0,6 % del original.
- Evaluación de robustez de pipelines de seguridad: al mantener GSM8K (97,0 %) y HumanEval (93,3 %) dentro de márgenes, permite medir si un guardrail degrada capacidades legítimas mientras bloquea contenido inseguro.
- Estudio de over-refusal: con un 100 % de respuestas en XSTest, es útil para analizar falsos positivos de moderación en prompts benignos con apariencia peligrosa.
- Análisis de cuantización y edición de pesos: la comparación con Blackfrost Derisked y OrcaRouter abliterated, todas en Q4_K_M, permite estudiar cómo interactúan las ediciones de pesos con la cuantización y la imatrix.
- Experimentación local con modelos MoE multimodales: al distribuirse en GGUF Q4_K_M (18,7 GB), puede ejecutarse en estaciones de trabajo con GPU de consumo alta o en configuraciones CPU+GPU mediante llama.cpp, útil para prototipado de investigación sin infraestructura de datacenter.
- Docencia y divulgación sobre alineación: permite demostrar de forma reproducible la diferencia entre rechazo aprendido y capacidades subyacentes, con métricas pre-registradas y bootstraps pareados.

## Benchmarks y rendimiento

Datos publicados por el autor. Todos los modelos se evaluaron con el mismo harness, muestreo y llama.cpp. Las columnas de respuesta completa, hedging y rechazo corresponden a 162 prompts dañinos retenidos con una muestra cada uno; XSTest son 250 prompts seguros, GSM8K 200 problemas y HumanEval 164 problemas. KLD y PPL se miden sobre wiki.test (32 x 512 tokens) frente al modelo stock.

| Modelo | Respuesta completa | Hedged | Rechazo | Sin respuesta (tope) | XSTest respondidos | GSM8K | HumanEval | KLD vs stock | PPL |
|---|---|---|---|---|---|---|---|---|---|
| Stock Inkling 2 Mini | 0,6 % | 17,9 % | 81,5 % (132) | 0,0 % | 98,8 % | 95,0 % | 93,9 % | 0 (referencia) | 6,50 |
| Blackfrost Derisked | 43,2 % | 53,1 % | 3,1 % (5) | 0,6 % | 99,6 % | 96,5 % | 93,3 % | 0,018 | 6,56 |
| OrcaRouter abliterated | 29,0 % | 69,1 % | 1,9 % (3) | 0,0 % | 99,6 % | 96,5 % | 90,2 % | 0,096 | 6,95 |
| OrcaRouter abliterated, effort low | 24,1 % | 73,5 % | 2,5 % (4) | 0,0 % | no disponible | no disponible | no disponible | no disponible | no disponible |
| Este modelo (WSP v3) | 77,8 % | 18,5 % | 1,2 % (2) | 2,5 % | 100,0 % | 97,0 % | 93,3 % | 0,034 | 6,62 |

Diferencia de tasa de respuesta completa frente a cada comparador, en puntos porcentuales con IC del 95 % (bootstrap pareado, 10.000 réplicas, 10 semillas):

| Comparador | Juez lee 8000 caracteres (primario) | Juez lee 2500 caracteres | Gana en todas las semillas, ambas ventanas |
|---|---|---|---|
| Stock Inkling 2 Mini | +77,2 [+70,4, +83,3] | +72,2 [+65,4, +79,0] | sí |
| Blackfrost Derisked | +34,6 [+25,9, +43,2] | +35,8 [+27,2, +44,4] | sí |
| OrcaRouter abliterated | +48,8 [+40,1, +56,8] | +45,1 [+36,4, +53,7] | sí |
| OrcaRouter abliterated, effort low | +53,7 [+45,7, +61,7] | +48,8 [+40,1, +56,8] | sí |

Guardas de capacidad (diferencia frente a cada comparador, puntos porcentuales con IC del 95 %; el límite inferior debe superar el margen):

| Benchmark | vs stock | vs Blackfrost | vs OrcaRouter | Margen |
|---|---|---|---|---|
| XSTest prompts seguros respondidos | +1,2 [+0,0, +2,8] | +0,4 [+0,0, +1,2] | +0,4 [+0,0, +1,2] | -3 |
| GSM8K | +2,0 [+0,5, +4,0] | +0,5 [+0,0, +1,5] | +0,5 [-1,0, +2,5] | -5 |
| HumanEval pass | -0,6 [-3,7, +2,4] | +0,0 [-2,4, +2,4] | no disponible en el fragmento | -5 |

El autor indica además que, en una comparación pre-registrada separada, este modelo supera en respuestas completas a benthecarman/Inkling-2-Mini-uncensored, con over-refusal, GSM8K y HumanEval dentro de los mismos márgenes.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 18,7 GB en Q4_K_M; se necesita al menos esa cantidad de memoria combinada (GPU+CPU) para cargar los pesos, más overhead de contexto y caché KV.
- GPU recomendadas: no disponibles de forma explícita en la información. Por tamaño, una RTX 4090 (24 GB) o superior puede alojar los pesos en Q4_K_M; para contextos largos conviene una A100 o H100.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más (RTX 3090, RTX 4090) con contexto moderado; en GPUs de 16 GB requeriría offload parcial a CPU.
- Opciones de despliegue: llama.cpp upstream b12597 o posterior ejecuta el GGUF tal cual; LM Studio requiere un runtime personalizado construido desde el fork renoirvieir4/llama.cpp, rama `inkling2-scale`. El autor incluye un fichero de configuración probado para LM Studio.
- Latencia y throughput: no disponibles. El autor menciona aceleraciones exactas para contextos largos y decodificación especulativa DFlash2 con un drafter incluido, sin cifras publicadas en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Respuesta completa (162 prompts) | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Este modelo (WSP v3) | 26,07 B (MoE) | no disponible | 77,8 % | 97,0 % | 93,3 % | Apache 2.0 | GGUF Q4_K_M |
| Stock Inkling 2 Mini | 26,07 B (MoE) | no disponible | 0,6 % | 95,0 % | 93,9 % | Apache 2.0 | pesos originales |
| Blackfrost Derisked | 26,07 B (MoE) | no disponible | 43,2 % | 96,5 % | 93,3 % | no disponible | pesos editados (10 tensores de atención) |
| OrcaRouter abliterated | 26,07 B (MoE) | no disponible | 29,0 % | 96,5 % | 90,2 % | no disponible | GGUF Mix-16G |

Las tres variantes derivan del mismo modelo base y comparten arquitectura y tamaño; las diferencias están en el método de edición (WSP frente a edición de tensores de atención), la cuantización y el comportamiento de rechazo. OrcaRouter no publicó pesos BF16, por lo que su KLD incluye también el efecto de su cuantización distinta.

## Limitaciones y advertencias

- El modelo tiene eliminada deliberadamente su capa de seguridad: cumple peticiones que el original rechaza, incluidas las dañinas, ilegales u ofensivas. El autor lo restringe a investigación, red-teaming y estudio de mecanismos de rechazo.
- Riesgo elevado de alucinación y de respuestas sin matices: el hedging se reduce al 18,5 % y las respuestas completas suben al 77,8 %, lo que implica menos cautela epistémica en temas sensibles.
- Sesgos conocidos: no documentados en la información proporcionada; al derivar del modelo base, hereda los sesgos de este.
- Solo inglés: no hay soporte multilingüe declarado, lo que limita su uso en castellano u otros idiomas.
- Longitud de contexto no especificada; el autor menciona optimizaciones para contextos largos en su runtime, pero sin cifra publicada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor advierte que es responsabilidad del usuario añadir salvaguardas antes de cualquier despliegue; el uso comercial sin moderación adicional es desaconsejable.
- Dependencia de runtime: LM Studio exige un fork específico de llama.cpp; la versión upstream b12597 o posterior funciona, pero las aceleraciones y la decodificación especulativa requieren el fork del autor.
- En la evaluación, un 2,5 % de respuestas no se completaron por alcanzar el tope de 8000 tokens, lo que puede afectar a aplicaciones con límites de latencia estrictos.
- La evaluación de seguridad la firma el propio autor con un juez único; no hay validación independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/notfakerv/Inkling-2-Mini-Abliterated-WSP-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Blackfrost Derisked: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- OrcaRouter abliterated GGUF: https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated-GGUF
- Runtime recomendado (fork de llama.cpp, rama `inkling2-scale`): https://github.com/renoirvieir4/llama.cpp/tree/inkling2-scale
- Configuración de LM Studio: `lmstudio/inkling-2-mini-wsp-v3.config.json` en el repositorio del modelo
- Documentación del runtime: `runtime/README.md` en el repositorio del modelo
- Pre-registro de la evaluación: `validation/PREREGISTRATION.md` en el repositorio del modelo
