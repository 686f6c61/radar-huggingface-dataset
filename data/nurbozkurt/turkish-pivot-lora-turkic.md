# nurbozkurt/turkish-pivot-lora-turkic

## Resumen

`nurbozkurt/turkish-pivot-lora-turkic` es un repositorio de adaptadores LoRA (PEFT) sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, publicado por el usuario nurbozkurt. No es un modelo completo, sino una coleccion de adaptadores de tarea y de idioma concebidos para evaluar el turco como idioma pivot en transferencia cross-lingual hacia seis lenguas turquicas de bajos recursos: azerbaiyano (`az`), turcomano (`tk`), uzbeko (`uz`), kazajo (`kk`), kirguis (`ky`) y tatar (`tt`), incluyendo variantes transliteradas de cirilico a latin (`kk_latn`, `ky_latn`, `tt_latn`).

El trabajo compara sistematicamente dos estrategias de pivot (turco frente a ingles) mediante evaluacion emparejada con tres semillas en tres tareas: clasificacion de temas (SIB-200), comprension lectora (Belebele) y reconocimiento de entidades nombradas (WikiANN). Los resultados muestran que el pivot turco supera al ingles en las tareas linguisticamente exigentes (Belebele y WikiANN) y que el merging lineal de adaptadores de tarea e idioma aporta ganancias adicionales en las variantes transliteradas.

Es relevante ahora porque documenta un metodo reproducible y barato (adaptadores `r=16` sobre un modelo de 1.5B parametros, repo de 0.3 GB) para mejorar el rendimiento en lenguas turquicas con muy pocos datos, un enfoque directamente aplicable a otras familias de lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct; rango r=16 |
| Parametros totales | No aplica (adaptadores LoRA; modelo base de ~1.5B parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (pivot) y seis lenguas turquicas: azerbaiyano (az), turcomano (tk), uzbeko (uz), kazajo (kk), kirguis (ky), tatar (tt), con variantes latinizadas kk_latn, ky_latn, tt_latn |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) |

## Arquitectura y entrenamiento

Los adaptadores se entrenan sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.5B parametros. Se incluyen adaptadores LoRA de rango `r=16` de dos tipos: adaptadores de tarea entrenados con datos en turco (`_tr_`) y en ingles (`_en_`) para SIB-200, Belebele y WikiANN, y adaptadores de idioma objetivo (`lang_{az,tk,uz,kk,kk_latn,ky,ky_latn,tt,tt_latn}_r16`) entrenados para modelado de lenguaje causal (CLM) sobre la particion `dev` de FLORES-200.

La innovacion metodologica es el merging lineal de adaptadores: se combinan adaptadores de tarea e idioma con pesos ponderados (por ejemplo `0.8 task + 0.2 lang`, `combination_type="linear"`), una tecnica de bajo coste que permite adaptar un modelo a una lengua de bajos recursos sin reentrenar el modelo completo. Los adaptadores de tarea de referencia se entrenaron con semilla 42. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de los datasets de tarea ni el uso de RLHF/DPO.

## Capacidades

- Generacion de texto y modelado de lenguaje causal en las lenguas turquicas objetivo mediante los adaptadores `lang_*` (entrenados en FLORES-200 dev).
- Clasificacion de temas en SIB-200 usando los adaptadores `sib200_{tr,en}_r16_seed42`.
- Comprension lectora tipo pregunta-respuesta multiple choice en Belebele usando los adaptadores `belebele_{tr,en}_r16_seed42`.
- Reconocimiento de entidades nombradas (NER) en WikiANN usando los adaptadores `wikiann_{tr,en}_r16_seed42`.
- Transferencia cross-lingual con turco como idioma pivot frente a ingles.
- Combinacion de adaptadores mediante merging lineal ponderado (`add_weighted_adapter`) para adaptar simultaneamente tarea e idioma.
- Soporte de variantes transliteradas de cirilico a latin (kazajo, kirguis y tatar).
- No se documenta tool calling, soporte de agentes, vision ni modo de razonamiento explicitado en la informacion disponible.

## Casos de uso

