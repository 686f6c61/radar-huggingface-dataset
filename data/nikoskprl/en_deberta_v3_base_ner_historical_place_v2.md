# NikosKprl/en_deberta_v3_base_ner_historical_place_v2

## Resumen

en_deberta_v3_base_ner_historical_place_v2 es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de toponimos y etnonimos en traducciones al ingles de textos clasicos. Lo desarrolla el usuario NikosKprl y parte del checkpoint microsoft/deberta-v3-base, afinado para una unica etiqueta, `PLACE`, que agrupa nombres de lugar y gentilicios (etnicos o demonimos). Se distribuye como pipeline de spaCy empaquetado en un wheel instalable, lo que permite cargarlo con una sola llamada a `spacy.load`.

El modelo resuelve un problema muy concreto: la extraccion fiable de referencias geograficas en corpus historicos en ingles, donde la variabilidad ortografica, los gentilicios y las formas arcaicas complican los NER genericos. Frente a su version anterior (v1), el salto es notable: el recall pasa de 51,40 a 95,25 y el F1 de 65,26 a 94,56 sobre el mismo conjunto de evaluacion, lo que indica una correccion sustancial del desequilibrio entre precision y cobertura.

Es relevante ahora para proyectos de humanidades digitales, edicion academica y construccion de indices geograficos que necesitan procesar grandes volumenes de texto clasico con una licencia permisiva (MIT) y un coste de inferencia bajo. No es un modelo generativo ni de proposito general: es un extractor de entidades de dominio restringido, y debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabeza de token classification, empaquetado en pipeline spaCy |
| Parametros totales | no disponible (el modelo base DeBERTa-v3-base ronda los 86M en la literatura, pero no se declara en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por la configuracion de DeBERTa-v3-base y la segmentacion de spaCy; no se declara) |
| Tipos de cuantizacion | no disponible; se menciona carga en fp16 por defecto con transformers>=5 y necesidad de fp32 para entrenamiento |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | wheel de spaCy (`.whl`) con pesos del transformer; tamano del repo 1,4 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre microsoft/deberta-v3-base, un transformer encoder con atencion desacoplada y embeddings de posicion relativos, afinado como clasificador de tokens (BIO o similar) para una sola clase, `PLACE`. La integracion con spaCy mediante spacy-transformers permite usar el pipeline como componente `ner` dentro de un `nlp` estandar, combinando el tokenizador y el transformer con la capa de entidades de spaCy.

El ajuste fino se realiza sobre textos clasicos en traduccion inglesa. El conjunto de evaluacion declarado es Pausanias, *Description of Greece*, con 3.169 parrafos y 12.708 menciones gold. No se especifican en la informacion disponible el volumen de datos de entrenamiento, su composicion exacta, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF, DPO u otras. La model card advierte un detalle tecnico relevante: con `transformers>=5`, los pesos de DeBERTa se cargan en fp16 por defecto, lo que funciona para inferencia pero exige `dtype="float32"` en la llamada a `from_pretrained` de spacy-transformers durante el entrenamiento.

## Capacidades

- Reconocimiento de entidades nombradas de tipo lugar (`PLACE`) en texto ingles, incluyendo toponimos y etnonimos o demonimos (por ejemplo, "Lacedemonians", "Sparta", "Tegea").
- Extraccion de menciones geograficas en traducciones al ingles de textos clasicos, con tolerancia a formas y variantes propias de corpus historicos.
- Integracion directa en pipelines de spaCy mediante `spacy.load`, con acceso a `doc.ents` y etiquetas por entidad.
- Procesamiento por lotes de documentos largos mediante `nlp.pipe`, adecuado para corpus de gran tamano.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No se declara soporte de tool calling, function calling ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles; no se declara cobertura de otras lenguas.

## Casos de uso

- Construccion de indices geograficos en ediciones digitales de textos clasicos: el modelo etiqueta cada mencion de lugar y gentilicio en el texto, permitiendo generar un index locorum automatizado que luego un editor revisa, con el ahorro de trabajo manual que supone procesar miles de parrafos.
- Humanidades digitales y analisis de corpus: extraer la red de lugares citados en un autor o conjunto de autores para estudiar rutas, regiones mencionadas o frecuencia de etnonimos, usando `nlp.pipe` sobre el corpus completo.
- Enriquecimiento de bibliotecas digitales: anotar automaticamente traducciones inglesas de fuentes griegas y latinas con entidades `PLACE` para facilitar busquedas facetadas por lugar en portales como Perseus o ToposText.
- Preprocesamiento para sistemas de georreferenciacion historica: las menciones extraidas sirven como entrada a un paso posterior de resolucion de entidades (entity linking) contra gazetteers historicos, separando la deteccion de la desambiguacion.
- Investigacion en filologia computacional: comparar la distribucion de toponimos entre traducciones o ediciones para estudiar decisiones de traduccion de gentilicios, aprovechando la etiqueta unificada `PLACE`.
- Docencia y anotacion asistida: usar el modelo como preanotador en herramientas de anotacion manual, reduciendo el esfuerzo de los anotadores que corrigen las predicciones en lugar de marcar desde cero.
- Pipelines de publicacion academica: integrar el extractor en un flujo de prepublicacion que detecte y marque lugares en manuscritos para revision editorial, con coste de inferencia bajo y licencia MIT compatible con uso comercial.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test retenido de Pausanias, *Description of Greece* (3.169 parrafos, 12.708 menciones gold). Los valores no estan verificados de forma independiente (`verified: false`).

