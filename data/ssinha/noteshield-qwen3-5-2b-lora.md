# ssinha/noteshield-qwen3.5-2b-lora

## Resumen

NoteShield es un adaptador LoRA de rango 32 y alpha 64 entrenado sobre el modelo base Qwen/Qwen3.5-2B para la desidentificación de notas clínicas. Lo desarrolla Sangeeta Sinha (VigilAI Solutions) en el marco del Adaptive Intelligence Challenge de Adaption, y su objetivo es eliminar identificadores personales de textos clínicos escritos en ingles, hinglish, hindi, banglish, suajili-ingles, pidgin nigeriano y frances, sustituyendolos por etiquetas entre corchetes como [NAME], [DATE], [PHONE] o [FACILITY] sin alterar el resto del contenido clinico.

El adaptador se distribuye como pesos PEFT en formato safetensors (0,1 GB) bajo licencia Apache 2.0, con el modelo base Qwen3.5-2B como dependencia obligatoria. Su relevancia actual radica en que aborda un problema de cumplimiento normativo (HIPAA y proteccion de datos de salud) con un modelo pequeno de 2.000 millones de parametros, desplegable en hardware modesto, y con resultados reportados de cero fugas de identificadores en 270 notas sinteticas de evaluacion.

La propuesta es deliberadamente acotada: no es un asistente clinico general, sino un componente especializado de preprocesado que debe ejecutarse con decodificacion voraz y modo de razonamiento desactivado para preservar la fidelidad del texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 64) sobre transformer Qwen3.5-2B (clase Qwen3_5ForConditionalGeneration) |
| Parametros totales | No disponible (adaptador de 0,1 GB; el modelo base Qwen3.5-2B tiene 2.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de carga usa bfloat16) |
| Idiomas soportados | Ingles, hindi, bengali, suajili, frances y pidgin nigeriano; incluye texto code-mixed (hinglish, banglish, suajili-ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B, un modelo multimodal de la familia Qwen3.5 cuya clase de carga correcta es Qwen3_5ForConditionalGeneration (AutoModelForImageTextToText), porque las claves del adaptador residen bajo el submodulo language_model. Cargarlo sobre la clase causal-LM estandar descarta silenciosamente los pesos del adaptador, segun advierte la model card. El ajuste es un LoRA supervisado de rango 32 y alpha 64 realizado con Adaption AutoScientist (job 91ab31cc-321b-4424-9369-936a2c6a0b20, denominado Run 9).

El conjunto de entrenamiento consta de 15.296 filas de notas clinicas sinteticas generadas por la propia autora, cubriendo 10 especialidades y varios estilos de nota; no se emplearon datos de pacientes reales. La model card indica que se verifico que ninguna nota de test, nombre, token de nombre, lugar o direccion de los conjuntos de evaluacion apareciera en entrenamiento. Se reporta una tasa de victoria en validacion de 0,9955 y un reentrenamiento independiente (Run 10, job 98cf247c-fad4-44b6-9a92-47f5d16f228f) sobre el mismo dataset que tambien alcanzo cero fugas, lo que suma dos ejecuciones consecutivas sin fugas y cuatro en total (Runs 5, 7, 9 y 10). No se documenta el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Desidentificacion de notas clinicas: sustituye identificadores por las etiquetas [NAME], [AGE] (solo para edades de 90 anos o mas), [DATE], [PHONE], [EMAIL], [ID], [ADDRESS], [LOCATION] y [FACILITY].
- Preservacion del contenido clinico: mantiene nombres de farmacos, dosis, duraciones y nombres de enfermedades sin modificarlos.
- Soporte multilingue y code-mixed: ingles, hindi en devanagari con nombres de farmacos en ingles, hinglish, banglish, suajili-ingles, pidgin nigeriano y frances.
- Robustez ante formatos diversos: la model card cita como casos de prueba layouts no vistos como edades compactas, handovers de WhatsApp, cartas de alta, cartas de derivacion, cabeceras de laboratorio y nombres compuestos.
- Manejo de notas sin identificadores: en los conjuntos de evaluacion se incluyen notas sin PHI (15 en el test duro y 5 en la comprobacion fresca) que deben permanecer intactas.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, vision ni audio para este adaptador.

## Casos de uso

- Preprocesado de notas clinicas antes de almacenamiento o analitica: el adaptador se situa como paso previo a un pipeline de ingesta para sustituir identificadores por etiquetas conservando el contenido farmacologico y diagnostico, lo que permite reutilizar las notas en estudios agregados bajo requisitos tipo HIPAA.
- Anonimizacion de handovers por mensajeria: la model card cita handovers de WhatsApp entre los formatos evaluados, por lo que el adaptador puede aplicarse a mensajes de traspaso entre turnos que contienen nombres de pacientes y fechas.
- Tratamiento de notas en contextos multilingues: en sistemas sanitarios con documentacion en hinglish, banglish o suajili-ingles, el adaptador cubre texto code-mixed donde las expresiones regulares fallan (la linea base de regex reporta un 62,1% de fugas en el test duro).
- Generacion de conjuntos de datos sinteticos conformes: al preservar farmacos y diagnosticos y etiquetar identificadores de forma consistente, las notas procesadas sirven para construir corpus de investigacion o entrenamiento de otros modelos clinicos.
- Integracion como microservicio de redaccion en HIS/EHR: el modelo de 2.000 millones de parametros con adaptador de 0,1 GB puede desplegarse en una GPU de consumo para redactar notas antes de que salgan de la red del hospital.
- Auditoria de fugas en textos ya procesados: el mismo adaptador puede ejecutarse sobre notas supuestamente anonimizadas para detectar identificadores residuales antes de su publicacion o intercambio.
- Normalizacion de cartas de alta y derivacion: los formatos de carta de alta y derivacion figuran entre los evaluados, lo que lo hace adecuado para flujos administrativos que intercambian documentacion entre centros.

## Benchmarks y rendimiento

Los datos proceden de tres conjuntos sinteticos de evaluacion (270 notas en total): hard_test_v3 (70 notas), notes_test_sample150 (150 notas estratificadas de 7 idiomas) y check_fresh_v1 (50 notas).

Fugas de identificadores (identificadores completos + tokens parciales de nombre):

| Conjunto | Baseline regex | Qwen3.5-2B base | Run 5 | Run 7 | Run 9 (campeon) | Run 10 |
|---|---|---|---|---|---|---|
| Hard test (70) | 62,1% fugas | 43,7% fugas | 0 + 0 | 0 + 0 | 0 + 0 | 0 + 0 |
| Muestra original (150) | No disponible | No disponible | 0 + 0 | 0 + 0 | 0 + 0 | 0 + 0 |
| Comprobacion fresca (50) | No disponible | No disponible | 0 + 0 | 0 + 0 | 0 + 0 | 0 + 0 |

Preservacion de contenido y coincidencia exacta:

| Conjunto | Metrica | Run 5 | Run 7 | Run 9 (campeon) | Run 10 |
|---|---|---|---|---|---|
| Hard test (70) | Edades menores de 90 conservadas | 100% | 100% | 100% | 100% |
| Hard test (70) | Farmacos / diagnosticos conservados | 97,3% | 98,2% | 98,2% | 97,3% |
| Hard test (70) | Coincidencia exacta | 84,3% | 95,7% | 90,0% | 84,3% |
| Hard test (70) | Notas sin PHI modificadas | 1/15 (etiqueta [AGE] anadida) | 0/15 | 1/15 (un punto nukta) | 1/15 (un punto nukta) |
| Muestra 150 | Edades menores de 90 conservadas | 100% | 99,1% | 100% | 100% |
| Muestra 150 | Farmacos / diagnosticos conservados | 93,9% | 94,4% | 93,3% | 93,9% |
| Muestra 150 | Coincidencia exacta | 91,3% | 91,3% | 92,0% | 93,3% |
| Comprobacion fresca (50) | Edades menores de 90 conservadas | 100% | 100% | 100% | 100% |
| Comprobacion fresca (50) | Farmacos / diagnosticos conservados | 98,6% | 98,6% | 98,6% | 98,6% |
| Comprobacion fresca (50) | Coincidencia exacta | 100,0% | 90,0% | 96,0% | 92,0% |
| Comprobacion fresca (50) | Notas sin PHI modificadas | 0/5 | 0/5 | 0/5 | 0/5 |
| Todas (270 notas) | Coincidencia exacta global | 246/270 (91,11%) | 249/270 (92,22%) | 249/270 (92,22%) | 245/270 (90,74%) |
| Todas (270 notas) | Etiquetas extra anadidas | 1 | 2 | 0 | 0 |

La model card justifica la eleccion del Run 9 como campeon por empatar en la coincidencia exacta global mas alta, tener cero etiquetas extra y mantener cero fugas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El ejemplo oficial carga el modelo base en bfloat16, lo que para 2.000 millones de parametros supone del orden de 4 GB de pesos mas la sobrecarga de activaciones y cache KV; el adaptador ocupa 0,1 GB adicionales.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo cabe en GPU de consumo con 8 GB o mas de VRAM, aunque no se documenta ninguna prueba en GPU concreta.
- Opciones de despliegue: el ejemplo oficial usa transformers con peft (AutoModelForImageTextToText + PeftModel) y decodificacion voraz (do_sample=False, max_new_tokens=512, enable_thinking=False). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NoteShield (Qwen3.5-2B LoRA) | 2.000 millones (base) + adaptador LoRA r=32 | No disponible | Desidentificacion clinica multilingue | Apache 2.0 | Hugging Face (ssinha/noteshield-qwen3.5-2b-lora) |
| Qwen3.5-2B base | 2.000 millones | No disponible | Modelo generativo multimodal general | No disponible en la ficha | Hugging Face (Qwen/Qwen3.5-2B) |
| Baseline por expresiones regulares | No aplica | No aplica | Redaccion por patrones | No aplica | Interno del proyecto |

No se dispone de datos de otros modelos especializados en desidentificacion clinica en la informacion proporcionada. Frente al modelo base, el adaptador reduce las fugas del 43,7% al 0% en el test duro; frente a la linea base de regex, la reduccion es del 62,1% al 0%.

## Limitaciones y advertencias

- Evaluacion exclusivamente sintetica: los 270 textos de prueba y las 15.296 filas de entrenamiento proceden de un generador propio; no hay validacion sobre notas clinicas reales, por lo que el rendimiento en dominios reales (jerga institucional, abreviaturas locales, errores tipograficos) es desconocido.
- Riesgo de fuga en produccion: aunque se reportan cero fugas en los conjuntos evaluados, no existe garantia formal; para uso regulado se recomienda una capa de verificacion adicional.
- Carga incorrecta silenciosa: si el adaptador se carga sobre la clase causal-LM estandar en lugar de Qwen3_5ForConditionalGeneration, los pesos se descartan sin error, lo que produciria salidas sin desidentificar.
- Dependencia de configuracion de decodificacion: la model card exige decodificacion voraz y modo de razonamiento desactivado (enable_thinking=False); desviarse puede degradar la fidelidad del texto.
- Modificaciones menores en notas sin PHI: en el test duro se modifico 1 de 15 notas sin identificadores (un punto nukta) y en runs anteriores se anadio una etiqueta [AGE] indebida.
- Perdida de contenido clinico: la preservacion de farmacos y diagnosticos es del 93,3% en la muestra de 150 notas, lo que implica que aproximadamente 1 de cada 15 notas puede sufrir alteraciones en ese contenido.
- Cobertura de edades: solo se etiqueta [AGE] para edades de 90 anos o mas; las edades inferiores se conservan deliberadamente, lo que puede no encajar con todas las politicas de privacidad.
- Idiomas: la cobertura se limita a los seis idiomas declarados; no hay datos para espanol ni para otras lenguas.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; el soporte y mantenimiento futuros no estan garantizados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/ssinha/noteshield-qwen3.5-2b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Referencia alternativa del modelo base citada en la config del adaptador: togethercomputer/Qwen3.5-2B (no se proporciona URL)
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
