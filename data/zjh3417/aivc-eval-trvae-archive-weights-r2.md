# zjh3417/aivc-eval-trvae-archive-weights-r2

## Resumen

El repositorio `zjh3417/aivc-eval-trvae-archive-weights-r2` no contiene un modelo de lenguaje, sino un archivo de pesos ajustados (*fitted weights*) de trVAE, un autoencoder variacional condicional (conditional variational autoencoder, cVAE) orientado a la generacion de datos de expresion genica de celula unica fuera de distribucion. Los pesos corresponden a tres estudios biologicos concretos (Adamson 2016, Dixit 2016 y Norman 2019) y se publican como parte del proyecto AIVC-Eval para reproduccion academica no comercial.

El modelo subyacente, trVAE, fue descrito por Lotfollahi, Naghipourfar, Theis y Wolf (2020) en *Bioinformatics*, con una implementacion original en el repositorio `theislab/trvae` bajo licencia MIT. La contribucion de este repositorio es el ajuste de esos modelos a tres conjuntos de datos de perturbacion genetica de celula unica, empaquetados como ficheros HDF5 (`trvae.h5`) de aproximadamente 5 MB cada uno.

Es relevante para investigadores que trabajan en biologia computacional y evaluacion de modelos generativos sobre datos de scRNA-seq, no para casos de uso de procesamiento de lenguaje natural. El repositorio no incluye model card con especificaciones de arquitectura, hiperparametros ni resultados de evaluacion mas alla de las referencias y los hashes de integridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | trVAE (autoencoder variacional condicional, cVAE) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (datos de expresion genica) |
| Licencia | other (CC BY-NC 4.0 para la contribucion del proyecto; derechos upstream vigentes) |
| Formato de pesos | HDF5 (`.h5`) |

## Arquitectura y entrenamiento

trVAE es un autoencoder variacional condicional disenado para generar perfiles de expresion genica bajo condiciones experimentales no observadas en el entrenamiento (out-of-distribution generation). La arquitectura combina un encoder y un decoder con una capa de maxima media por dominio (MMD, maximum mean discrepancy) que alinea las distribuciones latentes entre condiciones, lo que permite la transferencia entre lotes y perturbaciones.

Los pesos de este repositorio se han ajustado a tres estudios de perturbacion genetica de celula unica: Adamson et al. (2016), Dixit et al. (2016) y Norman et al. (2019). No se especifican en la model card el numero de celulas, el numero de genes, los hiperparametros de entrenamiento ni el regimen de validacion. El repositorio contiene exclusivamente los pesos ajustados, no las mediciones originales, que quedan sujetas a los terminos de sus fuentes upstream.

## Capacidades

- Generacion de perfiles de expresion genica condicionados a una perturbacion o condicion experimental.
- Transferencia entre lotes y condiciones (batch correction) mediante alineamiento MMD en el espacio latente.
- Generacion out-of-distribution de expresiones no observadas durante el entrenamiento.
- Representacion latente de celulas para analisis downstream (clustering, visualizacion, interpolacion).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues ni de procesamiento de texto.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Reproduccion academica de resultados: cargar los pesos `trvae.h5` y regenerar las predicciones del benchmark AIVC-Eval sobre Adamson, Dixit o Norman para verificar publicaciones.
- Prediccion de respuestas a perturbaciones geneticas no ensayadas: usar el decoder condicionado para estimar el perfil de expresion de una combinacion de genes knockout no presente en los datos de entrenamiento.
- Correccion de efectos de lote en scRNA-seq: aplicar el espacio latente alineado por MMD para integrar muestras de distintos experimentos antes de un analisis de expresion diferencial.
- Aumento de datos para entrenamiento de clasificadores: generar celulas sinteticas bajo condiciones subrepresentadas para equilibrar conjuntos de datos pequenos.
- Analisis de trayectorias celulares: interpolar en el espacio latente entre condiciones para estudiar transiciones de estado celular.
- Evaluacion comparativa de modelos generativos: usar los tres checkpoints como linea base fija (con hashes SHA-256 verificables) en estudios que comparen cVAE con otros metodos de generacion de scRNA-seq.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los ficheros pesan entre 5,3 y 5,7 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA o incluso CPU; no requiere aceleradores de datacenter.
- Cabe en GPU consumer: si, sin restricciones practicas de memoria.
- Opciones de despliegue: carga directa con el codigo de `theislab/trvae` (TensorFlow/Keras) y lectura de los ficheros HDF5; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trVAE (este repo) | cVAE para scRNA-seq | no disponible | no aplica | other (CC BY-NC 4.0 parcial) | Hugging Face, pesos HDF5 |
| scVI | VAE para scRNA-seq | no disponible | no aplica | MIT | GitHub, PyPI |
| scGen | VAE con transferencia | no disponible | no aplica | MIT | GitHub |
| CPA (Compositional Perturbation Autoencoder) | autoencoder para perturbaciones | no disponible | no aplica | no disponible | GitHub |

## Limitaciones y advertencias

- Licencia restrictiva: CC BY-NC 4.0 limita el uso a fines no comerciales; los derechos de las fuentes upstream (Adamson, Dixit, Norman) siguen vigentes y pueden imponer condiciones adicionales.
- Ambito estrictamente biologico: no es un modelo de lenguaje y no debe emplearse para tareas de NLP.
- Sesgo de dominio: los pesos estan ajustados a tres estudios concretos; su generalizacion a otros tejidos, especies o plataformas de secuenciacion no esta validada.
- Riesgo de alucinacion biologica: como modelo generativo, puede producir perfiles de expresion plausibles pero no reales; requiere validacion experimental.
- Ausencia de documentacion: la model card no detalla hiperparametros, metricas ni regimen de entrenamiento, lo que dificulta la auditoria.
- Repositorio vacio en cuanto a descargas y likes: no hay evidencia de uso o validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-01): inconsistencia temporal que conviene verificar antes de confiar en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/zjh3417/aivc-eval-trvae-archive-weights-r2
- Fuentes del dataset AIVC-Eval: https://huggingface.co/datasets/zjh3417/aivc-eval-dataset-sources
- Paper trVAE: https://doi.org/10.1093/bioinformatics/btaa800
- Implementacion original: https://github.com/theislab/trvae
- Estudio Adamson et al. (2016): https://doi.org/10.1016/j.cell.2016.11.048
- Estudio Dixit et al. (2016): https://doi.org/10.1016/j.cell.2016.11.038
- Estudio Norman et al. (2019): https://doi.org/10.1126/science.aax4438
