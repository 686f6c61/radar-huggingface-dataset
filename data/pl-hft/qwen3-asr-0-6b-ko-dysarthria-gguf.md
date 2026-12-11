# PL-HFT/qwen3-asr-0.6b-ko-dysarthria-GGUF

## Resumen

Qwen3-ASR-0.6B-ko-dysarthria-GGUF es la versión cuantizada en formato GGUF de un modelo de reconocimiento automático del habla (ASR) especializado en coreano, con especial énfasis en habla disártrica. Lo desarrolla el usuario PL-HFT como derivado de Qwen/Qwen3-ASR-0.6B-hf, sobre el que se aplicó un ajuste fino LoRA conjunto con un corpus que mezcla habla disártrica y habla típica, y posteriormente se fusionó y cuantizó para su uso en el runtime C++/Metal transcribe.cpp.

El problema que resuelve es concreto: cuando Qwen3-ASR-0.6B se ajusta únicamente con habla disártrica, su tasa de error sobre habla típica se degrada notablemente (de 4,63 % a 15,01 % CER con ajuste completo, y a 8,02 % con LoRA solo disártrico). El ajuste conjunto de una época sobre el corpus combinado elimina ese compromiso entre dominios, reduciendo el CER tanto en habla disártrica (de 4,26 % a 0,79 %) como en habla típica (de 4,63 % a 1,97 %) de forma simultánea.

