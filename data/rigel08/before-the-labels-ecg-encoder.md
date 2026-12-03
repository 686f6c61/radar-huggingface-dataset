# rigel08/before-the-labels-ecg-encoder

## Resumen

Before the Labels es un codificador fundacional de electrocardiogramas (ECG) desarrollado por el usuario rigel08, publicado en Hugging Face bajo licencia CC-BY-4.0. Su funcion es transformar cualquier ventana de ECG de 2,5 segundos a 100 Hz (12 derivaciones, o menos si las ausentes se rellenan con ceros) en un vector de embedding de 256 dimensiones. El modelo se preentreno con aprendizaje contrastivo SimCLR sobre 70.244 ECG de 12 derivaciones sin etiquetar procedentes de Alemania (PTB-XL, folds 1-8) y China (Chapman-Shaoxing, Ningbo, CPSC 2018 y datos adicionales).

El problema que resuelve es el de la escasez de etiquetas en senales biomedicas: permite entrenar clasificadores de ECG utiles a partir de muy pocas anotaciones, o buscar y agrupar ECG por similitud en el espacio de embeddings. Con solo un 1% de etiquetas (171 ECG), el ajuste fino del codificador alcanza un AUROC macro de 0,846 frente a 0,819 de un modelo entrenado desde cero, una mejora de +0,027 con intervalo de confianza bootstrap del 95% de [+0,022, +0,033].

