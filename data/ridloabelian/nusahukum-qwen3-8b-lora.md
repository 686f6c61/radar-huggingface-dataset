# ridloabelian/nusahukum-qwen3-8b-lora

## Resumen

NusaHukum-8B v1.0 LoRA es un adaptador PEFT (LoRA) entrenado sobre el modelo base Qwen/Qwen3-8B para razonamiento jurídico en indonesio. Lo desarrolla el autor independiente ridloabelian bajo el paraguas del proyecto NusaStack, y su objetivo es cubrir de forma especializada un conjunto cerrado de marcos legales indonesios: la Ley de Proteccion de Datos Personales (UU PDP 27/2022), la UU ITE (1/2024), el nuevo Codigo Penal Nacional de 2026 (UU 1/2023), legislacion laboral y de indemnizacion por despido (PP 35/2021), fiscalidad (PP 55/2022, PMK 131/2024, UU HPP) y derecho civil y de consumo (KUHPerdata, UU 8/1999).

El adaptador no modifica los pesos del modelo base: se distribuye como un repo de 0,4 GB con safetensors y se aplica sobre Qwen3-8B, un transformer denso de 8.000 millones de parametros con modo de razonamiento explicito. La innovacion principal es el formateo forzado de la respuesta: el modelo emite etiquetas think en indonesio puro, seguidas de las secciones "Analisis Hukum:", "Penafian Hukum:" (aviso legal) y una etiqueta final "Kesimpulan Hukum:". Ademas, incorpora un comportamiento de abtencion o rechazo ante articulos ficticios, un problema clasico de alucinacion en dominios legales.

Es relevante porque aborda dos fallos tipicos de los LLM en derecho: la invencion de referencias normativas y la mezcla de idiomas en el razonamiento. El autor reporta mejoras sustanciales en un benchmark propio de 360 casos no vistos, con un salto de +33,34 puntos en exactitud de conclusion juridica y de +71,11 puntos en rechazo de articulos falsos respecto al Qwen3-8B sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-8B |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA r=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | adaptador en safetensors; GGUF Q4_K_M con lora-f16 en repo separado |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repo derivado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 aplicado sobre Qwen3-8B, un transformer denso de 8.000 millones de parametros con capacidad de razonamiento en modo thinking. El entrenamiento se realizo en una NVIDIA L4 de 22,0 GB de VRAM en precision nativa bf16, durante 2 epocas, con 226 pasos de optimizador, tamano de lote efectivo de 16 y tasa de aprendizaje de 0,00015. La perdida de validacion final fue de 0,8717.

Los datos de entrenamiento provienen del dataset ridloabelian/nusahukum-bench, compuesto por 2.340 preguntas juridicas verificadas con solver y registro de articulos, sin filtracion entre particiones (0 fugas entre splits). El ajuste busca tres comportamientos concretos: razonamiento integro en indonesio, estructura de respuesta con secciones fijas y abtencion ante referencias normativas inexistentes. No se documentan en la informacion disponible fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento juridico en indonesio sobre los marcos legales cubiertos (UU PDP, UU ITE, KUHP 2026, laboral, fiscal, civil y consumo).
- Modo de razonamiento explicito con etiquetas think en indonesio puro, sin mezcla de idiomas.
- Estructuracion forzada de la respuesta en "Analisis Hukum:", "Penafian Hukum:" y "Kesimpulan Hukum:".
- Abtencion y rechazo de articulos ficticios (comportamiento anti-alucinacion normativa).
- Generacion de avisos legales (tasa de descargo de responsabilidad del 99,72% en el benchmark del autor).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Consulta juridica preliminar automatizada: el modelo puede responder preguntas sobre proteccion de datos o derecho laboral citando el marco normativo indonesio y cerrando con una conclusion etiquetada, util como primer filtro antes de la revision por un abogado.
- Deteccion de articulos inventados en borradores: gracias a su tasa de rechazo del 97,78% en articulos ficticios, puede integrarse en un pipeline de validacion que marque referencias normativas inexistentes en documentos generados por otros modelos.
- Asistencia a departamentos de recursos humanos: calculo orientativo de indemnizaciones por despido bajo PP 35/2021 y resolucion de dudas sobre derechos laborales, con aviso legal automatico en cada respuesta.
- Soporte en cumplimiento normativo de privacidad: interpretacion de obligaciones bajo UU PDP 27/2022 para equipos de proteccion de datos que necesitan respuestas rapidas en indonesio.
- Formacion y divulgacion juridica: generacion de explicaciones estructuradas de conceptos del KUHP 2026 o de la UU HPP para materiales internos, aprovechando la pureza del razonamiento en indonesio (99,72%).
- Clasificacion y triaje de consultas legales: el formato de salida fijo permite parsear automaticamente la conclusion juridica y enrutar el caso al area correspondiente (fiscal, laboral, civil).
- Despliegue local en Ollama: mediante el GGUF Q4_K_M con lora-f16 del repo derivado, permite prototipos en estaciones de trabajo sin GPU de datacenter.

