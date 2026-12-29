# tysirai/TIAToolbox-ResNet18-NCT-CRC

## Resumen

TIAToolbox-ResNet18-NCT-CRC v2 es un modelo de clasificación de imagen orientado a patología digital, publicado por TysirAI como "rebuild" reproducible del clasificador ResNet18 de TIAToolbox. Recibe un recorte (patch) RGB de tejido con tinción hematoxilina-eosina y devuelve la probabilidad de pertenencia a una de nueve clases tisulares del conjunto NCT-CRC-HE-100K-NONORM (Kather et al., 2019): ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR y TUM.

El modelo no es nuevo en sentido estricto: replica el artefacto `resnet18-kather100k.pth` de TIACentre con la misma arquitectura (ResNet18), los mismos pesos y el mismo preprocesado, empaquetado como modelo seccionado de biblioteca `tysirai` con interfaz `images` de entrada y `cls:logits`, `cls:probs` y `cls:label` de salida. La fidelidad declarada frente al pipeline original es de 1,2e-07 en probabilidades.

Es relevante ahora porque permite cargar el clasificador en una API uniforme (sin lidiar con dependencias de tiatoolbox) y ofrece cribado de tejido colorrectal a 224x224 y 0,5 mpp en CPU, con 720 descargas acumuladas y actualización v2 el 29 de diciembre de 2026. Su uso declarado es exclusivamente de investigación, no clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (red neuronal convolucional residual, clasificacion de imagen) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen; entrada 224 x 224 px a 0,5 mpp) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea no es linguistica) |
| Licencia | pesos y datos: CC-BY-4.0; codigo: Apache-2.0 |
| Formato de pesos | model.safetensors generado en la primera carga a partir del .pth original descargado de Hugging Face |
| Entrada | imagen RGB en [0, 1] (ToTensor), sin normalizacion; reescalado bilineal y recorte central a 224 px si el tamano difiere |
| Salidas | cls:logits Tensor(B, C); cls:probs Tensor(B, C) opcional; cls:label Tensor(B) int64 opcional |
| Numero de clases | 9 (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM) en el orden de histo/crc |
| Dataset de entrenamiento | NCT-CRC-HE-100K-NONORM (train); test CRC-VAL-HE-7K con normalizacion de tincion de Macenko |
| Biblioteca | tysirai (requiere version posterior a v0.1.6 para cargar v2) |
| Tamano del repo | 0,0 GB (sin copia de los pesos; se descargan en la primera carga) |

## Arquitectura y entrenamiento

ResNet18 es una CNN residual de 18 capas con bloques de atajo (skip connections) y clasificacion multiclase en la cabeza. El modelo operativo se obtiene cargando los pesos originales `resnet18-kather100k.pth` de TIACentre/TIAToolbox_pretrained_weights (revision eb2f3115) y aplicando el preprocesado por defecto de TIAToolbox: conversion a tensor en rango [0, 1] sin normalizacion por media/desviacion, y reescalado bilineal con recorte central a 224x224 cuando el patch tiene otro tamano. La resolucion de trabajo es de 0,5 mpp, coherente con NCT-CRC-HE-100K-NONORM.

El entrenamiento es el del clasificador Kather100k de TIAToolbox, sobre recortes de tejido colorrectal en 9 clases. El conjunto de entrenamiento utilizado por el cargador de TIAToolbox es `kather100k-train-nonorm-subset-20k` de la release sin normalizacion de color; el conjunto de validacion externo CRC-VAL-HE-7K esta normalizado con Macenko, por lo que su tincion difiere de la de entrenamiento. No se informa de numero de tokens (no aplica), composicion detallada del dataset ni uso de RLHF/DPO. Tampoco se reportan innovaciones tecnicas adicionales mas alla de la contenedorizacion en tysirai y la verificacion de fidelidad (tolerancia atol 1e-4 para logits y 1e-5 para probabilidades frente al pipeline original).

