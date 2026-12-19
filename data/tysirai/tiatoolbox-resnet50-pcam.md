# tysirai/TIAToolbox-ResNet50-PCam

## Resumen

TIAToolbox-ResNet50-PCam es un modelo de clasificación de imágenes médicas publicado por el usuario tysirai en Hugging Face, que empaqueta los pesos ResNet-50 entrenados por TIAToolbox para detectar tejido metastásico en parches de ganglios linfáticos del conjunto PatchCamelyon. El modelo resuelve una tarea de clasificación binaria (no tumor / tumor) sobre parches histopatológicos RGB de 96 x 96 píxeles a 1.0 mpp, y se distribuye como un modelo alojado ("hosted") bajo la librería tysirai, con una interfaz declarada de entrada de imagen y salidas de logits, probabilidades y etiqueta.

Con 23.565.250 parámetros y un tamaño de repositorio de 0,1 GB, se trata de una CNN clásica de tamaño medio, no de un modelo de lenguaje. Su relevancia radica en que ofrece una reproducción verificada del pipeline original de TIAToolbox (fidelidad declarada de 0.0e+00 en el conjunto de fidelidad) con pesos y datos de entrenamiento bajo licencia CC0-1.0, lo que facilita su reutilización en investigación de patología computacional. Es un modelo de uso exclusivamente investigador, no apto para diagnóstico clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN) |
| Parámetros totales | 23.565.250 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de 96 x 96 píxeles) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | CC0-1.0 (pesos y datos de entrenamiento); Apache-2.0 (código) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional ResNet-50, la arquitectura de referencia de TIAToolbox para clasificación de parches histopatológicos. La entrada es un parche RGB de 96 x 96 píxeles a 1.0 mpp, escalado a [0, 1] mediante ToTensor sin normalización, siguiendo el preprocesado predefinido de TIAToolbox; los parches de otro tamaño se redimensionan con interpolación bilineal y se recortan al centro a 96 píxeles.

Los pesos proceden del repositorio TIACentre/TIAToolbox_pretrained_weights (commit eb2f3115) y fueron entrenados sobre la partición de entrenamiento de PatchCamelyon (Veeling et al., 2018), un conjunto de parches de ganglios linfáticos para detección de metástasis. La model card declara que las probabilidades coinciden con el pipeline original dentro de 0.0e+00 en el conjunto de fidelidad, con tolerancias de 0.0001 (atol) para logits y 1e-05 para probabilidades. No se detallan hiperparámetros de entrenamiento, número de épocas ni composición exacta del dataset más allá de la referencia a PatchCamelyon.

## Capacidades

- Clasificación binaria de parches histopatológicos: salida "no tumor" o "tumor" (orden de TIAToolbox y de histo/pcam).
- Salidas múltiples: `cls:logits` (Tensor B x C), `cls:probs` (opcional) y `cls:label` (opcional, int64).
- Procesamiento por lotes (dimensión B en las salidas).
- Preprocesado integrado: escalado a [0, 1] sin normalización y redimensionado/recorte central a 96 píxeles.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de capacidades de audio o vídeo.

## Casos de uso

- Detección de metástasis en investigación oncológica: el modelo clasifica parches de ganglios linfáticos en tumor/no tumor, sirviendo como componente de pipelines de análisis de imágenes de patología digital en estudios retrospectivos.
- Análisis de portaobjetos completos (WSI) por teselado: al dividir una WSI en parches de 96 x 96 a 1.0 mpp, el modelo puede puntuar cada parche y agregar los resultados para localizar regiones sospechosas.
- Validación de pipelines de patología computacional: al reproducir el pipeline de TIAToolbox con fidelidad declarada de 0.0e+00, es útil como referencia para comprobar la correctitud de implementaciones propias.
- Docencia y formación en IA médica: modelo pequeño (0,1 GB) y con licencia CC0-1.0 que permite ilustrar clasificación de imágenes histopatológicas sin restricciones de redistribución.
- Generación de conjuntos de datos etiquetados: puede preetiquetar parches de PatchCamelyon o de conjuntos similares para acelerar la anotación manual en investigación.
- Integración en herramientas de análisis de tejidos: al exponerse mediante la librería tysirai con una interfaz de imagen a logits/probabilidades/etiqueta, se integra en cuadernos y scripts de análisis de tejidos junto a otros modelos de TIAToolbox.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad respecto al pipeline original: `cls:logits` con atol 0.0001 y rtol 0, y `cls:probs` con atol 1e-05 y rtol 0, sobre el conjunto de fidelidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,1 GB para los pesos en safetensors; con activaciones y lotes pequeños, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna y también en CPU.
- Opciones de despliegue: la librería tysirai (`tysirai.load("hf://tysirai/TIAToolbox-ResNet50-PCam@v1")`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TIAToolbox-ResNet50-PCam | 23.565.250 | Parche 96 x 96 a 1.0 mpp | Clasificación binaria de parches PCam | CC0-1.0 (pesos), Apache-2.0 (código) | Hugging Face (tysirai) |
| ResNet-50 original de TIAToolbox (resnet50-pcam.pth) | no disponible | Parche 96 x 96 | Clasificación binaria de parches PCam | Según licencia de los datos de entrenamiento (TIAToolbox) | Repositorio TIACentre/TIAToolbox_pretrained_weights |
| Otros clasificadores de PatchCamelyon | no disponible | no disponible | Clasificación binaria de parches PCam | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento (exactitud, AUC) en la información proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Uso exclusivamente investigador: la model card indica explícitamente "Research use only; not for diagnosis". No debe emplearse para diagnóstico clínico ni para toma de decisiones médicas.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse solo con PatchCamelyon, su generalización a otros tejidos, tinciones o escáneres no está garantizada.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, sin métricas publicadas que lo cuantifiquen.
- Limitaciones de entrada: solo acepta parches de 96 x 96 a 1.0 mpp con preprocesado específico (escalado a [0, 1] sin normalización); otros tamaños se redimensionan y recortan al centro, lo que puede degradar la precisión.
- Restricciones de licencia: pesos y datos de entrenamiento bajo CC0-1.0 y código bajo Apache-2.0, lo que permite uso comercial según la licencia, pero la advertencia de "research use only; not for diagnosis" prevalece para aplicaciones clínicas.
- Caveat para producción: el modelo se publica bajo la librería tysirai con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa ni de soporte de la comunidad.
- El orden de las clases es "no tumor, tumor" (orden de TIAToolbox y de histo/pcam); invertirlo produciría etiquetas erróneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/TIAToolbox-ResNet50-PCam
- Paper de TIAToolbox: Pocock et al., TIAToolbox as an end-to-end library for advanced tissue image analytics, Communications Medicine, 2022
- Código original de TIAToolbox: https://github.com/TissueImageAnalytics/tiatoolbox
- Pesos originales: https://huggingface.co/TIACentre/TIAToolbox_pretrained_weights/resolve/eb2f3115704b53c8d96de18963d93d5bfc9545e6/resnet50-pcam.pth
- Documentación de pesos preentrenados de TIAToolbox: https://tia-toolbox.readthedocs.io/en/latest/pretrained.html
