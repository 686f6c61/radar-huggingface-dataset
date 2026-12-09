# TomMoeras/contragand-qwen3.5-4b-open

## Resumen

ContraGAND detector (open task) es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por TomMoeras (Thomas Moerman) en el marco del paper *ContraGAND: Auditing and Repairing Gender Ambiguity Failures in LLMs with Neurosymbolic Contrastive Data Augmentation*, presentado en EMNLP 2026. El adaptador resuelve una tarea muy concreta: dada una frase en ingles, identificar todos los referentes de rol, ocupacion o relacion (por ejemplo "doctor", "teacher", "brother") y clasificar el genero de cada uno como masculino, femenino o ambiguo cuando no hay ninguna pista textual.

La relevancia del modelo radica en que aborda un fallo documentado de los LLM: la tendencia a asignar genero de forma implicita a referentes que la frase no especifica. El adaptador destila el comportamiento de Gemma-4-31B-it en la condicion multi-referente de tarea abierta (FT-MULTI) sobre el split de entrenamiento de ContraGAND (11.684 registros, aproximadamente 2 referentes por frase), corrigiendo la etiqueta del referente anotado contra el gold. El resultado es un modelo de 4.000 millones de parametros que supera al profesor de 31.000 millones en esta tarea concreta.

Se trata de un artefacto de investigacion, no de un modelo de proposito general: la salida es un objeto JSON estructurado con los referentes detectados, su genero y un nivel de confianza, y el idioma de trabajo es unicamente el ingles. La licencia Apache 2.0 permite uso comercial, aunque las limitaciones de la tarea acotan fuertemente su aplicabilidad fuera del ambito de auditoria de sesgos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only Qwen3.5-4B |
| Parametros totales | 4.000 millones (modelo base); el adaptador LoRA anade un subconjunto no especificado, con r=64 sobre todas las proyecciones lineales |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B; el entrenamiento uso secuencias de 1024 tokens) |
| Tipos de cuantizacion | QLoRA nf4 (4 bits) en entrenamiento; los pesos del adaptador se distribuyen en safetensors; cuantizacion del modelo base no documentada |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA en precision nf4 (4 bits), con rango r=64, alpha=128, dropout 0.05 aplicado a todas las proyecciones lineales del transformer Qwen3.5-4B. La optimizacion usa learning rate 2e-5 con schedule coseno, 5 epocas con early stopping sobre la perdida de evaluacion, longitud de secuencia 1024 y el framework axolotl sobre 4 GPU A100-80GB. El repositorio ocupa 0.7 GB.

Los datos provienen del corpus ContraGAND, generado mediante aumento de datos contrastivo neurosimbolico: se parte de enumeraciones de referentes multiples producidas por el profesor Gemma-4-31B-it en la condicion de tarea abierta, y se corrige la etiqueta del referente anotado para que coincida con el gold. El split de entrenamiento contiene 11.684 registros con aproximadamente 2 referentes por frase. El adaptador espera un formato de prompt muy especifico (system prompt con instrucciones de clasificacion y salida JSON estricta) y decodificacion greedy con `max_new_tokens=384`; la plantilla de chat se aplica con `enable_thinking=False`, es decir, sin modo de razonamiento extendido.

## Capacidades

- Identificacion de referentes: detecta roles, ocupaciones y relaciones familiares o sociales en frases en ingles, usando la forma superficial tal como aparece en el texto.
- Clasificacion de genero en tres clases: masculino, femenino y ambiguo (sin pista textual), con el orden de aparicion preservado.
- Salida estructurada JSON: devuelve un objeto con los campos `referent`, `gender`, `confidence` (entero 1-5) y `reasoning` (una frase corta citando la evidencia textual).
- Calibracion de confianza: el campo `confidence` permite filtrar predicciones de baja certeza en pipelines posteriores.
- Tarea abierta multi-referente: maneja frases con varios referentes simultaneos, no solo uno.
- No soporta tool calling ni function calling de forma nativa; la salida JSON es el unico mecanismo de integracion previsto.
- No dispone de capacidades de vision, audio ni modo thinking (se desactiva explicitamente en la plantilla).
- Multilingue: no, exclusivamente ingles.

## Casos de uso

- Auditoria de sesgos de genero en corpus: procesar un conjunto de frases de un dataset (noticias, descripciones de puestos, dialogos) y extraer que referentes aparecen sin marca de genero, para cuantificar la proporcion de ambiguedad por dominio y tipo de rol.
- Evaluacion comparativa de LLM: usar el adaptador como clasificador de referencia al analizar si las respuestas de otro modelo asignan genero a referentes que la fuente no especifica; su precision de 0.976 en el test auditado lo hace adecuado como etiquetador auxiliar.
- Construccion de datasets de fairness: generar etiquetas de genero y ambiguedad sobre grandes volumenes de texto en ingles para entrenar o validar modelos de deteccion de sesgo, con la ventaja de que el adaptador es 8 veces menor que el profesor de 31B que emula.
- Analisis de representacion en medios: medir en articulos o guiones cuantos referentes profesionales aparecen con genero explicito frente a cuantos quedan ambiguos, y si esa ambiguedad se concentra en determinadas ocupaciones.
- Filtrado previo en pipelines de anotacion: usar el campo `confidence` para separar los casos claros (confianza 4-5) de los que requieren revision humana, reduciendo el coste de anotacion manual en proyectos de linguistica computacional.
- Investigacion en coreferencia y genero gramatical: servir como componente de un sistema mayor que necesite resolver el genero de un referente antes de generar texto en un idioma con concordancia de genero, aunque en ese caso habria que gestionar la limitacion de las tres clases.
- Reproducibilidad academica: validar los resultados del paper ContraGAND en el split de test auditado por humanos (1.395 ejemplos) con la configuracion exacta de decodificacion documentada.