## Capacidades

- Clasificacion multiclase de patches de tejido colorrectal H&E en 9 clases (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM).
- Inferencia sobre imagenes RGB de cualquier tamano, con reescalado bilineal y recorte central automatico a 224 px.
- Salidas de logits y probabilidades por clase, con etiqueta argmax; permite cribado de tejido frente a tumor o tejido normal.
- Procesado por lotes (dimensión B en las salidas), ejecutable en CPU (ejemplo documentado en CPU el 2026-12-29 con tysirai 0.1.8).
- API tipada con slots de entrada/salida (`images`, `cls:logits`, `cls:probs`, `cls:label`) y carga por URI `hf://`.
- No soporta tool calling, agentes, razonamiento multi-step, generacion de texto, vision abierta ni capacidades linguisticas: es un clasificador puro de imagen.

## Casos de uso

- Clasificacion de recortes histologicos en pipelines de investigacion: el modelo asigna una de las 9 clases tisulares a cada patch de 224 px a 0,5 mpp, lo que permite construir mapas de tejido y contar proporciones de tumor (TUM) frente a tejido normal (NORM) en preparaciones colorrectales.
- Cribado previo en series de portaobjetos: al ejecutarse en CPU y procesar lotes, puede usarse para descartar patches sin interes antes de modelos de segmentacion o de deteccion mas costosos.
- Control de calidad de conjuntos de datos: clasificar tiles de un banco de imagenes y detectar mezclas de clases o dominios de tincion, dado que el test CRC-VAL-HE-7K usa normalizacion de Macenko y sirve para medir sensibilidad a variaciones de tincion.
- Integracion en herramientas de anotacion: la API `cls:label`/`cls:probs` se inserta con pocas lineas en scripts de visualizacion o dashboards, sin dependencias de tiatoolbox.
- Evaluacion comparativa de arquitecturas: funciona como baseline ResNet18 reproducible (mismos pesos y preprocesado) para contrastar contra modelos mas recientes en tareas Kather100k.
- Docencia y experimentacion en patologia computacional: ejemplo de referencia para entender el pipeline TIAToolbox completo, con tolerancias de fidelidad documentadas (1e-4/1e-5) y un ejemplo público reproducible en GitHub.
- Prototipado de clasificadores en entornos sin GPU: al ejecutarse en CPU con una sola imagen de ejemplo, sirve para validar flujos de extremo a extremo antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no proporciona metricas de exactitud, sensibilidad o especificidad sobre NCT-CRC-HE-100K-NONORM ni CRC-VAL-HE-7K, y el autor indica explicitamente que "una imagen no mide un modelo; lo hacen los resultados del tablero". Los unicos datos numericos son los de fidelidad frente al pipeline original: probabilidades dentro de 1,2e-07 en el conjunto de fidelidad, con tolerancias atol 0,0001 para logits y 1e-05 para probabilidades.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el recuento de parametros del repo no se ha comprobado y no debe inferirse del tamano del repo (0,0 GB, sin pesos copiados).
- GPU recomendadas: no disponibles; al tratarse de un ResNet18 de clasificacion en 224x224, cabe en GPU consumer (RTX 3060, RTX 4090) y tambien en CPU, segun el ejemplo ejecutado en CPU con tysirai 0.1.8.
- Cabe en GPU consumer: si, previsiblemente cualquiera con soporte CUDA, aunque no se aportan mediciones; la ejecucion documentada es en CPU.
- Opciones de despliegue: biblioteca `tysirai` (version posterior a v0.1.6 para v2); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen sin decoder.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Almacenamiento: la primera carga descarga el fichero original desde Hugging Face y construye `model.safetensors`; el repo pesa 0,0 GB. En versiones anteriores a v0.1.6 de tysirai hay que cargar v1, que si incluye copia de pesos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/TIAToolbox-ResNet18-NCT-CRC v2 | ResNet18 | Patch 224x224 a 0,5 mpp, 9 clases | Sin benchmarks publicados; fidelidad 1,2e-07 frente a TIAToolbox | Pesos y datos CC-BY-4.0; codigo Apache-2.0 | Hugging Face, biblioteca tysirai |
| TIACentre/TIAToolbox_pretrained_weights (`resnet18-kather100k.pth`) | ResNet18 | Mismos pesos y mismo preprocesado | Referencia original | Segun licencia de los datos de entrenamiento (TIAToolbox) | Hugging Face (fichero .pth) |
| Otros clasificadores de patologia ResNet/EfficientNet sobre NCT-CRC-HE-100K | CNN | Patch 224x224 | no disponible en la informacion proporcionada | no disponible | no disponible |

