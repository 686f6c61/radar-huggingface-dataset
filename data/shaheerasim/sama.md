# shaheerasim/SAMA

## Resumen

SAMA es un modelo de reconocimiento automático del habla (ASR) desarrollado por el usuario shaheerasim a partir de Whisper Large V3 Turbo de OpenAI, adaptado mediante Low-Rank Adaptation (LoRA). Su objetivo es transcribir audio en el que se alterna urdu e inglés (code-switching), con especial atención al vocabulario técnico de entrevistas y conversaciones profesionales. La particularidad principal es que escribe el urdu en su grafía nativa (árabe-urdu) mientras conserva los términos técnicos en inglés en alfabeto latino.

El modelo presenta dos formas de distribución: un adaptador PEFT en safetensors para cargar con Transformers y PEFT, y un modelo CTranslate2 en INT8 optimizado para CPU usable con faster-whisper. Sobre el modelo base, el autor reporta una reducción drástica del error de palabra en sus benchmarks: 8,13 % WER frente al 65,27 % de Whisper Turbo en 78 entrevistas técnicas reservadas, y 17,75 % WER frente al 71,35 % en 96 grabaciones externas de code-switching natural.

Su relevancia práctica es doble: cubre un hueco poco atendido (ASR técnico en urdu-inglés, con terminología que suele transcribirse mal) y lo hace con un despliegue ligero (782,31 MiB en INT8) con una aceleración medida de 1,82x en CPU respecto al modelo base local (referencia: base local, "local Whisper Turbo").

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Large V3 Turbo (encoder-decoder transformer) con adaptadores LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador LoRA se publica sobre Whisper Large V3 Turbo; el modelo base tiene 809 M según la documentación de OpenAI, dato externo a la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como valor numérico; segun la documentación, acepta grabaciones cortas y largas mediante detección automática de idioma, lo que corresponde a la ventana de 30 s de Whisper con troceado para audio largo |
| Tipos de cuantizacion | PEFT en safetensors (precisión del adaptador: no disponible; los ejemplos cargan la base en float32); CTranslate2 INT8 para CPU (782,31 MiB) |
| Idiomas soportados | Urdu (grafía nativa) e inglés (términos técnicos en latín); detección automática de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (raíz del repositorio y `adapter/`), CTranslate2 INT8 (`ctranslate2/`) |

## Arquitectura y entrenamiento

SAMA no entrena un modelo desde cero: aplica LoRA sobre Whisper Large V3 Turbo de OpenAI y publica el adaptador (relación `adapter` con respecto al modelo base `openai/whisper-large-v3-turbo`). El resultado es un encoder-decoder estándar de Whisper afue investigado en el decodificador y, probablemente, en las proyecciones del encoder; la configuración detallada de los adaptadores está en la configuración LoRA del repositorio, que la model card no reproduce. El modelo se distribuye en dos formatos: PEFT con safetensors para Transformers/PEFT, y un CTranslate2 INT8 que el autor describe como orientado a CPU y que ocupa 782,31 MiB.

Los datasets declarados son `ASLP-lab/UrduSpeech` y `Shzaib/SpecDox-Dataset`, orientados a habla técnica y code-switching urdu-inglés. No se indican el número de horas de audio, la composición exacta del dataset ni si hubo pasos de ajuste con RLHF/DPO (improcedente en un ASR). Tampoco se describe la hiperparametrización del LoRA (rango, alpha, módulos objetivo, épocas) ni la estrategia de congelado.

Como detalle técnico destacable, el autor publica `deployment_config.json` con ajustes de decodificación validados en CPU (`beam_size=5`, temperaturas de 0,0 a 1,0, `compression_ratio_threshold=2,4`, `log_prob_threshold=-1,0`, `no_speech_threshold=0,6`, `condition_on_previous_text=False`, sin prompt inicial) y `SHA256SUMS.json` para verificar la integridad de los artefactos. También se documenta que la conversión a CTranslate2 y el paso a INT8 incrementan el WER en 0,086 puntos porcentuales respecto al adaptador de investigación; el autor advierte que es una comparación agregada y no prueba de salidas idénticas.

## Capacidades

- Transcripción automática de voz (ASR) en urdu e inglés, con detección automática de idioma.
- Code-switching urdu-inglés: escribe el urdu en grafía nativa y mantiene los términos técnicos en inglés con alfabeto latino.
- Reconocimiento de terminología técnica de entrevistas y entornos profesionales: 96,04 % de recuperación de términos técnicos con el modelo INT8 en el benchmark principal.
- Manejo de audio corto y largo mediante el script de ejemplo `examples/transcribe_transformers.py` con troceado automático y entrada a 16 kHz.
- Decodificación robusta configurada (temperaturas ascendentales, umbrales de compresión y de probabilidad de log) para reducir alucinaciones en segmentos dudosos.
- Con timestamps a nivel de segmento (`without_timestamps=False` en el ejemplo); timestamps por palabra opcionales (`word_timestamps=False`).
- No es un modelo de chat ni de texto: no soporta tool calling, ni razonamiento multi-paso, ni visión, ni agentes. Es exclusivamente un modelo de reconocimiento del habla.
- Despliegue en dos ecosistemas: Transformers+PEFT (GPU o CPU) y faster-whisper/CTranslate2 (CPU, INT8).

