# zjh3417/aivc-eval-skin-pca-public-config-r2

## Resumen

`zjh3417/aivc-eval-skin-pca-public-config-r2` no es un modelo de lenguaje, sino un fichero de configuracion publicado en Hugging Face. En concreto, contiene los parametros del cabezal clasificador de vectores fijos empleado por la receta SCA-R4626 del benchmark AIVC-Eval, aplicada al dominio "Skin". El artefacto se limita a un unico fichero JSON (`skin-classifier-config-v1.json`, 636 bytes) que define las clases celulares ordenadas, la dimension de entrada y los argumentos del constructor del clasificador.

El autor del repositorio es el usuario `zjh3417`. La model card atribuye el diseno del clasificador a los autores de Geneformer y la distribucion del dataset Skin a los autores de CellFM, de modo que este repositorio actua como pieza de configuracion portable que debe combinarse con los vectores PCA fijos especificados por la receta. No incluye pesos, tokenizador ni codigo de inferencia.

Por su naturaleza, no dispone de arquitectura de red neuronal propia, parametros, contexto ni capacidades generativas. Su relevancia es acotada: sirve para reproducir de forma determinista la evaluacion del benchmark AIVC-Eval sobre datos de expresion celular, siempre que se disponga de los vectores PCA y del modelo base a los que hace referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de configuracion JSON, no es un modelo neuronal) |
| Parametros totales | no disponible (el fichero pesa 636 bytes; no contiene pesos) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | JSON (`skin-classifier-config-v1.json`); sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. El contenido es la configuracion proyectada de un cabezal clasificador de vectores fijos basado en el diseno de clasificacion de Geneformer, adaptado por los contribuidores de AIVC-Eval para la receta SCA-R4626. El JSON define las clases de tipo celular en orden, la dimension de entrada y los parametros del constructor del clasificador; debe emparejarse con los vectores PCA fijos que especifica la receta Skin.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset, ni procesos de RLHF o DPO. La model card unicamente cita la distribucion del dataset Skin de CellFM como origen de los datos empleados por la receta, remitiendo a los terminos upstream correspondientes tanto para el modelo como para los datos.

## Capacidades

- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- Define la configuracion de un clasificador de tipo celular sobre representaciones de vectores fijos (PCA) en el dominio Skin.
- Permite reconstruir de forma determinista el cabezal clasificador de la receta SCA-R4626 del benchmark AIVC-Eval.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Reproducibilidad de benchmarks: usar el JSON para instanciar exactamente el mismo clasificador que la receta SCA-R4626 y comparar resultados entre ejecuciones.
- Evaluacion de embeddings celulares: combinar la configuracion con los vectores PCA fijos de la receta Skin para clasificar tipos celulares a partir de representaciones de expresion genica.
- Integracion en pipelines de evaluacion: cargar el fichero como configuracion portable dentro de un harness de evaluacion que ya disponga del modelo base Geneformer y del dataset Skin.
- Auditoria de experimentos: verificar la integridad del artefacto mediante el SHA-256 documentado (`e5ecb82266d48aeef366656bdba8633f754132ecccaba10faf8e6a2db4d09b1b`) antes de incorporarlo a un experimento.
- Replicacion de resultados publicados: reconstruir el cabezal clasificador para validar cifras reportadas por AIVC-Eval en el dominio Skin.
- Control de versiones de configuracion: emplear el repositorio como referencia canonica de los parametros del clasificador (clases ordenadas, dimension de entrada, argumentos del constructor) en un entorno de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica al artefacto en si; depende del modelo base Geneformer y de los vectores PCA con los que se combine.
- GPU recomendadas: no disponible para este repositorio; el modelo base al que referencia es de escala reducida y no requiere GPU de datacenter, pero no se aportan cifras.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no hay pesos ni servidor de inferencia; el JSON se consume desde codigo Python del harness de evaluacion).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Este repositorio | Geneformer (modelo base) | CellFM (origen del dataset Skin) |
|---|---|---|---|
| Tipo de artefacto | Configuracion JSON de cabezal clasificador | Modelo de lenguaje sobre expresion genica | Modelo y distribucion de dataset celular |
| Parametros | No aplica (636 bytes) | No disponible en esta ficha | No disponible en esta ficha |
| Contexto | No aplica | No disponible en esta ficha | No disponible en esta ficha |
| Licencia | other | Segun terminos upstream | Segun terminos upstream |
| Disponibilidad | Hugging Face (0 descargas) | Hugging Face | Zenodo |

## Limitaciones y advertencias

- No es un modelo utilizable de forma autonoma: sin los vectores PCA fijos de la receta Skin y sin el modelo base Geneformer no produce ninguna salida.
- La licencia "other" exige revisar los terminos upstream de Geneformer y CellFM antes de cualquier uso, incluido el comercial.
- No se documentan sesgos, pero el dataset Skin de CellFM puede arrastrar sesgos de composicion biologica o de poblacion que no se detallan.
- Riesgo de alucinacion no aplica al no ser generativo; el riesgo real es de mala configuracion si el orden de clases o la dimension de entrada no coinciden con los vectores PCA.
- El repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria aparente; conviene verificar el SHA-256 antes de usarlo.
- No se especifican idiomas ni restricciones de contexto porque no aplican.
- La fecha de creacion indicada (2026-12-01) es posterior a la fecha actual de redaccion, lo que sugiere un posible error de metadatos en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zjh3417/aivc-eval-skin-pca-public-config-r2
- Geneformer (modelo base del diseno del clasificador): https://huggingface.co/ctheodoris/Geneformer
- CellFM (distribucion del dataset Skin): https://zenodo.org/records/15138665
