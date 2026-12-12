# Xylolabs/phi-4-Tenstorrent-Tensix-BFP8

## Resumen

phi-4-Tenstorrent-Tensix-BFP8 es una cuantización de microsoft/phi-4 realizada por Xylolabs para su ejecución sobre NPUs Tenstorrent Tensix. El modelo base, phi-4, es un transformer decoder-only de 14.660 millones de parámetros desarrollado por Microsoft, orientado a razonamiento, matemáticas y generación de código con una ventana de contexto de 16.000 tokens. Esta variante no modifica la arquitectura ni los datos de entrenamiento: solo cambia la representación numérica de los pesos para que encajen en el hardware Tensix.

La aportación de Xylolabs es un esquema de cuantización en coma flotante por bloques (block floating point, BFP) con formatos bfloat8_b y bfloat4_b, aplicado de forma selectiva por capa. En la carpeta `bfp8/` se cuantizan a bfloat8_b las matrices de atención y del MLP, mientras que el resto de tensores permanece en bf16; en `bfp4/` se rebajan a bfloat4_b las proyecciones gate y up del MLP y la atención, con la proyección down en bfloat8_b. Existen además variantes `-packed` que almacenan los pesos como tiles Tensix listos para cargar con tensix-runner.

El interés de esta ficha es doble: por un lado documenta un caso real de despliegue de un LLM de 14B en aceleradores no-GPU (Tenstorrent), y por otro ofrece métricas de degradación (KL divergence frente a bf16) que permiten evaluar el coste de precisión de cada formato. El repositorio ocupa 81,6 GB e incluye las cuatro carpetas de pesos; la licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base: microsoft/phi-4) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.000 tokens (heredada de phi-4; no se indica cambio en la model card) |
| Tipos de cuantizacion | bfloat8_b (BFP8), bfloat4_b (BFP4) y bf16 para tensores no cuantizados; formatos BFP por bloques |
| Idiomas soportados | Inglés (tag `en`); la evaluación KL incluye texto en inglés y coreano |
| Licencia | MIT |
| Formato de pesos | safetensors (carpetas `bfp4/`, `bfp8/`) y tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`) |
| Tamano del repositorio | 81,6 GB |
| Tamano empaquetado BFP8 | 16,539 GB (grid) / 16,544 GB (packed) |
| Tamano empaquetado BFP4 | 11,559 GB (grid) / 11,563 GB (packed) |
| Modelo base | microsoft/phi-4 |
| Libreria | transformers (carga estándar) y tensix-runner / tt-metal (ejecución en NPU) |

## Arquitectura y entrenamiento

La arquitectura es la de phi-4 sin modificaciones: un transformer decoder-only denso de 14.660 millones de parámetros con atención multi-cabeza estándar y un bloque MLP con proyecciones gate, up y down. No hay mezcla de expertos, ni atención lineal, ni capas SSM. El contexto es de 16.000 tokens. Esta ficha no aporta información nueva sobre el entrenamiento del modelo base (composición del dataset, número de tokens, fases de RLHF o DPO); esos detalles deben consultarse en la model card de microsoft/phi-4.

La innovación de esta variante está exclusivamente en la cuantización. Xylolabs aplica block floating point, un formato en el que un bloque de valores comparte un exponente y cada elemento conserva su mantisa, lo que encaja con la aritmética nativa de los núcleos Tensix. La asignación de precisión es selectiva: en BFP8, atención y MLP van a bfloat8_b y el resto a bf16; en BFP4, atención y las proyecciones gate/up del MLP van a bfloat4_b, la proyección down a bfloat8_b y el resto a bf16. La model card reporta la divergencia KL frente a bf16 calculada sobre 16.280 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat: 0,00071 para BFP8 y 0,02224 para BFP4. Las carpetas `-packed` contienen los mismos valores verificados tensor a tensor (salvo el signo del cero), por lo que heredan esas cifras.

## Capacidades

- Generación de texto en inglés con la plantilla de chat de phi-4 (`apply_chat_template`).
- Razonamiento y matemáticas: hereda las capacidades del modelo base phi-4, orientado explícitamente a tareas de razonamiento.
- Generación de código: capacidad heredada de phi-4; no se documenta un ajuste específico adicional en esta variante.
- Ejecución en NPU Tenstorrent Tensix mediante tt-metal (v0.81.1) y tt-transformers, con soporte de `--use_hf_rope`.
- Carga estándar en transformers con `AutoModelForCausalLM` en bfloat16 y `device_map="auto"` para inspección o ejecución en GPU/CPU.
- Empaquetado y verificación de tiles: scripts `pack_tensix.py` y `verify_grid.py` incluidos en el repositorio.
- Tool calling, function calling, agentes multi-paso, visión, audio o modo thinking: no documentados en la información disponible para esta variante.

## Casos de uso

- Despliegue de un LLM de 14B en aceleradores Tenstorrent: el formato BFP8 (16,5 GB) permite cargar phi-4 en una NPU Tensix con pérdida de calidad mínima (KL 0,00071), adecuado para entornos donde no se quiere depender de GPU NVIDIA.
- Inferencia de bajo consumo en edge o servidores con presupuesto energético ajustado: la variante BFP4 reduce el peso a 11,6 GB, lo que facilita colocarlo en tarjetas Tensix de gama baja a costa de un KL de 0,02224.
- Evaluación comparativa de cuantizaciones: los scripts de verificación y las métricas KL publicadas permiten reproducir el impacto de bfloat8_b y bfloat4_b sobre el mismo modelo base, útil para investigar formatos BFP.
- Generación de texto en inglés con contexto medio (hasta 16.000 tokens): chat multi-turno, resumen de documentos y respuesta a preguntas sobre corpus de extensión moderada.
- Razonamiento y resolución de problemas matemáticos en pipelines internos: phi-4 está entrenado para estas tareas y la variante BFP8 conserva la distribución de salida casi intacta.
- Prototipado de asistentes conversacionales en inglés sobre hardware Tensix: la plantilla de chat y el ejemplo de la model card permiten arrancar un servicio de generación con `max_new_tokens` configurables.
- Investigación en hardware alternativo: sirve como referencia para medir latencia y throughput de un transformer de 14B en tt-metal con configuraciones de precisión mixta (`precision_cfg`, `fidelity_cfg`).

## Benchmarks y rendimiento

La model card solo publica métricas de divergencia KL frente a bf16, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Formato | Tamano empaquetado (GB) | KL medio vs BF16 |
|---|---|---|
| BFP4 (`bfp4/`) | 11,559 | 0,02224 |
| BFP4 packed (`bfp4-packed/`) | 11,563 | 0,02224 |
| BFP8 (`bfp8/`) | 16,539 | 0,00071 |
| BFP8 packed (`bfp8-packed/`) | 16,544 | 0,00071 |

La KL se calcula sobre 16.280 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/peso en memoria: BFP8 ocupa 16,5 GB y BFP4 11,6 GB en el formato empaquetado; el repositorio completo son 81,6 GB en disco.
- Hardware objetivo: NPUs Tenstorrent Tensix con tt-metal v0.81.1 y tt-transformers; requiere tensix-runner e4361257 o posterior para las carpetas `-packed`.
- GPU consumer: la carga estándar en transformers se hace en bfloat16, lo que exige aproximadamente 29 GB solo para pesos, más caché KV y activaciones; no cabe en GPUs de 24 GB sin cuantización adicional fuera de este repositorio. Las carpetas BFP no están pensadas para ejecutarse en CUDA.
- Opciones de despliegue: tt-metal + tt-transformers (recomendado para Tensix), transformers con `device_map="auto"` (inspección o GPU/CPU), tensix-runner para los tiles empaquetados. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos formatos.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo incluye un comando de test de rendimiento (`simple_text_demo.py -k "performance and batch-1"`) sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/phi-4-Tenstorrent-Tensix-BFP8 | 14,66B | 16.000 | BFP8/BFP4 para Tensix | MIT | Hugging Face |
| microsoft/phi-4 (base) | 14,66B | 16.000 | bf16, GPU/CPU | MIT | Hugging Face |
| Xylolabs/phi-4-Tenstorrent-Tensix-BFP4 (integrado en este repo, carpeta `bfp4/`) | 14,66B | 16.000 | BFP4 para Tensix | MIT | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a otras cuantizaciones (GPTQ, AWQ, GGUF) de phi-4 en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés declarado: aunque la evaluación KL incluye coreano, el tag de idioma es `en`; el rendimiento en otros idiomas no está garantizado.
- Degradación medible en BFP4: KL de 0,02224 frente a 0,00071 en BFP8, lo que implica una pérdida de fidelidad notable en el formato más agresivo.
- Dependencia de hardware específico: los formatos BFP y los tiles empaquetados requieren NPUs Tenstorrent y versiones concretas de tt-metal (v0.81.1) y tensix-runner; no son portables a CUDA sin conversión.
- Riesgo de alucinación heredado de phi-4: no se documenta mitigación adicional en esta variante.
- Sesgos: no se documentan análisis de sesgo específicos para esta cuantización; deben asumirse los del modelo base.
- Contexto limitado a 16.000 tokens: insuficiente para casos que requieran ventanas mayores.
- La licencia MIT permite uso comercial, pero conviene revisar `NOTICE` para los cambios introducidos por Xylolabs; los scripts `pack_tensix.py` y `verify_grid.py` son Apache-2.0.
- Repositorio de 81,6 GB: la descarga selectiva por carpeta (`--include "bfp8/*"`) es imprescindible para no arrastrar todos los formatos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio de código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- tt-metal: https://github.com/tenstorrent/tt-metal
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