| Modelo | Precision | Recall | F1 |
|---|---|---|---|
| en_deberta_v3_base_ner_historical_place_v2 (este modelo) | 93,88 | 95,25 | 94,56 |
| en_deberta_v3_base_ner_historical_place (v1) | 89,37 | 51,40 | 65,26 |

No se han publicado en la informacion disponible resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a una tarea de token classification.

## Requisitos de hardware

- VRAM estimada para inferencia: no declarada. Con un encoder de tipo base y pesos en fp16, el consumo es bajo (del orden de pocos GB incluyendo el runtime de spaCy y PyTorch), pero no se proporciona una cifra concreta en la informacion disponible.
- GPU recomendadas: no especificadas. Cualquier GPU consumer moderna es suficiente en la practica para un encoder base; no se aportan mediciones.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con varios GB de VRAM, aunque no se confirma con datos del autor.
- Opciones de despliegue: instalacion del wheel de spaCy (`pip install ...whl`) y carga con `spacy.load`; el pipeline puede ejecutarse en CPU o GPU segun la configuracion de spaCy y spacy-transformers. No se declaran integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Etiquetas | Contexto | F1 declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| en_deberta_v3_base_ner_historical_place_v2 | NER dominio historico (spaCy + DeBERTa-v3-base) | `PLACE` | no disponible | 94,56 (Pausanias) | MIT | Hugging Face |
| en_deberta_v3_base_ner_historical_place (v1) | NER dominio historico (spaCy + DeBERTa-v3-base) | `PLACE` | no disponible | 65,26 (Pausanias) | MIT | Hugging Face |
| NER generico en spaCy (p. ej. `en_core_web_trf`) | NER general (spaCy + transformer) | LOC, GPE, ORG, PERSON, etc. | no disponible | no disponible en esta ficha | MIT | spaCy |

La comparacion con NER genericos es cualitativa: un modelo general cubre mas tipos de entidad pero no esta especializado en toponimos clasicos ni en etnonimos, por lo que su recall en este dominio concreto seria previsiblemente menor. No se dispone de cifras comparativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio restringido: solo detecta la etiqueta `PLACE`; no reconoce personas, organizaciones, fechas ni otras entidades.
- Entrenado y evaluado en ingles: no se declara rendimiento en otras lenguas ni en textos no traducidos (griego o latin original).
- El conjunto de evaluacion es un unico corpus (Pausanias); el rendimiento en otros autores, generos o traducciones puede diferir y no esta medido en la informacion disponible.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- Riesgo de alucinacion: en un modelo discriminativo de token classification el riesgo se manifiesta como falsos positivos (marcar como lugar terminos que no lo son) y falsos negativos, no como texto inventado.
- Posibles sesgos derivados de la distribucion del corpus de entrenamiento: toponimos y etnonimos sobrerrepresentados en el texto clasico usado pueden tener mejor cobertura que otros.
- La etiqueta unificada `PLACE` mezcla toponimos y gentilicios, lo que puede requerir un postprocesado si se necesita distinguir ambas categorias.
- Caveat tecnico de produccion: con `transformers>=5` los pesos se cargan en fp16 por defecto; la inferencia funciona, pero el reentrenamiento exige forzar `dtype="float32"`.
- Licencia MIT: permisiva para uso comercial, sin las restricciones de licencias de investigacion; aun asi, conviene revisar la licencia del modelo base (microsoft/deberta-v3-base) por si impone condiciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikosKprl/en_deberta_v3_base_ner_historical_place_v2
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Version anterior (v1): https://huggingface.co/NikosKprl/en_deberta_v3_base_ner_historical_place
- Wheel de instalacion: https://huggingface.co/NikosKprl/en_deberta_v3_base_ner_historical_place_v2/resolve/main/en_deberta_v3_base_ner_historical_place_v2-2.0.0-py3-none-any.whl
- spaCy: https://spacy.io
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
