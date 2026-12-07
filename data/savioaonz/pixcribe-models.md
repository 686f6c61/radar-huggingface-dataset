# SavioAonz/pixcribe-models

## Resumen

Pixcribe models es un repositorio de modelos de reconocimiento automático del habla (ASR) y modelos de lenguaje publicados por SavioAonz para Pixcribe, una aplicación de dictado de escritorio offline orientada a la redacción de informes de radiología, desarrollada por Pixray. El repositorio no contiene un modelo único, sino un conjunto de artefactos en formato GGUF y KenLM: versiones de Google MedASR (original y con fine-tuning propio), una conversión a 8 bits de Parakeet Unified English 0.6B de NVIDIA y dos modelos de lenguaje de 6-gramas para shallow fusion. El modelo principal, el MedASR afinado, tiene 105.316.112 parámetros (unos 105 millones) y está especializado en transcripción de dictado médico en inglés.

La relevancia del repositorio es doble. Por un lado, demuestra un patrón de despliegue práctico para ASR especializado en dominios verticales: conversión a GGUF, cuantización, decodificación CTC con prefix beam search y fusión superficial de modelos de lenguaje específicos del dominio. Por otro, expone una comparativa honesta entre el modelo base de Google y el fine-tune de Pixray, medida sobre 50 grabaciones humanas y 300 clips sintéticos, con mejoras notables en la ortografía de epónimos radiológicos (del 10 % al 80 % en el conjunto humano).

Conviene subrayar que este repositorio es un contenedor de artefactos de inferencia para una aplicación concreta, no una familia de modelos de propósito general. Su licencia HAI-DEF impone restricciones de uso y no está pensado para uso clínico sin validación y autorización regulatoria. Todos los materiales son en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (MedASR, base google/medasr); modelo acústico para ASR con decodificación por prefix beam search y KenLM shallow fusion. Parakeet: arquitectura no detallada en la información disponible |
| Parametros totales | 105.316.112 (MedASR, dato de safetensors); Parakeet Unified EN 0.6B: aproximadamente 600 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0 (GGUF); KenLM en formato binario .kenlm |
| Idiomas soportados | en (inglés); el fine-tune incluye voces sintéticas de inglés indio |
| Licencia | health-ai-developer-foundations (HAI-DEF) para MedASR y lm_6.kenlm; RadLex License 2.1 para radiology_6.kenlm; CC BY 4.0 para Parakeet |
| Formato de pesos | GGUF (transcribe.cpp), KenLM (.kenlm) |

## Arquitectura y entrenamiento

MedASR es un modelo acústico de reconocimiento del habla basado en CTC (Connectionist Temporal Classification), según se deduce del pipeline de decodificación descrito: CTC prefix beam search con fusión superficial de KenLM (beam 8, alpha 0,5, beta 1,5). El fine-tune de Pixray aplica LoRA de rango 16 sobre las capas de atención y feed-forward de MedASR, y posteriormente fusiona los adaptadores en los pesos base. El entrenamiento se realizó exclusivamente con dictado radiológico sintético generado por text-to-speech, incluyendo voces de inglés indio y puntuación pronunciada literalmente ("comma", "period"). No se utilizaron datos de pacientes.

El pipeline de decodificación combina dos modelos de lenguaje de 6-gramas: `lm_6.kenlm` (copia sin modificar del KenLM de Google MedASR, orientado a estilo de informe) y `radiology_6.kenlm` (construido por Pixray con términos RadLex de la RSNA, incluyendo epónimos radiológicos), mezclados con pesos 0,8 y 0,2 respectivamente. Los ficheros GGUF de MedASR provienen de la conversión handy-computer/medasr-gguf sobre google/medasr en el commit ae1e484; los de Parakeet provienen de handy-computer/parakeet-unified-en-0.6b-gguf y son copias sin reentrenar, reempaquetadas a 8 bits.

## Capacidades

- Transcripción de voz a texto en inglés para dictado médico y radiológico.
- Reconocimiento de terminología radiológica especializada, incluidos epónimos y términos RadLex, gracias al KenLM específico de dominio.
- Manejo de puntuación dictada explícitamente ("comma", "period").
- Robustez ante acentos de inglés indio, gracias a las voces sintéticas empleadas en el fine-tune.
- Streaming en inglés general mediante Parakeet Unified English 0.6B (cuantizado a Q8_0).
- Ejecución offline en escritorio (Windows, macOS, Linux) a través de la librería transcribe.cpp.
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá de la transcripción ni razonamiento multi-paso: es un modelo ASR, no un LLM generativo.

## Casos de uso