No se dispone de datos para comparar parametros, contexto, rendimiento ni licencias de alternativas distintas a las resenadas en la model card; la unica comparacion solida es que este modelo reproduce, con tolerancia de 1e-4 en logits y 1e-5 en probabilidades, al clasificador Kather100k original de TIAToolbox.

## Limitaciones y advertencias

- Uso solo para investigacion: la model card advierte expresamente que no sirve para diagnostico; el ejemplo de software se publica sin valor clinico.
- Riesgo de sobreajuste al dominio de tincion: entrenado con la release sin normalizacion de color y evaluado (CRC-VAL-HE-7K) con normalizacion de Macenko, la tincion difiere entre entrenamiento y test.
- Orden de etiquetas distinto al de TIAToolbox: las salidas siguen el orden de histo/crc (ADI, BACK, DEB, LYM, MUC, MUS, NORM, STR, TUM) frente a BACK, NORM, DEB, TUM, ADI, MUC, MUS, STR, LYM del pipeline original; traducir indice a clase sin corregir esto produce errores sistematicos.
- Limitacion de resolucion y tamano: cualquier patch se reescala y recorta a 224 px, perdiendo informacion fuera del recorte central.
- Licencia: pesos y datos bajo CC-BY-4.0 (requiere atribucion); codigo Apache-2.0. TIAToolbox indica que los pesos siguen la licencia de sus datos de entrenamiento (ver documentacion de pretrained), por lo que conviene revisar condiciones antes de uso comercial.
- Dependencia de version: v2 no incluye copia de pesos y requiere tysirai posterior a v0.1.6; versiones antiguas cargan v1, con el modelo.safetensors embebido (mismo SHA-256).
- Sin soporte multilingue, tool calling, agentes ni generacion de texto: cualquier aplicacion fuera de clasificacion de imagen queda fuera de alcance.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero existe riesgo de clasificacion erronea o excesivamente confiada en clases ausentes o con artefactos de tincion; las probabilidades mostradas en el ejemplo estan saturadas (1,0000 en la clase argmax), lo que impide usarlas como incertidumbre calibrada sin analisis adicional.
- Sesgos: no se informa de analisis de sesgo por centro, escaner, sexo, edad ni subpoblaciones; solo se cubre tejido colorrectal.
- Tamano del repositorio en 0,0 GB y descargas (720) y likes (0): cifras de consumo, no evidencias de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/TIAToolbox-ResNet18-NCT-CRC
- Repositorio original de TIAToolbox: https://github.com/TissueImageAnalytics/tiatoolbox
- Pesos originales: https://huggingface.co/TIACentre/TIAToolbox_pretrained_weights/resolve/eb2f3115704b53c8d96de18963d93d5bfc9545e6/resnet18-kather100k.pth
- Documentacion de pesos pretrained de TIAToolbox: https://tia-toolbox.readthedocs.io/en/latest/pretrained.html
- Paper de TIAToolbox (Pocock et al., Communications Medicine, 2022): no disponible en la informacion proporcionada (citado en la model card sin URL)
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/histo/colon.png
- Licencia y origen del ejemplo: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