## Casos de uso

- Transcripción de entrevistas técnicas bilingües urdu-inglés: el modelo está entrenado precisamente con `Shzaib/SpecDox-Dataset` y grabaciones de entrevistas técnicas; en 78 entrevistas reservadas reduce el WER de 65,27 % (Whisper Turbo) a 8,13 % y mantiene 96,04 % de recuperación de términos técnicos en INT8, lo que evita que nombres de conceptos de programación queden mal transcritos.
- Subtitulado y documentación de charlas o clases en urdu con terminología inglesa: el code-switching se resuelve escribiendo el urdu en su grafía y los términos técnicos en latín, de modo que la transcripción es legible para hablantes nativos sin necesidad de transliterar.
- Transcripción de soporte técnico y atención al cliente en centros de contacto paquistaníes: el modelo tolera el habla natural mezclada (17,75 % WER en 96 grabaciones externas de code-switching natural) y se puede desplegar en CPU con INT8 para procesar colas de llamadas sin GPU dedicada.
- Integración en pipelines de actas y notas de reuniones de equipos de desarrollo en urdu-inglés: el CTranslate2 INT8 de 782,31 MiB cabe en servidores modestos y la decodificación robusta con `condition_on_previous_text=False` limita la propagación de errores en audio largo.
- Preprocesado de corpus de habla para investigación en NLP urdu: el adaptador LoRA se puede cargar con Transformers+PEFT y permite generar transcripciones etiquetadas por idioma a escala, con la ventaja de que el formato de salida es homogéneo (urdu nativo + inglés latino).
- Evaluación de calidad de modelos ASR en entornos de code-switching: los benchmarks publicados (seis conjuntos, con subconjuntos de urdu estándar y inglés paquistaní) sirven como referencia reproducible; el repositorio incluye `SHA256SUMS.json` y `deployment_config.json` para fijar versiones y ajustes de decodificación.
- Dictado de notas técnicas en dispositivos sin GPU: la versión INT8 con faster-whisper (1,82x de aceleración en CPU frente al modelo base local) permite ejecutar la transcripción en portátiles convencionales con `cpu_threads=4`.

## Benchmarks y rendimiento

Resultados reportados por el autor (WER a nivel de corpus, normalización simétrica de texto, detección automática de idioma, sin prompt inicial):

| Benchmark | Grabaciones | Whisper Turbo WER | SAMA WER |
|---|---:|---:|---:|
| Entrevistas reservadas (principal) | 78 | 65,27 % | 8,13 % |
| Reto avanzado (referencias provisionales) | 30 | 60,70 % | 10,56 % |
| Habla externa (total) | 148 | 67,60 % | 18,31 % |
| Code-switching natural | 96 | 71,35 % | 17,75 % |
| Urdu estándar (subconjunto) | 36 | 78,31 % | 24,89 % |
| Inglés paquistaní (subconjunto) | 16 | 6,15 % | 5,15 % |

Despliegue INT8 (mismas 78 grabaciones de 5.828 palabras de referencia):

| Metrica | Whisper Turbo local | SAMA INT8 |
|---|---:|---:|
| WER | 58,39 % | 8,22 % |
| CER | 51,55 % | 3,88 % |
| Errores de palabra | 3.403 | 479 |