- Dictado de informes de radiología en entorno clínico: la aplicación Pixcribe usa el MedASR afinado con ambos KenLM para transcribir dictados y respetar la ortografía de epónimos radiológicos, con una tasa de acierto del 80 % en el conjunto humano de prueba.
- Despliegue offline en equipos de escritorio sin conectividad: los GGUF de 122 MB (Q8_0) permiten ejecutar la transcripción en local, sin enviar audio a servicios en la nube, lo que simplifica el cumplimiento de privacidad.
- Integración en aplicaciones de terceros mediante transcribe.cpp: cualquier aplicación C++ puede cargar los GGUF y el KenLM para obtener transcripción con sesgo de dominio.
- Prototipado de ASR especializado en dominios verticales: el patrón LoRA + KenLM de dominio sirve de plantilla para adaptar MedASR a otras especialidades médicas con vocabulario controlado.
- Evaluación comparativa de modelos ASR médicos: el repositorio incluye versiones originales y afinadas del mismo modelo, lo que permite medir el efecto del fine-tune y de la fusión de LM de forma aislada.
- Transcripción general en inglés con streaming: el Parakeet Q8_0 (697 MB) cubre dictado no médico y casos donde se requiere latencia baja en flujo continuo.
- Generación de conjuntos de datos sintéticos de dictado: el pipeline de TTS con puntuación hablada descrito puede replicarse para aumentar datos de entrenamiento en dominios con poco corpus real.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos dentro de Pixcribe con el modelo en F32. La métrica es word error rate (WER) y porcentaje de epónimos radiológicos escritos correctamente.

| Configuracion | 50 grabaciones humanas (WER / eponimos) | 300 clips sinteticos reservados (WER / eponimos) |
|---|---|---|
| MedASR original + lm_6 | 8,67 % / 10 % | 6,69 % / 62 % |
| MedASR original + ambos LM | 7,92 % / 10 % | no disponible |
| MedASR afinado + ambos LM | 8,07 % / 80 % | 1,41 % / 95 % |

El propio autor advierte que el conjunto humano es pequeño (50 clips) y debe interpretarse como una comprobación de cordura, no como un benchmark. No se han publicado resultados de benchmarks estándar (MLS, LibriSpeech, Common Voice) en la información disponible.

## Requisitos de hardware

- VRAM estimada para MedASR: muy baja; con 105 millones de parámetros, el fichero Q8_0 ocupa 122 MB y el F32 402 MB. Cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- VRAM estimada para Parakeet 0.6B: el GGUF Q8_0 ocupa 697 MB; la inferencia requiere del orden de 1-2 GB de memoria, asumible en GPUs de consumo modestas.
- Los KenLM añaden 672 MB (`lm_6.kenlm`) y 45 MB (`radiology_6.kenlm`) en disco y memoria durante la decodificación.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con 2 GB o más de VRAM es suficiente, y la ejecución en CPU es viable para dictado en tiempo real.
- Opciones de despliegue: transcribe.cpp (librería oficial del ecosistema de estos GGUF); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo CTC de ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pixcribe MedASR afinado | 105 M | no disponible | ASR CTC médico con KenLM de dominio | HAI-DEF | GGUF en este repo |
| Google MedASR original | 105 M | no disponible | ASR CTC médico | HAI-DEF | GGUF en handy-computer/medasr-gguf y google/medasr |
| NVIDIA Parakeet Unified EN 0.6B | ~600 M | no disponible | ASR inglés general con streaming | CC BY 4.0 | GGUF en este repo y en handy-computer |
| Whisper (referencia de la categoría) | 39 M - 1,55 B según variante | 30 s de audio | ASR multilingüe transformer encoder-decoder | MIT | amplia |

La comparación relevante es interna: el fine-tune de Pixray mejora la ortografía de epónimos del 10 % al 80 % en el conjunto humano respecto a MedASR original, con un WER ligeramente mejor con ambos LM (8,07 % frente a 8,67 %). Frente a Parakeet, el modelo de Pixray está especializado en dominio médico, mientras que Parakeet prioriza inglés general y streaming. Frente a Whisper, la diferencia principal es el tamaño (dos órdenes de magnitud menor en MedASR) y la especialización, a costa de no ser multilingüe.

## Limitaciones y advertencias

- Solo inglés; no hay soporte multilingüe ni de otros idiomas.
- El fine-tune se entrenó únicamente con datos sintéticos de TTS; el propio autor reconoce que el conjunto humano de evaluación es pequeño y no constituye un benchmark.
- Riesgo de alucinación y de sustituciones en terminología médica fuera del vocabulario cubierto por los KenLM; la validación clínica es responsabilidad del usuario.
- La licencia HAI-DEF impone restricciones de uso y no está destinada a uso clínico sin validación y autorización regulatoria.
- `radiology_6.kenlm` contiene términos RadLex bajo RadLex License 2.1 y no está respaldado por la RSNA.
- El repositorio es un contenedor de artefactos de una aplicación concreta; no hay garantía de mantenimiento ni de compatibilidad fuera de Pixcribe y transcribe.cpp.
- No se publican datos de sesgos, robustez ante ruido real, ni evaluación con acentos distintos del inglés indio.
- El rendimiento en producción depende de la configuración de decodificación (beam 8, alpha 0,5, beta 1,5, mezcla 0,8/0,2); cambiarla puede alterar los resultados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SavioAonz/pixcribe-models
- Modelo base MedASR: https://huggingface.co/google/medasr
- Conversión GGUF de MedASR: https://huggingface.co/handy-computer/medasr-gguf
- Modelo base Parakeet: https://huggingface.co/nvidia/parakeet-unified-en-0.6b
- Conversión GGUF de Parakeet: https://huggingface.co/handy-computer/parakeet-unified-en-0.6b-gguf
- Librería transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Términos de la licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
