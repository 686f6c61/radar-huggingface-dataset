# proofbird/gector-bert-en

## Resumen

`gector-bert-en` (Proofbird Grammar — English) es un modelo de correccion gramatical del ingles basado en GECToR, un enfoque de etiquetado de secuencias construido sobre `google-bert/bert-base-cased` y exportado a ONNX en fp32. Lo publica proofbird, el equipo de la aplicacion de escritura Proofbird, con la idea de que cualquiera pueda inspeccionar el modelo que se ejecuta localmente en su dispositivo. No reescribe ni parafrasea texto: para cada token predice una etiqueta de edicion (mantener, borrar, reemplazar, anadir, cambiar mayusculas o cambiar forma verbal) y aplica esas ediciones de forma iterativa hasta cinco pasadas.

El modelo resuelve errores locales frecuentes del ingles escrito: concordancia sujeto-verbo, formas verbales (participios, infinitivo tras auxiliar), articulos y plurales, palabras homofonas u ortograficamente confundibles (`their`/`there`/`they're`, `its`/`it's`), pronombres en pares, mayusculas en dias y meses, duplicaciones y errores de registro en preguntas e imperativos. Funciona en CPU sin GPU ni clave de API, lo que lo hace adecuado para correccion en tiempo real en editores, navegadores y aplicaciones de escritorio; el repositorio ocupa 1,7 GB y la version actual es la 2.5.2 (run `2026-12-14-1206`).

La relevancia practica viene de dos decisiones: el modelo es pequeno y determinista en su ejecucion local (buena base para privacidad y despliegue on-device) y su salida incluye sugerencias con posicion de caracter, lo que facilita integrarlo como subrayado y correccion en una interfaz de edicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (`google-bert/bert-base-cased`) con cabeza de etiquetado de secuencias estilo GECToR; exportacion ONNX fp32 |
| Parametros totales | No disponible (heredados de BERT base; el dato exacto no figura en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio usa ONNX fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (en), con criterio de ortografia americana y britanica delegado al corrector ortografico |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32), con tokenizer; el repositorio incluye `quickstart.py` y `quickstart.ipynb` |
| Tamano del repositorio | 1,7 GB |
| Pipeline | token-classification |
| Libreria | onnx (ONNX Runtime) |
| Dataset | `wikimedia/wikipedia` |
| Versiones | 2.5.2, run `2026-12-14-1206`, tag `v2.5.2` |

## Arquitectura y entrenamiento

El modelo sigue el esquema GECToR: un codificador BERT y una cabeza de clasificacion por token que predice, en cada paso, una etiqueta de edicion local. Las ediciones se aplican y la frase se vuelve a etiquetar hasta un maximo de cinco iteraciones, lo que permite corregir cadenas de errores encadenados sin reescribir el texto. Al ser un etiquetador, no genera libremente; esto evita parafraseos y reduce el espacio de errores posibles, aunque limita la correccion a cambios locales.

El modelo parte de `google-bert/bert-base-cased` y hereda el entrenamiento de BERT base. La receta propia de Proofbird (denominada "receta de noviembre de 2026" en la model card) anade a Wikipedia un segundo corpus de lengua hablada, pares de entrenamiento dirigidos y frases con mayoritariamente un solo error por oracion. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO. La model card menciona "guards" (guardas) y reglas que se actualizan en cada version para corregir plurales complejos y casos concretos, como el plural de `businessman` o la tabla de verbos.

## Capacidades

- Concordancia sujeto-verbo, incluso con el sujeto separado del verbo por varios elementos.
- Formas verbales: participio tras `have`, participio usado por pasado simple, verbo tras auxiliar, `to` o `did`, `of` por `have`, y forma `-ing` tras preposicion.
- Articulos y nombres: `a`/`an`, plurales tras numero, plurales irregulares (`mice`, `knives`), plurales que no se forman anadiendo `-s`, plural tras palabra singular, plural sobre nombre masivo, `much`/`many` y `few`/`little`, comparativos duplicados.
- Confusiones entre palabras de sonido o grafia similar: `their`/`there`/`they're`, `your`/`you're`/`you`, `its`/`it's`/`it`, `then`/`than`, `to`/`too`, `were`/`where`, `know`/`no`, `whether`/`weather`.
- Erratas de una letra que forman otra palabra valida y contracciones sin apostrofo.
- Pronombres en pares (`Tom and me` → `Tom and I`) y mayusculas en dias, meses e idiomas.
- Palabras duplicadas, mayusculas al inicio de frase y errores de registro en preguntas e imperativos.
- Funcionamiento sin puntuacion final y deteccion de errores en frases largas con frecuencia similar a frases cortas.
- Salida con sugerencias: posicion de caracter (`start`, `length`), texto original y reemplazo.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un corrector gramatical puro.

