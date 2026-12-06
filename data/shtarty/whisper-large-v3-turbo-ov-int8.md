# shtarty/whisper-large-v3-turbo-ov-int8

## Resumen

whisper-large-v3-turbo-ov-int8 es una exportación del modelo de reconocimiento automático del habla (ASR) openai/whisper-large-v3-turbo al formato OpenVINO IR con pesos cuantizados a int8. Lo publica el usuario shtarty y está pensado para su uso con la librería OpenVINO GenAI, concretamente con su clase WhisperPipeline, sobre GPUs Intel (Arc, Core Ultra, Iris Xe). No se trata de un modelo nuevo ni de un fine-tune con datos adicionales, sino de una conversión de formato y precisión del modelo original de OpenAI.

El interés de esta versión radica en la reducción de tamaño: pasa de aproximadamente 1,6 GB en fp16 a 0,8 GB en int8, manteniendo, según el autor, una transcripción equivalente a la build int8 de CTranslate2 del mismo modelo en pruebas con dictado en ruso, inglés y hebreo. Esto lo hace atractivo para aplicaciones de dictado local en Windows y para despliegues en hardware Intel sin GPU dedicada de gran tamaño.

El modelo conserva la arquitectura transformer encoder-decoder de Whisper large-v3-turbo y su naturaleza multilingüe. Es relevante para desarrolladores que ya trabajan en el ecosistema OpenVINO y quieren integrar ASR de calidad en aplicaciones de escritorio o edge con aceleración por GPU Intel, sin depender de CUDA ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | no disponible (modelo base: 809 M segun la familia Whisper large-v3-turbo; no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper; no confirmado explicitamente en la informacion) |
| Tipos de cuantizacion | int8 (compresion solo de pesos, weight-only) |
| Idiomas soportados | multilingue |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (incluye tokenizer y detokenizer convertidos) |

## Arquitectura y entrenamiento

El modelo es una conversión de openai/whisper-large-v3-turbo, un transformer encoder-decoder para ASR con capacidad multilingüe. La exportación se realizó con optimum-intel (optimum 2.3.1) mediante el comando `optimum-cli export openvino --model openai/whisper-large-v3-turbo --weight-format int8`, que aplica compresión de pesos a int8. No se ha realizado ningún entrenamiento ni fine-tuning adicional: los pesos proceden íntegramente del modelo base de OpenAI.

La innovación técnica de esta ficha no está en el entrenamiento, sino en el empaquetado: pesos int8 en formato OpenVINO IR, tokenizer y detokenizer incluidos, y compatibilidad directa con OpenVINO GenAI WhisperPipeline para GPUs Intel. El autor advierte que en GPUs Intel sin motores matriciales XMX (Iris Xe, Core Ultra serie U) conviene usar decodificación greedy (`num_beams=1`), ya que la búsqueda por haces con inferencia fp16 puede entrar en bucles en ese hardware.

## Capacidades

- Reconocimiento automático del habla (transcripción) multilingüe.
- Tareas de transcripción y traducción al inglés (parámetro `task` de la pipeline).
- Selección de idioma mediante tokens de idioma (por ejemplo, `<|en|>`).
- Procesamiento de audio de entrada a 16 kHz en formato float.
- Integración con OpenVINO GenAI WhisperPipeline sobre dispositivos GPU Intel.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Dictado por pulsar-para-hablar en Windows: el autor indica que el modelo se usa en una aplicación local de dictado push-to-talk; su tamaño de 0,8 GB y su ejecución en GPU Intel lo hacen adecuado para escritorio.
- Transcripción local de reuniones: al ser multilingüe y ejecutarse en hardware Intel, permite transcribir audio sin enviar datos a la nube.
- Subtitulado de vídeo en aplicaciones de escritorio: la pipeline acepta audio a 16 kHz y devuelve texto, integrable en herramientas de edición.
- Traducción de audio a inglés: la tarea `translate` de Whisper permite generar texto en inglés a partir de audio en otros idiomas.
- Asistentes de voz en edge: al no requerir CUDA, puede desplegarse en equipos con GPU Intel integrada o Arc para comandos de voz.
- Prototipado rápido con OpenVINO GenAI: el ejemplo de código de la model card permite validar la transcripción en pocas líneas sobre GPU Intel.
- Aplicaciones de accesibilidad: dictado y transcripción en tiempo real en equipos de sobremesa con gráficos Intel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo menciona que, en sus pruebas de dictado en ruso, inglés y hebreo, el texto coincidió con la build int8 de CTranslate2 del mismo modelo, sin aportar métricas numéricas (WER, latencia o throughput).

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,8 GB, por lo que la inferencia en int8 requiere del orden de 1 GB o menos de memoria de GPU, aunque no se proporciona una cifra oficial.
- GPU recomendadas: GPUs Intel Arc, Core Ultra e Iris Xe, según la model card.
- Cabe en GPUs consumer Intel integradas y dedicadas; no se documenta soporte para GPU NVIDIA o AMD en esta build.
- Despliegue mediante OpenVINO GenAI (`WhisperPipeline`) sobre dispositivo "GPU"; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de compatibilidad: en GPUs sin XMX (Iris Xe, Core Ultra serie U) usar `num_beams=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shtarty/whisper-large-v3-turbo-ov-int8 | no disponible (base large-v3-turbo) | no disponible | OpenVINO IR int8 | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible | no disponible | safetensors (original) | MIT | Hugging Face |
| Build int8 de CTranslate2 del mismo modelo | no disponible | no disponible | CTranslate2 int8 | MIT | Referenciada por el autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la única comparación cualitativa es la equivalencia de transcripción observada por el autor frente a CTranslate2 int8.

## Limitaciones y advertencias

- Es una conversión de formato y precisión, no un modelo nuevo: hereda los sesgos y limitaciones del whisper-large-v3-turbo original.
- Riesgo de alucinación inherente a Whisper, especialmente en audio con ruido, silencios largos o idiomas poco representados.
- La cuantización int8 puede degradar ligeramente la precisión frente a fp16; el autor solo reporta equivalencia cualitativa con CTranslate2 int8.
- En GPUs Intel sin XMX la búsqueda por haces puede entrar en bucles; se recomienda decodificación greedy.
- Soporte limitado al ecosistema OpenVINO y a GPUs Intel; no está pensado para CUDA ni para otras librerías de inferencia.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base de OpenAI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria amplia.
- No se documentan métricas de WER ni evaluaciones formales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shtarty/whisper-large-v3-turbo-ov-int8
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- OpenVINO: https://github.com/openvinotoolkit/openvino
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- optimum-intel: no disponible como enlace directo en la informacion proporcionada
