# NeuroPlato/neuroplato-base

## Resumen

NeuroPlato es un modelo fundacional de actividad cerebral visual desarrollado por investigadores de la Universidad de Tsinghua (Dongyang Li, Fan Ye, Liyuan Wang, Xiaoxuan Jia). A diferencia de los modelos de lenguaje, su propósito es poner imágenes y registros cerebrales en un mismo espacio latente compartido, de modo que un único conjunto de pesos pueda leer señales humanas (EEG, MEG, fMRI) y de macaco (actividad multiunitaria y LFP), reconocer qué imagen se ha visto, predecir la respuesta cerebral ante una imagen nueva y convertir registros entre modalidades, sujetos e incluso especies.

El modelo tiene 91,7 millones de parámetros y se ha preentrenado desde cero sobre un corpus de 4,4 millones de ensayos humanos y de macaco procedentes de 12 conjuntos de datos. Se distribuye bajo licencia MITNC-1.0 (MIT con cláusula de prohibición de uso con Claude) y se publica como checkpoint base del artículo arXiv 2612.24909. Su relevancia actual radica en que unifica tareas de decodificación, codificación y conversión entre señales cerebrales con un solo modelo, sin modelos específicos por dataset, y permite incorporar individuos nuevos mediante tokenizadores sensibles a los sensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo fundacional multimodal con tokenizadores sensibles a sensores; no se especifica si es transformer, SSM o híbrido) |
| Parametros totales | 91.700.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de señales cerebrales, no de texto) |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un modelo fundacional multimodal con tokenizadores sensibles a los sensores, que procesa cinco tipos de señal cerebral (EEG, MEG y fMRI humanos; actividad multiunitaria y LFP de macaco) y las proyecta a un espacio compartido con representaciones de imágenes. El modelo se ha preentrenado desde cero sobre 4,4 millones de ensayos de 12 datasets, incluyendo THINGS-EEG2, THINGS-MEG, THINGS-fMRI y TVSD. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

Como innovación destacable, el modelo aborda tres tareas con un único conjunto de pesos: decodificación (cerebro a imagen), codificación (imagen a cerebro) y conversión cerebro a cerebro (incluyendo la conversión de MEG humano a actividad de macaco). Además, los registros se describen mediante sus sensores, lo que permite incorporar participantes nuevos no vistos durante el entrenamiento con un rendimiento de 25,9% top-1 en EEG (frente al 0,5% de azar).

## Capacidades

- Decodificación cerebro a imagen: identifica la imagen vista entre un conjunto de candidatos a partir de registros de EEG, MEG, fMRI, actividad multiunitaria o LFP.
- Codificación imagen a cerebro: predice la respuesta cerebral ante una imagen nueva para cada modalidad y especie.
- Conversión cerebro a cerebro: transforma registros entre modalidades, sujetos y especies (por ejemplo, MEG humano a actividad de macaco).
- Procesamiento multimodal de señales: EEG, MEG, fMRI, actividad multiunitaria y LFP mediante tokenizadores sensibles a los sensores.
- Generalización a individuos nuevos: los registros se describen por sus sensores, permitiendo evaluar participantes excluidos del entrenamiento.
- Extracción de características (pipeline feature-extraction) en un espacio latente compartido entre imágenes y señales cerebrales.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de texto o visión generativa.

## Casos de uso

