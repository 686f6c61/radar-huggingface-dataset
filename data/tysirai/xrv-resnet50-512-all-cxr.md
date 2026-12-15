# tysirai/XRV-ResNet50-512-All-CXR

## Resumen

XRV-ResNet50-512-All-CXR v2 es un modelo de clasificacion multilabel de radiografias de torax (CXR) publicado por TysirAI como "rebuild" del modelo ResNet-50 de TorchXRayVision entrenado a 512x512 sobre cinco conjuntos de datos clinicos. El modelo recibe una imagen de radiografia de torax y devuelve, para cada una de las K patologias del esquema, un vector de probabilidades (`multilabel:probs`) y los logits correspondientes (`multilabel:logits`).

No es un modelo generativo ni un LLM: es un backbone convolucional ResNet-50 adaptado a clasificacion medica multilabel, empaquetado en la libreria `tysirai` con una interfaz estandarizada de entrada (`images`) y salida (tensores B x K). Su relevancia radica en que reproduce fielmente los pesos de referencia de TorchXRayVision (con tolerancias de fidelidad documentadas de 1e-5 en probabilidades y 1e-4 en logits) y agrupa en un unico artefacto el entrenamiento multi-dataset (PadChest, NIH ChestX-ray14, RSNA Pneumonia, SIIM-ACR Pneumothorax y VinDr-CXR), lo que facilita su evaluacion y despliegue reproducible en pipelines de investigacion en imagen medica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-50 (clasificacion multilabel) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 512 x 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es modelo de lenguaje) |
| Licencia | Codigo: Apache-2.0; pesos: unknown; datos de entrenamiento: mixed |
| Formato de pesos | Pesos originales de TorchXRayVision en `.pt` (state dict); el repo de Hugging Face no publica los pesos (tamano 0.0 GB) |

## Arquitectura y entrenamiento

El modelo emplea una red convolucional ResNet-50 con cabeza de clasificacion multilabel, entrenada a resolucion 512 x 512. La salida es un tensor de forma (B, K) con logits y probabilidades por patologia, segun la interfaz declarada en la model card. No se especifica en la informacion disponible el numero exacto de clases K ni el esquema concreto de etiquetas.

El entrenamiento se realizo sobre cinco conjuntos de datos: PadChest, NIH ChestX-ray14, RSNA Pneumonia, SIIM-ACR Pneumothorax y VinDr-CXR, todos en su particion de train segun la model card. Un caveat importante documentado por el autor es que el script de entrenamiento de TorchXRayVision divide las imagenes de forma aleatoria por paciente y no respeta el split oficial de NIH, por lo que es probable que imagenes del test oficial de NIH esten presentes en los datos de entrenamiento. No se documentan en la informacion disponible detalles sobre funciones de perdida, aumento de datos, regimen de RLHF/DPO (no aplica) ni innovaciones tecnicas adicionales.

## Capacidades

- Clasificacion multilabel de radiografias de torax: devuelve probabilidades y logits simultaneos para K patologias.
- Interfaz estandarizada en la libreria `tysirai`: carga via `tysirai.load("hf://tysirai/XRV-ResNet50-512-All-CXR@v2")` y llamada `model(images=images)`.
- Salidas dobles (`multilabel:probs` y `multilabel:logits`) aptas para umbralizado, calibracion y post-procesado posterior.
- Entrada de imagen a 512 x 512, adecuada para radiografias de torax en formato CXR.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No se documentan capacidades de vision general, audio ni modo "thinking".

## Casos de uso

- Triaje automatizado de radiografias de torax: el modelo puede puntuar cada imagen con probabilidades por patologia y priorizar en la cola de lectura aquellas con mayor riesgo, gracias a su salida multilabel calibrable.
- Investigacion en imagen medica: sirve como baseline reproducible para comparar tecnicas de clasificacion CXR, ya que reproduce fielmente los pesos de TorchXRayVision con tolerancias de fidelidad documentadas.
- Deteccion de neumotorax y neumonia en pipelines de urgencias: el entrenamiento incluye SIIM-ACR Pneumothorax y RSNA Pneumonia, lo que lo hace adecuado para screening rapido en esos dominios concretos.
- Auditoria de modelos y estudios de generalizacion cruzada: al estar entrenado sobre cinco datasets heterogeneos (PadChest, NIH, RSNA, SIIM, VinDr), permite analizar el comportamiento cross-domain documentado en el paper de Cohen et al. (MIDL 2020).
- Pre-anotacion de datasets: las probabilidades por patologia pueden usarse para generar etiquetas preliminares que luego revisa un radiologo, reduciendo el coste de anotacion.
- Integracion en sistemas de soporte a la decision: la salida en logits y probabilidades permite aplicar umbrales por patologia ajustados al contexto clinico o combinarse con otros modelos en un ensamble.
- Validacion de pipelines de despliegue: la interfaz `tysirai` estandarizada facilita pruebas de integracion y comparacion con otros modelos rebuild del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta tolerancias de fidelidad frente a los pesos originales de TorchXRayVision:

