# tysirai/TIAToolbox-ResNet18-PCam

## Resumen

TIAToolbox-ResNet18-PCam es un modelo de clasificacion de imagenes histopatologicas publicado por el usuario tysirai bajo el formato de "modelo alojado" de la plataforma TysirAI. Se trata de una red ResNet-18 entrenada con la libreria TIAToolbox (Tissue Image Analytics) para detectar tejido metastasico en parches de ganglios linfaticos del conjunto de datos PatchCamelyon (PCam), una tarea de clasificacion binaria (no tumor / tumor) presentada como clasificacion multiclase.

El modelo tiene 11.187.138 parametros y procesa parches RGB de 96 x 96 pixeles a 1.0 mpp (micrones por pixel). Su relevancia es practica: permite reproducir el pipeline de inferencia de TIAToolbox dentro del ecosistema TysirAI con una fidelidad numerica practicamente identica (diferencias de 0.0e+00 en el conjunto de fidelidad), lo que facilita integrar analisis de imagen de tejidos en flujos de trabajo de investigacion en patologia computacional.

No es un modelo de lenguaje ni un modelo generativo: es un clasificador de vision especializado en un dominio medico concreto, con pesos derivados de los pesos preentrenados oficiales de TIACentre y licencia CC0-1.0 para los pesos y Apache-2.0 para el codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (red neuronal convolucional residual) |
| Parametros totales | 11.187.138 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de 96 x 96 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | pesos: CC0-1.0; codigo: Apache-2.0; datos de entrenamiento: CC0-1.0 |
| Formato de pesos | safetensors (repo en Hugging Face); pesos originales en .pth (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-18 estandar, una red convolucional residual de 18 capas con conexiones de salto, disenada originalmente para clasificacion de imagenes. El modelo fue entrenado por TIAToolbox sobre la particion de entrenamiento de PatchCamelyon, un conjunto de parches de 96 x 96 pixeles extraidos de secciones de ganglios linfaticos con anotaciones de metastasis (Veeling et al., 2018). La tarea es de clasificacion multiclase en la interfaz del modelo, aunque las clases documentadas son dos: no tumor y tumor, en el orden de TIAToolbox y de histo/pcam.

El preprocesamiento es el predefinido por TIAToolbox: el parche RGB se escala a [0, 1] con ToTensor y sin normalizacion; los parches de otro tamano se redimensionan de forma bilineal y se recortan al centro a 96 x 96. Los pesos provienen de TIACentre/TIAToolbox_pretrained_weights (commit eb2f3115), y TIAToolbox indica que los pesos siguen la licencia de sus datos de entrenamiento. No se documentan detalles sobre el numero de epocas, la funcion de perdida, aumentos de datos ni tecnicas de regularizacion empleadas.

## Capacidades

- Clasificacion binaria/multiclase de parches histopatologicos en dos categorias: no tumor y tumor.
- Inferencia por lotes: la interfaz acepta un tensor de imagenes `images` y devuelve `cls:logits` (Tensor(B, C)), `cls:probs` (opcional) y `cls:label` (opcional, int64).
- Reproduccion fiel del pipeline original de TIAToolbox: las probabilidades coinciden con el pipeline original dentro de 0.0e+00 en el conjunto de fidelidad.
- Preprocesamiento integrado para parches de distinto tamano (redimensionado bilineal y recorte central a 96 x 96).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes, capacidades multilingues ni modos de pensamiento: es exclusivamente un clasificador de vision.

## Casos de uso

- Investigacion en patologia computacional: clasificacion automatica de parches de ganglios linfaticos para detectar metastasis en estudios de validacion de algoritmos, aprovechando la fidelidad del pipeline respecto a TIAToolbox.
- Reproducibilidad de experimentos: integracion en cuadernos y scripts que necesiten replicar resultados de TIAToolbox dentro del entorno TysirAI sin depender de la instalacion original.
- Analisis de imagenes de biopsias: procesamiento por lotes de parches extraidos de secciones histologicas para generar mapas de probabilidad de tumor a nivel de parche.
- Docencia y formacion: ejemplo practico de clasificacion de imagenes medicas con una CNN residual de tamano moderado (11,2 M de parametros) y pesos de dominio publico.
- Construccion de pipelines de analisis de tejidos: uso como componente de clasificacion en cadenas mas amplias de procesamiento de imagen (segmentacion, extraccion de parches, agregacion de resultados).
- Prototipado de sistemas de apoyo a la investigacion: generacion de etiquetas preliminares sobre conjuntos de parches para tareas de curacion o analisis exploratorio, siempre en contexto de investigacion y no de diagnostico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la fidelidad frente al pipeline original de TIAToolbox en el conjunto `fidelity`:

| Salida | atol | rtol |
|---|---|---|
| `cls:logits` | 0.0001 | 0 |
| `cls:probs` | 1e-05 | 0 |

No se proporcionan valores de exactitud, AUC, F1 ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 11,2 M de parametros, los pesos en precision completa ocupan aproximadamente 45 MB (float32) o 22 MB (float16), mas el coste de activaciones para lotes de parches de 96 x 96.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; funciona en GPU de consumo como GTX 1050, RTX 3050, RTX 4090, y tambien en GPU de datacenter (A100, H100) aunque estas estan sobredimensionadas para el modelo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna e incluso en CPU para lotes pequenos.
- Opciones de despliegue: la interfaz documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/TIAToolbox-ResNet18-PCam@v1")`); los pesos originales en .pth pueden cargarse con PyTorch o TIAToolbox. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el modelo es una ResNet-18 de 11,2 M de parametros entrenada sobre PatchCamelyon; otros clasificadores de PCam habituales en la literatura emplean arquitecturas como ResNet-50 o variantes mas profundas, pero no se aportan cifras para comparar.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| TIAToolbox-ResNet18-PCam | 11.187.138 | imagen 96 x 96 px | CC0-1.0 (pesos) | Hugging Face (tysirai) |
| Alternativas PCam | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente "Research use only; not for diagnosis". No debe emplearse para diagnostico clinico.
- Dominio muy restringido: solo clasifica parches de ganglios linfaticos a 1.0 mpp y 96 x 96 px; el rendimiento fuera de ese dominio (otros tejidos, otras resoluciones, otras modalidades) no esta documentado.
- Sin datos de rendimiento: no se publican metricas de exactitud, sensibilidad ni especificidad, por lo que no es posible evaluar su calidad predictiva a partir de la informacion disponible.
- Preprocesamiento especifico: requiere el escalado a [0, 1] sin normalizacion de TIAToolbox; usar otra normalizacion puede degradar los resultados.
- Sesgos conocidos: no disponibles; el conjunto PatchCamelyon puede reflejar sesgos de los centros y protocolos de adquisicion de las imagenes originales.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion, sin tasas documentadas.
- Licencia: pesos y datos bajo CC0-1.0 y codigo bajo Apache-2.0, lo que permite uso comercial segun la licencia, pero la advertencia de "research use only" limita el uso clinico o diagnostico.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/TIAToolbox-ResNet18-PCam
- Paper de TIAToolbox: Pocock et al., TIAToolbox as an end-to-end library for advanced tissue image analytics, Communications Medicine, 2022
- Codigo original: https://github.com/TissueImageAnalytics/tiatoolbox
- Pesos originales: https://huggingface.co/TIACentre/TIAToolbox_pretrained_weights/resolve/eb2f3115704b53c8d96de18963d93d5bfc9545e6/resnet18-pcam.pth
- Documentacion de pesos preentrenados de TIAToolbox: https://tia-toolbox.readthedocs.io/en/latest/pretrained.html
- Conjunto de datos PatchCamelyon: Veeling et al., 2018 (referenciado en la model card)
