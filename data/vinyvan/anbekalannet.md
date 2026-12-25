# VinyVan/anbekalanNet

## Resumen

anbekalanNet es un modelo de reconocimiento automático del habla (ASR) en lengua bambara (código `bm`) desarrollado por el usuario VinyVan como ajuste fino del checkpoint `RobotsMali/stt-bm-quartznet15x5-v2`. Emplea la arquitectura convolucional QuartzNet 15x5 con unas 18 millones de parámetros y se entrenó con pérdida CTC mediante NVIDIA NeMo, orientado a la transcripción de materiales de lectura infantil en bambara.

Su relevancia actual es limitada: el propio autor lo etiqueta como `legacy-model` y `deprecated`, y advierte de que la arquitectura QuartzNet está oficialmente retirada porque muestra trayectorias de alineamiento inestables en escenarios de bajos recursos frente a sistemas híbridos attention-transducer. Aun así, el checkpoint documenta el efecto de ampliar el volumen de datos (de 1,6 h a 45,6 h) sobre el sobreajuste léxico, reduciendo el WER de prueba del 93,0 % al 40,0 % y el CER del 80,0 % al 15,0 %.

El modelo se publica bajo licencia CC-BY-4.0, con un tamaño de repositorio de aproximadamente 0,1 GB, y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | QuartzNet 15x5 (convolucional, convoluciones separables en tiempo y canal 1D) |
| Parametros totales | ~18 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo acústico CTC; entrada de audio a 16 kHz mono) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bambara (`bm`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch / NVIDIA NeMo (repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

QuartzNet es un modelo ASR puramente convolucional formado por bloques de convoluciones separables en tiempo y canal (1D time-channel separable convolutions), diseñado para reducir el número de parámetros manteniendo la representación acústica. Esta variante usa una estructura de 15x5 bloques con unos 18 millones de parámetros y se entrena con Connectionist Temporal Classification (CTC) sobre audio de 16 kHz mono. La salida es texto codificado por caracteres, en minúsculas y sin puntuación ni mayúsculas.

El ajuste fino se realizó con NVIDIA NeMo sobre el corpus educativo `RobotsMali/an-be-kalan-bench`, combinando el split Main (1,6 h, 22 libros GAIFE leídos por 8 hablantes distintos) y el split Duplicate (44 h de lecturas redundantes multihablante para introducir variabilidad vocal, acústica infantil y acentos regionales), hasta un total de 45,6 h. Se definieron cuatro configuraciones experimentales para medir el efecto del vocabulario y la regularización; la versión final (`exp3`) no usa SpecAugment y aplica early stopping con paciencia de 15 épocas monitorizando métricas de validación. Debido a una convergencia léxica muy rápida en entrenamiento (<4 % WER) y al estancamiento temprano de la validación, el entrenamiento se detuvo forzosamente en la época 30 para evitar el colapso de generalización del encoder.

## Capacidades

- Reconocimiento automático del habla en bambara a partir de audio WAV de 16 kHz mono.
- Transcripción a nivel de carácter en minúsculas, sin puntuación ni mayúsculas.
- Decodificación greedy sin modelos de lenguaje externos en las evaluaciones publicadas.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo de pensamiento, visión ni audio más allá de la propia transcripción.
- Capacidad multilingüe limitada al único idioma declarado (`bm`).

## Casos de uso

- Digitalización de material de lectura infantil: transcribir grabaciones de lecturas de los 22 libros GAIFE del corpus para generar texto alineado con el audio; el modelo está ajustado específicamente a este dominio y a voces infantiles.
- Evaluación de fluidez lectora en aulas: comparar la hipótesis del modelo con el texto de referencia para estimar errores de lectura en niños, aprovechando que el entrenamiento incluyó 44 h de lecturas redundantes multihablante.
- Investigación sobre ASR de bajos recursos: usar el checkpoint como línea base documentada (18 M de parámetros, CTC, 45,6 h de datos) para estudiar sobreajuste léxico y el efecto de SpecAugment.
- Prototipado de aplicaciones de voz en bambara: integrar el modelo en un pipeline NeMo para transcripción offline de audios cortos con requisitos mínimos de hardware.
- Replicación de experimentos: reproducir las cuatro configuraciones (Main vs Main+Duplicate, con y sin SpecAugment) para validar la metodología de ajuste fino sobre el corpus An be kalan.
- Archivado lingüístico: transcribir grabaciones históricas o educativas en bambara para construir corpus textual etiquetado, siempre con revisión humana dado el 40 % de WER.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de `RobotsMali/an-be-kalan-bench` (idioma `bm`), decodificación greedy sin modelos de lenguaje externos:

| Modelo / configuración | Dataset | SpecAugment | Volumen de entrenamiento | Test WER (%) | Test CER (%) |
|---|---|---|---|---|---|
| anbekalanNet-exp3 (esta release) | Main + Duplicate | No | 45,6 h | 40,0 | 15,0 |
| anbekalanNet-exp1 | Main | No | 1,6 h | 93,0 | 80,0 |
| anbekalanNet-exp2 | Main | Sí | 1,6 h | 64,0 | 23,0 |
| anbekalanNet-exp4 | Main + Duplicate | Sí | 45,6 h | 42,0 | 16,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; con unos 18 M de parámetros en precisión completa, la huella de pesos es de decenas de MB, y el repositorio ocupa 0,1 GB.
- GPU recomendadas: no disponible específicamente; el requisito de NVIDIA NeMo no restringe a gamas altas por el tamaño del modelo.
- Encaje en GPU de consumo: previsiblemente sí en cualquier GPU de consumo actual por el tamaño (18 M de parámetros), aunque el dato no está confirmado en la ficha.
- Opciones de despliegue: NVIDIA NeMo (`nemo-toolkit['asr']`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Notas |
|---|---|---|---|---|
| anbekalanNet | ~18 M | Audio 16 kHz mono | CC-BY-4.0 | ASR bambara, QuartzNet 15x5, legacy/deprecated |
| RobotsMali/stt-bm-quartznet15x5-v2 | No disponible | Audio 16 kHz mono | No disponible | Modelo base del ajuste fino; misma arquitectura QuartzNet |
| Alternativas híbridas attention-transducer | No disponible | No disponible | No disponible | Mencionadas en la model card como superiores a QuartzNet en bajos recursos, sin nombres concretos |

No se dispone de otros modelos comparables detallados en la información proporcionada.

## Limitaciones y advertencias

- El autor declara la arquitectura QuartzNet oficialmente retirada y el modelo como `deprecated` y `legacy-model`; no se prevén más actualizaciones ni ampliaciones.
- Alineamientos inestables en condiciones de bajos recursos, según la evaluación del propio autor.
- WER de prueba del 40,0 % sin modelo de lenguaje externo; errores sustanciales para uso en producción sin postprocesado.
- El modelo no genera puntuación ni mayúsculas, lo que limita su utilidad directa en textos publicables.
- Sesgos potenciales por el dominio de entrenamiento (lecturas infantiles de 22 libros GAIFE y 8 hablantes en el split Main), con posible falta de cobertura de otros registros o acentos.
- Restricciones de licencia: CC-BY-4.0 exige atribución; el uso comercial está permitido con esa condición.
- La model card indica `RobotsMali/anbekalanNet` en el código de ejemplo para cargar el modelo, mientras que el ID del repositorio es `VinyVan/anbekalanNet`; conviene verificar el nombre correcto al cargarlo.
- Riesgo de alucinación en transcripciones: no disponible como dato específico, pero el WER elevado implica hipótesis incorrectas frecuentes.

## Enlaces

- Hugging Face: https://huggingface.co/VinyVan/anbekalanNet
- Modelo base: https://huggingface.co/RobotsMali/stt-bm-quartznet15x5-v2
- Dataset: https://huggingface.co/datasets/RobotsMali/an-be-kalan-bench
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Repositorio de seguimiento: https://github.com/RobotsMali-AI/bambara-asr/
