# ZhengPeng7/GLCNet-Plus-MovieNet-PS_N10

## Resumen

GLCNet-Plus-MovieNet-PS_N10 es un modelo de *person search* (busqueda de personas por identidad en escenas) desarrollado por ZhengPeng7. Dado un recorte de una persona en una imagen de consulta y una galeria de imagenes de escena, el modelo detecta todas las personas presentes en cada imagen de la galeria y ordena dichas imagenes segun el parecido entre su mejor candidato y la consulta. Es la implementacion de los pesos descritos en el articulo "Contextual Person Search with Extended Identity" (arXiv:2612.44197), dentro de la linea GLCNet+.

El modelo integra un backbone DINOv3-L (DINOv3 grande) con la cabeza y el flujo de GLCNet+, y se ha entrenado sobre el split de entrenamiento de MovieNet-PS con un maximo de 10 instancias por identidad (N = 10). Los pesos completos, backbone incluido, suman 258.033.277 parametros y se distribuyen en un unico `model.safetensors` de aproximadamente 1,0 GB, lo que permite ejecucion offline sin descargas adicionales.

Su relevancia actual radica en que aborda una tarea mas exigente que la re-identificacion clasica de personas: no solo compara recortes, sino que localiza personas en escenas completas y las asocia a una identidad de consulta. Los resultados declarados en MovieNet-PS con galerias de 2.000 imagenes son 61,3 mAP y 92,8 top-1 sin re-ranking en tiempo de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-L |
| Parametros totales | 258.033.277 |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (soporta pesos en bf16 y fp32 segun la model card) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo corresponde al metodo GLCNet+ presentado en "Contextual Person Search with Extended Identity". Emplea un backbone DINOv3-L de ViT para extraer caracteristicas visuales y la cabeza y el flujo de inferencia propios de GLCNet+, orientados a la busqueda de personas con contexto extendido de identidad. La API expuesta es `model.search(query, box, gallery)`, que devuelve por cada imagen de galeria con personas una entrada con el indice de la imagen (`image`), la caja de la persona mas parecida (`box`) y la puntuacion (`score`, producto interno de los embeddings de re-ID).

Se entreno sobre el split de entrenamiento de MovieNet-PS con N = 10 (18.714 imagenes, como maximo 10 instancias por identidad) durante 10 epocas, siguiendo el calendario del codigo de GLCNet+ para este conjunto de datos. Los pesos publicados son los guardados en la epoca 10. No se detallan en la informacion disponible datos como tokens de entrenamiento, composicion exacta del dataset, uso de RLHF/DPO o tecnicas de decodificacion especulativa, por tratarse de un modelo de vision y no de lenguaje.

## Capacidades

- Person search: deteccion y asociacion de identidades a partir de una consulta con caja delimitadora y una galeria de imagenes de escena.
- Deteccion de objetos: pipeline declarado `object-detection`, con deteccion de todas las personas en cada imagen de galeria.
- Re-identificacion de personas (person re-identification) mediante embeddings comparables por producto interno.
- Ranking de imagenes de galeria segun similitud con la consulta, con cajas y puntuaciones por candidato.
- Extraccion de caracteristicas (`feature-extraction` en los tags del modelo).
- Ejecucion offline: el safetensors contiene todo el modelo, backbone incluido.
- Inferencia en bf16 y en fp32 (metodo `use_bf16_weights_for_inference()`).
- No se declaran capacidades de lenguaje natural, tool calling, agentes, vision generativa ni audio.

## Casos de uso

- Busqueda de personas en archivos audiovisuales: dado el fotograma y la caja de un personaje, se puede recorrer una galeria de escenas indexadas para recuperar los fotogramas que mas probablemente contienen esa identidad, util en catalogacion y postproduccion.
- Indexado y recuperacion en videotecas: procesar grandes colecciones de imagenes de escenas con un pipeline de deteccion + re-ID, ordenando los resultados por `score` para priorizar la revision humana.
- Analisis de continuidad en cine y series: localizar apariciones de un mismo personaje a lo largo de escenas y planos, detectando cambios de vestuario o encuadre mediante el ranking por similitud.
- Sistemas de investigacion y forense visual: pistas de busqueda por persona dentro de galerias de escenas bajo protocolos de auditoria; el modelo aporta cajas por imagen y puntuaciones interpretables.
- Prototipos de seguridad y analitica de multitudes: deteccion de personas en imagenes de escena y comparacion con una consulta para alertar en escenarios controlados de investigacion.
- Evaluacion de modelos de person search: referencia reproducible frente al protocolo de MovieNet-PS (galerias de 2.000 imagenes, 1.000 consultas), util para comparar metodos de re-ID y person search.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (porcentaje, mayor es mejor), sin re-ranking en tiempo de test, evaluado en bf16 con el codigo GLCNet+ en su configuracion por defecto:

