# Synapsr/komz-max-v5

## Resumen

Komz Max v0.5 es un modelo de reconocimiento automatico del habla (ASR) especializado en breton (con las cuatro variantes dialectales, incluida el gwenedeg o vannetais) y en frances bilingue, desarrollado por Synapsr dentro de la familia Komz. Se distribuye como un fine-tune de Whisper Large v3 Turbo convertido a CTranslate2 y empaquetado para la libreria faster-whisper, por lo que funciona como sustituto directo en cualquier pipeline que ya use faster-whisper. Resuelve un problema concreto: la escasez de sistemas ASR fiables para una lengua minorizada como el breton, donde los modelos genericos de Whisper presentan tasas de error muy elevadas.

El modelo se presenta como la version insignia de servidor de la familia Komz (v0.5), con un enfoque explicito en precision maxima y en la robustez frente a bucles de repeticion, un fallo tipico de Whisper en lenguas de bajos recursos. Incorpora variantes FP16 (1,62 GB) e INT8 (819 MB) y admite un prompt inicial para forzar la variante dialectal, lo que mejora los resultados en gwenedeg. Su licencia MIT facilita el uso comercial y la integracion en productos.

La relevancia actual radica en que demuestra que un fine-tune bien curado sobre Whisper Large v3 Turbo puede reducir el WER en breton en mas de 13 puntos frente a alternativas publicas, manteniendo un coste de inferencia bajo gracias a la arquitectura turbo y a la cuantizacion INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3 Turbo), convertido a CTranslate2 |
| Parametros totales | no disponible (heredados de Whisper Large v3 Turbo; el autor no declara cifra) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio tipica de Whisper de 30 s por segmento) |
| Tipos de cuantizacion | FP16 (1,62 GB) e INT8 (819 MB) |
| Idiomas soportados | Breton (br, incluye gwenedeg/vannetais) y frances (fr) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (compatible con faster-whisper); no se distribuyen safetensors ni GGUF |
| Modelo base | Synapsr/komz-max-v0.4 (a su vez fine-tune de Whisper Large v3 Turbo) |
| Tamano del repositorio | 2,4 GB |
| Libreria | faster-whisper |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo parte de Whisper Large v3 Turbo, un transformer encoder-decoder con atencion completa en el encoder y decodificacion autoregresiva, optimizado para reducir el numero de capas del decoder y acelerar la inferencia. Synapsr realiza un fine-tune sobre su version previa komz-max-v0.4, orientado especificamente al breton y al frances bilingue, y posteriormente convierte los pesos a CTranslate2 para su uso con faster-whisper. El autor declara que los manifiestos de entrenamiento tienen cero solapamiento de hablante, episodio, audio y texto con los conjuntos de evaluacion, lo que refuerza la validez de los resultados reportados.

Los datos de entrenamiento no se detallan en la informacion disponible (numero de tokens, composicion exacta del corpus, uso de RLHF o DPO). La model card menciona que los conjuntos de evaluacion publicos combinan archivos dialectales rurales BSDB/CRBC (91,8 %) y Lingua Libre (7,7 %), lo que sugiere que el entrenamiento se apoya en corpus similares de breton. Una innovacion practica destacable es el uso de `initial_prompt="Gwenedeg"` para condicionar la decodificacion hacia la variante vannetais, con una mejora medible en WER y CER, ademas de la ausencia declarada de bucles de repeticion en los conjuntos de prueba.

## Capacidades

- Transcripcion de voz a texto en breton con cobertura de las cuatro variantes dialectales, incluida el gwenedeg o vannetais.
- Transcripcion bilingue breton-frances, con resultados reportados en un conjunto de prueba de radio francesa bilingue.
- Soporte de prompt inicial para forzar variante dialectal o sesgar la decodificacion.
- Decodificacion con beam search configurable (los benchmarks usan beam=5 y beam=1).
- Ejecucion en FP16 e INT8 con perdida minima de precision (diferencias de WER inferiores a 0,5 puntos en la mayoria de conjuntos).
- Integracion directa con faster-whisper y CTranslate2, incluida la API de transcripcion por segmentos con marcas de tiempo opcionales (`without_timestamps=True` en la configuracion primaria).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades de vision, audio generativo ni modo thinking.

## Casos de uso

- Subtitulado y transcripcion de archivos de radio en breton: el modelo esta entrenado y evaluado sobre emisiones de radio (Selaou-Expert-Clean, Selaou-Gold), por lo que es adecuado para generar subtitulos de archivos audiovisuales en lengua bretona con un WER en torno al 14 %.
- Digitalizacion de archivos orales dialectales: con el prompt `Gwenedeg` se obtiene un WER del 12,50 % en material vannetais ciego, lo que lo hace util para proyectos de preservacion de patrimonio oral en variantes rurales (BSDB/CRBC).
- Atencion al cliente bilingue breton-frances: al soportar ambos idiomas y funcionar con faster-whisper, puede integrarse en sistemas de transcripcion de llamadas o asistentes de voz para administraciones y servicios publicos en Bretana.
- Investigacion linguistica y corpus: la baja tasa de CER (en torno al 4-8 % en varios conjuntos) permite generar transcripciones utilizables para anotacion, busqueda y analisis de corpus orales.
- Accesibilidad en directo: con la variante INT8 (819 MB) y decodificacion beam=1 (WER 4,75 % en Common Voice 22.0) puede desplegarse en servidores modestos para subtitulado casi en tiempo real.
- Integracion en pipelines existentes de Whisper: al ser un drop-in replacement de faster-whisper, sustituye al modelo generico en produccion sin cambios de codigo, mejorando la precision en breton de forma inmediata.
- Transcripcion de contenido multimedia frances con sesgo breton: el conjunto French Radio 20 Blind arroja un WER del 11,28 %, adecuado para emisiones bilingues o con code-switching.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente). Configuracion primaria: FP16, beam=5, `without_timestamps=True`.

