# zchx/VOICE

## Resumen

Morph2Mol es un modelo fundacional de biologia computacional desarrollado por el autor zchx (repositorio `zchx/VOICE` en Hugging Face) para predecir la expresion genica espacial a nivel de celula individual a partir de imagenes de histologia teñidas con H&E. El modelo combina un codificador de imagen, un decodificador espacial y un banco de referencia de celulas con expresion medida, resolviendo el problema de inferir el transcriptoma espacial sin necesidad de realizar secuenciacion espacial experimental sobre la muestra objetivo.

La propuesta se apoya en dos checkpoints (`stage1.pt` para alineamiento imagen-ARN y `stage2.pt` para prediccion de expresion genica espacial) y en pesos de fusion por organo y panel genomico. Se distribuye como paquete PyTorch de 3,1 GB, con prediccion sobre imagenes de portaobjetos completos en formatos SVS, NDPI, MRXS, PNG, JPEG y TIFF, y con soporte para hasta 18.580 genes del modelo. Su relevancia actual radica en que permite obtener perfiles de expresion espacial de forma computacional a partir de imagenes rutinarias de patologia, reduciendo la dependencia de costosos ensayos de transcriptomica espacial.

El modelo se publica bajo el identificador `zchx/VOICE`, aunque la model card se titula "Morph2Mol" y remite al portal Morph2Mol, al repositorio GitHub `zchxhcz1/Morph2Mol` y al articulo arXiv:2608.08366. No se declaran idiomas soportados ni licencia en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (codificador de imagen + decodificador espacial + banco de referencia de celulas, segun la model card) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No aplica en el sentido de contexto textual; el bloque espacial usa hasta 128 celulas objetivo y 64 celulas vecinas de contexto en un radio de 137 µm |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch (`.pt`: `stage1.pt`, `stage2.pt`), pesos de fusion en JSON y banco de referencia; tamano del repo 3,1 GB |
| Libreria | PyTorch |
| Dominio | Biologia, transcriptomica espacial, image-to-expression |
| Entrada | Imagen histologica H&E (SVS, NDPI, MRXS, PNG, JPEG, TIFF) |
| Salida | Matriz de expresion genica por celula en formato `.h5ad` |
| Genes del modelo | Hasta 18.580 genes (opcion `--genes all`, por defecto) |
| Organos con pesos de fusion | 15 organos de referencia y 20 grupos organo/panel |
| Encoder externo | UNI2-h (MahmoodLab/UNI2-h), requiere solicitud de acceso separada |
| Segmentacion | Cellpose (descarga automatica en la primera ejecucion; sustituible con `--segment-model`) |
| Hardware | CUDA por defecto; inferencia en CPU disponible con `--device cpu --amp fp32` |

## Arquitectura y entrenamiento

La model card describe un pipeline de prediccion en dos etapas: un checkpoint `stage1.pt` para el alineamiento entre imagen y ARN y un checkpoint `stage2.pt` para la prediccion de expresion genica espacial. El flujo de inferencia segmenta nucleos, extrae recortes centrados en cada celula, predice expresion, recupera expresion de referencia y combina ambas predicciones mediante pesos de fusion. El codificador de imagen emplea UNI2-h (acceso controlado en `MahmoodLab/UNI2-h`), y la prediccion espacial procesa bloques de hasta 128 celulas objetivo y 64 celulas de contexto seleccionadas en un radio de 137 µm, con atencion sobre todas las celulas del bloque y guardado unicamente de las predicciones objetivo.

Los pesos de fusion se ajustan por organo y por anchura de panel (`narrow` con menos de 1.000 genes medidos del modelo en la referencia de ajuste, `wide` con al menos 1.000). Cada peso genetico es la media igual de sus pesos ajustados entre los portaobjetos de referencia contribuyentes del grupo organo/panel; el ajuste recupera de otros portaobjetos de referencia de distintos tejidos, excluyendo la referencia de consulta y sus muestras relacionadas de donante/bloque. Se documentan 15 organos (bone, brain, breast, cervix, colon, heart, kidney, liver, lung, lymph_node, ovary, pancreas, prostate, skin y tonsil) y 20 grupos organo/panel, con recuentos de genes ajustados que van de 369 (heart, tonsil) a 18.539 (colon/wide).

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de entrenamiento, el uso de RLHF/DPO ni innovaciones especificas mas alla de las descritas (atención sobre bloques espaciales, particionado determinista con semilla fija y combinacion con banco de referencia). Tampoco se detalla el numero de parametros de los checkpoints.

## Capacidades

- Prediccion de expresion genica espacial a nivel de celula individual a partir de imagenes H&E.
- Procesamiento de portaobjetos completos en formatos SVS, NDPI, MRXS (via OpenSlide), PNG, JPEG y TIFF.
- Segmentacion automatica de nucleos mediante Cellpose, con opcion de usar contornos celulares preexistentes (`--cells cells.npz`) o datos preparados (`--prepared`).
- Seleccion de organo y anchura de panel (`--tissue lung/wide`) para aplicar pesos de fusion especificos.
- Prediccion de subconjuntos ordenados de genes mediante lista de simbolos (`--genes genes.txt`) o de los 18.580 genes del modelo (`--genes all`).
- Guardado de caracteristicas de imagen y espaciales con `--save-embeddings`.
- Exlusion de objetos de referencia concretos mediante sus identificadores del banco (`--exclude object_00 object_01`).
- Prediccion sin necesidad de expresion medida ni caracteristicas de imagen precalculadas para el portaobjetos objetivo.
- Entrada de resolucion fisica cuando la imagen no incluye metadatos: parametro `--mpp`.
- Escritura de matrices de prediccion por lotes a disco, con salida proporcional al numero de celulas y genes solicitados.
- No se documentan capacidades de conversacion, tool calling, agentes, vision generica ni razonamiento multi-paso: se trata de un modelo especializado de image-to-expression.