El modelo es deliberadamente pequeno (405.760 parametros) y se distribuye en formato ONNX y como `state_dict` de PyTorch. No es un dispositivo medico: se entreno y evaluo exclusivamente con datos retrospectivos publicos y no debe usarse para diagnostico ni decisiones de tratamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con tallo convolucional de 7 taps + 3 bloques residuales (ancho 128) + pooling concat(average, max); preentrenamiento SimCLR |
| Parametros totales | 405.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de 2,5 s a 100 Hz (250 muestras por ventana); el ejemplo usa 7 ventanas deslizantes sobre 1.000 muestras (10 s) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y PyTorch sin cuantizar) |
| Idiomas soportados | no disponible (modelo de senal, no de texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder.onnx`) y PyTorch `state_dict` (`encoder.pt`) |

## Arquitectura y entrenamiento

El codificador es una red convolucional compacta: un tallo convolucional de 7 taps seguido de tres bloques residuales con ancho 128 y un pooling que concatena la media y el maximo, produciendo un embedding de 256 dimensiones. El preentrenamiento emplea SimCLR con perdida NT-Xent: dos aumentaciones aleatorias de la misma ventana se atraen mutuamente mientras se repelen respecto a otras ventanas. Las aumentaciones incluyen recorte aleatorio, escalado, ruido gaussiano, deriva de linea base y dropout de derivaciones.

El entrenamiento se realizo durante 40 epocas en un Apple M2 con 8 GB de RAM sobre 70.244 ECG sin etiquetas. Todas las fuentes se armonizaron a 100 Hz, milivoltios y el orden estandar de derivaciones, y se eliminaron los registros con mas de dos derivaciones planas. No se menciona uso de RLHF ni DPO, algo esperable en un modelo de senal y no de lenguaje.

## Capacidades

- Extraccion de embeddings de ECG: convierte ventanas de 12 derivaciones (o menos, rellenando con ceros) en vectores de 256 numeros.
- Aprendizaje con pocas etiquetas: sirve como base para ajuste fino o para entrenar una regresion logistica o un MLP pequeno sobre los embeddings.
- Busqueda y agrupamiento por similitud: los embeddings permiten recuperar y agrupar ECG parecidos.
- Robustez a derivaciones ausentes: soporta entrada de una sola derivacion (estilo smartwatch) poniendo a cero las once restantes.
- Procesamiento por ventanas deslizantes: el ejemplo encadena 7 ventanas de 250 muestras y promedia los embeddings para representar un ECG completo.
- Inferencia via ONNX Runtime, con coincidencia respecto a PyTorch dentro de 4e-6.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es un extractor de caracteristicas de senal.

## Casos de uso

- Clasificacion de ECG con pocas etiquetas: entrenar una regresion logistica o un MLP sobre los embeddings con un conjunto reducido de diagnosticos anotados; la mejora frente a entrenar desde cero es maxima en el regimen de 1% de etiquetas (AUROC 0,846 frente a 0,819).
- Triaje inicial en investigacion clinica: generar embeddings de grandes cohortes retrospectivas y agruparlas por similitud para identificar patrones antes de anotar.
- Deteccion con senal de una sola derivacion: usar el codificador congelado y una regresion logistica sobre la derivacion I para escenarios tipo wearable, donde alcanza AUROC 0,798 con 171 etiquetas.
- Recuperacion de casos similares: indexar embeddings de un archivo de ECG y recuperar los mas parecidos a un caso dado para revision por especialistas.
- Preprocesamiento en pipelines de aprendizaje automatico: usar el ONNX como extractor de caracteristicas en un pipeline que alimente clasificadores posteriores con menos coste de anotacion.
- Control de calidad y armonizacion de datos: verificar que senales de distintas fuentes (100 Hz, mV, orden estandar) producen embeddings coherentes antes de integrarlas en un estudio.
- Prototipado rapido en hardware modesto: el modelo cabe y se entrena en un Apple M2 de 8 GB, lo que permite iterar en portatiles sin GPU dedicada.

## Benchmarks y rendimiento

Resultados en el fold de test 10 de PTB-XL (AUROC macro, media de 3 semillas, IC bootstrap del 95%):

| Etiquetas usadas | Desde cero | Codificador ajustado | Ganancia |
|---|---|---|---|
| 1% (171 ECG) | 0,819 | 0,846 | +0,027 [+0,022, +0,033] |
| 10% | 0,890 | 0,897 | +0,007 [+0,003, +0,011] |
| 100% | 0,929 | 0,933 | +0,004 [+0,002, +0,006] |

Resultados adicionales:

| Escenario | Desde cero | Codificador | Notas |
|---|---|---|---|
| Hospital de EE. UU. no visto (Georgia), 1% etiquetas | 0,764 | 0,788 | datos nunca vistos en preentrenamiento ni entrenamiento |
| Solo derivacion I (estilo smartwatch), 171 etiquetas | 0,767 | 0,798 | codificador congelado + regresion logistica |

## Requisitos de hardware

- VRAM estimada para inferencia: minima; con 405.760 parametros el modelo ocupa del orden de megabytes en FP32, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU via ONNX Runtime. Cualquier GPU (RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Cabe en GPU consumer: si, en todas; el preentrenamiento se realizo en un Apple M2 de 8 GB.
- Opciones de despliegue: ONNX Runtime (recomendado, es el formato distribuido), PyTorch para el `state_dict`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste por ventana es bajo dado el tamano del modelo.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna, la model card compara el codificador preentrenado frente a una red completa entrenada desde cero sobre los mismos ECG, pero no frente a otros codificadores fundacionales de ECG publicos.

| Modelo | Parametros | Contexto | AUROC (1% etiquetas, PTB-XL) | Licencia |
|---|---|---|---|---|
| Before the Labels (este) | 405.760 | ventana 2,5 s a 100 Hz | 0,846 | CC-BY-4.0 |
| Red desde cero (baseline del autor) | no disponible | misma ventana | 0,819 | no aplica |
| Otros codificadores de ECG | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion, no dispositivo medico: entrenado y evaluado solo con datos retrospectivos publicos; no debe usarse para diagnostico ni decisiones de tratamiento.
- Cobertura geografica limitada: datos de preentrenamiento solo de Alemania y China; validacion downstream en PTB-XL y un unico conjunto de EE. UU. (Georgia).
- Ganancia marginal con todas las etiquetas: +0,004 de AUROC al 100%; el valor esta en escenarios de pocas etiquetas.
- Los resultados de derivacion I usan la derivacion I extraida de registros de 12 derivaciones, no senales reales de smartwatch.
- Riesgo de sesgo por la composicion del dataset y por la armonizacion (eliminacion de registros con mas de dos derivaciones planas).
- No hay informacion sobre cuantizacion, latencia ni throughput en produccion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero las advertencias clinicas siguen aplicando.

## Enlaces

- Hugging Face: https://huggingface.co/rigel08/before-the-labels-ecg-encoder
- Codigo, informe completo y model card: https://github.com/rigel08/ecg-foundation-model
- Perfil de GitHub: https://github.com/rigel08
- Portfolio: https://rigel08.github.io/portfolio-site/
- Todos los modelos y demos del autor: https://huggingface.co/rigel08
