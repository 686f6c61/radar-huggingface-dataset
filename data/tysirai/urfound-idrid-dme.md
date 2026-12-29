# tysirai/UrFound-IDRiD-DME

## Resumen

UrFound-IDRiD-DME es un modelo de clasificación de imágenes médicas publicado por TysirAI en diciembre de 2026. Concretamente, es un clasificador multiclase del riesgo de edema macular diabético (DME) a partir de retinografías, con tres niveles de gravedad (grado 0 a 2). No es un modelo entrenado desde cero: es una sonda lineal (regresión logística de scikit-learn) ajustada sobre las características congeladas del codificador UrFound, un modelo fundacional de retina presentado en MICCAI 2024 por Yu et al.

El modelo resuelve la evaluación automatizada del riesgo de DME a partir de imágenes de fondo de ojo, una tarea con relevancia clínica en el cribado de retinopatía diabética. Su interés práctico radica en que demuestra cómo un modelo fundacional de retina preentrenado puede adaptarse a una tarea clínica concreta con muy pocos datos (413 imágenes de entrenamiento) y sin reentrenar el codificador, manteniendo el pipeline de inferencia del ecosistema TysirAI.

El modelo se distribuye bajo licencia MIT, con la salvedad de que los pesos del codificador no se alojan en TysirAI sino que se cargan desde la colección original `yyyyk/UrFound`. La arquitectura exacta del codificador, el número de parámetros y la longitud de contexto (en su caso) no están disponibles en la información proporcionada. El modelo declara resultados en el conjunto de test oficial de IDRiD con un kappa cuadrático de 0,751.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador UrFound congelado (modelo fundacional de retina) + cabeza lineal de regresión logística de scikit-learn estandarizada |
| Parametros totales | no disponible (pesos del codificador no alojados en este repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión) |
| Licencia | MIT (código y pesos); datos de entrenamiento: various (datasets públicos del artículo FLAIR) y CC-BY-4.0 (IDRiD) |
| Formato de pesos | safetensors (solo la cabeza lineal; el codificador se carga en `urfound_mm.pth` desde `yyyyk/UrFound` en el commit `44c2700f`) |

## Arquitectura y entrenamiento

El modelo sigue un patrón de sonda lineal sobre un codificador visionial fundacional. El codificador es UrFound, presentado en el artículo "UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling" (Yu et al., MICCAI 2024), que emplea enmascarado guiado por conocimiento para el preentrenamiento en imágenes de retina. El codificador se mantiene congelado y el modelo solo añade una cabeza de clasificación lineal.

La cabeza es una regresión logística de scikit-learn sobre características estandarizadas, con la estandarización integrada en la propia cabeza y un parámetro de regularización C = 0,01, elegido entre un barrido de `[1e-05, 0.0001, 0.001, 0.01, 0.1, 1, 10]` mediante kappa cuadrático sobre el 10 % de las filas de entrenamiento (41 filas, con un kappa de 0,8577 y semilla 0). El ajuste se hizo sobre las 413 imágenes del split oficial de entrenamiento de IDRiD, ya que dicho split no tiene partición de validación. El preentrenamiento del codificador usó los datasets públicos del artículo FLAIR y `tysirai/RFMiD-Cls@v1`; el ajuste de la cabeza usó `tysirai/IDRiD-Cls@v1`. El entrenamiento se ejecutó en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16.

## Capacidades

- Clasificación multiclase de retinografías en tres grados de riesgo de edema macular diabético (0 a 2).
- Entrada de imagen RGB por lotes (tensor de forma `(B, 3, H, W)`).
- Salidas por lote: `cls:logits`, `cls:probs` y `cls:label` (índice de clase predicha).
- Integración con la librería `tysirai` mediante `tysirai.load("hf://tysirai/UrFound-IDRiD-DME@v1")`.
- Verificación de integridad SHA-256 de los pesos externos del codificador al cargar el grafo.
- No dispone de generación de texto, tool calling, capacidades de agente ni multilingüismo al tratarse de un clasificador de imagen.

## Casos de uso

