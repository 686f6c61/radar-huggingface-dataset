# urktv/urktv-align-cmn

## Resumen

URKTV lyric aligners (Mandarin singing) es un paquete de dos modelos CTC de alineamiento forzado de letras para canto en mandarín, desarrollados por urktv para su sitio de karaoke. El objetivo es situar cada línea y cada carácter de la letra sobre la línea temporal de la canción, ejecutándose íntegramente en el navegador del usuario mediante onnxruntime-web (wasm). Se ofrecen dos variantes: una rápida basada en Zipformer CTC small de k2-fsa y otra de mayor calidad basada en Zipformer CTC large, ambas afinadas sobre voz cantada y cuantizadas a int8.

La relevancia actual radica en que el alineamiento de letras cantadas es un problema sensiblemente más difícil que el reconocimiento de voz hablada: el modelo debe tolerar vibrato, melismas, cambios de tempo y letras que el cantante no pronuncia exactamente como están escritas. Estos modelos abordan ese problema con un ajuste fino específico sobre datos de canto generados con IA, sin emplear grabaciones comerciales, y con un diseño de entrada que corrige la escala de las características acústicas para que coincidan con las usadas en el entrenamiento.

El repositorio ocupa 0,4 GB e incluye los ficheros ONNX en int8, el vocabulario de 1000 tokens BPE a nivel de byte y la documentación de la interfaz de entrada y salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer CTC (k2-fsa), dos variantes: small y large |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de audio; el sitio usa ventanas de 5 s con 1 s de contexto) |
| Tipos de cuantizacion | int8 (ficheros `.site.int8.onnx`) |
| Idiomas soportados | zh (mandarín) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (con vocabulario `tokens.txt` de 1000 tokens BPE a nivel de byte) |

## Arquitectura y entrenamiento

Ambos modelos son redes Zipformer con cabeza CTC derivadas de los modelos chinos de k2-fsa (`csukuangfj/sherpa-onnx-zipformer-ctc-small-zh-2025-07-16` y `csukuangfj/sherpa-onnx-zipformer-ctc-zh-2025-07-03`), afinadas sobre voz cantada. La entrada es un fbank de Kaldi de 80 bins a 16 kHz (ventana de 25 ms, paso de 10 ms, ventana de Povey, sin dither, `snip_edges` falso, banda de 20 a 7600 Hz). La salida son log-probabilidades con vocabulario de 1000 tokens (id 0 = blank) a 25 fotogramas por segundo, con `T' = ((T - 7) // 2 + 1) // 2`.

Los ficheros `.site` incorporan un paso fijo de entrada, `x -> max(x - 20.794415, -15.942385)`, que transforma las características calculadas sobre muestras escaladas a [-32768, 32768] en las características de muestras en [-1, 1] con las que se entrenaron los modelos. Para usar los modelos con características de muestras en [-1, 1] hay que sumar 20.794415 a esas características antes de la inferencia, o bien eliminar los nodos `urktv_site_scale_*` y reconectar `x` a `/encoder_embed/Unsqueeze`.

El ajuste fino se realizó sobre canciones en mandarín generadas por IA del propio URKTV (ACE-Step 1.5, MIT) junto con las letras con las que se generaron. De 503 canciones, 453 se reservaron para entrenamiento y 50 para prueba; el entrenamiento usó 4.628 fragmentos (9,4 h) de 432 de esas 453 canciones, cortados donde el modelo large de k2-fsa situó las letras sobre la voz limpia con confianza >= -2,5. Cada fragmento se presentó como voz limpia, como tallo vocal de tres remezclas aleatorias y como voz separada de esas remezclas mediante Mel-Band RoFormer de Kim. No se emplearon grabaciones comerciales.

## Capacidades

- Alineamiento forzado de letras cantadas en mandarín a nivel de línea y de carácter sobre la línea temporal del audio.
- Reconocimiento libre de voz cantada en mandarín (salida CTC con vocabulario BPE de 1000 tokens).
- Puntuación de confianza por línea CTC, utilizada para aceptar o rechazar letras y detectar ficheros de letra incorrectos.
- Ejecución en navegador mediante onnxruntime-web (wasm), sin servidor.
- Inferencia por lotes en el modelo small (el large usa lote 1 en el sitio).
- No dispone de tool calling, capacidades de agente, visión ni audio más allá del alineamiento sobre características fbank.

## Casos de uso

- Karaoke en navegador: el modelo sitúa cada línea y carácter de la letra sobre la línea temporal de la canción en el propio dispositivo del usuario, con onnxruntime-web y ventanas de 5 s con 1 s de contexto, lo que evita enviar audio a un servidor.
- Validación de ficheros de letra: la diferencia de confianza entre letras correctas e incorrectas (por ejemplo, -1,50 frente a -8,84 en small-v2) permite rechazar automáticamente letras que no corresponden a la canción.
- Sincronización de subtítulos para vídeos musicales: el alineamiento a nivel de carácter sirve para generar subtítulos con resaltado progresivo tipo karaoke.
- Segmentación de canciones por líneas: los cortes donde el modelo large de k2-fsa coloca las letras con confianza >= -2,5 se usaron para construir el conjunto de entrenamiento, lo que demuestra su utilidad como segmentador de líneas cantadas.
- Análisis de interpretación vocal: la tasa de error de tokens (0,189 en large-v2 frente a 0,237 en k2-fsa large sobre fragmentos con letra cantada tal como está escrita) permite estudiar desviaciones entre la letra escrita y lo cantado.
- Pipeline de separación y alineamiento: combinado con separadores vocales como Mel-Band RoFormer, el modelo alinea letras sobre el tallo vocal de remezclas, un flujo habitual en producción musical y karaoke.
- Evaluación de modelos ASR sobre canto: los 50 temas reservados y las métricas CER, líneas colocadas y confianza con letras correctas e incorrectas sirven como banco de pruebas para comparar modelos de alineamiento.