## Casos de uso

- Correccion en tiempo real en editores y procesadores de texto: el modelo devuelve sugerencias con `start` y `length` sobre el texto del usuario, lo que permite subrayar el error y ofrecer la correccion sin reescribir el documento.
- Autocompletado y asistente de escritura en navegador: al ejecutarse en ONNX Runtime sobre CPU, puede desplegarse en el cliente sin enviar texto a servidores, lo que encaja en escenarios de privacidad.
- Revision de correos y mensajes: detecta errores frecuentes de registro, contracciones sin apostrofo y confusiones `your`/`you're`, especialmente en textos informales.
- Control de calidad de textos en ingles en aplicaciones educativas: la salida estructurada con sugerencias permite explicar al estudiante que se cambio y por que, al ser errores locales y acotados.
- Normalizacion previa en pipelines de NLP: aplicar el corrector antes de un clasificador o un indexador para reducir ruido de concordancia, articulos y plurales en datos de entrada.
- Correccion de documentacion tecnica o contenido generado por humanos: elimina errores de mayusculas en meses y dias, duplicaciones de palabras y formas verbales incorrectas en articulos y guias.
- Extensiones de escritorio multiplataforma: al no requerir GPU ni claves de API, puede integrarse en un cliente ligero con descarga de un modelo ONNX y ejecucion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe cualitativamente el comportamiento (por ejemplo, que detecta errores en frases largas con frecuencia similar a frases cortas), pero no aporta cifras de MMLU, HumanEval, GSM8K ni de conjuntos GEC como CoNLL-2014 o BEA-2019.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta en ONNX fp32 y la model card indica explicitamente que se ejecuta en CPU; el quickstart no requiere GPU ni clave de API.
- VRAM estimada: no disponible. Al ser un modelo BERT base en fp32, el uso de memoria ronda el orden de cientos de MB, pero el dato no esta publicado en la informacion proporcionada.
- GPU recomendadas: no disponibles; cualquier GPU con soporte ONNX Runtime seria suficiente, pero no se documenta.
- Cabe en GPU de consumo: si, previsiblemente, al ser un BERT base, aunque no se especifica compatibilidad ni rendimiento por GPU.
- Opciones de despliegue: ONNX Runtime (via `onnxruntime`, `tokenizers` y `huggingface_hub`), con `quickstart.py` y `quickstart.ipynb` como punto de partida; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El proceso aplica hasta cinco pasadas de etiquetado por frase, lo que condiciona el coste, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `proofbird/gector-bert-en` | No disponible (base BERT) | No disponible | Etiquetado de secuencias GECToR sobre BERT, ONNX fp32 | Apache 2.0 | Hugging Face, app Proofbird |
| `google-bert/bert-base-cased` | ~110 M (BERT base) | 512 tokens (por arquitectura BERT) | Modelo base de lenguaje y clasificacion | Apache 2.0 | Hugging Face |
| Otros correctores GEC basados en GECToR | No disponible | No disponible | GECToR | Variable | No verificado en la informacion disponible |
| Correctores generativos (p. ej. modelos tipo T5/LLM) | No disponible | No disponible | Generacion libre con reescritura | Variable | No verificado en la informacion disponible |

La comparativa se limita a la relacion con el modelo base, ya que la informacion disponible no incluye resultados ni especificaciones verificadas de alternativas concretas.

## Limitaciones y advertencias

- No reescribe ni parafrasea: solo propone ediciones locales, por lo que no corrige problemas de estilo, estructura, coherencia global ni errores que requieran reformular una frase.
- La correccion depende de hasta cinco pasadas de etiquetado; errores encadenados que necesiten mas iteraciones pueden quedar sin resolver.
- No corrige ortografia americana frente a britanica (`colour`/`color`, `organise`/`organize`); delega en un corrector ortografico externo.
- Solo soporta ingles.
- No hay datos publicados de sesgos, tasas de alucinacion o evaluacion cuantitativa sobre conjuntos GEC estandar.
- La longitud de contexto y los parametros exactos no estan documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y aviso de cambios; no se indican restricciones adicionales en la model card.
- Es un componente de Proofbird; la model card indica que se publica para inspeccionar lo que se ejecuta en la maquina, y que la version de la app usa el tag `v2.5.2`. Para reproducir el comportamiento exacto conviene fijar `revision="v2.5.2"`.
- El repositorio ocupa 1,7 GB, un peso relevante para despliegues en dispositivos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-en
- Tag de version 2.5.2: https://huggingface.co/proofbird/gector-bert-en/tree/v2.5.2
- Aplicacion Proofbird: https://proofbird.app
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-en/blob/main/quickstart.ipynb
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Dataset: https://huggingface.co/datasets/wikimedia/wikipedia
