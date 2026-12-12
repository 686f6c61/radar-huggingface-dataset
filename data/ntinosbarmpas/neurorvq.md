# ntinosbarmpas/NeuroRVQ

## Resumen

NeuroRVQ es una familia de modelos fundamentales para bioseriales (EEG, ECG, EMG y PPG) desarrollada por investigadores del Imperial College London, Cogitat, la Universidad Nacional y Kapodistriaca de Atenas, la Universidad Aristóteles de Tesalónica y la Northeastern University London. No es un modelo de lenguaje: es un tokenizador multimodal de bioseriales y un modelo fundacional asociado que aprende representaciones discretas de señales fisiológicas para tareas de interfaces cerebro-computador (BCI) y análisis clínico.

El problema que resuelve es la pérdida de dinámica de alta frecuencia en los tokenizadores convencionales de bioseriales. NeuroRVQ descompone la señal en representaciones específicas de frecuencia mediante convoluciones temporales multiescala, codifica cada escala en códebooks RVQ (residual vector quantization) jerárquicos y emplea una función de pérdida consciente de la fase de Fourier para respetar la topología circular de la fase espectral. El resultado es una reconstrucción de alta fidelidad que, según los autores, impulsa el rendimiento de los modelos fundacionales aguas abajo.

La relevancia actual radica en que los autores demuestran que la calidad del tokenizador es un factor crítico para el rendimiento de los modelos fundacionales de bioseriales: entrenando un modelo enmascarado simple sobre los tokens de NeuroRVQ (NeuroRVQ-FM) se alcanza un rendimiento competitivo o superior al de modelos específicos de modalidad existentes. El trabajo se presentó en NeurIPS 2026 y los pesos están publicados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador multiescala con convoluciones temporales + transformer encoder + códebooks RVQ jerárquicos por escala; modelo fundacional con predicción de tokens enmascarados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (operan sobre parches de series temporales multivariantes) |
| Tipos de cuantizacion | RVQ (residual vector quantization) multiescala; no se documentan cuantizaciones de pesos tipo GGUF/AWQ |
| Idiomas soportados | no aplica (modelo de bioseriales, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | .pt (PyTorch) para tokenizadores y modelos fundacionales |

## Arquitectura y entrenamiento

El tokenizador NeuroRVQ segmenta la serie temporal multivariante de entrada en parches que se codifican mediante un encoder temporal multiescala a varias resoluciones; las representaciones se combinan con un transformer encoder y se discretizan en tokens neurales a través de códebooks RVQ por escala. La decodificación reconstruye los parches de entrada usando el espectro de Fourier, y la función de pérdida incorpora un término consciente de la fase para respetar la topología circular de la fase espectral. El diseño es adaptable por modalidad: se ajustan la resolución temporal, el número y tamaño de los kernels temporales y la profundidad del RVQ según las características espectro-temporales de cada bioserial (EEG, ECG, EMG, PPG).

El modelo fundacional NeuroRVQ-FM opera sobre la representación tokenizada con predicción de tokens enmascarados y enmascaramiento simétrico. Los códebooks aprendidos sirven como objetivos de predicción durante el preentrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets ni si se emplearon RLHF/DPO (no aplicables en este dominio). Se publican versiones v1 y v1.5 para EEG y v1.5 para EMG, además de tokenizadores v1 para las cuatro modalidades.

## Capacidades

- Tokenización de bioseriales EEG, ECG, EMG y PPG en tokens neurales discretos.
- Reconstrucción de alta fidelidad de la señal original desde los tokens, preservando dinámica de alta frecuencia.
- Extracción de representaciones para modelos fundacionales mediante predicción de tokens enmascarados.
- Transferencia a tareas BCI aguas abajo: motor imagery, potenciales evocados (ERP), memoria, sueño y detección de ojos (según la tabla de rendimiento de la model card).
- Adaptación por modalidad mediante ajuste de resolución temporal, kernels y profundidad RVQ.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No dispone de capacidades multilingües ni de visión/audio convencionales.

## Casos de uso

- Decodificación de motor imagery en BCI: el tokenizador EEG convierte señales de electrocorticografía/EEG en tokens que alimentan un clasificador para interfaces cerebro-computador de rehabilitación, aprovechando la preservación de alta frecuencia.
- Monitorización de sueño: el modelo fundacional EEG v1.5 se usa para clasificar fases del sueño a partir de registros nocturnos, una de las cinco tareas evaluadas en la model card.
- Detección de potenciales evocados (ERP): útil en paradigmas P300 para sistemas de comunicación asistida, donde la fidelidad de reconstrucción de transitorios es crítica.
- Análisis de ECG para arritmias: el tokenizador ECG v1 permite comprimir latidos en tokens discretos y reconstruirlos, habilitando pipelines de telemonitorización con menor ancho de banda.
- Electromiografía para prótesis: el tokenizador y el modelo fundacional EMG v1.5 permiten decodificar patrones de activación muscular para control de prótesis de mano.
- Investigación en fisiología computacional: los códebooks RVQ sirven como representación intermedia para estudiar dinámicas neurales abstractas y dependencias de largo alcance.
- Fotopletismografía (PPG) para wearables: el tokenizador PPG v1 permite procesar señales de pulsioximetría en dispositivos de bajo consumo.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento aguas abajo para EEG con cinco tareas de clasificación (Motor, ERP, Memory, Sleep, Eyes) comparando por parámetros del backbone, pero los valores numéricos no están completos en la información proporcionada. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 2,5 GB, lo que sugiere que los pesos caben en GPUs consumer de 8-12 GB, pero no se confirma.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: probablemente sí por el tamaño del repo, pero no confirmado.
- Opciones de despliegue: PyTorch nativo (pesos .pt); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Modalidad | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroRVQ | EEG, ECG, EMG, PPG | no disponible | no disponible | no disponible | Hugging Face (.pt) |
| Modelos fundacionales específicos de modalidad citados por los autores | EEG/EMG | no disponible | no disponible | no disponible | no disponible |

La model card afirma que NeuroRVQ-FM logra un rendimiento competitivo o superior frente a modelos fundacionales específicos de modalidad existentes, pero no se detallan los nombres ni las cifras en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni código; su evaluación debe hacerse en tareas de bioseriales.
- La licencia no está especificada, lo que impide confirmar el uso comercial.
- No se documentan sesgos, pero los datasets de bioseriales pueden reflejar sesgos demográficos y de adquisición (equipos, poblaciones).
- Riesgo de alucinación no aplicable en el sentido de LLM, pero sí de reconstrucciones inexactas en señales fuera de distribución.
- El rendimiento depende de la calidad y del preprocesamiento de la señal (frecuencia de muestreo, filtrado, artefactos).
- Los benchmarks publicados en la model card están incompletos en la información disponible; no se deben asumir cifras.
- La versión v1.5 solo está disponible para EEG y EMG; ECG y PPG solo tienen tokenizador v1.

## Enlaces

- Hugging Face: https://huggingface.co/ntinosbarmpas/NeuroRVQ
- arXiv: https://arxiv.org/abs/2510.13068v5
- Página del proyecto: https://neurorvq.github.io
- NeurIPS 2026: https://neurips.cc/virtual/2026/loc/sydney/poster/149661
- Web del autor principal: https://www.barmpas.com