| Salida | atol | rtol |
|---|---|---|
| `multilabel:probs` | 1e-05 | 0 |
| `multilabel:logits` | 0.0001 | 0 |

No se proporcionan metricas clinicas (AUROC, AUPRC, F1) por patologia ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un ResNet-50 a 512 x 512 se espera del orden de 1-3 GB en FP32 y menos en FP16, pero no hay dato confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. Un modelo ResNet-50 de este tamano es ejecutable en GPU consumer (por ejemplo, RTX 3060/4090) y en GPUs de datacenter (A100, H100), pero no hay recomendacion oficial en la model card.
- Cabe en GPU consumer: previsiblemente si, al tratarse de una ResNet-50, aunque no se documenta.
- Opciones de despliegue: la model card solo documenta la libreria `tysirai` (`tysirai.load(...)`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/XRV-ResNet50-512-All-CXR v2 | ResNet-50 multilabel | no disponible | Imagen 512 x 512 | Codigo Apache-2.0; pesos unknown | HF (pesos no publicados en el repo) |
| TorchXRayVision ResNet-50 (pc-nih-rsna-siim-vin-resnet50-test512-e400) | ResNet-50 multilabel | no disponible | Imagen 512 x 512 | Pesos unknown (consulta abierta mlmed/torchxrayvision#206) | GitHub releases de mlmed/torchxrayvision |
| TorchXRayVision DenseNet-121 | DenseNet-121 multilabel | no disponible | Imagen 512 x 512 | Pesos unknown | GitHub releases de mlmed/torchxrayvision |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. La principal diferencia del modelo de TysirAI es el empaquetado en la libreria `tysirai` con interfaz estandarizada y tolerancias de fidelidad documentadas frente a los pesos originales.

## Limitaciones y advertencias

- Licencia de pesos no declarada: TorchXRayVision no especifica la licencia de los pesos (consulta abierta en mlmed/torchxrayvision#206), lo que impide confirmar si el uso comercial esta permitido.
- Fuga de datos potencial: el script de entrenamiento de TorchXRayVision divide por paciente de forma aleatoria y no respeta el split oficial de NIH, por lo que imagenes del test oficial de NIH pueden estar en el entrenamiento; las metricas sobre ese split serian optimistas.
- Los pesos no se publican en el repositorio de Hugging Face (tamano 0.0 GB); el modelo se reconstruye a partir del archivo de los autores, cuyo SHA-256 registra la model card.
- Riesgo de alucinacion y falsos positivos/negativos inherente a cualquier clasificador CXR; no sustituye el diagnostico de un radiologo.
- Sesgos derivados de los datasets de entrenamiento (PadChest, NIH, RSNA, SIIM, VinDr), con posibles diferencias de prevalencia, equipos y poblaciones.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes.
- No se documentan umbrales recomendados por patologia ni calibracion, necesarios para uso clinico real.
- El numero de clases K y el esquema de etiquetas no se detallan en la informacion disponible, lo que dificulta su interpretacion directa sin consultar TorchXRayVision.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/XRV-ResNet50-512-All-CXR
- Paper TorchXRayVision (MIDL 2022): https://arxiv.org/abs/2111.00595
- Paper cross-domain generalization (MIDL 2020): https://arxiv.org/abs/2002.02497
- Codigo original: https://github.com/mlmed/torchxrayvision
- Pesos originales: https://github.com/mlmed/torchxrayvision/releases/download/v1/pc-nih-rsna-siim-vin-resnet50-test512-e400-state.pt
- Issue de licencia de pesos: https://github.com/mlmed/torchxrayvision/issues/206
- Datasets referenciados: PadChest, tysirai/NIH-ChestXray14-Cls, tysirai/VinDr-CXR-Cls, RSNA Pneumonia, SIIM-ACR Pneumothorax