## Casos de uso

- Prediccion de transcriptoma espacial en muestras de biobanco sin secuenciacion espacial: a partir de una imagen H&E de un portaobjetos completo se obtiene una matriz `.h5ad` por celula con hasta 18.580 genes, evitando el coste de un ensayo de transcriptomica espacial.
- Analisis retrospectivo de cohortes histologicas: se pueden reanalizar laminas de patologia ya digitalizadas en formatos SVS, NDPI o MRXS para estimar expresion genica espacial donde no existe ARN emparejado.
- Tumores de colon con panel amplio: el grupo `colon/wide` dispone de pesos de fusion ajustados para 18.539 genes, lo que permite una prediccion de transcriptoma amplia en tejido colorrectal.
- Estudios de biologia espacial con contexto de vecindad: el bloque de hasta 128 celulas objetivo y 64 vecinas en 137 µm permite capturar senales de microentorno en organos como pulmon (`lung/wide`, 4.954 genes) o prostata (`prostate/wide`, 4.958 genes).
- Validacion de expresion en muestras con contornos celulares predefinidos: el flujo admite `--cells cells.npz` o `--prepared`, util cuando ya se dispone de segmentacion experta y se quiere estandarizar la prediccion de expresion.
- Screening computacional en investigacion traslacional: el particionado determinista con semilla fija y el guardado en lotes facilitan la reproducibilidad y el procesamiento por lotes de laminas en pipelines de investigacion.
- Uso en CPU para entornos sin GPU: con `--device cpu --amp fp32` se puede ejecutar inferencia en infraestructura sin CUDA, a costa de mayor latencia.
- Integracion en pipelines bioinformaticos: la salida en `.h5ad` y el guardado opcional de embeddings permiten conectar con flujos de analisis de AnnData y reducir el uso de memoria GPU transitoria con `--enc-chunk 32 --query-batch 64`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la model card no da cifras de memoria. El tamano del paquete es de 3,1 GB, pero requiere ademas el checkpoint UNI2-h y la carga de los checkpoints (`stage1.pt`, `stage2.pt`), por lo que la VRAM real sera mayor que el tamano del paquete.
- GPU recomendadas: no disponible; no se indican modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; CUDA es el dispositivo por defecto, lo que sugiere que puede ejecutarse en GPU con CUDA, pero no se confirma que quepa en GPU de consumo ni en cuales.
- Opciones de despliegue: inferencia mediante el script `predict/predict.py` del repositorio GitHub; CUDA por defecto o CPU con `--device cpu --amp fp32`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo no es un modelo de lenguaje).
- Reduccion de memoria GPU transitoria: `--enc-chunk 32 --query-batch 64`.
- CPU: `--workers 4` para la carga de recortes celulares.
- Latencia y throughput: no disponibles.
- Almacenamiento: repo de 3,1 GB; prediccion por lotes a disco con salida proporcional al numero de celulas y genes.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Morph2Mol (`zchx/VOICE`) | No disponible | Bloques de 128 celulas objetivo + 64 de contexto en 137 µm; imagenes H&E | No disponible | No disponible | Hugging Face + GitHub + Space |
| Alternativas de image-to-expression espacial | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no declarada en la informacion disponible: antes de un uso comercial es necesario contactar con el autor para conocer las condiciones.
- Requiere acceso independiente a UNI2-h (`MahmoodLab/UNI2-h`) con autenticacion propia en Hugging Face; sin ese checkpoint el modelo no puede ejecutarse completo.
- El primer uso de segmentacion descarga el modelo Cellpose; en entornos restringidos conviene proporcionar pesos locales con `--segment-model`.
- La segmentacion automatica produce solo nucleos; si se necesitan contornos celulares completos se deben aportar con `--cells` o `--prepared`.
- Los portaobjetos grandes deben usarse en formato legible por OpenSlide para no cargar la imagen completa en memoria; requiere la libreria del sistema OpenSlide.
- Si la imagen carece de metadatos de resolucion fisica es obligatorio indicar `--mpp`; un valor incorrecto puede degradar la prediccion al alterar el radio espacial de 137 µm.
- El modelo predice expresion, no la mide: no se documentan metricas de error, benchmarks ni intervalos de confianza que permitan valorar la fiabilidad de las predicciones.
- Los pesos de fusion no cubren todos los organos ni todos los paneles: no todos los organos tienen grupo `wide` y el número de genes con peso ajustado varía entre 369 y 18.539 segun el grupo.
- La prediccion con `--genes all` produce salidas grandes de disco, proporcionales al numero de celulas y de genes.
- No se documentan sesgos conocidos ni riesgo de alucinacion, pero el uso en entornos clinicos no esta descrito ni validado en la informacion disponible.
- El particionado de celulas es determinista para un mismo ID de muestra y semilla fija; cambiar la semilla o la segmentacion puede alterar los resultados.
- No se indica cuantizacion ni optimizacion para GPUs de bajos recursos; el uso en CPU puede tener latencias altas no documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/zchx/VOICE
- Portal Morph2Mol: https://morph2mol.vercel.app/
- Demo en Hugging Face Space: https://huggingface.co/spaces/zchx/Morph2Mol-demo
- Codigo en GitHub: https://github.com/zchxhcz1/Morph2Mol
- Articulo arXiv: https://arxiv.org/abs/2608.08366
- Checkpoint UNI2-h requerido: https://huggingface.co/MahmoodLab/UNI2-h
- Estructura de pesos: https://github.com/zchxhcz1/Morph2Mol/blob/main/weights/README.md
