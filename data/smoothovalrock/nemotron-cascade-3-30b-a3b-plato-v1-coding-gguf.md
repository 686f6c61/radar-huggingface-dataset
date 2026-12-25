# smoothovalrock/Nemotron-Cascade-3-30B-A3B-Plato-v1-Coding-GGUF

## Resumen

Nemotron-Cascade-3-30B-A3B-Plato-v1-Coding-GGUF es una distribucion cuantizada en formato GGUF del ajuste fino "Plato v1", publicado por el usuario smoothovalrock sobre el modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`. El modelo base es un hibrido NemotronH de NVIDIA con 31,58 mil millones de parametros totales y aproximadamente 3B activos, combinando 23 capas Mamba-2, 6 capas de atencion global sin RoPE y 23 capas MoE de 128 expertos, con una ventana de contexto nativa de 1M tokens.

El ajuste Plato v1 se orienta a programacion y uso agentico con eficiencia de tokens: segun la model card, reduce un 57% los tokens necesarios para resolver la misma tarea, mejora el uso paralelo de herramientas (BFCL) del 56,2% al 82,8% y multiplica por 2,5 los aciertos en LiveCodeBench v6. El distribuidor publica GGUFs preparados para llama.cpp en tamanos de 16, 20 y 24 GB, mas un LoRA conmutador de 3 MiB para activar o desactivar la variante sin censura en tiempo de carga.

Es relevante ahora porque demuestra que el ajuste fino selectivo de la tronco denso y los routers, sin tocar los expertos enrutados, permite mejorar modelos MoE grandes en equipos de consumo (una sola GPU de 24 GB a unos 143 tok/s segun el autor) sin provocar degradacion por cuantizacion en los expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida NemotronH: 23 capas Mamba-2 SSM + 6 capas de atencion Global-NoPE (2 cabezas KV) + 23 capas MoE de 128 expertos con activacion relu2 |
| Parametros totales | 31.577.940.288 (31,58B) |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | GGUF cuantizado con imatrix; el autor menciona variantes de 16 GB, 20 GB y 24 GB; matrices de tronco en Q8_0 y routers MoE en FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | MITNC-1.0 (MIT + No Claude) para los deltas Plato y la evaluacion; pesos base bajo OpenMDW-1.1 |
| Formato de pesos | GGUF (llama.cpp), con LoRA conmutador GGUF de 3,0 MiB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura NemotronH del base: 52 capas en total, de las cuales solo 6 asignan cache KV (con 2 cabezas KV cada una), lo que reduce el cache KV aproximadamente 16 veces respecto a un transformer denso de 30B. De los 31,58B de parametros, el 93,0% (29,37B) reside en los expertos enrutados de cada capa MoE. El ajuste Plato v1 entrena exclusivamente las 116 matrices de tronco denso (24 de atencion Global-NoPE, 46 de Mamba-2 y 46 de expertos compartidos) mediante LoRA con rango 64, mas los 23 routers MoE en FP32, sin modificar ninguna de las 2.944 matrices de expertos enrutados.

El entrenamiento combina destilacion de dos profesores (DeepSeek-V4.1-Flash-1214 y Amazon Ergo 1.1T) mediante CKA lineal y Dr. GRPO en dos rondas con distribucion bimodal, segun la model card. El autor reporta una mejora de 60,0% a 65,6% (+18 resoluciones netas, McNemar p = 0,0505) en 320 tareas reservadas, y un LoRA conmutador de 3,0 MiB para alternar entre la version "Clean" y la variante sin censura mediante SVD-Shielded refusal removal, cargable con `--lora` en llama.cpp.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think).
- Programacion: mejoras reportadas en LiveCodeBench v6 (2,5x) y algoritmos de dificultad alta locales (4/10 a 6/10).
- Uso de herramientas y function calling, con mejora especifica en llamadas paralelas BFCL (56,2% a 82,8%).
- Razonamiento agentico de varios pasos orientado a tareas de terminal y SWE-bench (el base reporta 95,3% SWE-bench Pro V2 y 85,3% Terminal-Bench 2.1).
- Contexto largo nativo de 1M tokens con cache KV reducido.
- Conocimiento STEM de posgrado (MMLU-Pro Graduate STEM: 70,3% a 79,7%).
- Multilingue limitado: la model card declara solo ingles como idioma soportado.
- LoRA conmutador opcional para desactivar rechazos en tiempo de carga.

## Casos de uso

- Asistentes de programacion en local: con 24 GB de VRAM y una velocidad de unos 143 tok/s segun el autor, pode integrarse en un IDE o CLI para autocompletado, refactorizacion y generacion de pruebas sin depender de API.
- Agentes de terminal y automatizacion de tareas DevOps: el modelo base reporta 85,3% en Terminal-Bench 2.1 y soporta uso de herramientas paralelas, lo que facilita pipelines de ejecucion de comandos y verificacion.
- Atencion al cliente con tool calling: la mejora en BFCL paralelo (82,8%) permite consultar varias fuentes o APIs en una misma turn de conversacion.
- Analisis de repositorios completos: la ventana de 1M tokens y el cache KV reducido permiten cargar codebases grandes en una sola pasada sin trocear el contexto.
- Destilacion y ajuste selectivo: el enfoque de entrenar solo tronco y routers (con parcheo de GGUFs en unos 15 segundos en CPU con numpy) sirve de metodologia replicable para tunear modelos MoE sin reentrenar expertos.
- Inferencia en una sola GPU de consumo: adecuado para prototipos, investigacion y despliegues edge con llama.cpp en una RTX 4090 o similares de 24 GB.
- Evaluacion de modelos sin censura: el LoRA conmutador permite comparar comportamiento con y sin rechazos sobre el mismo archivo GGUF.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (comparaciones sobre el modelo base stock y en tareas locales):

| Benchmark | Base stock | Plato v1 | Variacion |
|---|---|---|---|
| BFCL (llamadas paralelas) | 56,2% | 82,8% | +26,6 pp, -45,4% tokens |
| LiveCodeBench v6 | 6,2% | 15,6% | 2,5x |
| MMLU-Pro Graduate STEM | 70,3% | 79,7% | +9,4 pp |
| Algoritmos dificiles locales (10 problemas) | 4/10 | 6/10 | +50%, -34,1% tokens |
| Suite reservada (320 tareas) | 60,0% | 65,6% | +18 resoluciones netas, p=0,0505 |
| Resolucion con presupuesto de tokens | linea base | -57,0% tokens | 2,33x mas rapido |
| SWE-bench Pro V2 (modelo base) | no disponible | 95,3% (base) | no disponible |
| Terminal-Bench 2.1 (modelo base) | no disponible | 85,3% (base) | no disponible |
| Velocidad nativa en 1 GPU | no disponible | ~143,8 tok/s | no disponible |

No se han publicado resultados independientes de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor publica variantes GGUF de 16 GB, 20 GB y 24 GB segun cuantizacion; con 3B parametros activos el consumo en inferencia es bajo respecto al tamano total.
- GPU recomendadas: una RTX 4090 (24 GB) permite ejecutar la variante de 24 GB; para variantes de 16-20 GB basta una GPU de 16 GB. Para despliegues de mayor concurrencia, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o superiores; el modelo base usa cache KV reducido (~16x menor que un transformer de 30B) gracias a que solo 6 de 52 capas lo alocan.
- Opciones de despliegue: llama.cpp (formato GGUF, con soporte de `--lora` para el conmutador de 3 MiB); el modelo es compatible con endpoints; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: unos 143,8 tok/s en una sola GPU segun el autor; sin datos adicionales de latencia.
- Parcheo de GGUFs: el autor indica que se pueden parchear GGUFs de Cascade-3 en CPU en unos 15 segundos usando solo numpy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Cascade-3-30B-A3B-Plato-v1-Coding-GGUF (este) | 31,58B totales / ~3B activos | 1M | MITNC-1.0 + OpenMDW-1.1 | GGUF en Hugging Face |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 31,58B totales / ~3B activos | 1M | OpenMDW-1.1 | Pesos en Hugging Face |
| Plato-v1-Heretic-Uncensored (variante sin censura) | 31,58B / ~3B activos | 1M | MITNC-1.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B-Plato-v5-Coding-GGUF | 35B / A3B | no disponible | no disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- Solo ingles: la model card declara un unico idioma soportado, por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo sin datos publicados al respecto, no se aportan tasas de alucinacion; la model card no reporta evaluaciones de factualidad.
- Sesgos: el autor no documenta analisis de sesgo; el modelo base y los profesores de destilacion pueden transmitir sesgos propios.
- Licencia: MITNC-1.0 ("MIT + No Claude") restringe el uso con Claude o productos relacionados; los pesos base estan bajo OpenMDW-1.1, por lo que conviene revisar ambas condiciones antes de uso comercial.
- Los benchmarks reportados son autoinformados por el autor y no han sido verificados de forma independiente; algunos valores (p = 0,0505, marginalmente significativo) conviene tratarlos con cautela.
- El modelo esta especializado en programacion y agentes; en tareas generales puede degradarse respecto al base.
- La variante "sin censura" (LoRA o sibling) puede producir contenido no apropiado para entornos de produccion con requisitos de moderacion.
- La fecha de creacion (2026) y el numero de descargas (0) indican una publicacion muy reciente, con poca validacion comunitaria.
- La cuantizacion GGUF puede afectar a tareas sensibles a precision numerica; el autor afirma no haber modificado expertos enrutados, pero no hay evaluacion exhaustiva de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Nemotron-Cascade-3-30B-A3B-Plato-v1-Coding-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Coleccion Plato Distills: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Variante sin censura: https://huggingface.co/smoothovalrock/Nemotron-Cascade-3-30B-A3B-Plato-v1-Heretic-Uncensored-GGUF
- Modelo hermano: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF
- Modelo hermano: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- Repositorio de codigo: https://github.com/Clifford-Swartz/platos-key
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
