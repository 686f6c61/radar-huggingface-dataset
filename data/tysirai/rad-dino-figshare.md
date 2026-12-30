# tysirai/RAD-DINO-Figshare

## Resumen
RAD-DINO-Figshare v3 es un clasificador multiclase de imagenes medicas publicado por TysirAI (usuario tysirai) en Hugging Face. No es un modelo entrenado desde cero: combina el codificador visual RAD-DINO de Microsoft (Perez-Garcia et al., Nature Machine Intelligence, 2025) con una cabeza lineal de regresion logistica ajustada sobre caracteristicas congeladas del codificador. La tarea concreta es clasificar imagenes de resonancia magnetica cerebral en tres tipos de tumor: meningioma, glioma y tumor pituitario.

El modelo se enmarca en el ecosistema TysirAI, una libreria de despliegue que empaqueta recetas de reconstruccion sobre pesos de terceros. El repositorio pesa 0,3 GB y no contiene copia de los pesos originales: en la primera carga descarga model.safetensors desde microsoft/rad-dino y reconstruye el modelo, guardando en head.safetensors solo los tensores propios de la cabeza. Los pesos del codificador son MIT y el codigo Apache-2.0 segun la model card.

Su relevancia es practica: demuestra un flujo reproducible de adaptacion por probing lineal sobre un encoder medico preentrenado con datos de radiologia (MIMIC-CXR, CheXpert, NIH-ChestXray14, PadChest, BRAX) y lo aplica a una tarea de neuroimagen con un rendimiento reportado de balanced accuracy 0,900 en el fold 1. Es un modelo de investigacion, no apto para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagenes RAD-DINO congelado (Vision Transformer) mas cabeza lineal de regresion logistica multiclase (3 clases) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y la model card no lo indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; no hay contexto textual) |
| Tipos de cuantizacion | No disponible (la model card no documenta cuantizacion; pesos en safetensors) |
| Idiomas soportados | No disponibles (no hay componente linguistico) |
| Licencia | MIT para pesos; Apache-2.0 para codigo; datos de entrenamiento CC-BY-4.0 (Figshare) y mixtos para el preentrenamiento |
| Formato de pesos | safetensors (model.safetensors descargado de microsoft/rad-dino y head.safetensors con los tensores de la cabeza) |
| Tarea | image-classification (clasificacion multiclase de imagenes medicas) |
| Clases | 3: meningioma, glioma, tumor pituitario |
| Interfaz | Entrada `images` (image); salidas `cls:logits` (Tensor(B,C)), `cls:probs` y `cls:label` |
| Libreria | tysirAI (version posterior a v0.1.6) |
| Tolerancias de fidelidad | `cls:probs` atol 0,0001 rtol 0; `cls:logits` atol 0,001 rtol 0; `cls:label` atol 0 rtol 0 |

## Arquitectura y entrenamiento
La arquitectura es un clasificador de dos etapas. La primera etapa es el codificador RAD-DINO de Microsoft, un Vision Transformer entrenado con datos de radiologia (MIMIC-CXR, CheXpert, NIH-ChestXray14, PadChest y BRAX, segun la model card) que se desarrolla en el articulo "Exploring scalable medical image encoders beyond text supervision". Sus pesos se cargan sin modificacion desde el repositorio original y permanecen congelados durante el ajuste.

La segunda etapa es una regresion logistica de scikit-learn sobre caracteristicas estandarizadas (la estandarizacion se pliega en la cabeza), con C = 0,01 seleccionado por balanced accuracy sobre una retencion del 10 % de las filas agrupadas por paciente (269 filas). El ajuste se realizo sobre 2.522 filas de los folds 2 a 5 del dataset tysirai/Figshare-Brain-Tumor-Cls@v1 y se evalua en el fold 1 bajo el protocolo brain/figshare@v1. El ajuste uso una GPU NVIDIA L4, CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16, con seed 0 y max_iter 1000. La receta exacta (probe/1) es la ruta src/tysirai/packs/brain/recipes/rad-dino-figshare-v1.yaml del repositorio tysirai/tysirai. La model card indica que el ajuste no registro un commit que contenga su codigo.

