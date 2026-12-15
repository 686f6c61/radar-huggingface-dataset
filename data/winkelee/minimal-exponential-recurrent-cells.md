# winkelee/Minimal-Exponential-Recurrent-Cells

## Resumen

Repositorio de pesos asociado al artículo «eMGU and eGRU: Minimal Exponential Recurrent Cells» (Staroverov, 2026, Zenodo). Contiene los pesos del mejor paso de entrenamiento de todos los modelos evaluados en el estudio, orientados a investigar las celdas recurrentes mínimas capaces de soportar compuerta exponencial como solución al decaimiento de memoria en modelos secuenciales. Se proponen eMGU (celda de 1 estado) y eGRU (celda de 4 estados) como ejemplos de diseños mínimos con compuerta exponencial, destacando que eMGU supera de forma consistente a MGU y resulta una opción preferible en entornos con recursos limitados.

El trabajo documenta además un modo de fallo específico de mLSTM-standalone denominado *Autoregressive Attractor Loop* (AAL) y analiza otros modos de fallo de celdas recurrentes. No se trata de un modelo de lenguaje preentrenado para uso general, sino de una colección de checkpoints experimentales para reproducción de resultados de investigación. El repositorio ocupa aproximadamente 0,8 GB y los pesos se distribuyen en formato PyTorch (`.pt`), organizados por número de experimento y nombre de modelo.

La relevancia actual radica en el interés creciente por arquitecturas recurrentes eficientes y alternativas a la atención cuadrática (Mamba, mLSTM, RWKV, xLSTM), donde las compuertas exponenciales permiten mitigar el olvido a largo plazo con un coste paramétrico mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Celda recurrente con compuerta exponencial (eMGU de 1 estado, eGRU de 4 estados); familia de celdas recurrentes |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (la model card menciona «Apache CC 4.0», redaccion contradictoria; la metadata de Hugging Face indica `cc-by-4.0`) |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El repositorio agrupa checkpoints de celdas recurrentes mínimas con compuerta exponencial. eMGU es una celda de 1 estado y eGRU una celda de 4 estados, ambas diseñadas para incorporar gating exponencial con el mínimo número posible de parámetros y estados ocultos. El objetivo declarado es estudiar hasta qué punto se puede reducir la complejidad de una celda recurrente sin perder la capacidad de mantener memoria a largo plazo que proporciona la compuerta exponencial.

El entrenamiento se realizó en el marco de una batería de experimentos de evaluación (la estructura del repositorio indica carpetas por `experiment_number/model_name/name_experiment_step_number.pt`), incluyendo al menos un experimento sobre WikiText (`ex6_wikitext/`, que incluye `vocab.json`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. El estudio también analiza el modo de fallo *Autoregressive Attractor Loop* (AAL) observado en mLSTM-standalone y otros modos de fallo de celdas recurrentes.

## Capacidades

- Entrenamiento y evaluación de celdas recurrentes mínimas con compuerta exponencial (eMGU, eGRU) en tareas de modelado de lenguaje secuencial.
- Reproducción de los resultados del artículo mediante los checkpoints del mejor paso por experimento.
- Comparación experimental frente a líneas base recurrentes (MGU, mLSTM-standalone y otras celdas analizadas en el paper).
- Análisis de modos de fallo en celdas recurrentes, incluido el *Autoregressive Attractor Loop*.
- No es un modelo de chat ni un modelo instructivo: no hay soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- Capacidades multilingües: no disponibles (el vocabulario incluido corresponde al experimento de WikiText).

## Casos de uso

- Reproducción de investigación en arquitecturas recurrentes: cargar los checkpoints `.pt` por experimento para replicar las curvas y métricas del artículo sobre modelado de lenguaje.
- Estudio de compuertas exponenciales: usar eMGU y eGRU como líneas base mínimas al comparar nuevas celdas recurrentes o híbridos SSM/atención.
- Análisis de modos de fallo: emplear los checkpoints de mLSTM-standalone incluidos para reproducir el *Autoregressive Attractor Loop* y estudiar su mitigación.
- Experimentos en entornos con recursos limitados: eMGU, al ser una celda de 1 estado, sirve como punto de partida de bajo coste paramétrico para prototipos de modelos secuenciales.
- Docencia y formación: ilustrar de forma práctica la diferencia entre celdas recurrentes clásicas (MGU/GRU) y variantes con gating exponencial usando los pesos y el vocabulario de WikiText.
- Evaluación comparativa de celdas: integrar los checkpoints en un pipeline propio de evaluación (perplejidad, tareas de memoria a largo plazo) para contrastar con implementaciones propias.
- Base para ablaciones: partir de los mejores pasos publicados para diseñar ablaciones sobre número de estados, inicialización o régimen de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo en Zenodo para los resultados completos; no se incluyen tablas de MMLU, HumanEval, GSM8K ni métricas equivalentes en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 0,8 GB, por lo que los checkpoints individuales son de tamaño reducido y previsiblemente caben en GPUs de consumo.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es razonable esperar ejecución en GPUs de consumo (por ejemplo, RTX 3060/4090) e incluso en CPU para los modelos más pequeños, aunque no hay datos confirmados.
- Cabe en consumer GPU: probablemente sí, dado el tamaño total del repositorio (0,8 GB); no confirmado en la información disponible.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) de los ficheros `.pt`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje estándar en formato safetensors/GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eMGU / eGRU (este repositorio) | Celda recurrente con compuerta exponencial | no disponible | no disponible | CC BY 4.0 | Pesos en Hugging Face (`.pt`) |
| MGU (línea base del paper) | Celda recurrente clásica | no disponible | no disponible | no disponible | Implementación en el paper |
| mLSTM-standalone (línea base del paper) | Celda recurrente con memoria matricial | no disponible | no disponible | no disponible | Implementación en el paper |
| Mamba / RWKV (alternativas SSM/RNN) | Arquitecturas secuenciales eficientes | no disponible | no disponible | no disponible | Repositorios públicos |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el artículo de Zenodo es la fuente para dichos datos.

## Limitaciones y advertencias

- No es un modelo de lenguaje listo para producción: son checkpoints experimentales de investigación, sin pipeline definido ni instrucciones de uso en inferencia general.
- La model card menciona «Apache CC 4.0», una denominación contradictoria; la metadata de Hugging Face indica `cc-by-4.0`. Conviene verificar la licencia aplicable antes de un uso comercial.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación; al no ser un modelo generativo de propósito general, estas categorías no aplican de forma directa.
- El repositorio solo incluye el mejor paso de cada experimento; para todos los pasos de entrenamiento se remite al repositorio `Minimal-Exponential-Recurrent-Cells-Expanded`.
- Los modos de fallo documentados (incluido el *Autoregressive Attractor Loop* en mLSTM-standalone) advierten de que las celdas recurrentes con compuerta exponencial pueden presentar comportamientos degenerados en generación autoregresiva.
- No hay datos de contexto máximo, cuantización ni despliegue en servidores de inferencia estándar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/winkelee/Minimal-Exponential-Recurrent-Cells
- Repositorio con todos los pasos de entrenamiento: https://huggingface.co/winkelee/Minimal-Exponential-Recurrent-Cells-Expanded
- Artículo en Zenodo: https://zenodo.org/records/22944853
- DOI del artículo: https://doi.org/10.5281/zenodo.22944853
