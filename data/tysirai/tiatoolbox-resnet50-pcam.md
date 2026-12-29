# tysirai/TIAToolbox-ResNet50-PCam

## Resumen

TIAToolbox-ResNet50-PCam es un modelo de clasificacion binaria de imagenes histopatologicas publicado por TysirAI como reconstruccion ("rebuild") de los pesos preentrenados de TIAToolbox. Se trata de una ResNet-50 entrenada para detectar tejido metastasico en parches de PatchCamelyon (PCam) de secciones de ganglio linfatico, con entradas de 96 x 96 pixeles a 1.0 mpp. La salida son dos clases: `no_tumor` y `tumor`.

El modelo se distribuye a traves del ecosistema TysirAI (libreria `tysirai`, version 0.1.8 o superior para el formato v3) y expone una interfaz tipada con entradas `images` y salidas `cls:logits`, `cls:probs` y `cls:label`. El repositorio no contiene copia de los pesos originales: la primera carga descarga el archivo original desde Hugging Face (TIACentre/TIAToolbox_pretrained_weights, commit eb2f3115) y construye un `model.safetensors` con el mismo SHA-256.

Su relevancia es practica para desarrolladores que quieren reproducir el pipeline de inferencia de TIAToolbox con una interfaz moderna y verificable, con fidelidad documentada frente al pipeline original (diferencia de probabilidades de 0.0e+00 en el conjunto de fidelidad). Es un modelo de investigacion: el propio autor advierte que no sirve para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN residual), clasificacion binaria de imagenes |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 96 x 96 RGB a 1.0 mpp) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | CC0-1.0 para pesos y datos; Apache-2.0 para el codigo |
| Formato de pesos | `model.safetensors` (generado al cargar desde el `.pth` original) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 entrenada por TIAToolbox para la tarea PCam de deteccion de metastasis en parches de ganglio linfatico (Veeling et al., 2018). La entrada es un parche RGB de 96 x 96 pixeles a 1.0 mpp; el preprocesado predefinido de TIAToolbox escala los valorres a [0, 1] con `ToTensor` sin normalizacion. Los parches de otro tamano se redimensionan (bilineal) y se recortan al centro a 96 x 96. La salida son logits y probabilidades para dos clases en el orden de TIAToolbox y de `histo/pcam`: `no_tumor` (indice 0) y `tumor` (indice 1).

El entrenamiento se realizo sobre el conjunto `tysirai/PatchCamelyon-Cls@v1` (split de train). No se documentan en la informacion disponible el numero de tokens o imagenes, la composicion detallada del dataset, ni si se emplearon tecnicas de ajuste como RLHF o DPO (no aplicables a un clasificador de vision). La innovacion tecnica relevante en este repositorio es la reconstruccion reproducible: el modelo se reconstruye a partir de los pesos originales de TIACentre con verificacion de SHA-256 y un conjunto de fidelidad que compara `cls:logits` (atol 0.0001, rtol 0) y `cls:probs` (atol 1e-05, rtol 0) frente al pipeline original.

## Capacidades

- Clasificacion binaria de imagenes histopatologicas de ganglio linfatico (`no_tumor` / `tumor`).
- Inferencia por lotes: las salidas `cls:logits` y `cls:probs` tienen forma `Tensor(B, C)`.
- Salida de etiqueta entera (`cls:label`, `Tensor(B) int64`) ademas de logits y probabilidades.
- Preprocesado integrado: escalado a [0, 1] sin normalizacion y redimensionado con recorte central a 96 x 96 para entradas de otro tamano.
- No soporta tool calling, agents, razonamiento multi-paso, texto, audio ni vision general fuera del dominio histopatologico.
- No dispone de capacidades multilingues (modelo exclusivamente visual).

## Casos de uso

- Reproduccion de pipelines TIAToolbox en produccion: permite cargar el mismo ResNet-50 de PCam con la libreria `tysirai` y obtener logits y probabilidades equivalentes al pipeline original, verificable mediante el conjunto de fidelidad.
- Analisis de parches de ganglio linfatico en investigacion traslacional: clasificar parches de 96 x 96 a 1.0 mpp en estudios de deteccion de metastasis, como paso previo a un pipeline de patologia digital.
- Validacion de infraestructura de inferencia: util como modelo de referencia para medir latencia y throughput en CPU o GPU antes de desplegar modelos de patologia mayores.
- Filtrado previo de conjunto de datos: separar parches candidatos con `tumor` frente a `no_tumor` antes de revisiones manuales, siempre con supervision humana y sin uso diagnostico.
- Docencia y experimentacion en clasificacion de patologia computacional: el modelo y su ejemplo de carga (`histo/lymph-node.png`) sirven para demostrar el flujo completo de inferencia y sus limitaciones, incluido el error documentado en el ejemplo.
- Integracion en pipelines de investigacion con trazabilidad de pesos: el repositorio no almacena copias de los pesos y verifica SHA-256 del `model.safetensors`, lo que facilita auditorias de procedencia en proyectos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor documenta unicamente un conjunto de fidelidad frente al pipeline original de TIAToolbox, con las siguientes tolerancias:

