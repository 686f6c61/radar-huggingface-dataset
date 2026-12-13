# sm-ai-team/simplemind-weights

## Resumen

SimpleMind weights es un repositorio de pesos de modelos de segmentacion de imagenes medicas utilizados por los flujos de trabajo publicos de SimpleMind, un sistema basado en grafos de conocimiento orientado a imagen medica. No se trata de un unico modelo, sino de una coleccion de checkpoints independientes (redes U-Net con backbone EfficientNet-B0 y carpetas de inferencia de nnU-Net) que cubren dos dominios: radiografia de torax (pulmones y traquea) y tomografia computarizada de abdomen (rinon y lesiones renales).

El repositorio lo mantiene el equipo sm-ai-team y su funcion principal es servir de origen verificable de pesos: cada fichero se descarga mediante la herramienta `simplemind.kg assets fetch`, se comprueba contra un sha256 registrado en `plans_dir/kg/WEIGHTS.yaml` y se enlaza en un checkout local. El tamano total del repositorio es de 3,0 GB y el acceso es publico, sin necesidad de cuenta.

La relevancia actual del repositorio es doble. Por un lado, ofrece modelos de segmentacion listos para usar en pipelines de investigacion clinica con licencias diferenciadas por fichero; por otro, ejemplifica un patron de publicacion de pesos heterogeneos donde la licencia (BSD-3-Clause para torax, CC BY-NC-SA 4.0 para rinon) condiciona el uso comercial. No es un modelo generativo ni conversacional: no procesa texto ni mantiene contexto linguistico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con backbone EfficientNet-B0 (modelos de torax) y nnU-Net v2 en 2D con cinco folds (modelos de traquea y rinon) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en `.pth` y carpetas de inferencia nnU-Net en `.zip`) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Mixta por fichero: BSD-3-Clause (torax) y CC BY-NC-SA 4.0 (rinon); el repositorio figura como "other" |
| Formato de pesos | `.pth` (PyTorch) y `.zip` con la carpeta de inferencia nnU-Net (plans, dataset description y `checkpoint_best.pth` de los cinco folds) |

## Arquitectura y entrenamiento

Los modelos de torax combinan dos enfoques. El modelo de pulmon (`cxr/lungs.pth`, reentrenado el 2026-11-18) es una U-Net con backbone EfficientNet-B0 a 512 px, entrenada sobre 650 radiografias frontales de torax (PA y AP) procedentes de NIH ChestX-ray14, con 100 imagenes adicionales para seleccionar el checkpoint. Las mascaras de referencia son las de CheXmask v1.0.0, que excluyen el pulmon situado detras del corazon, y el modelo reproduce esa convencion. El conjunto es reconstruible desde fuentes publicas con el script `data_manifests/examples/build_cxr_tutorial_sets.py` (manifiesto `cxr_lungs_nih_1000`). La traquea se obtiene combinando las mascaras de dos modelos: un nnU-Net v2 en 2D con cinco folds (solo ficheros de inferencia) y una U-Net EfficientNet-B0 afinada a partir de `cxr/trachea.pth`. Los datos de entrenamiento de los modelos de traquea no se detallan.

El modelo renal es una carpeta de inferencia nnU-Net entrenada con los datos del reto KiTS23. El repositorio incluye los ficheros necesarios para inferir (planes, descripcion del dataset y `checkpoint_best.pth` de los cinco folds), pero no los registros ni la configuracion de entrenamiento. No se documentan innovaciones como decodificacion especulativa, atencion lineal ni mecanismos de razonamiento, ya que no aplican a esta familia de modelos.

## Capacidades

- Segmentacion binaria de pulmones en radiografia de torax frontal (PA y AP) a 512 px.
- Segmentacion de traquea en radiografia de torax mediante combinacion de dos modelos.
- Segmentacion de rinon izquierdo y derecho en TC de abdomen.
- Segmentacion de lesiones renales en TC de abdomen.
- Calculo de mascaras funcionales de rinon y mediciones volumetricas funcionales a partir de las segmentaciones.
- Calculo del score de nefrometria renal (RENAL nephrometry score) sobre TC de abdomen.
- Localizacion del extremo del tubo endotraqueal (ETT) respecto a la carina en radiografia de torax (flujo `cxr_ett_tip_to_carina`).
- Verificacion de integridad de pesos mediante sha256 antes de la carga.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modo de pensamiento.

## Casos de uso