- Investigación en neurociencia visual: el modelo permite evaluar hipótesis sobre representaciones visuales comparando directamente las predicciones de codificación (imagen a cerebro) con las respuestas medidas en EEG, MEG o fMRI.
- Interfaces cerebro-computadora (BCI) experimentales: la decodificación cerebro a imagen con 96,3% top-1 en EEG sobre 200 candidatos sirve como base para sistemas de comunicación asistida en laboratorio.
- Análisis de datos de macaco: la decodificación con 99,5% (multiunitaria) y 99,8% (LFP) sobre 100 candidatos permite automatizar la identificación de estímulos en experimentos con primates no humanos.
- Armonización de datasets heterogéneos: la conversión cerebro a cerebro (por ejemplo, MEG humano a macaco) facilita comparar o integrar registros de distintas modalidades y especies en un mismo espacio latente.
- Evaluación de nuevos participantes: gracias a los tokenizadores sensibles a los sensores, se pueden analizar registros de sujetos no incluidos en entrenamiento (25,9% top-1 en EEG) sin reentrenar el modelo.
- Reproducibilidad y benchmarking: el checkpoint base y los ejemplos incluidos (nueve registros de ejemplo) permiten reproducir las métricas del artículo y comparar métodos de decodificación sobre THINGS-EEG2, THINGS-MEG, THINGS-fMRI y TVSD.

## Benchmarks y rendimiento

Resultados de recuperación de imagen sobre imágenes no vistas, para individuos incluidos en entrenamiento (figura 2b del artículo; media de dos ejecuciones de entrenamiento, este repositorio contiene una de ellas):

| Benchmark | Señal | Individuos | Candidatos | Azar | Top-1 |
|---|---|---|---|---|---|
| THINGS-EEG2 | EEG humano | 10 | 200 | 0,5% | 96,3% |
| THINGS-MEG | MEG humano | 4 | 200 | 0,5% | 81,2% |
| THINGS-fMRI | fMRI humano | 3 | 100 | 1,0% | 90,8% |
| TVSD | Actividad multiunitaria de macaco | 2 | 100 | 1,0% | 99,5% |
| TVSD | LFP de macaco | 2 | 100 | 1,0% | 99,8% |

Datos adicionales: 34,0% top-1 con un único ensayo de EEG y 25,9% top-1 para participantes de EEG excluidos del entrenamiento (azar 0,5%). Los resultados en ratón del artículo provienen de modelos ajustados con datos de ratón que no forman parte de este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,0 GB y el modelo tiene 91,7 millones de parámetros, por lo que la inferencia en precisión completa requiere aproximadamente 0,4 GB de VRAM solo para pesos; con overhead de activaciones y datos de ejemplo, el consumo será de unos pocos GB.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería ser suficiente.
- Cabe en GPU consumer: sí, por el tamaño del modelo (91,7M de parámetros).
- Opciones de despliegue: la librería oficial `neuroplato` (instalación con `pip install "neuroplato[demo] @ git+https://github.com/NeuroPlato/NeuroPlato.git"`, Python 3.10+) y la API `from_pretrained()`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de la misma categoría (modelos fundacionales de decodificación cerebral multimodal) con datos verificables de parámetros, contexto y licencia. No disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto; el modelo produce representaciones y predicciones, no texto libre.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni idiomas; no se especifica longitud de contexto.
- Restricciones de licencia: licencia MITNC-1.0 (MIT + NO CLAUDE), que prohíbe el uso con Claude; es necesario revisar el archivo LICENSE para los términos exactos antes de uso comercial.
- Caveats para producción: los resultados publicados corresponden a la media de dos ejecuciones de entrenamiento y este repositorio contiene solo una de ellas, por lo que las puntuaciones pueden diferir ligeramente; los resultados en ratón del artículo no están incluidos en este checkpoint; las reconstrucciones mostradas en las figuras de decodificación son ilustrativas y no forman parte del checkpoint; el rendimiento cae notablemente en participantes no vistos (25,9% top-1 en EEG frente a 96,3% en individuos entrenados).

## Enlaces

- Hugging Face: https://huggingface.co/NeuroPlato/neuroplato-base
- Artículo arXiv: https://arxiv.org/abs/2612.24909
- Página del proyecto: https://neuroplato.github.io
- Código en GitHub: https://github.com/NeuroPlato/NeuroPlato
- Demo en vivo: https://huggingface.co/spaces/NeuroPlato/NeuroPlato
- Licencia: https://huggingface.co/NeuroPlato/neuroplato-base/blob/main/LICENSE