Las versiones se documentan: v2 deja de incluir los pesos del codificador y descarga el fichero original de Microsoft (mismo SHA-256), manteniendo en head.safetensors solo los tensores propios; v3 corrige una nota sobre el intervalo del score sin cambiar el modelo. Se reporta un conjunto de fidelidad con tolerancias numéricas para logits, probabilidades y etiqueta.

## Capacidades
- Clasificacion multiclase de imagenes de resonancia magnetica cerebral en tres categorias: meningioma, glioma y tumor pituitario.
- Salida de logits por clase, probabilidades (opcional) y etiqueta predicha en formato int64.
- Extraccion de caracteristicas del codificador RAD-DINO, que puede servir para otras tareas de vision medica mediante nuevas cabezas lineales.
- Inferencia por lotes: la interfaz acepta un tensor (B, 3, H, W) y devuelve salidas con dimension de lote.
- No incluye generacion de texto, razonamiento conversacional, tool calling, agentes ni capacidades multilingues.
- No es un modelo multimodal en sentido amplio: no admite entradas de texto o audio; la entrada es exclusivamente imagen.
- Reconstruccion determinista: los pesos se descargan del repositorio original y se verifican por SHA-256, con un conjunto de fidelidad documentado.

## Casos de uso
- Investigacion en clasificacion de tumores cerebrales: usar el modelo para obtener etiquetas de referencia en estudios retrospectivos y comparar con otros clasificadores sobre el mismo protocolo brain/figshare@v1.
- Prototipado de herramientas de investigacion clinica: integrar la salida `cls:probs` en un panel de analisis para explorar la distribucion de probabilidades entre las tres clases en cohortes academicas.
- Extraccion de caracteristicas para transferencia: congelar el codificador y reentrenar cabezas lineales para nuevas tareas de neuroimagen o radiologia, aprovechando el preentrenamiento de RAD-DINO con datasets de rayos X.
- Conjuntos de datos y curacion de datos: emplear el modelo como etiquetador debil para filtrar o anotar imagenes en pipelines de investigacion con revision humana posterior.
- Evaluacion de robustez: usar el conjunto de fidelidad y la reconstruccion por descarga de pesos para reproducir resultados y medir derivas numericas entre entornos.
- Docencia y formacion en IA medica: demostrar el flujo completo de un modelo de probing sobre un encoder de imagenes medicas, desde la receta hasta la inferencia.
- Integracion en la libreria TysirAI: servir como ejemplo de paquete `rebuild` con interfaz estandarizada (`images` como entrada; `cls:logits`, `cls:probs`, `cls:label` como salidas) en aplicaciones que usen versión posterior a v0.1.6.

## Benchmarks y rendimiento
Los datos reportados en la model card corresponden a metricas de clasificacion sobre el fold 1 del protocolo brain/figshare@v1, no a benchmarks generales tipo MMLU o HumanEval:

| Metrica | Valor | Intervalo |
|---|---|---|
| Balanced accuracy | 0,900 | 0,874 a 0,925 (remuestreando cortes; el intervalo por paciente es mas ancho) |
| Accuracy | 0,897 | no disponible |
| Macro F1 | 0,884 | no disponible |
| Balanced accuracy en la retencion de seleccion de C | 0,9049 | no disponible (269 filas, 10 %, agrupadas por paciente) |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones directas con otros clasificadores.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma precisa, porque el recuento de parametros no esta verificado. El repositorio ocupa 0,3 GB y no almacena los pesos originales; el codificador RAD-DINO se descarga aparte, por lo que el espacio en disco y memoria debe contemplar ese fichero adicional.
- El ajuste de la cabeza lineal se realizo con una GPU NVIDIA L4, CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16, en lotes de 32.
- GPUs recomendadas: la model card solo documenta la NVIDIA L4 para el ajuste; no se especifican requisitos de GPU para inferencia.
- Inferencia en GPU de consumo: no confirmado en la informacion disponible; depende del tamano del codificador RAD-DINO descargado.
- Despliegue: la via documentada es la libreria `tysirai` con `tysirai.load("hf://tysirai/RAD-DINO-Figshare@v3")`; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (el modelo no es de lenguaje).
- Latencia y throughput: no disponibles; no hay mediciones publicadas en la model card.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/RAD-DINO-Figshare v3 | Clasificacion multiclase de RM cerebral (3 clases) | No disponible | No disponible (vision) | Balanced accuracy 0,900 en fold 1 | MIT (pesos), Apache-2.0 (codigo) | Hugging Face |
| microsoft/rad-dino | Codificador de imagenes radiologicas | No disponible | No disponible (vision) | No disponible en esta ficha | MIT (segun la model card del repo origen, no verificado aqui) | Hugging Face |
| tysirai/RAD-DINO@v2 | Codificador base usado por este modelo | No disponible | No disponible (vision) | No disponible | MIT | Hugging Face |