La relevancia actual reside en que ofrece esa precisión mejorada en un formato ligero (entre 558,7 MB y 850,4 MB según cuantización) ejecutable localmente en C++/Metal, lo que facilita el despliegue en entornos con recursos limitados o sin conectividad. El modelo cuenta con 782.452.240 parámetros reales (según safetensors) y está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ASR (derivada de Qwen3-ASR-0.6B), ajustada con LoRA y fusionada; cuantizada a GGUF |
| Parametros totales | 782.452.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (segmentos de audio de hasta 29,5 s en entrenamiento) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_0, Q4_K_M |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (613 tensores por preset, cuantizados desde el mismo BF16 GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-0.6B-hf, un modelo ASR de aproximadamente 782 millones de parámetros. Sobre él se aplicó un ajuste fino LoRA de una época sobre el corpus `combine`, que fusiona dos conjuntos de datos públicos coreanos del proyecto AI-Hub (Ministerio de Ciencia y TIC de Corea, con apoyo de NIA): habla disártrica (161.911 segmentos, 283,86 horas, 44,20 % de la duración total) y habla típica (236.282 segmentos, 358,32 horas, 55,80 % de la duración). El total asciende a 398.193 segmentos y 642,18 horas.

El preprocesado incluyó detección de actividad vocal con Silero VAD y alineamiento forzado CTC en coreano mediante kresnik/wav2vec2-large-xlsr-korean, conservando únicamente segmentos alineados de forma estricta (etiqueta "Green", hasta 29,5 s, con pausas intra-enunciado preservadas). El desglose por trastorno del habla disártrica es: laríngeo 57,9 % (164,44 h), audición y habla 22,3 % (63,36 h) y neurológico 19,7 % (56,05 h). Tras el ajuste, el adaptador LoRA se fusionó con el modelo base y se exportó a GGUF BF16, desde el que se generaron las cuatro cuantizaciones. La validación de inferencia local y de fidelidad de cuantización se realizó con transcribe.cpp (revisión 5700f127).

## Capacidades

- Reconocimiento automático del habla en coreano (transcripción de audio a texto).
- Manejo específico de habla disártrica, con reducción de CER de 4,26 % a 0,79 % en el corpus de evaluación.
- Mantenimiento de precisión en habla típica pese a la especialización (CER de 1,97 %).
- Procesamiento de segmentos de audio de hasta 29,5 s en formato WAV mono a 16 kHz.
- Inferencia local en C++/Metal mediante transcribe.cpp (transcribe-cli).
- Soporte de indicación de idioma mediante el flag `-l ko`.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción clínica de habla disártrica: el modelo puede transcribir grabaciones de pacientes con trastornos laríngeos, auditivos o neurológicos con un CER del 0,79 %, lo que lo hace adecuado para documentación médica asistida y seguimiento de terapias del habla.
- Subtitulado y actas de reuniones en coreano: al mantener un CER del 1,97 % en habla típica, sirve para generar transcripciones de conversaciones y reuniones con buena fidelidad.
- Herramientas de accesibilidad en tiempo real: su tamaño reducido (desde 558,7 MB en Q5_0) permite ejecutarlo localmente en dispositivos de gama media para dar voz escrita a personas con dificultades motoras del habla.
- Procesamiento por lotes en servidores sin GPU: la versión GGUF con transcribe.cpp permite transcribir grandes volúmenes de audio en CPU, útil para archivos de audio clínicos o académicos.
- Investigación en ASR y trastornos del habla: sirve como referencia reproducible para comparar técnicas de ajuste conjunto frente a ajuste solo disártrico, dado que la model card documenta los CER de ambas estrategias.
- Aplicaciones de atención al cliente en coreano: integrado en un pipeline de voz, puede transcribir consultas de usuarios para su posterior procesamiento, aunque el contexto está limitado a segmentos de 29,5 s.
- Despliegue en entornos con conectividad limitada o requisitos de privacidad: al ejecutarse localmente con transcribe.cpp, evita enviar audio sensible a servicios en la nube.

## Benchmarks y rendimiento

Los datos disponibles en la model card son tasas de error (CER) sobre los corpus de evaluación del autor, no benchmarks estándar como MMLU o HumanEval (no aplicables a un modelo ASR):

| Escenario | CER base | CER tras ajuste |
|---|---|---|
| Habla disártrica (LoRA solo disártrico) | 4,26 % | 0,79 % |
| Habla típica (LoRA solo disártrico) | 4,63 % | 8,02 % |
| Habla típica (ajuste completo solo disártrico) | 4,63 % | 15,01 % |
| Habla típica (LoRA conjunto, corpus combine) | 4,63 % | 1,97 % |

No se han publicado resultados de benchmarks estándar (tipo MMLU, HumanEval o GSM8K) en la información disponible, ya que no son aplicables a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de los ficheros GGUF va de 558,7 MB (Q5_0) a 850,4 MB (Q8_0), por lo que la huella de memoria es reducida.
- GPU recomendadas: no se especifican en la model card; el runtime validado es transcribe.cpp con soporte C++/Metal, lo que sugiere uso en CPU y GPUs Apple vía Metal.
- Cabe en GPU de consumo: sí, con los tamaños indicados cualquier GPU con más de 1 GB de memoria libre debería poder cargar los presets, aunque no se documentan requisitos exactos.
- Opciones de despliegue: transcribe.cpp (transcribe-cli) es el runtime validado; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-ko-dysarthria-GGUF (este) | 782.452.240 | no disponible (segmentos ≤ 29,5 s) | coreano | Apache 2.0 | GGUF |
| Qwen/Qwen3-ASR-0.6B-hf (base) | ~0,6 B | no disponible | multilingüe (según modelo base) | no disponible en la información | safetensors |
| PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria (fusionado) | 782.452.240 | no disponible | coreano | Apache 2.0 | safetensors (transformers) |
| PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-LoRA | adaptador LoRA | no disponible | coreano | Apache 2.0 | PEFT |

No se dispone de datos de benchmarks comparativos con otros modelos ASR coreanos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en coreano; no se documenta soporte para otros idiomas.
- El audio de entrada debe ser WAV mono a 16 kHz y segmentos de hasta 29,5 s; audios más largos requieren segmentación previa.
- La cuantización Q4_K_M mostró tasas de error más altas en las muestras evaluadas, por lo que se recomienda Q6_K o Q8_0 para producción.
- Existe riesgo de alucinación inherente a los modelos ASR, especialmente en audio con ruido o habla muy degradada.
- No se documentan sesgos específicos, pero el corpus de entrenamiento proviene de conjuntos públicos coreanos concretos, lo que puede limitar la generalización a otras variedades o acentos.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento originales de AI-Hub no se redistribuyen en este repositorio.
- No se documentan capacidades de tool calling, agentes ni multimodalidad más allá de la transcripción.
- El runtime validado es transcribe.cpp; no se garantiza compatibilidad con otras herramientas GGUF como llama.cpp u Ollama.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/PL-HFT/qwen3-asr-0.6b-ko-dysarthria-GGUF
- Modelo fusionado (transformers): https://huggingface.co/PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria
- Adaptador LoRA (peft): https://huggingface.co/PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-LoRA
- Modelo base original: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Colección de reconocimiento de habla disártrica coreana: https://huggingface.co/collections/PL-HFT/korean-dysarthria-speech-recognition-asr-6b1a088111a2ac5d849700d7
- Runtime transcribe.cpp (revisión validada): https://github.com/handy-computer/transcribe.cpp/tree/5700f127e38dd53c4735ea23ef743b4b538eacd4
- Dataset AI-Hub disártrico (No. 013, dataSetSn=608): https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=608
- Dataset AI-Hub habla típica (dataSetSn=109): https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=109
- Portal AI-Hub: https://www.aihub.or.kr