| Conjunto de evaluacion | Segmentos | Metrica | FP16 | INT8 |
|---|---|---|---|---|
| Selaou-Expert-Clean Breton Radio Test | 365 | WER | 14,09 % | 14,42 % |
| Selaou-Expert-Clean Breton Radio Test | 365 | CER | 7,58 % | 7,76 % |
| Selaou-Gold v1 Breton Radio Test | 410 | WER | 14,11 % | 14,42 % |
| Selaou-Gold v1 Breton Radio Test | 410 | CER | 7,54 % | 7,72 % |
| Selaou-Vannetais-Eval Blind Gwenedeg (prompt=Gwenedeg) | 559 | WER | 12,50 % | 12,62 % |
| Selaou-Vannetais-Eval Blind Gwenedeg (prompt=Gwenedeg) | 559 | CER | 4,42 % | 4,50 % |
| Selaou-Vannetais-Eval Blind Gwenedeg (sin prompt) | 559 | WER | 13,28 % | no disponible |
| Selaou-Vannetais-Eval Blind Gwenedeg (sin prompt) | 559 | CER | 4,64 % | no disponible |
| Public Gold Breton Dev (completo) | 2.725 | WER | 37,40 % | 37,48 % |
| Public Gold Breton Dev (completo) | 2.725 | CER | 20,09 % | 20,23 % |
| Public Gold Breton Dev (slice 600, paridad v4) | 600 | WER | 39,15 % | no disponible |
| Mozilla Common Voice 22.0 Breton Test | 2.865 | WER | 5,55 % | 5,37 % (beam=5) / 4,75 % (beam=1) |
| Mozilla Common Voice 22.0 Breton Test | 2.865 | CER | 1,34 % | no disponible |
| French Radio 20 Blind Bilingual Test | 20 | WER | 11,28 % | 11,47 % |
| French Radio 20 Blind Bilingual Test | 20 | CER | 5,32 % | 5,29 % |

Comparaciones declaradas por el autor: en el slice de 600 segmentos de Public Gold, Komz Max v0.5 (39,15 % WER) supera a Komz Max v0.4 (46,03 %) en 6,88 puntos y a `Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton` (52,21 % WER / 29,79 % CER) en 13-15 puntos de WER y 9,7 puntos de CER. En Selaou-Vannetais-Eval, v0.5 (12,50 % WER) mejora a v0.4 (32,77 % WER) en 20,27 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en FP16 y 1 GB en INT8, mas el overhead de activaciones y del audio de entrada (Whisper procesa ventanas de 30 s).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas. Para despliegues de alto volumen, A100/H100 con CTranslate2 permiten mayor paralelismo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 2060 en adelante) e incluso en CPU con INT8 para cargas moderadas.
- Opciones de despliegue: faster-whisper (nativo), CTranslate2, y servidores compatibles con la API de faster-whisper. No se distribuyen pesos en formato GGUF, por lo que llama.cpp y Ollama no son aplicables directamente.
- Latencia y throughput: no disponibles de forma oficial. La arquitectura turbo y la cuantizacion INT8 reducen el coste respecto a Whisper Large v3 estandar, con una degradacion de precision inferior a 0,5 puntos de WER en la mayoria de conjuntos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER breton (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz Max v0.5 | no disponible (base Whisper Large v3 Turbo) | ventanas de 30 s | 37,40 % (Public Gold), 12,50 % (Vannetais), 5,55 % (CV22) | MIT | Hugging Face, faster-whisper |
| Komz Max v0.4 | no disponible | ventanas de 30 s | 46,03 % (slice 600 Public Gold), 32,77 % (Vannetais) | MIT | Hugging Face |
| Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton | no disponible (Whisper Large v3 Turbo) | ventanas de 30 s | 52,21 % WER / 29,79 % CER (slice 600 Public Gold) | no disponible en la informacion | Hugging Face |
| Whisper Large v3 Turbo (generico) | no disponible | ventanas de 30 s | no disponible (referencia base) | MIT (OpenAI) | Hugging Face, multiple runtime |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El WER en el conjunto Public Gold completo (37,40 %) es elevado en terminos absolutos; el rendimiento varia mucho segun el dominio y la calidad del audio.
- El conjunto Common Voice 22.0 tiene una advertencia explicita en la model card sobre su caveat; no debe tomarse como medida representativa de audio espontaneo.
- El modelo solo cubre breton y frances; no es multilingue general y puede degradarse con otros idiomas o con code-switching no contemplado.
- Riesgo de alucinacion y bucles de repeticion: el autor declara cero bucles en los conjuntos de prueba, pero este comportamiento puede reaparecer en audio ruidoso o fuera de dominio.
- No dispone de marcas de tiempo por defecto en la configuracion primaria (`without_timestamps=True`); si se necesitan, deben activarse explicitamente.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda conservar el aviso de copyright y validar el rendimiento en el dominio concreto de produccion.
- El modelo no es adecuado para tareas de generacion de texto, razonamiento, codigo o agentes; su uso esta limitado a ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-max-v5
- Modelo base: https://huggingface.co/Synapsr/komz-max-v0.4
- Sitio oficial de Komz: https://komz.synapsr.io
- faster-whisper (repositorio): https://github.com/SYSTRAN/faster-whisper
- Modelo comparado Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton: https://huggingface.co/Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton
- Mozilla Common Voice 22.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_22_0