| Conjunto de prueba | mAP | top-1 |
|---|---:|---:|
| MovieNet-PS (gallery size 2000) | 61,3 | 92,8 |

Notas de la model card: el log de evaluacion guardado con estos pesos se escribio durante el entrenamiento con pesos fp32 bajo autocast bf16, por lo que sus numeros pueden diferir de la tabla en hasta 0,5 puntos. No se han publicado resultados de comparacion frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; con 258 millones de parametros, el modelo en bf16 ocupa aproximadamente 0,5 GB de pesos y en fp32 aproximadamente 1,0 GB, a lo que se anaden activaciones y la memoria de las imagenes procesadas.
- GPU: no se especifican modelos recomendados en la informacion proporcionada.
- GPU de consumo: por tamano de pesos es compatible en principio con GPUs de consumo con 8 GB o mas (por ejemplo, RTX 3070/4070 y superiores), aunque la model card no publica mediciones; el ejemplo oficial contempla ejecucion en CPU.
- Despliegue: el ejemplo usa `transformers` con `trust_remote_code=True`; la model card menciona nodos de inferencia de Hugging Face que instalan `requirements.txt` automaticamente. No se mencionan vLLM, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Dependencias fijadas de referencia: `torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de resultados comparativos frente a otros modelos de person search en la informacion proporcionada. Como referencias de contexto, la model card cita el conjunto MovieNet-PS del articulo de ICASSP 2023 y el protocolo de evaluacion con galerias de 2.000 imagenes, pero no se publican cifras de modelos alternativos.

| Modelo | Parametros | Contexto | Licencia | Benchmarks disponibles |
|---|---|---|---|---|
| GLCNet-Plus-MovieNet-PS_N10 | 258.033.277 | no disponible | MIT | mAP 61,3; top-1 92,8 en MovieNet-PS (galeria 2000) |
| Alternativas de person search | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible; al tratarse de un modelo entrenado sobre MovieNet-PS, su comportamiento estara condicionado por la distribucion de ese conjunto (escenas de peliculas).
- Riesgo de alucinacion: no aplica en el sentido generativo; el riesgo es de falsos positivos y falsas asociaciones en el ranking de personas, especialmente en escenas con multitudes o parecidos fisicos. La model card indica que hay re-ranking opcional (CBGM) no aplicado en las cifras publicadas.
- Limitaciones de contexto e idioma: no se declaran idiomas; las metricas se reportan sin galerias mayores de 2.000 imagenes.
- Restricciones de licencia: los pesos del modelo tienen licencia MIT, pero los datos de entrenamiento y de evaluacion (MovieNet-PS) se declaran bajo CC BY-NC-SA 4.0, solo para investigacion o educacion no comercial. Cualquier uso comercial debe revisarse con detenimiento.
- Caveats de produccion: la inferencia requiere `trust_remote_code=True` y versiones especificas de `torch`, `torchvision`, `timm`, `transformers`, `numpy` y `pillow`; los resultados difieren hasta 0,5 puntos segun precision de pesos; no hay garantia de compatibilidad con versiones distintas de las pinneadas.
- Uso responsable: la busqueda de personas plantea implicaciones de privacidad y vigilancia; su despliegue debe ajustarse a la normativa aplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus-MovieNet-PS_N10
- Articulo arXiv: https://arxiv.org/pdf/2612.44197
- Material suplementario (PDF): https://drive.google.com/file/d/1YpXeU79xaI5uMS3spOFE7TRaomavGAO0/view
- Codigo (GitHub): https://github.com/ZhengPeng7/GLCNet-Plus
- Demo online (Space): https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Dataset MovieNet-PS: https://huggingface.co/datasets/ZhengPeng7/MovieNet-PS
- Articulo de MovieNet-PS (ICASSP 2023): https://ieeexplore.ieee.org/document/10096010
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