| Salida | atol | rtol |
|---|---|---|
| `cls:logits` | 0.0001 | 0 |
| `cls:probs` | 1e-05 | 0 |

Tambien se publica un ejemplo de inferencia en CPU (tysirai 0.1.8, 2026-12-29) con el parche `histo/lymph-node.png`: `cls:logits [[2.1655, -2.0863]]`, `cls:probs [[0.9860, 0.0140]]`, `cls:label [0]` (`no_tumor`). El propio autor indica que esta salida es incorrecta para esa imagen (se trata de una metastasis de ganglio linfatico) y que una sola imagen no mide un modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el tamano del repositorio es de 0.1 GB y la arquitectura es ResNet-50, que en precision completa suele situarse en el rango de unos cientos de MB de memoria, aunque no se proporcionan medidas verificadas.
- GPU recomendadas: no se indican en la informacion disponible; por tratarse de una CNN de 96 x 96, cualquier GPU moderna con CUDA es sobradamente suficiente.
- Cabe en GPU de consumo: si, en principio cualquier GPU de consumo con memoria suficiente para un modelo de este tamano (modelo confirmado en CPU en el ejemplo del autor).
- Opciones de despliegue: libreria `tysirai` (ejemplo oficial con `tysirai.load("hf://tysirai/TIAToolbox-ResNet50-PCam@v3")`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput estimados: no disponibles; el ejemplo se ejecuto en CPU con `tysirai 0.1.8`, sin cifras publicadas.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada. Como referencia contextual, el modelo original del que deriva es el oficial de TIACentre (TIAToolbox_pretrained_weights, `resnet50-pcam.pth`), con los mismos pesos y licencia heredada del conjunto de entrenamiento. Cualquier comparacion adicional con otros clasificadores de PCam no esta disponible en la informacion.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: el autor indica explicitamente "not for diagnosis" (no apto para diagnostico).
- La salida del ejemplo publico es incorrecta para la imagen mostrada (clasifica como `no_tumor` una metastasis de ganglio linfatico): una inferencia aislada no valida el modelo y se recomienda evaluar con conjuntos de validacion.
- Riesgo de alucinacion/clasificacion erronea inherente a un clasificador binario entrenado en un dominio acotado (parches de 96 x 96 a 1.0 mpp); no debe generalizarse a otras resoluciones, organos o tareas.
- Dependencia de versiones: v3 requiere una release de TysirAI posterior a v0.1.6; versiones anteriores cargan v2 (con copia local de los pesos).
- La primera carga necesita acceso a Hugging Face para descargar los pesos originales de TIACentre; sin red, la carga falla.
- Restricciones de licencia: codigo bajo Apache-2.0, pesos y datos bajo CC0-1.0 segun el repositorio; TIAToolbox indica que los pesos originales heredan la licencia de su conjunto de entrenamiento, por lo que conviene verificar esa cadena de licencias antes de un uso comercial.
- El modelo no procesa texto ni admite idiomas; las entradas fuera del dominio histopatologico produciran salidas sin significado clinico.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/TIAToolbox-ResNet50-PCam
- Paper: Pocock et al., TIAToolbox as an end-to-end library for advanced tissue image analytics, Communications Medicine, 2022 (enlace directo no disponible)
- Codigo original: https://github.com/TissueImageAnalytics/tiatoolbox
- Pesos originales: https://huggingface.co/TIACentre/TIAToolbox_pretrained_weights/resolve/eb2f3115704b53c8d96de18963d93d5bfc9545e6/resnet50-pcam.pth
- Licencias de pesos de TIAToolbox: https://tia-toolbox.readthedocs.io/en/latest/pretrained.html
- Ejemplo de imagen: https://github.com/tysirai/examples/blob/samples-v1/samples/histo/lymph-node.png
- Datos de ejemplo y licencia: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
