# peach10/adsorbsample

## Resumen

AdsorbSample es un modelo de muestreo por difusión entrenado por energía para generar configuraciones de adsorbatos sobre superficies de catalizadores. Lo desarrolla el autor de Hugging Face `peach10` (repositorio de código asociado: `akhilapram/adsorbsample`) y se publica como un conjunto de checkpoints de un controlador de apenas 3,19 millones de parámetros. No es un modelo de lenguaje: es una herramienta de dominio científico orientada a química computacional y catálisis, concretamente al problema IS2RE (initial structure to relaxed energy) sobre el conjunto de datos OC20.

El modelo resuelve la generación de estructuras iniciales razonables de adsorbatos sobre slabs metálicos, un paso crítico y costoso en los flujos de trabajo de cribado catalítico de alto rendimiento. Se entrena primero con flow matching condicional sobre OC20 IS2RE (1120 épocas) y después con un entrenamiento de "Flow Sampling" guiado por energía hasta la época 1580. La relevancia actual radica en que sustituye o acelera los muestreos aleatorios y las relajaciones DFT costosas por un sampler amortizado y entrenado con señal energética.

El repositorio ocupa aproximadamente 0,1 GB y contiene únicamente pesos del controlador (sin estado del optimizador en el checkpoint principal), pensados para muestreo y evaluación. La licencia figura como "other" y el propio autor deja un TODO indicando que debe elegirse antes de publicar el repositorio, por lo que las condiciones de uso comercial no están definidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Controlador de difusión (flow matching) entrenado por energía para muestreo de adsorbatos; no es un transformer de lenguaje |
| Parametros totales | 3,19 M (controlador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantizacion | No disponible (pesos en punto flotante PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo científico, no lingüístico) |
| Licencia | other (TODO en la model card: pendiente de elegir, p. ej. CC-BY-4.0) |
| Formato de pesos | `.pt` (diccionarios PyTorch de tensores y enteros, cargables con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

AdsorbSample se compone de un controlador de difusión de 3,19 M de parámetros que actúa como sampler generativo de configuraciones de adsorbatos sobre superficies de catalizador. El entrenamiento tiene dos fases documentadas: primero un preentrenamiento de flow matching condicional sobre OC20 IS2RE durante 1120 épocas (checkpoint `flow_amortized_is2re_pretrain/checkpoints/epoch_1120.pt`, que conserva estado del optimizador y sirve de punto de partida), y después un entrenamiento de Flow Sampling guiado por energía hasta la época 1580 (checkpoint `adsorbsample_paper/checkpoints/epoch_1580.pt`, solo pesos del controlador). Ambos checkpoints contienen el mismo controlador.

Los datos de entrenamiento y evaluación son los slabs OC20-Dense y una caché de referencia UMA, publicados en Zenodo (DOI 10.5281/zenodo.25024054). La innovación técnica principal es el uso de señal energética durante el muestreo (energy-trained diffusion sampler), que orienta la generación hacia configuraciones de baja energía en lugar de muestrear de forma puramente geométrica. No se documentan en la información disponible detalles sobre número total de tokens, composición exacta del dataset, ni uso de RLHF/DPO (no aplicables a este dominio).

## Capacidades

- Generación de configuraciones iniciales de adsorbatos sobre superficies de catalizador (slabs) mediante muestreo por difusión.
- Muestreo guiado por energía: el controlador se entrena con señal energética para favorecer estructuras de baja energía.
- Preentrenamiento amortizado IS2RE: genera estructuras iniciales condicionadas a la combinación adsorbato-superficie.
- Integración en flujos de evaluación y entrenamiento mediante scripts del repositorio de código (`scripts/download_data.sh`, `scripts/train_adsorbslab.sh`).
- Carga segura de pesos con `torch.load(..., weights_only=True)` sin ejecución de código.
- No soporta tool calling, function calling, agentes, razonamiento multi-step lingüístico ni capacidades multilingües: es un modelo científico especializado, no un modelo de lenguaje.

## Casos de uso

- Cribado catalítico de alto rendimiento: generar estructuras iniciales de adsorbatos sobre cientos de superficies metálicas antes de la relajación DFT, reduciendo el número de relajaciones necesarias y el coste computacional del pipeline.
- Aceleración de flujos IS2RE: sustituir el muestreo aleatorio de configuraciones iniciales por un sampler amortizado entrenado, mejorando la tasa de estructuras iniciales cercanas al mínimo energético.
- Generación de datasets aumentados: producir configuraciones diversas de adsorbatos para entrenar o validar otros modelos de energía o de estructura, usando el checkpoint de Flow Sampling.
- Estudio de sensibilidad a la inicialización: comparar cómo distintas configuraciones iniciales generadas por el sampler afectan a la energía relajada final y a la estabilidad del mínimo encontrado.
- Reproducción de experimentos: cargar los checkpoints publicados con las configuraciones Hydra incluidas para reproducir los resultados del paper (pendiente de cita) y evaluar el controlador sobre OC20-Dense.
- Punto de partida para fine-tuning: reutilizar el checkpoint de preentrenamiento IS2RE (con estado del optimizador) como inicialización para nuevos entrenamientos de Flow Sampling sobre otros conjuntos de adsorbatos o superficies.
- Docencia e investigación en métodos generativos para química: estudiar un caso compacto (3,19 M de parámetros) de difusión guiada por energía aplicada a un problema científico concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima, inferior a 1 GB, dado que el controlador tiene 3,19 M de parámetros (unos 13 MB en fp32) y el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja son más que suficientes para el controlador.
- Cabe en cualquier GPU de consumo e incluso podría ejecutarse en CPU para muestreo de lotes pequeños, aunque no se documentan latencias.
- Opciones de despliegue: scripts propios del repositorio de código (PyTorch + Hydra); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de muestreo de adsorbatos por difusión guiados por energía, ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia "other" sin definir: la model card incluye un TODO explícito sobre la elección de licencia, por lo que el uso comercial no está autorizado de forma clara hasta que el autor la concrete.
- Modelo de dominio muy específico: solo genera configuraciones de adsorbatos sobre superficies de catalizador; no sirve para tareas de lenguaje, visión ni propósito general.
- Dependencia de los datos de referencia: el entrenamiento y la evaluación dependen de OC20-Dense y de la caché UMA alojada en Zenodo; sin esos datos no se puede reproducir el flujo completo.
- Cita pendiente: la model card marca la cita del paper como TODO, lo que dificulta la trazabilidad académica.
- Riesgo de sesgo hacia la distribución de OC20: el sampler puede generalizar mal a sistemas adsorbato-superficie fuera de la distribución de entrenamiento (metales o adsorbatos no representados).
- Checkpoint principal sin estado del optimizador: no permite reanudar el entrenamiento de Flow Sampling, solo muestreo y evaluación; para reanudar hay que partir del checkpoint de preentrenamiento.
- Sin información sobre cuantizaciones ni latencias: no se puede planificar un despliegue en producción con garantías de rendimiento sin medirlo.
- Riesgo de alucinación en sentido estricto no aplica, pero sí de generar configuraciones físicamente poco razonables si se usa fuera de su dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/peach10/adsorbsample
- Repositorio de código: https://github.com/akhilapram/adsorbsample
- Datos OC20-Dense y caché UMA (Zenodo): https://doi.org/10.5281/zenodo.25024054
- Paper: no disponible (TODO en la model card)
