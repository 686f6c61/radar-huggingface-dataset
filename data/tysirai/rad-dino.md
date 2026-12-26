# tysirai/RAD-DINO

## Resumen

RAD-DINO v3 es un encoder de imagenes de radiografias de torax desarrollado originalmente por Microsoft Research y republicado por TysirAI como modelo de tipo "rebuild" bajo el identificador `tysirai/RAD-DINO`. Su tarea es la extraccion de embeddings de imagen para radiografia de torax (`medical/chest_xray/embedding`), devolviendo un vector de 768 caracteristicas (el token de clase tras la ultima normalizacion de capa) que puede usarse directamente con una sonda lineal para clasificacion.

El modelo se basa en la arquitectura DINOv2 (transformer de vision con preentrenamiento auto-supervisado sin etiquetas) y fue preentrenado sobre 882.775 radiografias de torax procedentes de MIMIC-CXR, CheXpert, NIH ChestX-ray14 (incluyendo el split de test oficial), PadChest y BRAX. La publicacion de referencia es Perez-Garcia et al., "Exploring scalable medical image encoders beyond text supervision", en Nature Machine Intelligence (2025).

Su relevancia radica en que demuestra que un encoder visual puro, sin supervision textual, alcanza prestaciones competitivas en tareas medicas, y en que esta republicacion (v3) no aloja los pesos: la primera carga descarga el fichero original de Hugging Face y reproduce el mismo `model.safetensors` con idéntico SHA-256, manteniendo una fidelidad de 0.0e+00 frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision (ViT) DINOv2, solo encoder |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 518 x 518 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | MIT (pesos, Copyright Microsoft Corporation); codigo Apache-2.0 |
| Formato de pesos | safetensors (descargado del repositorio original en la primera carga) |

## Arquitectura y entrenamiento

Se trata de un vision transformer (ViT) basado en DINOv2, es decir, preentrenamiento auto-supervisado sin etiquetas ni supervision textual. El modelo genera un embedding de imagen de 768 dimensiones correspondiente al token de clase tras la ultima normalizacion de capa. La entrada se procesa como imagen RGB redimensionando el lado corto a 518 px con interpolacion bicubica, recorte central a 518 x 518 y normalizacion con media 0.5307 y desviacion tipica 0.2583.

El preentrenamiento abarca 882.775 radiografias de torax de cinco conjuntos publicos: MIMIC-CXR, CheXpert, NIH ChestX-ray14 (las 112.120 imagenes, incluido el split de test oficial), PadChest y BRAX. No se ha aplicado RLHF ni DPO; el entrenamiento es auto-supervisado. La innovacion destacable es precisamente demostrar escalabilidad de encoders medicos sin supervision textual, y la sonda lineal (receta `probe/1`) como mecanismo para anadir capacidad de clasificacion sobre el embedding. La fidelidad verificada frente al modelo original de Microsoft (transformers AutoModel y AutoImageProcessor, revision `110cbc18`) es de 0.0e+00 en el conjunto de fidelidad, con tolerancias atol 0.001 y rtol 0 para `features`.

## Capacidades

- Generacion de embeddings de imagen para radiografias de torax (vector de 768 dimensiones por imagen).
- Extraccion de caracteristicas reusable con sonda lineal para clasificacion (enfermedades toracicas, hallazgos radiologicos).
- Procesamiento por lotes de imagenes (`Tensor(B, F)`, con B imagenes y F=768 caracteristicas).
- Compatible con el pipeline de referencia de `microsoft/rad-dino` y la receta `probe/1` de TysirAI.
- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de soporte multilingue relevante (es un modelo de vision unico en su tarea).
- No dispone de modo de pensamiento, vision de video ni audio.

## Casos de uso

