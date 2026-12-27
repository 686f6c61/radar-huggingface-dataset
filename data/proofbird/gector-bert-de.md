# proofbird/gector-bert-de

## Resumen

`proofbird/gector-bert-de` es un modelo de correccion gramatical del aleman (GEC) con enfoque GECToR, desarrollado por Proofbird como componente local ("on-device") de su asistente de escritura. Se basa en `dbmdz/bert-base-german-cased` y se distribuye en formato ONNX (fp32) para ejecutarse en CPU sin GPU ni clave de API, lo que permite integrarlo en aplicaciones de escritorio, navegador o movil con inferencia privada.

El modelo no reescribe ni parafrasea: para cada token predice una etiqueta de edicion (mantener, borrar, reemplazar, anadir palabra o coma, cambiar mayusculas, cambiar forma verbal, restaurar dieresis, unir palabras) y aplica las ediciones reetiquetando la frase hasta cinco veces. Esta restriccion lo hace predecible y auditable, con salida en forma de sugerencias con posicion de caracter (`start`, `length`, `original`, `replacement`).

Su relevancia actual radica en que combina un esquema de tagger compacto y bien conocido con un export ONNX cuantizado y una version fijada (`v2.7.0`, run `2026-12-25-2128`) pensada para distribucion en producto, con correcciones especificas de aleman (concordancia sujeto-verbo, casos tras preposicion, pronombres, coma subordinada, mayusculas de sustantivos, umlaut y ß).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT encoder-only (base `dbmdz/bert-base-german-cased`) + cabecera de token classification estilo GECToR |
| Parametros totales | No disponible (heredados del base BERT-base german-cased; no desglosado en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del encoder base; no se indica en la ficha) |
| Tipos de cuantizacion | Export ONNX fp32 (cuantizaciones adicionales no disponibles) |
| Idiomas soportados | Aleman (`de`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

Se trata de un modelo encoder-only de la familia BERT en su variante alemana con distincion de mayusculas (`dbmdz/bert-base-german-cased`), sobre el que se anade una cabecera de clasificacion por token para predecir etiquetas de edicion GECToR. El esquema GECToR es iterativo: el texto se etiqueta, se aplican las ediciones propuestas y se vuelve a etiquetar hasta un maximo de cinco iteraciones. Las etiquetas cubren operaciones locales (keep, delete, replace, append, change case, cambio de forma verbal, restauracion de dieresis y union de palabras), de modo que el modelo nunca genera texto libre ni reformulaciones.

En cuanto a datos de entrenamiento, la ficha solo indica el uso del dataset `wikimedia/wikipedia`. No se proporciona informacion sobre numero de tokens, composicion del corpus, ni si hubo etapas de RLHF, DPO u otro ajuste por preferencias. Tampoco se documentan innovaciones tecnicas adicionales aparte del propio esquema GECToR y el export ONNX para CPU. La ficha menciona una version `v2.7.0` con un run concreto (`2026-12-25-2128`) y una politica de versionado que distingue cambios de diseno, de entrenamiento y de tarjeta.

## Capacidades

- Correccion gramatical en aleman mediante prediccion de ediciones locales por token.
- Concordancia sujeto-verbo en presente y pasado, incluidos sujetos separados del verbo, y en Konjunktiv.
- Ajuste de persona verbal tras `du` e `ihr`.
- Eleccion de auxiliar `haben` / `sein` en tiempos perfectos.
- Correccion de pronombres de objeto tras verbo o preposicion y de pronombres relativos.
- Correccion de articulos, genero, caso tras preposicion, contracciones incorrectas (`zur`/`zum`) y adjetivos tras `ein` / `mein`.
- Correccion de formas nominales: plurales con dieresis, exceso de `-n` y genitivo.
- Desambiguacion de palabras homofonas (`Seit`/`Seid`, `wieder`/`wider`, `weis`/`weiß`) y de `das`/`dass`, y `wie` frente a `als` en comparativos.
- Insercion y eliminacion de comas en subordinadas y relativas.
- Reescritura ortografica normativa: mayusculas de sustantivos, dieresis, `ß` tras vocal larga o diptongo, formas anteriores a la reforma de 1996 y palabras escritas juntas.
- Deteccion de palabras repetidas, tambien al inicio de frase, con proteccion frente a repeticiones legitimas.
- Salida de sugerencias con posicion de caracter (`start`, `length`, `original`, `replacement`), apta para interfaces de subrayado y aplicacion selectiva.
- Ejecucion on-device en CPU con ONNX Runtime; no requiere GPU ni clave de API.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Revision ortografica y gramatical en editores de texto y correo: el modelo devuelve sugerencias con posicion de caracter (`start`, `length`, `original`, `replacement`), lo que permite subrayar el error y ofrecer la correccion sin reescribir la frase.
- Asistentes de escritura en escritorio y movil: al ejecutarse en ONNX Runtime sobre CPU, puede empaquetarse como libreria local en una aplicacion nativa o web sin enviar el texto a servidores, algo relevante para cumplimiento de privacidad.
- Correccion de documentos largos por lotes: el modelo maneja errores aislados en frases de 40 palabras o mas con la misma fiabilidad que en frases cortas, adecuado para limpiar articulos, informes o corpus de texto antes de publicacion.
- Preprocesamiento de datasets alemanes para entrenamiento de modelos: aplicar correccion de mayusculas, dieresis, `ß` y comas antes de indexar o entrenar mejora la consistencia de corpus procedentes de Wikipedia y fuentes similares.
- Integracion en correctores de formularios o herramientas estilo "linting" de prosa alemana: al devolver ediciones tipadas (cambio de caso, sustitucion de palabra, insercion de coma), las reglas pueden filtrarse o priorizarse segun el contexto del formulario.
- Ensenanza de aleman como lengua extranjera: las sugerencias explicables (el texto original y su reemplazo con posicion exacta) permiten mostrar al estudiante que se cambio y donde, sin parafraseo que opacaria el error.
- Verificacion de subtitulos o transcripciones en aleman: detecta y corrige palabras homofonas frecuentes en transcripcion automatica (`Seit`/`Seid`, `das`/`dass`, `wieder`/`wider`, `weis`/`weiß`) y formas verbales mal concordadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se distribuye en ONNX fp32 y esta explicitamente disenado para ejecutarse en CPU sin GPU.
- VRAM: no aplica en despliegue CPU; el uso principal es memoria RAM del proceso ONNX Runtime. El tamano del repositorio es de 3,6 GB, que incluye pesos y artefactos adicionales.
- GPU recomendadas: no disponibles; no se documenta requisito ni optimizacion para GPU.
- Cabe en hardware de consumidor: si, en CPU de portatil o sobremesa; no se especifican requisitos minimos de RAM ni de CPU.
- Opciones de despliegue: ONNX Runtime (via `onnxruntime`); el autor incluye `quickstart.py` y un cuaderno de Colab. Compatibilidad con llama.cpp, Ollama, vLLM o TGI no disponible.
- Latencia y throughput: no disponibles. Se conoce el mecanismo iterativo de hasta cinco pasadas de etiquetado por frase.

## Comparativa con modelos similares

| Modelo | Base | Enfoque | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| `proofbird/gector-bert-de` | `dbmdz/bert-base-german-cased` | Tagger GECToR con ediciones locales | Aleman | ONNX fp32 | Apache-2.0 | On-device en CPU, sugerencias por caracter |
| Otros modelos GECToR alemanes | BERT aleman | GECToR | Aleman | No disponible | Variable | No disponible en la informacion proporcionada |
| Modelos generativos de correccion (p. ej. LLM multilingues) | Decoder-only | Reescritura generativa | Multiples | Safetensors / GGUF | Variable | Mayor coste de inferencia y riesgo de parafraseo; no disponible en la fuente |

No se dispone de datos comparativos de rendimiento ni de especificaciones verificadas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Correccion limitada a ediciones locales: el modelo no reformula, no detecta errores que requieran reordenar frases ni cambios de estructura discursiva.
- Solo aleman: no cubre otros idiomas ni variantes regionales; la ficha no detalla cobertura de variedades del aleman (austriaco, suizo).
- Sesgos: no se documentan analisis de sesgos; al entrenarse sobre Wikipedia, puede reflejar la distribucion de registro enciclopedico y ser menos preciso en jerga, dialecto o texto informal.
- Riesgo de falsos positivos: la ficha menciona explicitamente excepciones que el modelo deja intactas (repeticiones correctas, sustantivo seguido de su propio verbo, Konjunktiv I), pero no se documenta tasa de error ni evaluacion cuantitativa.
- Riesgo de alucinacion: al no generar texto libre, el riesgo de contenido inventado es bajo; el riesgo se concentra en sustituciones erroneas de palabras o comas.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft; conviene revisar las condiciones del modelo base `dbmdz/bert-base-german-cased`.
- Uso en produccion: la ficha recomienda fijar la revision (`revision="v2.7.0"`) para evitar cambios implicitos; las versiones anteriores permanecen bajo sus etiquetas.
- Tamano del repositorio de 3,6 GB: puede complicar la distribucion en entornos con almacenamiento limitado; no se detalla que parte corresponde a pesos ONNX fp32 frente a otros artefactos.
- No hay datos publicados de benchmarks, latencia ni consumo de memoria, por lo que la evaluacion en produccion requiere medicion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-de
- Version fijada v2.7.0: https://huggingface.co/proofbird/gector-bert-de/tree/v2.7.0
- Cuaderno de inicio rapido (Colab): https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-de/blob/main/quickstart.ipynb
- Script de inicio rapido: https://huggingface.co/proofbird/gector-bert-de/blob/main/quickstart.py
- Modelo base: https://huggingface.co/dbmdz/bert-base-german-cased
- Dataset: https://huggingface.co/datasets/wikimedia/wikipedia
- Producto Proofbird: https://proofbird.app