- Clasificacion de temas en lenguas turquicas de bajos recursos: cargar el adaptador `sib200_tr_r16_seed42` (o el equivalente con pivot ingles) y aplicarlo a textos en uzbeko, kazajo o tatar para categorizacion automatica de contenido, aprovechando el conocimiento transferido desde el turco.
- Extraccion de entidades nombradas para periodismo y archivistas en lenguas turquicas: el adaptador WikiANN mas el adaptador de idioma permite detectar personas, organizaciones y lugares en textos kazajos, kirguises o tataros sin entrenar un modelo especifico.
- Sistemas de comprension lectora educativos: el adaptador Belebele se usa para responder preguntas sobre pasajes en las seis lenguas objetivo; el pivot turco obtiene +4.58% de accuracy sobre el pivot ingles en esta tarea.
- Normalizacion y adaptacion de textos en alfabeto cirilico a latin: las variantes `kk_latn`, `ky_latn` y `tt_latn`, con merging lineal (`0.8 task + 0.2 lang`) que reporta ganancias de hasta +5.24 F1 en `ky_latn`, sirven para pipelines de procesamiento de idiomas transliterados.
- Investigacion en transferencia cross-lingual comparativa: el repositorio permite replicar la evaluacion de tres semillas y hacer nuevos experimentos con el turco u otros idiomas pivot.
- Generacion de texto en lenguas turquicas con modelos de 1.5B parametros desplegables en hardware modesto: los adaptadores `lang_*` ajustan el modelo base Qwen2.5 para generacion Causal LM en az, tk, uz, kk, ky y tt.
- Prototipado rapido de aplicaciones multilingues en turco y lenguas turquicas: el formato PEFT permite cargar/descargar adaptadores segun el idioma y la tarea sin duplicar el modelo base.

## Benchmarks y rendimiento

Evaluacion emparejada con tres semillas en los idiomas objetivo originales:

| Tarea | Metrica | TR-LoRA (B3) | EN-LoRA (B2) | Diferencia (TR - EN) | p-valor (t-test emparejado) |
|---|---|---|---|---|---|
| SIB-200 (clasificacion de temas) | Macro-F1 | 64.63% | 66.76% | -2.12% | 0.0005 |
| Belebele (comprension lectora) | Accuracy | 28.62% | 24.04% | +4.58% | 0.0030 |
| WikiANN (NER) | Entity-F1 | 42.57% | 31.54% | +11.03% | < 0.0001 |

En SIB-200, el pivot turco supera al ingles en todas las variantes transliteradas de cirilico a latin (`kk_latn`, `ky_latn`, `tt_latn`), y el merging lineal (`0.8 task + 0.2 lang`) aporta hasta +5.24 F1 de ganancia en `ky_latn`. No se proporcionan resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la informacion proporcionada. Como referencia estructural, el modelo base tiene ~1.5B parametros en precision float16 (empleada en el ejemplo de uso), mas el peso residual de los adaptadores `r=16`, pero no se confirma el consumo exacto.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `device_map="auto"` y `torch.float16`, lo que permite ejecucion en una sola GPU con memoria suficiente para 1.5B parametros; no se enumeran GPUs concretas.
- Encaje en GPU de consumo: no confirmado en la informacion disponible; el tamano del modelo base (1.5B) es compatible con GPUs de consumo, pero no hay datos verificados.
- Opciones de despliegue: libreria `peft` con `transformers` (`AutoModelForCausalLM`, `PeftModel`), carga de adaptadores por subcarpeta y `add_weighted_adapter`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo/recurso | Parametros | Contexto | Rendimiento en tareas turquicas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (LoRA turco pivot sobre Qwen2.5-1.5B) | Base ~1.5B + adaptadores LoRA r=16 | No disponible | SIB-200 64.63 F1, Belebele 28.62 acc, WikiANN 42.57 F1 | apache-2.0 | Hugging Face (`nurbozkurt/turkish-pivot-lora-turkic`) |
| Variante con pivot ingles del mismo repo (EN-LoRA) | Base ~1.5B + adaptadores LoRA r=16 | No disponible | SIB-200 66.76 F1, Belebele 24.04 acc, WikiANN 31.54 F1 | apache-2.0 | Incluida en el mismo repo |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento absoluto bajo en las tareas evaluadas: 28.62% de accuracy en Belebele y 42.57 de Entity-F1 en WikiANN, lejos de niveles de produccion para comprension lectora y NER.
- El pivot turco no supera al ingles en SIB-200 (diferencia de -2.12 puntos de Macro-F1), por lo que la eleccion de pivot depende de la tarea.
- Los resultados se obtienen en evaluaciones con tres semillas sobre seis lenguas turquicas; no hay evidencia de generalizacion a otras familias linguisticas.
- No es un modelo completo: requiere descargar y cargar `Qwen/Qwen2.5-1.5B-Instruct` y anadir los adaptadores; el uso independiente de las subcarpetas sin el base model no es posible.
- La licencia apache-2.0 del repositorio cubre los adaptadores publicados; el uso comercial debe comprobar tambien la licencia del modelo base Qwen2.5.
- No se documentan sesgos, riesgos de alucinacion, longitud de contexto efectiva ni evaluaciones de seguridad en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el codigo de ejemplo de la model card muestra `lolliyn/turkish-pivot-lora-turkic`, distinto del ID del repositorio (`nurbozkurt/...`), por lo que ese snippet debe revisarse antes de usarlo.
- No se especifica el pipeline ni los idiomas en los metadatos de Hugging Face; parte de la informacion tecnica falta.

## Enlaces

- Hugging Face: https://huggingface.co/nurbozkurt/turkish-pivot-lora-turkic
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se proporcionan enlaces adicionales a papers, blogs, repositorios o demos en la informacion disponible.