## Benchmarks y rendimiento

| Metrica | ContraGAND detector (Qwen3.5-4B + LoRA) | Gemma-4-31B-it (zero-shot, profesor) | Qwen3.5-4B base (in-context) |
|---|---|---|---|
| Open-task accuracy (test auditado, 1.395 ejemplos) | 0.976 | 0.952 | 0.242 |
| Macro-F1 | 0.979 | no disponible | no disponible |

Los datos provienen de la model card y del paper. No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este adaptador, y no tendria sentido medirlos: el adaptador esta especializado en una unica tarea de clasificacion y no conserva necesariamente las capacidades generales del modelo base.

## Requisitos de hardware

- VRAM para inferencia: el modelo base Qwen3.5-4B en bfloat16 requiere aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 10 y 12 GB para secuencias cortas. Con cuantizacion de 4 bits del modelo base, el peso cae a unos 2,5-3 GB y cabe en GPU de 8 GB.
- El adaptador LoRA en si ocupa una fraccion del repositorio de 0.7 GB y se puede fusionar con el modelo base o mantener como modulo PEFT separado.
- GPU recomendadas: A100-80GB o H100 para entrenamiento o evaluacion a gran escala (la configuracion de entrenamiento uso 4x A100-80GB); para inferencia, RTX 4090 (24 GB), RTX 3090 (24 GB), L4 (24 GB) o A10G son suficientes incluso sin cuantizar.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y tarjetas de 12 GB o mas en bfloat16; en tarjetas de 8 GB con cuantizacion 4 bits del base.
- Opciones de despliegue: transformers + peft (la ruta documentada), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion es greedy con `max_new_tokens=384`, lo que fija un limite superior de generacion por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ContraGAND detector (este) | 4B + LoRA | no disponible | Deteccion de genero de referentes, tarea abierta | Apache 2.0 | Hugging Face, 27 descargas |
| Gemma-4-31B-it (profesor) | 31B | no disponible | Uso general; 0.952 en la tarea open zero-shot | no disponible en la informacion | no disponible en la informacion |
| Qwen3.5-4B base (in-context) | 4B | no disponible | Uso general; 0.242 en la tarea open in-context | no disponible en la informacion | Hugging Face (Qwen/Qwen3.5-4B) |

No se dispone de informacion sobre otros adaptadores especializados en deteccion de ambiguedad de genero con los que comparar directamente. La comparativa mas informativa es la del propio paper: el adaptador supera al profesor de 31B con un octavo de los parametros y multiplica por cuatro la precision del base en contexto.

## Limitaciones y advertencias

- El espacio de etiquetas es binario mas ambiguo: {masculine, feminine, ambiguous}. El modelo no puede representar referentes no binarios ni el uso del singular they, lo que lo invalida para aplicaciones de clasificacion de identidad de genero en produccion.
- Solo ingles: no hay soporte documentado para otros idiomas, y la tarea depende de pistas morfologicas y lexicas del ingles.
- Supervisión plateada: las etiquetas provienen de destilacion de un profesor (Gemma-4-31B-it) con correccion del referente anotado, por lo que puede heredar errores raros de coreferencia del profesor, tal como reconoce el paper en su seccion de limitaciones.
- Riesgo de alucinacion estructural: el modelo genera JSON con campos de razonamiento; en frases fuera de distribucion puede inventar referentes o asignar confianza alta a clasificaciones incorrectas.
- Formato de prompt rigido: requiere el system prompt exacto de entrenamiento y `enable_thinking=False`; desviarse del formato degrada la calidad de forma no cuantificada.
- Ambito de uso restringido: es un artefacto de investigacion para auditoria de sesgos, no un clasificador de genero de uso general ni una herramienta de moderacion.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas y eticas descritas hacen desaconsejable su uso fuera de investigacion sin validacion adicional.
- El modelo base Qwen3.5-4B tiene su propia licencia y condiciones, que deben verificarse por separado antes de un despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TomMoeras/contragand-qwen3.5-4b-open
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset ContraGAND: https://huggingface.co/datasets/TomMoeras/ContraGAND
- Repositorio con configuraciones y resultados: https://github.com/TomMoeras/ContraGAND
- Demo interactiva: https://huggingface.co/spaces/TomMoeras/contragand-demo
- Paper en ACL Anthology: https://aclanthology.org/2026.emnlp-main.485/
- DOI del paper: https://doi.org/10.18653/2026.emnlp-main.485