- Segmentacion pulmonar en cohortes de radiografia de torax: el modelo `cxr/lungs.pth` genera mascaras de pulmon con Dice 0,953 frente a CheXmask en 200 peliculas reservadas de NIH, adecuado para preprocesar estudios de investigacion a gran escala.
- Analisis de traquea y via aerea en radiografia: la combinacion de nnU-Net y U-Net EfficientNet-B0 permite obtener la mascara de traquea para estudios de posicionamiento o de via aerea superior.
- Verificacion de posicion del tubo endotraqueal: el flujo `cxr_ett_tip_to_carina` usa los modelos de traquea para localizar la carina y comprobar la posicion del extremo del tubo en radiografias de pacientes intubados, en contexto de investigacion.
- Segmentacion renal en TC abdominal: el nnU-Net de rinon genera mascaras izquierda y derecha para estudios de volumetria y morfometria renal.
- Caracterizacion de lesiones renales: el mismo modelo segmenta lesiones, lo que permite medir volumen tumoral y comparar seguimientos en cohortes de investigacion.
- Calculo del score de nefrometria renal: el flujo `ct_abdomen_renal_nephrometry_score` emplea las mascaras renales y de lesion para derivar el score RENAL, util en estudios de planificacion quirurgica retrospectiva.
- Mediciones volumetricas funcionales: los flujos `..._functional_kidney_masks` y `..._functional_kidney_volume_measurements` calculan volumen funcional renal a partir de las segmentaciones, aplicable a estudios de funcion renal en imagen.

## Benchmarks y rendimiento

| Modelo | Metrica | Valor | Conjunto de evaluacion |
|---|---|---|---|
| `cxr/lungs.pth` | Dice frente a mascaras CheXmask | 0,953 | 200 radiografias reservadas de NIH ChestX-ray14 |

No se han publicado resultados de benchmarks para los modelos de traquea ni para el nnU-Net renal en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; una U-Net EfficientNet-B0 a 512 px y un nnU-Net 2D son modelos ligeros que caben holgadamente en GPU de consumo, pero no se aportan cifras.
- GPU recomendadas: no disponibles en la informacion proporcionada; por la naturaleza de los modelos (2D, resolucion moderada) no requieren GPU de datacenter.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de los modelos, aunque no se confirma con datos.
- Opciones de despliegue: la via documentada es la herramienta propia `python -m simplemind.kg assets fetch <workflow>`, que descarga y verifica los pesos; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dominio | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpleMind weights | U-Net EfficientNet-B0 y nnU-Net 2D | Radiografia de torax y TC abdominal | no aplica | Mixta (BSD-3-Clause y CC BY-NC-SA 4.0) | Hugging Face, acceso libre |
| CheXmask | Segmentacion anatomica de torax | Radiografia de torax | no aplica | CC BY 4.0 (dataset) | PhysioNet |
| nnU-Net (referencia KiTS23) | nnU-Net | TC abdominal | no aplica | CC BY-NC-SA 4.0 (datos) | kits-challenge.org, GitHub |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a tipo, dominio, licencia y disponibilidad.

## Limitaciones y advertencias

- Uso exclusivo en investigacion: los modelos no estan aprobados para uso clinico, tal como declara el autor.
- Licencia no comercial para el modelo renal: el nnU-Net de rinon se distribuye bajo CC BY-NC-SA 4.0, lo que impide uso comercial, exige atribucion y obliga a compartir-al-igual; para uso comercial hay que consultar a los organizadores de KiTS.
- Licencia mixta por fichero: el repositorio figura como "other"; cada fichero tiene su propia licencia y es necesario revisarla individualmente antes de reutilizarlo.
- Convencion de mascaras de pulmon: el modelo excluye el pulmon detras del corazon, igual que CheXmask; comparaciones con otros modelos que incluyan esa region daran valores de Dice distintos.
- Datos de entrenamiento incompletos: no se detallan los datos de los modelos de traquea y no se distribuyen registros ni configuracion de entrenamiento del nnU-Net renal.
- Riesgo de generalizacion limitada: el modelo de pulmon se entrena con 650 imagenes de NIH ChestX-ray14, lo que puede reducir su robustez ante equipos, protocolos o poblaciones distintas.
- Modelos de tubo y carina no distribuidos: el flujo ETT depende de modelos que no se incluyen en este repositorio, por lo que no es reproducible de extremo a extremo solo con estos pesos.
- Sin capacidades de lenguaje: no procesa texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- Integridad dependiente de la herramienta: la verificacion sha256 solo se aplica si se descarga mediante `kg assets fetch`; descargas manuales no se validan.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sm-ai-team/simplemind-weights
- CheXmask Database (PhysioNet): https://doi.org/10.13026/3705-zg36
- ChestX-ray8 (Wang et al., CVPR 2017): referencia bibliografica citada en la model card, sin URL directa en la informacion disponible
- KiTS23 Challenge: doi:10.5281/zenodo.7840134, https://kits-challenge.org, https://github.com/neheller/kits23
- Script de reconstruccion del conjunto de pulmon: `data_manifests/examples/build_cxr_tutorial_sets.py` (manifiesto `cxr_lungs_nih_1000`), dentro del proyecto SimpleMind; no se proporciona URL directa
- Fichero de integridad de pesos: `plans_dir/kg/WEIGHTS.yaml`, dentro del proyecto SimpleMind; no se proporciona URL directa
