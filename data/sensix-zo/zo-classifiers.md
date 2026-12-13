# sensix-zo/zo-classifiers

## Resumen

Zo-classifiers es una coleccion de clasificadores de texto publicada por el usuario sensix-zo en Hugging Face, orientada a la identificacion de lengua (language identification) dentro del grupo de lenguas kuki-chin, habladas principalmente en el noreste de la India y el oeste de Myanmar. El repositorio agrupa multiples artefactos identificados por codigos ISO 639-3 (pck, ctd, zom, smt, vap, gnb, tcz, hmr, lus, cnh, cfm, csy) junto con ingles (en), hindi (hi), birmano (my) y manipuri (mni), lo que sugiere un clasificador multietiqueta para discriminar entre lenguas minoritarias estrechamente relacionadas y lenguas mayoritarias de la region.

El modelo se distribuye con la libreria numpy, lo que indica que no se trata de una red neuronal profunda empaquetada con transformers, sino de un clasificador ligero basado en vectores de caracteristicas y pesos en formato numpy (probablemente un modelo lineal o un ensemble de n-gramas con pesos aprendidos). El tamano del repositorio es de 0.0 GB, coherente con un artefacto de pocos kilobytes o megabytes. La tarea declarada en el pipeline es text-classification.

La relevancia de este modelo reside en su enfoque sobre lenguas de bajos recursos: las lenguas kuki-chin tienen pocos hablantes y escasa representacion en herramientas NLP comerciales, por lo que un clasificador especifico permite filtrar y enrutar texto en pipelines de datos multilingues. El acceso esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de texto ligero basado en numpy (no se especifica el tipo exacto; no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (artefacto numpy, no requiere cuantizacion de pesos neuronales) |
| Idiomas soportados | pck, ctd, zom, smt, vap, gnb, tcz, hmr, lus, cnh, cfm, csy, en, hi, my, mni |
| Licencia | other (consultar terminos en la model card) |
| Formato de pesos | numpy (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna. La libreria declarada es numpy y el tamano del repositorio es practicamente nulo, lo que apunta a un clasificador estadistico clasico (posiblemente regresion logistica, naive Bayes o un modelo de n-gramas de caracteres con pesos serializados en arrays numpy) en lugar de un transformer. La tarea declarada es text-classification y el caso de uso etiquetado es language-identification.

No se han publicado datos sobre el volumen de entrenamiento, la composicion del corpus, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa. La lista de idiomas sugiere que el corpus de entrenamiento combina textos en lenguas kuki-chin (pck, ctd, zom, smt, vap, gnb, tcz, hmr, lus, cnh, cfm, csy) con muestras en ingles, hindi, birmano y manipuri, presumiblemente para distinguir las lenguas minoritarias de las mayoritarias con las que conviven.

## Capacidades

- Identificacion de lengua (language identification) sobre texto de entrada.
- Discriminacion entre lenguas kuki-chin estrechamente emparentadas (pck, ctd, zom, smt, vap, gnb, tcz, hmr, lus, cnh, cfm, csy).
- Distincion frente a lenguas mayoritarias de la region: ingles (en), hindi (hi), birmano (my) y manipuri (mni).
- Clasificacion de texto de una sola pasada, sin generacion.
- No se documenta soporte de tool calling, function calling ni capacidad de agentes.
- No se documenta modo de razonamiento (thinking), vision ni audio.
- Capacidad multilingue limitada al conjunto de 16 codigos de lengua listados.

## Casos de uso

- Enrutamiento de texto en pipelines multilingues: dado un documento o mensaje, el clasificador asigna la lengua para dirigirlo al modelo o al revisor humano adecuado, algo critico cuando conviven lenguas kuki-chin con hindi, birmano e ingles.
- Curado de corpus para entrenamiento: filtrar grandes volumenes de texto web y separar las muestras en lenguas minoritarias de las que estan en lenguas mayoritarias, mejorando la calidad de los datasets para modelos de traduccion o ASR.
- Moderacion de contenido en plataformas regionales: detectar en que lengua esta escrito un comentario para aplicar politicas o equipos de revision especificos por comunidad linguistica.
- Analisis sociolinguistico y censos: clasificar respuestas abiertas o texto de redes sociales para estimar la distribucion de lenguas en una region del noreste de la India o el oeste de Myanmar.
- Preprocesado para traduccion automatica: etiquetar la lengua de origen antes de invocar un sistema de traduccion, evitando que textos en lenguas minoritarias se traten erroneamente como hindi o birmano.
- Indexacion y busqueda multilingue: anadir metadatos de lengua a un indice documental para permitir busquedas filtradas por idioma en bibliotecas digitales o archivos comunitarios.
- Investigacion en lenguas de bajos recursos: servir como linea base de identificacion de lengua para comparar con modelos neuronales multilingues en las lenguas kuki-chin.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; al ser un artefacto numpy, la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier hardware consumer, incluidos portatiles de gama baja y dispositivos embebidos (Raspberry Pi, etc.).
- Opciones de despliegue: script Python con numpy, servicio REST ligero (FastAPI, Flask), o integracion en pipelines de preprocesado; no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de pesos neuronales en formato estandar.
- Latencia y throughput: no disponibles; por la naturaleza del artefacto se espera latencia de microsegundos a milisegundos por muestra en CPU, aunque no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sensix-zo/zo-classifiers | no disponible (artefacto numpy) | no disponible | 16 codigos (kuki-chin + en, hi, my, mni) | other (gated) | Hugging Face, acceso restringido |
| fastText lid.176 | ~1M (modelo lineal) | no aplica | 176 | MIT | Publico |
| GlotLID | ~modelo neuronal multilingue | no disponible | >2000 | Apache 2.0 | Publico |
| CLD3 (Chrome) | modelo compacto | no aplica | ~160 | BSD | Publico |

La comparativa es orientativa: los modelos alternativos cubren muchas mas lenguas pero no estan especializados en el grupo kuki-chin, donde zo-classifiers ofrece granularidad que los modelos genericos no alcanzan. No hay datos de rendimiento comparativo publicados para zo-classifiers.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar; no es un modelo de uso inmediato.
- Licencia "other": hay que revisar los terminos exactos en la model card antes de cualquier uso comercial.
- Sin datos publicados de arquitectura, entrenamiento ni evaluacion: la reproducibilidad es limitada.
- Al ser un clasificador ligero, la precision en textos cortos o con code-switching (mezcla de lenguas) puede degradarse; no hay metricas que lo cuantifiquen.
- Riesgo de confusion entre lenguas kuki-chin estrechamente emparentadas y con el manipuri o el birmano; no se documenta la matriz de confusion.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling.
- Sesgos potenciales derivados del corpus de entrenamiento (no documentado): puede infrarepresentar variantes dialectales o registros informales.
- No apto para tareas de traduccion, resumen ni generacion; su unico proposito es la clasificacion.

## Enlaces

- Hugging Face: https://huggingface.co/sensix-zo/zo-classifiers
