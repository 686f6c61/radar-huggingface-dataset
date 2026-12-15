# tysirai/CheXNet-DenseNet121-CXR

## Resumen

CheXNet-DenseNet121-CXR es un modelo de clasificación multilabel de imágenes de radiografía de tórax, publicado por el usuario tysirai bajo la iniciativa TysirAI como un "rebuild" del CheXNet original de Rajpurkar et al. (arXiv:1711.05225). El objetivo del modelo es detectar catorce patologías torácicas (entre ellas neumonía, derrame pleural, cardiomegalia o neumotórax) a partir de una radiografía en formato imagen, devolviendo un vector de probabilidades por clase.

El modelo se basa en una arquitectura DenseNet-121 y se ha entrenado sobre el dataset NIH ChestX-ray14 en su variante `tysirai/NIH-ChestXray14-Cls`. No se publican los pesos directamente en el repositorio de Hugging Face: según la model card, los pesos se reconstruyen a partir del fichero original de los autores (`arnoweng/CheXNet`), cuyo SHA-256 queda registrado en la ficha.

La relevancia de esta ficha es doble: por un lado, ofrece una interfaz estandarizada (`tysirai.load`) para un modelo clásico de imagen médica; por otro, advierte explícitamente de una partición no oficial de los datos que invalida la comparación directa con los resultados publicados del paper original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (red convolucional densa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen; sin procesamiento de lenguaje) |
| Licencia | Código: Apache-2.0; pesos: unknown; datos de entrenamiento: NIH Clinical Center terms |
| Formato de pesos | no disponible en el repositorio (los pesos se reconstruyen desde el fichero `model.pth.tar` de `arnoweng/CheXNet`) |

## Arquitectura y entrenamiento

El modelo emplea una DenseNet-121, una red convolucional con conexiones densas entre capas que reduce el número de parámetros frente a arquitecturas más profundas manteniendo buena capacidad de representación. La salida es una capa de clasificación multilabel con 14 salidas sigmoideas, una por patología del dataset NIH ChestX-ray14.

El entrenamiento se realizó sobre el dataset `tysirai/NIH-ChestXray14-Cls` con una partición aleatoria 70/10/20 de las imágenes, según indica la propia model card. Esta partición **no** coincide con la partición oficial de ChestX-ray14, de modo que es probable que imágenes del split de test oficial estén presentes en los datos de entrenamiento del modelo; esto invalida cualquier comparación directa con las métricas publicadas en el paper de Rajpurkar et al. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de aumento de datos más allá del test de diez recortes (ten-crop) que se aplica en inferencia promediando las probabilidades de los diez recortes por imagen.

Como innovación técnica destacable, la ficha registra un conjunto de fidelidad (`fidelity`) que verifica la equivalencia numérica del rebuild frente a los pesos originales con tolerancias `atol=1e-05` y `rtol=0` sobre la salida `multilabel:probs`.

## Capacidades

- Clasificación multilabel de radiografías de tórax en 14 patologías del dataset NIH ChestX-ray14.
- Entrada: imagen (slot `images`); salida: tensor `Tensor(B, K)` con probabilidades por clase (`multilabel:probs`).
- Inferencia con test de diez recortes (ten-crop) promediando probabilidades entre los diez recortes de cada imagen.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: no procesa texto.
- No dispone de modo thinking, visión general fuera del dominio radiológico, ni audio.

## Casos de uso