El autor señala que SAMA tuvo menos errores de palabra en cada una de las 78 grabaciones y que la pérdida de calidad al pasar al modelo INT8 fusionado y convertido es de 0,086 puntos porcentuales de WER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada. Como referencia estructural, el adaptador PEFT se carga sobre Whisper Large V3 Turbo (modelo base de 809 M de parámetros según la documentación externa de OpenAI); en ese caso los ejemplos cargan el modelo base en `float32`, por lo que el consumo depende de la GPU. La variante INT8 CTranslate2 ocupa 782,31 MiB en disco y está pensada para CPU.
- GPU recomendadas: no disponibles en la información proporcionada. Los ejemplos soportan ejecución en CUDA o CPU (`device = "cuda" if torch.cuda.is_available() else "cpu"`).
- Uso en GPU de consumo: no se indica compatibilidad ni probada en modelos concretos; la ruta prevista por el autor es CPU con INT8 y faster-whisper.
- Opciones de despliegue: Transformers + PEFT (`transformers==4.57.3`, `peft==0.18.0`, `accelerate==1.12.0`) y faster-whisper (`faster-whisper==1.2.1`, `ctranslate2==4.9.0`) con el directorio `ctranslate2/`. También es compatible con el formato Whisper de CTranslate2, que otras herramientas suelen consumir; no se mencionan vLLM ni TGI (no aplican a un ASR encoder-decoder).
- Latencia y throughput: el autor reporta una aceleración medida de 1,82x en CPU sobre el modelo base local en el benchmark principal, sin dar latencias absolutas por audio ni segundos de audio por segundo. Configuración de referencia: `device="cpu"`, `compute_type="int8"`, `cpu_threads=4`, `num_workers=1`, `beam_size=5`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| SAMA (shaheerasim) | Adaptador LoRA sobre Whisper Large V3 Turbo | Ventana de 30 s de Whisper, audio largo por troceado | Urdu (nativo) e inglés (code-switching) | Apache 2.0 | 8,13 % WER en entrevistas; 17,75 % en code-switching natural |
| Whisper Large V3 Turbo (OpenAI) | ~809 M (dato externo a la ficha) | Ventana de 30 s, audio largo por troceado | 99 idiomas | MIT (dato externo a la ficha) | 65,27 % WER en entrevistas; 71,35 % en code-switching natural (según las mediciones del autor) |
| Modelo base `openai/whisper-large-v3-turbo` con adaptador PEFT | No disponible | Igual que el base | Urdu e inglés | Apache 2.0 | Ver fila anterior: es el punto de partida que SAMA reduce |

No se han identificado en la información disponible otras alternativas especializadas en code-switching urdu-inglés para comparar de forma directa. La comparación relevante es, por tanto, SAMA frente a su propio modelo base: la mejora de WER es de 57,14 puntos porcentuales en el benchmark principal y de 53,6 puntos en code-switching natural, según cifras del autor.

## Limitaciones y advertencias

- Sesgo de dominio: el ajuste se hizo para habla técnica y entrevistas; el rendimiento en urdu estándar baja al 24,89 % WER y en inglés paquistaní sube al 5,15 % WER (mejor, pero el modelo está afinado para code-switching, no para inglés general). Para urdu coloquial sin términos técnicos o para inglés nativo, el modelo base puede ser competitivo o mejor.
- Riesgo de alucinación: al ser un modelo Whisper, hereda la tendencia a inventar texto en segmentos con ruido, silencios o música. La configuración recomendada (`no_speech_threshold=0,6`, `compression_ratio_threshold=2,4`, `condition_on_previous_text=False`, temperaturas ascendentes) mitiga este riesgo, pero no lo elimina.
- Sensibilidad a la normalización: el WER publicado usa normalización simétrica y es sensible a diferencias de sistema de escritura (urdu nativo frente a transliteración latina). Comparar resultados con otros trabajos sin aplicar la misma normalización infla o reduce artificialmente las cifras.
- Limitaciones de contexto: la ventana de atención es de 30 s (propia de Whisper) y el audio largo depende del troceado del script; no hay una ventana de contexto de texto extendida. No hay soporte de timestamps por palabra activado por defecto.
- Licencia: Apache 2.0 para el adaptador y los artefactos publicados; el uso comercial está permitido siempre que se respeten las condiciones de la licencia (atribución y aviso). El modelo base de OpenAI tiene su propia licencia (MIT según su documentación externa), que también debe cumplirse al redistribuir.
- En el benchmark principal, el modelo INT8 tiene un WER de 8,22 % frente al 8,13 % del adaptador de investigación: pérdida pequeña pero no nula. El autor advierte de que su comparación es agregada y no aísla el efecto de la cuantización.
- El reto avanzado (30 grabaciones) tiene referencias provisionales, según el propio autor; sus resultados deben tomarse con cautela.
- El modelo es poco probado por la comunidad: 18 descargas y 1 me gusta en el momento de la ficha, con creación del 28 de diciembre de 2026 y actualización del 29 de diciembre de 2026. No hay terceros independientes que hayan validado los resultados.
- No es un modelo de propósito general de texto: no genera respuestas, no usa herramientas ni razona. Cualquier uso fuera de ASR es incorrecto.
- La model card no detalla hiperparámetros de LoRA, composición exacta de los datasets ni horas de audio, lo que dificulta reproducir el entrenamiento.
- Los archivos de ejemplos mencionan versiones fijadas (`transformers==4.57.3`, `peft==0.18.0`, `accelerate==1.12.0`, `faster-whisper==1.2.1`, `ctranslate2==4.9.0`); versiones más recientes pueden cambiar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/shaheerasim/SAMA
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset UrduSpeech: https://huggingface.co/datasets/ASLP-lab/UrduSpeech
- Dataset SpecDox: https://huggingface.co/datasets/Shzaib/SpecDox-Dataset
- Ejemplo de transcripción con Transformers: `examples/transcribe_transformers.py` dentro del repositorio de Hugging Face.