- Cribado de riesgo de DME en entornos de investigación: el modelo produce probabilidades por grado que pueden ordenar una cola de revisión priorizando casos con mayor riesgo, dentro siempre de protocolos de estudio y sin uso diagnóstico.
- Validación de pipelines de modelos fundacionales de retina: sirve como referencia de cómo una sonda lineal sobre UrFound rinde en una tarea clínica concreta con 413 ejemplos de entrenamiento.
- Aprendizaje por transferencia de bajo coste: útil para equipos que quieran reproducir o adaptar la receta `probe/1` a otros conjuntos de retinografías, sustituyendo la cabeza por una nueva.
- Reproducibilidad experimental: el modelo incluye un conjunto de fidelidad (`fidelity`) con tolerancias (`atol` 0,01 en `cls:logits`, 0,001 en `cls:probs`) que permite verificar que una implementación de inferencia coincide con la de referencia.
- Evaluación comparativa en tableros de modelos: se integra con el tablero `tysirai/Retina-IDRiD-DME-Leaderboard-results@2026.1` y la revisión `retina/idrid-dme@v1`, facilitando la comparación contra otras propuestas sobre el mismo protocolo.
- Detección temprana en estudios de cohorte: al entregar etiqueta y probabilidades por muestra, puede integrarse en scripts de análisis retrospectivo sobre conjuntos de retinografías ya digitalizadas.
- Demostración docente: ejemplo didáctico de congelar un codificador y ajustar una cabeza lineal para clasificación médica multiclase.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (todos marcados como `verified: false`). Protocolo `retina/idrid-dme@v1`, split de test oficial de IDRiD, ejecución `run 2cb911577a9ef802` del tablero `TysirAI retina-idrid-dme board 2026.1`:

| Metrica | Valor |
|---|---|
| quadratic_kappa | 0,75 |
| accuracy | 82,52 % |
| balanced_accuracy | 68,89 % |
| f1_macro | 71,23 % |

En la model card el autor precisa estos mismos resultados con más decimales: kappa cuadrático 0,751 (intervalo de confianza del 95 % de 0,615 a 0,868), accuracy 0,825, balanced accuracy 0,689 y macro F1 0,712. No se han proporcionado resultados de benchmarks frente a modelos comparables.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el tamaño del codificador no se publica en este repositorio (los pesos de la cabeza lineal son mínimos, pero el coste dominante es el del codificador UrFound cargado desde `yyyyk/UrFound`).
- GPU recomendadas: no disponibles en la información proporcionada; el autor indica que el ajuste se hizo en una NVIDIA L4, lo que sugiere que ese nivel de tarjeta fue suficiente para la fase de entrenamiento de la sonda.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la librería `tysirai` (`tysirai.load("hf://tysirai/UrFound-IDRiD-DME@v1")`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son servidores de LLM y no aplican a este clasificador de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. El tablero `tysirai/Retina-IDRiD-DME-Leaderboard-results@2026.1` existe como referencia pública, pero sus entradas no están incluidas en los datos recibidos.

| Modelo | Parametros | Contexto | Rendimiento (kappa cuadratico IDRiD-DME) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/UrFound-IDRiD-DME | no disponible (codificador externo) | no disponible | 0,75 (declarado) | MIT | Hugging Face (`tysirai/UrFound-IDRiD-DME`) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigación; el autor indica explícitamente que no es para diagnóstico. Cualquier aplicación clínica requeriría validación regulatoria adicional.
- El conjunto de entrenamiento de la cabeza es pequeño (413 imágenes) y no cuenta con partición de validación oficial; el hiperparámetro C se eligió sobre 41 filas, lo que introduce riesgo de sobreajuste a esa submuestra.
- La balanced accuracy (68,89 %) es sustancialmente inferior a la accuracy global (82,52 %), lo que indica un comportamiento desigual entre clases, probablemente por desbalance en el conjunto.
- El intervalo de confianza del kappa cuadrático es amplio (0,615 a 0,868), reflejando la incertidumbre del tamaño de test.
- Los pesos del codificador no están alojados en este repositorio: la inferencia depende de la disponibilidad y del commit concreto (`44c2700f`) de `yyyyk/UrFound` y de la verificación SHA-256.
- No hay información sobre sesgos por subgrupos demográficos, tipo de cámara o calidad de imagen.
- Los datos de entrenamiento tienen licencias heterogéneas (datasets públicos del artículo FLAIR y CC-BY-4.0 para IDRiD); aunque los pesos se liberan bajo MIT, conviene revisar las condiciones de cada dataset antes de un uso comercial de los derivados.
- No se proporcionan especificaciones de cuantización, latencia ni requisitos de hardware; cualquier despliegue en producción requeriría medirlos empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/UrFound-IDRiD-DME
- Pesos originales del codificador UrFound: https://huggingface.co/yyyyk/UrFound (commit `44c2700f9225518259cc18d1e3246478f20af8d0`)
- Código original de UrFound: https://github.com/yukkai/UrFound
- Artículo: Yu et al., UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling, MICCAI 2024
- Tablero de resultados: https://huggingface.co/datasets/tysirai/Retina-IDRiD-DME-Leaderboard-results/tree/2026.1
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/3597db0bee40d5711dae50bff8b0a9d1a791afef/src/tysirai/packs/retina/recipes/urfound-idrid-dme-v1.yaml
- Ejemplos de uso de la librería tysirai: https://github.com/tysirai/examples/tree/samples-v1 (imagen de ejemplo `samples/retina/diabetic-retinopathy.jpg`)
