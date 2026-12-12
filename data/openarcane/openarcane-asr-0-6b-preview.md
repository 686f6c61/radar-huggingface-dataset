# openarcane/openarcane-asr-0.6b-preview

## Resumen

OpenArcane ASR 0.6B es un modelo experimental de reconocimiento automatico del habla (ASR) especializado en cuatro lenguas dravidicas de la India: kannada, malayalam, tamil y telugu. Lo desarrolla el usuario independiente openarcane a partir de Qwen/Qwen3-ASR-0.6B, sobre el que aplica un ajuste fino con adaptadores LoRA y una extension del tokenizador para cubrir los cuatro alfabetos nativos.

El modelo resuelve un problema concreto: la mayoria de sistemas ASR multilingues de proposito general rinden de forma desigual en lenguas indias del sur, con alfabetos propios y escasez relativa de datos de calidad. Esta ficha se publica como preview experimental, orientada a pruebas y a recoger feedback, y el propio autor desaconseja explicitamente su uso en produccion en este estado.

Con 0.6 mil millones de parametros, el modelo es lo bastante pequeno para ejecutarse en hardware modesto, lo que lo hace interesante para prototipos de transcripcion en entornos con recursos limitados. La licencia Apache-2.0, heredada del modelo base, facilita su evaluacion y experimentacion sin fricciones legales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen3-ASR; ajuste fino con LoRA) |
| Parametros totales | 0.6 mil millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Kannada (kn), malayalam (ml), tamil (ta), telugu (te); hindi, ingles, chino y japones del modelo base siguen funcionando pero no son el foco |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-0.6B, un sistema ASR de 0.6 mil millones de parametros, y se adapta mediante un ajuste fino con LoRA. Ademas del adaptador, se amplia el tokenizador para cubrir los cuatro sistemas de escritura objetivo (kannada, malayalam, tamil y telugu), de modo que la salida se genera directamente en escritura nativa.

El entrenamiento combina un conjunto amplio de corpus publicos: IndicVoices, Kathbath, SPRING-INX, FLEURS, Rasa, SYSPIN, IndicTTS (en variantes ingles, tamil y telugu), LibriTTS-R, AISHELL-1 y MUSAN. No se especifican en la informacion disponible el numero total de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la arquitectura interna del modelo base (tipo de encoder/decoder, atencion, etc.).

## Capacidades

- Transcripcion de voz a texto en kannada, malayalam, tamil y telugu, con salida en escritura nativa.
- Deteccion automatica del idioma, aunque el autor recomienda indicar el idioma explicitamente cuando se conoce.
- Entrada de audio como ruta de fichero o como tupla `(numpy_array, sample_rate)`.
- Interfaz de linea de comandos (`python inference.py clip.wav --language Telugu`) ademas de la API Python.
- Conserva cierta capacidad en hindi, ingles, chino y japones heredada del modelo base, aunque no es su objetivo.
- Insercion de puntuacion en los cuatro idiomas, con calidad irregular.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Prototipado de transcripcion para kannada, malayalam, tamil y telugu: el modelo permite montar un pipeline ASR funcional con muy pocos recursos y evaluar la viabilidad antes de invertir en un sistema mayor.
- Investigacion linguistica sobre lenguas dravidicas: util para generar transcripciones preliminares de corpus orales que luego se revisan manualmente, dado su tamano reducido y su licencia permisiva.
- Subtitulado experimental de contenido audiovisual en lenguas del sur de la India: el modelo produce texto en escritura nativa que puede servir como borrador para revision humana.
- Evaluacion comparativa de modelos ASR: al ser un ajuste LoRA sobre Qwen3-ASR, sirve como punto de referencia para medir el efecto del ajuste fino en lenguas de bajos recursos.
- Despliegue en entornos con GPU modestas o incluso CPU: con 0.6B de parametros y un repo de 0.2 GB, es viable en estaciones de trabajo sin aceleradores de gama alta para pruebas internas.
- Educacion y accesibilidad: transcripcion de material didactico o conversaciones en estas lenguas para generar apuntes o textos buscables, siempre con supervision humana por tratarse de un preview.
- Integracion en herramientas de investigacion via Python: la funcion `transcribe` y el cargador `load` permiten incorporar el modelo en cuadernos y scripts de analisis de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye ejemplos de audio seleccionados manualmente (FLEURS test e IndicVoices valid) en los que la salida coincide palabra por palabra con la referencia, pero el propio autor advierte que no son representativos del rendimiento tipico.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 0.6B de parametros, la inferencia en precision completa deberia caber holgadamente en GPU de consumo, aunque no se confirman cifras.
- GPU recomendadas: no especificadas; el codigo de inferencia usa GPU si esta disponible y, en caso contrario, CPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, aunque no se documentan requisitos minimos.
- Opciones de despliegue: script `inference.py` propio del repositorio, con dependencias `qwen-asr==0.0.6`, `peft==0.17.1` y `soundfile`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas foco | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| OpenArcane ASR 0.6B | 0.6B | Kannada, malayalam, tamil, telugu | no disponible | Apache-2.0 | Preview experimental |
| Qwen/Qwen3-ASR-0.6B | 0.6B | Multilingue general | no disponible | no disponible en la informacion | Modelo base estable |
| Otros ASR especializados en lenguas indias | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con alternativas especializadas en lenguas dravidicas no esta disponible en la informacion proporcionada. El referente inmediato es el modelo base Qwen3-ASR-0.6B, del que este modelo hereda arquitectura y licencia, y al que anade cobertura de escritura nativa para los cuatro idiomas objetivo.

## Limitaciones y advertencias

- Es un preview experimental: el autor advierte explicitamente de que pueden aparecer errores y desaconseja su uso en produccion.
- La puntuacion puede faltar o ser incorrecta, especialmente en las comas.
- Los numeros se generan como palabras en lugar de cifras (por ejemplo, "1200" se transcribe como "ಸಾವಿರದ ಇನ್ನೂರು").
- El habla conversacional y con ruido es mas dificil que el habla leida.
- La deteccion automatica de idioma es menos fiable, sobre todo en telugu y en clips muy cortos; se recomienda indicar el idioma.
- La extension del tokenizador y el ajuste LoRA pueden degradar el rendimiento en los idiomas del modelo base (hindi, ingles, chino, japones), que no son el foco.
- No se documentan sesgos especificos, pero al entrenar sobre corpus publicos de dominios concretos es probable que herede sus sesgos de dominio y de hablantes.
- Riesgo de alucinacion en audio ruidoso o fuera de dominio: no se cuantifica.
- Licencia Apache-2.0: permite uso comercial, pero el estado experimental hace arriesgado desplegarlo sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openarcane/openarcane-asr-0.6b-preview
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset Kathbath: https://huggingface.co/datasets/ai4bharat/kathbath
- Dataset Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- SPRINGLab (SPRING-INX e IndicTTS): https://huggingface.co/SPRINGLab
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset SYSPIN: https://vaani.iisc.ac.in/dataset/syspindataset
- IndicTTS English: https://huggingface.co/datasets/SPRINGLab/IndicTTS-English
- IndicTTS Tamil: https://huggingface.co/datasets/SPRINGLab/IndicTTS_Tamil
- IndicTTS Telugu: https://huggingface.co/datasets/SPRINGLab/IndicTTS_Telugu
- Dataset LibriTTS-R: https://huggingface.co/datasets/mythicinfinity/libritts_r
- Dataset AISHELL-1: https://huggingface.co/datasets/AISHELL/AISHELL-1
