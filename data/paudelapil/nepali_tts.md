# paudelapil/nepali_tts

## Resumen

`paudelapil/nepali_tts` es un modelo de síntesis de voz (text-to-speech) para nepalí desarrollado por el usuario de Hugging Face paudelapil como un ajuste fino de `ai4bharat/vits_rasa_13`. Resuelve la generación de audio en nepalí a partir de texto en escritura devanagari, con soporte para 24 voces distintas y estilos de habla opcionales derivados del corpus Rasa. Con 39,8 millones de parámetros y salida a 24 kHz, está pensado para entornos donde el coste computacional importa: el propio autor reporta un factor de tiempo real de 0,30–0,33 sobre dos hilos de CPU.

El modelo es relevante porque cubre un idioma con muy poca oferta de TTS abierto de calidad y lo hace con pesos en safetensors, licencia CC-BY-4.0 y una evaluación reproducible publicada (CER con dos ASR independientes y UTMOS22). La combinación de tamaño reducido, licencia permisiva y velocidad de inferencia en CPU lo hace viable para despliegues en producción de bajo presupuesto y para investigación en síntesis de voz de bajos recursos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parámetros totales | 39.757.776 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | nepalí (`ne`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema TTS end-to-end que combina un codificador de texto, un prior variacional sobre representaciones acústicas y un decodificador generativo entrenado con aprendizaje adversario. Parte del modelo `ai4bharat/vits_rasa_13` y se ajustó durante 200.000 pasos sobre voz en nepalí, entrenando con ejemplos de los datasets `ai4bharat/Rasa` e `ai4bharat/indicvoices_r`.

Las modificaciones principales respecto al modelo base son tres: sustitución del frontend de fonemas por el de espeak-ng para nepalí en IPA (56 símbolos), una nueva tabla de 24 hablantes y una entrada opcional de estilo de habla. Durante el entrenamiento cada clip se condicionó con su embedding de emotion2vec+ centrado en la entrega normal de ese hablante; un estilo concreto se define como la media de los embeddings de un estilo del corpus Rasa, mientras que `plain` corresponde al vector cero. No se documenta uso de RLHF ni DPO, algo esperable en un modelo TTS de esta familia.

## Capacidades

- Síntesis de voz en nepalí a partir de texto en devanagari, con salida a 24 kHz.
- 24 voces: `rasa_Female`, `rasa_Male`, `ne_Male` y 21 voces `ivr_*` (7 femeninas y 14 masculinas) procedentes de IndicVoices-R.
- Estilos de habla opcionales: `HAPPY`, `SAD`, `ANGER`, `FEAR`, `SURPRISE`, `DISGUST`, `CONV`, `NEWS`, `BOOK`, `WIKI`, entre otros, con un parámetro `intensity` para modular la intensidad.
- Control de velocidad mediante `length_scale`, y de estocasticidad mediante `noise_scale`, `noise_scale_w` y `seed`.
- Ejecución en CPU con factor de tiempo real de 0,30–0,33 sobre dos hilos de un Ryzen 7 7700.
- Interfaz programática (`NepaliVits.from_pretrained` + `synthesize`) y de línea de comandos (`nepali_vits.py`).
- No soporta tool calling, agentes, visión ni audio de entrada: es un modelo puramente texto-a-voz.

## Casos de uso

- Atención al cliente telefónica automatizada en nepalí: el modelo permite generar respuestas habladas en menos de un segundo para frases cortas (unos 39 caracteres en aproximadamente un segundo), lo que encaja en un flujo IVR o en un agente conversacional de turnos rápidos.
- Audiolibros y narración de contenidos en nepalí: las 24 voces permiten asignar timbres distintos por personaje o sección, y el estilo `BOOK` o `WIKI` ajusta la entonación a lectura informativa.
- Sistemas de accesibilidad para aplicaciones en nepalí: leer en voz alta notificaciones, menús y mensajes de error con una ventana de latencia compatible con interfaces de usuario en tiempo real, incluso sin GPU dedicada.
- Generación de contenidos educativos y de noticias: los estilos `NEWS` y `CONV` permiten producir locuciones con registro adecuado, y el control de `length_scale` ajusta la velocidad para materiales didácticos.
- Pruebas y prototipado con datos de síntesis para entrenar ASR: el modelo puede generar horas de audio etiquetado en nepalí para aumentación de datos, un uso habitual cuando un idioma tiene pocos corpus grabados.
- Investigación en TTS de bajos recursos: con licencia CC-BY-4.0 y una evaluación reproducible (CER con IndicConformer y MMS-1b, más UTMOS22), sirve como baseline para comparar otras aproximaciones en nepalí.
- Integración en dispositivos con recursos limitados: al pesarse en 0,2 GB y ejecutarse en CPU, puede desplegarse en entornos embebidos o servidores sin acelerador gráfico.

## Benchmarks y rendimiento

Los resultados publicados corresponden a una evaluación sobre 50 frases (47 de FLEURS Nepali en devanagari y 3 líneas de asistente) con dos modelos ASR independientes y UTMOS22 para naturalidad:

| Voz | CER IndicConformer | CER MMS-1b | UTMOS |
|---|---|---|---|
| `rasa_Female` | 2,7 % [2,0; 3,4] | 5,1 % [4,4; 6,0] | 3,28 |
| `ne_Male` | 2,6 % [2,0; 3,2] | 5,8 % [5,0; 6,6] | 2,91 |
| `rasa_Male` | 3,7 % [2,8; 4,8] | 6,2 % [5,2; 7,1] | 3,38 |
| 21 hablantes IndicVoices-R | 2,7–5,8 % | 6,8–14,0 % | 2,30–3,04 |
| Habla real (grabaciones FLEURS) | 4,6 % [3,3; 6,1] | 6,1 % [5,1; 7,2] | 2,27 |
| `rasa_Female` con muestreo de duración de transformers | 28,8 % | 29,5 % | 2,68 |

Los intervalos entre corchetes son al 95 % por bootstrap sobre frases. El autor advierte que las grabaciones humanas puntúan peor en CER que las principales voces sintéticas porque el habla sintética limpia es más fácil de transcribir para un ASR, y que UTMOS está entrenado en inglés y penaliza las condiciones de grabación de FLEURS, por lo que sirve para comparar voces entre sí y no como MOS real. La concordancia entre los dos ASR al ordenar las 24 voces es alta (Spearman ρ = 0,87). Otras métricas (WER, velocidad de habla, factor de tiempo real) están en `eval/results.json` del repositorio.

## Requisitos de hardware

- Memoria: el repositorio ocupa 0,2 GB y el modelo tiene 39,8 M de parámetros; el peso en FP32 ronda los 160 MB, de modo que cualquier GPU consumer y la mayoría de CPU recientes son suficientes.
- CPU: el autor reporta factor de tiempo real de 0,30–0,33 sobre dos hilos de un Ryzen 7 7700, con aproximadamente un segundo para una frase de 39 caracteres.
- GPU: no se publican mediciones específicas en GPU; por tamaño, cabe con holgura en tarjetas como RTX 3060, RTX 4090, A100 o H100, pero no hay cifras de latencia o throughput publicadas para esos entornos.
- Despliegue: la librería oficial de uso es `transformers` junto con `phonemizer`, `espeak-ng`, `safetensors` y `soundfile`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, lo cual es coherente con que se trate de un modelo TTS y no de un LLM.
- Dependencia externa: requiere `espeak-ng` en el `PATH`, y el modelo aprendió los fonemas de nepalí de espeak-ng 1.52; el cargador avisa si la versión instalada fonemiza de forma distinta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| `paudelapil/nepali_tts` | 39,8 M | TTS nepalí, 24 voces, 24 kHz | CC-BY-4.0 | Hugging Face |
| `ai4bharat/vits_rasa_13` (modelo base) | no disponible | TTS multilingüe indio, corpus Rasa | no disponible en la información proporcionada | Hugging Face |
| `facebook/mms-tts-npi` | no disponible en la información proporcionada | TTS nepalí (MMS) | no disponible en la información proporcionada | Hugging Face |
| `ai4bharat/indicconformer_stt_ne_hybrid_ctc_rnnt_large` | no disponible | ASR nepalí (tarea inversa, usado aquí como evaluador) | no disponible en la información proporcionada | Hugging Face |

La comparación de rendimiento entre estos modelos TTS no está disponible en la información proporcionada; la única referencia cruzada publicada es la del propio autor comparando sus voces con grabaciones humanas de FLEURS y con el comportamiento por defecto del muestreo de duración de `transformers`.

## Limitaciones y advertencias

- El frontend es dependiente de `espeak-ng` 1.52: versiones distintas pueden cambiar la fonemización y degradar la calidad, y el cargador emite un aviso cuando detecta discrepancias.
- Los números y las palabras en inglés deben escribirse en devanagari antes de la síntesis, porque espeak-ng los procesa mal; además, quedaron excluidos de la evaluación publicada.
- La evaluación está limitada a 50 frases; no hay validación por hablante individual con intervalos de confianza completos en la información disponible, solo cifras por voz en `eval/results.json`.
- Las voces `ivr_*` provienen de grabaciones más ruidosas y su calidad es inferior: la peor, `ivr_S4258045700390584`, alcanza CER de 5,8 % con IndicConformer y 14,0 % con MMS-1b.
- El muestreo de duración integrado en `transformers` produce resultados muy degradados (CER 28,8 %, frente a 2,7 % con la ruta recomendada); el autor recomienda explícitamente no usarlo.
- Los estilos de habla dependen de embeddings medios de emotion2vec+, pero el autor no publica su evaluación en la parte visible de la model card, por lo que su efectividad no está verificada de forma independiente.
- UTMOS no es un MOS fiable en este contexto: está entrenado en inglés y puntúa peor el habla real que la sintética.
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribución al autor y al modelo base; debe revisarse la licencia del modelo base `ai4bharat/vits_rasa_13`, no disponible en la información proporcionada.
- Riesgo de alucinación no aplica en el sentido de los LLM, pero sí hay riesgo de pronunciación incorrecta de nombres propios, siglas y extranjerismos al no estar cubiertos por los fonemas del frontend.

## Enlaces

- Hugging Face: https://huggingface.co/paudelapil/nepali_tts
- Modelo base: https://huggingface.co/ai4bharat/vits_rasa_13
- Dataset Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset IndicVoices-R: https://huggingface.co/datasets/ai4bharat/indicvoices_r
- Evaluador ASR IndicConformer: https://huggingface.co/ai4bharat/indicconformer_stt_ne_hybrid_ctc_rnnt_large
- Evaluador ASR MMS: https://huggingface.co/facebook/mms-1b-all
- Muestras de audio y archivos de evaluación: https://huggingface.co/paudelapil/nepali_tts/tree/main/samples y https://huggingface.co/paudelapil/nepali_tts/tree/main/eval
