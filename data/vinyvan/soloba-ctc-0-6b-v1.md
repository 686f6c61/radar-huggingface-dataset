# VinyVan/soloba-ctc-0.6b-v1

## Resumen

soloba-ctc-0.6b-v1 es un modelo de reconocimiento automático del habla (ASR) para bambara (`bm`), un ajuste fino de RobotsMali/soloba-ctc-0.6b-v0 sobre el subconjunto revisado por humanos del conjunto de datos RobotsMali/kunkado. Lo publica el usuario VinyVan en Hugging Face y se apoya en el trabajo del proyecto RobotsMali-AI, con una arquitectura FastConformer con decodificador convolucional y pérdida CTC de aproximadamente 600 millones de parametros.

El modelo resuelve la transcripcion de audio mono de bambara, un idioma con recursos limitados en el que los modelos multilingues generalistas suelen tener un rendimiento pobre. Su relevancia radica en que ofrece un punto de partida ligero y reentrenable con NeMo para investigacion y desarrollo de ASR de bajos recursos, con metricas publicadas (WER del 42,80 % en Kunkado y del 40,19 % en Nyana Eval).

Se trata de un esfuerzo de investigacion en curso: el propio autor advierte de que el modelo aun no generaliza bien entre todos los dialectos y condiciones de habla, y de que no produce de forma consistente mayusculas ni puntuacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + decodificador convolucional con perdida CTC |
| Parametros totales | ~0,6B (600 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entrada de audio mono remuestreada a 16 kHz |
| Tipos de cuantizacion | no disponible (pesos PyTorch/NeMo en el repositorio, 2,4 GB) |
| Idiomas soportados | bambara (`bm`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch / NeMo (`.nemo`), no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo emplea un encoder FastConformer, una variante optimizada de Conformer con downsampling convolucional depthwise-separable de factor 8x, seguido de un decodificador convolucional entrenado con CTC. El tokenizador se entreno sobre las transcripciones de texto del conjunto de entrenamiento de RobotsMali/kunkado con el script oficial de NeMo (`process_asr_text_tokenizer.py`).

El ajuste fino se realizo con NVIDIA NeMo durante 162.445 pasos sobre el modelo base RobotsMali/soloba-ctc-0.6b-v0. El conjunto de datos de ajuste es el subconjunto revisado por humanos de kunkado, con unas 40 horas de voz bambara transcrita; los textos se normalizaron con la libreria `bambara-normalizer` (normalizacion de numeros, eliminacion de puntuacion y de etiquetas) antes del entrenamiento. No se indica en la informacion disponible el uso de RLHF ni DPO.

## Capacidades

- Reconocimiento automatico del habla en bambara sobre audio mono en formato wav, remuestreado internamente a 16 kHz.
- Transcripcion de voz con salida en texto plano (objeto hipotesis con atributo de texto en NeMo >= 2.3).
- Ajuste fino adicional posible con NVIDIA NeMo (`pip install nemo-toolkit['asr']`).
- No soporta tool calling, agentes, vision, audio mas alla de la transcripcion ni razonamiento multi-paso.
- No genera puntuacion ni mayusculas de forma consistente y no emite etiquetas de eventos acusticos presentes en las transcripciones de Kunkado.

## Casos de uso

- Transcripcion de audios de investigacion en bambara: el modelo acepta wav mono a 16 kHz y devuelve transcripciones en NeMo, util para procesar corpus de campo y medir calidad base antes de entrenar variantes propias.
- Linea base para ajuste fino de ASR en idiomas de bajos recursos: al partir de un checkpoint de 600 millones de parametros con FastConformer-CTC, sirve como inicializacion para nuevos datasets de bambara o de idiomas cercanos.
- Creacion de conjuntos de datos etiquetados: se puede usar para preanotar audio y luego revisar manualmente, reduciendo el coste de anotacion en proyectos comunitarios.
- Prototipado de interfaces de voz en entornos sin conectividad: al ser un modelo de 0,6B con pesos de 2,4 GB, es desplegable en hardware modesto para demos de dictado o busqueda por voz en bambara.
- Evaluacion comparativa de sistemas ASR: sirve como referencia publicada (WER 42,80 % en Kunkado y 40,19 % en Nyana Eval) contra la que comparar modelos nuevos en el mismo idioma.
- Investigacion linguistica y documentacion de lenguas: ayuda a digitalizar grabaciones orales y a estudiar variacion dialectal, siempre con revision humana por el WER actual.
- Integracion en pipelines de NeMo: se puede cargar con `ASRModel.from_pretrained` y encadenar con el toolkit para lotes de audio, aunque el modelo no ofrece decodificacion especulativa ni aceleracion especifica.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Decodificacion | WER (%) | CER (%) |
|---|---|---|---|
| Kunkado (test) | CTC | 42,80 | 24,92 |
| Nyana Eval (test) | CTC | 40,19 | 20,94 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,6B de parametros en PyTorch FP32 serian unos 2,4 GB de pesos mas activaciones y memoria de audio, y en FP16/BF16 aproximadamente 1,2 GB.
- GPU recomendadas: no se indica ninguna en la informacion; por tamano, cabe en GPU consumer como RTX 3060/4060/4090 y tambien en A100/H100 para lotes grandes.
- Caben en consumer GPU: si, el checkpoint completo (2,4 GB en el repositorio) entra en GPUs consumer con 8 GB o mas; CUDA es necesaria para NeMo.
- Opciones de despliegue: NVIDIA NeMo (`nemo_asr.models.ASRModel.from_pretrained`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| soloba-ctc-0.6b-v1 | ~0,6B (FastConformer-CTC) | audio mono 16 kHz | WER 42,80 % (Kunkado), 40,19 % (Nyana Eval) | CC-BY-4.0 | Hugging Face, formato NeMo |
| RobotsMali/soloba-ctc-0.6b-v0 | ~0,6B (FastConformer-CTC) | audio mono 16 kHz | no disponible | no disponible | Hugging Face, modelo base |
| Otros modelos ASR para bambara | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no generaliza de forma uniforme entre todos los dialectos y condiciones de habla; es un esfuerzo de investigacion en curso.
- Riesgo de alucinacion y errores de transcripcion elevados: WER por encima del 40 % en los dos conjuntos evaluados.
- No produce mayusculas ni puntuacion de manera consistente y no emite etiquetas de eventos acusticos.
- Soporte limitado a un solo idioma (`bm`) y a audio mono remuestreado a 16 kHz.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el autor indica que el modelo se publica principalmente con fines de investigacion.
- Los resultados de benchmarks no estan verificados y el informe de evaluacion humana esta pendiente.
- No se recomienda su uso en produccion sin una revision humana y un ajuste adicional segun el dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VinyVan/soloba-ctc-0.6b-v1
- Modelo base: https://huggingface.co/RobotsMali/soloba-ctc-0.6b-v0
- Conjunto de datos: https://huggingface.co/datasets/RobotsMali/kunkado
- Codigo de ajuste: https://github.com/RobotsMali-AI/bambara-asr/
- Documentacion de FastConformer en NeMo: https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer
- Script del tokenizador: https://github.com/NVIDIA/NeMo/blob/main/scripts/tokenizers/process_asr_text_tokenizer.py
- Libreria de normalizacion: https://pypi.org/project/bambara-normalizer/
- Repositorio de NeMo: https://github.com/NVIDIA/NeMo