- Indexacion de archivos de radiografias: extraer un embedding de 768 dimensiones por imagen para construir un indice vectorial que permita busqueda por similitud y recuperacion de casos previos similares.
- Triaje y clasificacion con sonda lineal: entrenar un clasificador ligero sobre los embeddings para etiquetar hallazgos (por ejemplo, cardiomegalia o derrame pleural) en un pipeline de cribado.
- Agrupamiento no supervisado de estudios: aplicar clustering sobre los embeddings para descubrir patrones de cohorte o duplicados sin necesidad de etiquetas.
- Deteccion de deriva de datos en produccion: comparar la distribucion de embeddings de radiografias nuevas frente a una referencia historica para detectar cambios de dominio o de equipamiento.
- Preprocesamiento para modelos multimodales: usar los embeddings como representacion visual de entrada de modelos de informe radiológico o de vision-lenguaje, reduciendo el coste de entrenar un encoder propio.
- Investigacion de representaciones: estudiar la transferibilidad de encoders auto-supervisados en dominios medicos sirviendose de la fidelidad verificada respecto al modelo original de Microsoft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta un dato de fidelidad frente a `microsoft/rad-dino` (0.0e+00 de diferencia en `features` en el conjunto de fidelidad) y advierte de que la puntuacion en NIH ChestX-ray14 no es comparable con la de un encoder que no haya visto las imagenes de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 0.3 GB, pero la model card advierte que no se debe inferir tamano de pesos ni VRAM a partir del recuento de parametros no verificado.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible, sin datos de VRAM.
- Opciones de despliegue: carga mediante la libreria `tysirai` (`tysirai.load("hf://tysirai/RAD-DINO@v3")`, requiere una version posterior a v0.1.6; versiones anteriores cargan v2) y compatibilidad funcional con `transformers` AutoModel y AutoImageProcessor sobre el checkpoint original `microsoft/rad-dino`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/RAD-DINO | ViT DINOv2 (embedding) | no disponible | imagen 518 x 518 px | MIT (pesos, Microsoft) | Hugging Face, 48 descargas |
| microsoft/rad-dino | ViT DINOv2 (embedding) | no disponible | imagen 518 x 518 px | MIT (pesos, uso solo investigacion segun README) | Hugging Face, original |
| Otros encoders medicos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentacion proporcionada, aunque el preentrenamiento sobre conjuntos publicos hospitalarios introduce los sesgos de esos datasets.
- Riesgo de alucinacion: no aplica de forma directa, pero una sonda mal calibrada puede producir clasificaciones erroneas; el modelo no esta pensado para uso clinico.
- Sobreajuste del benchmark de test: el preentrenamiento incluye el split de test oficial de NIH ChestX-ray14, por lo que cualquier resultado en ese conjunto no es comparable con el de un encoder que no haya visto test.
- Restriccion de licencia: los pesos son MIT Copyright (c) Microsoft Corporation, pero el README del modelo original indica que RAD-DINO se comparte solo con fines de investigacion y no para uso clinico.
- Codigo y pesos con licencias distintas (Apache-2.0 para codigo, MIT para pesos); el codigo de TysirAI se publica bajo Apache-2.0 y los pesos bajo MIT.
- Version v3 no aloja los pesos: la primera carga descarga el fichero original desde Hugging Face, por lo que depende de la disponibilidad de ese repositorio y requerira red en la primera ejecucion.
- Requiere TysirAI posterior a v0.1.6; en versiones anteriores se carga v2.
- Contexto e idioma: no aplica (modelo de vision, sin interfaz de texto).
- El recuento de parametros no esta verificado y no debe usarse para dimensionar infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/RAD-DINO
- Modelo original: https://huggingface.co/microsoft/rad-dino
- Pesos originales: https://huggingface.co/microsoft/rad-dino/resolve/110cbc18d5133582e320b43d53bf5c44e410c936/model.safetensors
- Paper: Perez-Garcia et al., Exploring scalable medical image encoders beyond text supervision, Nature Machine Intelligence, 2025, doi:10.1038/s42256-024-00965-w
- Datasets de preentrenamiento referenciados: MIMIC-CXR, CheXpert, tysirai/NIH-ChestXray14-Cls, PadChest y BRAX.