## Benchmarks y rendimiento

Resultados sobre 50 canciones reservadas, ventanas de 5 s con 1 s de contexto, voz separada con Mel-Band RoFormer, medianas por canción. CER = lo que el modelo escribe al escuchar libremente frente a la letra (menor es mejor); líneas colocadas = porcentaje de líneas cuya confianza CTC alcanza el umbral del sitio (>= -4,5); confianza con letras correctas e incorrectas.

| Modelo, entrada | CER | Líneas colocadas | Confianza, letras correctas | Confianza, letras incorrectas |
|---|---|---|---|---|
| k2-fsa small, características del sitio (muestras x 32768) | 0,972 | 5% | -6,90 | -7,66 |
| k2-fsa large, características del sitio | 1,000 | 0% | -9,01 | -9,04 |
| urktv-align-cmn-small-v2.site, características del sitio | 0,457 | 74% | -1,50 | -8,84 |
| urktv-align-cmn-large-v2.site, características del sitio | 0,382 | 75% | -1,00 | -9,66 |
| referencia: k2-fsa small, características de muestras en [-1, 1] | 0,429 | 76% | -1,45 | -8,30 |
| referencia: k2-fsa large, características de muestras en [-1, 1] | 0,413 | 75% | -1,26 | -8,58 |

Sobre 512 fragmentos de 49 de estas canciones (0,99 h, 6.448 caracteres) donde el modelo large de k2-fsa colocó la letra escrita sobre la voz limpia con confianza >= -2,5, la tasa de error de tokens (BPE a nivel de byte, agrupada sobre todos los fragmentos) fue de 0,235 para small-v2 frente a 0,272 para k2-fsa small, y de 0,189 para large-v2 frente a 0,237 para k2-fsa large, todos con características de muestras en [-1, 1] y el mismo vocal separado.

En canciones completas, el modelo rápido sigue por detrás del k2-fsa small alimentado con las características con las que se entrenó (CER 0,457 frente a 0,429).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,4 GB y los ficheros son int8, por lo que la huella de inferencia es reducida.
- GPU recomendadas: no se especifican; el diseño apunta a ejecución en CPU/navegador mediante onnxruntime-web (wasm), no a GPU dedicada.
- Cabe en GPU de consumo: sí, con margen amplio, aunque el caso de uso previsto es CPU/navegador.
- Opciones de despliegue: onnxruntime-web (wasm) en navegador; onnxruntime en servidor; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo CTC ONNX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | CER (canciones reservadas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| urktv-align-cmn-small-v2.site | Zipformer CTC small, int8 | ventanas de 5 s + 1 s | 0,457 | Apache-2.0 | Hugging Face |
| urktv-align-cmn-large-v2.site | Zipformer CTC large, int8 | ventanas de 5 s + 1 s | 0,382 | Apache-2.0 | Hugging Face |
| k2-fsa sherpa-onnx-zipformer-ctc-small-zh-2025-07-16 | Zipformer CTC small | no disponible | 0,429 (con características de [-1, 1]) | Apache-2.0 | Hugging Face |
| k2-fsa sherpa-onnx-zipformer-ctc-zh-2025-07-03 | Zipformer CTC large | no disponible | 0,413 (con características de [-1, 1]) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Entrenado únicamente con canciones en mandarín generadas por IA (ACE-Step 1.5); el rendimiento sobre grabaciones comerciales o voces reales no está medido.
- El modelo rápido (small-v2) en canciones completas queda por detrás del k2-fsa small con las características de entrenamiento (CER 0,457 frente a 0,429).
- La métrica de líneas colocadas del sitio incluye además una comprobación de tiempos que las pruebas publicadas no evalúan.
- El paso de escala integrado en los ficheros `.site` asume características calculadas sobre muestras en [-32768, 32768]; usarlos con características de muestras en [-1, 1] sin corregir produce resultados degradados (CER 0,972 y 1,000 en los modelos base).
- El modelo large en el sitio usa lote 1; el small admite cualquier lote.
- Riesgo de alucinación en el reconocimiento libre: la salida CTC puede transcribir contenido no presente en la letra, por lo que la confianza debe usarse con umbral.
- Licencia Apache-2.0 con NOTICE que documenta los cambios respecto a los modelos base de k2-fsa; es obligatorio conservar LICENSE y NOTICE en redistribuciones.
- No hay datos publicados sobre sesgos, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/urktv/urktv-align-cmn
- Modelo base small: https://huggingface.co/csukuangfj/sherpa-onnx-zipformer-ctc-small-zh-2025-07-16
- Modelo base large: https://huggingface.co/csukuangfj/sherpa-onnx-zipformer-ctc-zh-2025-07-03