No se dispone en la informacion proporcionada de otros clasificadores de tumores cerebrales directamente comparables sobre el mismo protocolo.

## Limitaciones y advertencias
- Uso exclusivamente de investigacion: la model card indica explicitamente "Research use only; not for diagnosis". El ejemplo de la propia documentacion recuerda que el modelo no emite diagnosticos.
- El intervalo de confianza del 0,900 se calcula remuestreando cortes individuales; un intervalo apropiado a nivel de paciente seria mas ancho, por lo que la precision real puede ser inferior a la sugerida.
- La cabeza se entrena con 2.522 filas de cuatro folds de un unico conjunto (Figshare-Brain-Tumor-Cls); no se documenta validacion en cohortes externas.
- El codificador se entrena con datos de radiologia de torax (MIMIC-CXR, CheXpert, NIH-ChestXray14, PadChest, BRAX) y se aplica a neuroimagen; la transferencia no esta validada fuera del dataset Figshare.
- Codificador congelado: no hay ajuste fino sobre las representaciones, lo que limita el techo de rendimiento frente a un fine-tuning completo.
- Riesgo de alucinacion en sentido literal no aplica (no genera texto), pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.
- Sesgos: no se documentan analisis de sesgo por edad, sexo, etnia ni centro hospitalario.
- Reproducibilidad: la model card señala que el ajuste no registro un commit con su codigo; la receta se referencia por ruta y por el bloque JSON incluido.
- Compatibilidad de versiones: requiere una version de TysirAI posterior a v0.1.6; las versiones anteriores cargan v1.
- Restricciones de licencia: los pesos son MIT y el codigo Apache-2.0, pero los datos de entrenamiento son mixtos (CC-BY-4.0 para Figshare) y el uso de los datasets preentrenados de terceros (MIMIC-CXR, CheXpert, PadChest) puede tener condiciones adicionales no recogidas en la licencia del peso.
- Carga inicial: la primera ejecucion descarga pesos desde Hugging Face; entornos sin acceso a la red o con proxies restrictivos fallaran al cargar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/tysirai/RAD-DINO-Figshare
- Codificador original RAD-DINO: https://huggingface.co/microsoft/rad-dino
- Pesos originales del codificador: https://huggingface.co/microsoft/rad-dino/resolve/110cbc18d5133582e320b43d53bf5c44e410c936/model.safetensors
- Articulo: Perez-Garcia et al., "Exploring scalable medical image encoders beyond text supervision", Nature Machine Intelligence, 2025, doi:10.1038/s42256-024-00965-w
- Receta de ajuste: https://github.com/tysirai/tysirai/blob/b1effe72e024a8211349f61881dcacf72b76d93d/src/tysirai/packs/brain/recipes/rad-dino-figshare-v1.yaml
- Ejemplo de uso (imagen y licencia): https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Imagen de ejemplo: https://raw.githubusercontent.com/tysirai/examples/samples-v1/samples/brain/meningioma.jpg
- Dataset de ajuste: tysirai/Figshare-Brain-Tumor-Cls@v1 (disponible en Hugging Face como tysirai/Figshare-Brain-Tumor-Cls)