## Benchmarks y rendimiento

Evaluacion sobre 360 casos no vistos (60 por cada uno de 6 dominios), segun el autor:

| Metrica (n = 360) | Qwen3-8B sin ajustar | NusaHukum-8B v1.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Exactitud de conclusion juridica | 23,33% | 56,67% | +33,34 pp |
| Exactitud de abtencion y articulos ficticios (n = 60) | 45,00% | 85,00% | +40,00 pp |
| Exactitud de rechazo de articulos ficticios (n = 45) | 26,67% | 97,78% | +71,11 pp |
| Pureza del razonamiento en indonesio | 0,00% | 99,72% | +99,72 pp |
| Tasa de aviso legal | 11,39% | 99,72% | +88,33 pp |
| Completitud de pasos de rubrica | 29,63% | 87,17% | +57,54 pp |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade una huella minima; el modelo base Qwen3-8B requiere aproximadamente 16 GB en bf16 y alrededor de 5-6 GB en cuantizacion Q4_K_M (estimacion estandar, no confirmada en la informacion proporcionada).
- GPU recomendadas: NVIDIA L4 (22 GB) fue la usada para el entrenamiento; para inferencia son adecuadas A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con bf16 y en RTX 3090/4080 o superiores con cuantizacion Q4_K_M.
- Opciones de despliegue: Ollama mediante el GGUF Q4_K_M con lora-f16 del repo ridloabelian/nusahukum-qwen3-8b-gguf; vLLM o TGI con el adaptador PEFT sobre Qwen3-8B (no confirmado en la informacion proporcionada); llama.cpp con el GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaHukum-8B v1.0 LoRA | 8.000 M (base) | no disponible | Juridico indonesio | Apache 2.0 | HF (adaptador + GGUF) |
| Qwen/Qwen3-8B | 8.000 M | no disponible | Generalista multilingue | Apache 2.0 | HF |
| Modelos juridicos indonesios alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con otros adaptadores juridicos en indonesio no esta disponible en la informacion proporcionada. El unico punto de referencia documentado es el Qwen3-8B sin ajustar, incluido en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en indonesio; no se garantiza un comportamiento correcto en otros idiomas.
- La exactitud de conclusion juridica es del 56,67% en casos no vistos: sigue siendo insuficiente para uso autonomo en asesoramiento legal real.
- Aunque la tasa de rechazo de articulos ficticios es alta (97,78%), persiste un margen de error; toda referencia normativa debe verificarse contra el texto oficial.
- Riesgo de sesgo derivado del corpus de entrenamiento (2.340 preguntas) y del modelo base Qwen3-8B; no se documenta una evaluacion de sesgos en la informacion disponible.
- El modelo emite avisos legales de forma casi sistematica, lo que puede resultar redundante en respuestas encadenadas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la exactitud juridica; el uso en produccion requiere supervision humana.
- El adaptador depende del modelo base Qwen3-8B; cualquier cambio en la version del base puede afectar al comportamiento.
- No hay informacion sobre tool calling, agentes ni contexto maximo efectivo tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-lora
- GGUF + Ollama: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusahukum-bench
- Space de playground: https://huggingface.co/spaces/ridloabelian/nusahukum-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusahukum
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