- Triaje de radiografías de tórax en entornos de investigación: el modelo puede generar una lista priorizada de patologías sospechosas por imagen, útil para prototipos de sistemas de apoyo a la lectura radiológica en laboratorio.
- Anotación asistida de datasets: dado un lote de radiografías sin etiquetar, el modelo produce probabilidades por clase que pueden servir como preetiquetas para revisión humana posterior.
- Filtrado y control de calidad de datasets médicos: aplicar el modelo sobre conjuntos de imágenes para detectar casos con alta probabilidad de patología y priorizar su revisión.
- Investigación en aprendizaje profundo médico: como baseline reproducible para comparar arquitecturas o estrategias de aumento de datos sobre ChestX-ray14, siempre que se use una partición propia y no la oficial.
- Docencia y formación: ejemplo didáctico de clasificación multilabel en imagen médica con una interfaz de carga estandarizada (`tysirai.load`).
- Validación de pipelines de imagen médica: comprobar que un pipeline de preprocesado (reescalado, normalización, ten-crop) reproduce las salidas esperadas dentro de las tolerancias del conjunto de fidelidad (`atol=1e-05`, `rtol=0`).
- Detección preliminar de neumonía en entornos de investigación: el modelo original se diseñó específicamente para esta tarea, por lo que sigue siendo un caso de uso natural, aunque sin validez clínica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas (AUC por patología, precisión, recall, F1) ni comparaciones con el paper original. Además, la partición no oficial 70/10/20 impide comparar de forma válida con las cifras publicadas por Rajpurkar et al.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Para una DenseNet-121 típica en inferencia con batch pequeño, el requisito suele ser de pocos GB, pero no se documenta en la ficha.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible explícitamente; por el tamaño típico de DenseNet-121 es esperable que quepa en GPUs de consumo, pero no se confirma en la información.
- Opciones de despliegue: la ficha indica el cargador propio `tysirai.load("hf://tysirai/CheXNet-DenseNet121-CXR@v1")`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/CheXNet-DenseNet121-CXR | DenseNet-121 | Clasificación multilabel CXR (14 clases) | Imagen | Código Apache-2.0; pesos unknown | Hugging Face (rebuild, pesos no publicados en el repo) |
| CheXNet original (arnoweng/CheXNet) | DenseNet-121 | Clasificación multilabel CXR (14 clases) | Imagen | Sin licencia declarada | GitHub (código y pesos `model.pth.tar`) |
| CheXNet paper (Rajpurkar et al., 2017) | DenseNet-121 | Detección de neumonía y 14 patologías | Imagen | No aplica (paper) | arXiv:1711.05225 |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- Partición no oficial: el entrenamiento usa un split aleatorio 70/10/20, no el split oficial de ChestX-ray14; es probable que imágenes del test oficial estén en el conjunto de entrenamiento, lo que invalida comparaciones con el paper original.
- Pesos no publicados en el repositorio: el modelo se reconstruye a partir del fichero de los autores; la licencia de los pesos es "unknown".
- Licencia del código original: `arnoweng/CheXNet` no declara licencia (hay una issue abierta, `arnoweng/CheXNet#50`), lo que introduce incertidumbre legal para uso comercial.
- Datos de entrenamiento sujetos a los términos del NIH Clinical Center, que restringen su uso.
- Sin validación clínica: es un modelo de investigación; no debe usarse como herramienta diagnóstica ni como apoyo a decisiones clínicas sin validación regulatoria.
- Sesgos conocidos: no documentados en la información disponible, pero el dataset NIH ChestX-ray14 tiene sesgos demográficos e institucionales conocidos en la literatura.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación.
- Limitaciones de idioma: no aplica (modelo de imagen).
- Sin información sobre cuantización, latencia ni requisitos de hardware documentados.
- El pipeline de inferencia requiere el test de diez recortes para reproducir las salidas esperadas; usar otro preprocesado puede degradar la fidelidad respecto al conjunto `fidelity`.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/CheXNet-DenseNet121-CXR
- Paper original (arXiv): https://arxiv.org/abs/1711.05225
- Código original (arnoweng/CheXNet): https://github.com/arnoweng/CheXNet
- Pesos originales: https://github.com/arnoweng/CheXNet/raw/63c159f973ecaef5c6de85597de60d6729fc87b4/model.pth.tar
- Issue sobre licencia en el repo original: https://github.com/arnoweng/CheXNet/issues/50
- Dataset de entrenamiento: https://huggingface.co/datasets/tysirai/NIH-ChestXray14-Cls
