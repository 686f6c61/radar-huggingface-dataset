# software-mansion/whisper-small-ExecuTorch

## Resumen

whisper-small-ExecuTorch es una exportación del modelo de reconocimiento automático del habla Whisper Small de OpenAI, empaquetado como programas ExecuTorch `.pte` para su ejecución en dispositivo. Lo publica el equipo de Software Mansion dentro del ecosistema de React Native ExecuTorch, una librería que permite ejecutar modelos de IA localmente en aplicaciones React Native sin depender de la nube. El modelo base es un transformer encoder-decoder de 244 millones de parámetros entrenado por OpenAI para transcripción multilingüe.

La relevancia de esta ficha no está en el modelo original, ampliamente conocido, sino en el formato de distribución: seis variantes compiladas para distintos backends (CoreML, MLX, Vulkan, XNNPACK) en precisiones fp32, fp16 e int8, lo que permite elegir el binario según el hardware objetivo del dispositivo móvil o de escritorio. El repositorio ocupa 34,2 GB en total, aunque cada variante individual pesa entre 276 MB (MLX int8) y 1,1 GB (XNNPACK fp32).

El modelo resuelve el problema de la transcripción de voz en local con baja latencia y sin conexión, un caso de uso habitual en aplicaciones móviles de notas, subtitulado o asistentes de voz. La licencia Apache 2.0 del modelo original se mantiene, lo que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 244 millones (modelo base whisper-small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (estándar de Whisper) |
| Tipos de cuantizacion | fp32, fp16, int8 (8da8w: activaciones int8 dinámicas, pesos int8 por canal) |
| Idiomas soportados | multilingüe (el modelo original cubre 99 idiomas; la model card no detalla la lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (un fichero por backend y precisión) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Small de OpenAI, un transformer encoder-decoder con atención estándar que procesa espectrogramas log-Mel de 80 canales y genera tokens de texto autoregresivamente. La arquitectura sigue el diseño original de Whisper: el encoder consume una ventana de 30 segundos de audio y el decoder produce la transcripción condicionada por tokens especiales de idioma y tarea. No hay innovaciones arquitectónicas respecto al modelo original; el valor añadido está en la compilación.

El entrenamiento corresponde al de Whisper Small publicado por OpenAI (680.000 horas de audio débilmente supervisado, según la documentación pública del modelo base), con ajuste fino supervisado y sin RLHF. La exportación a ExecuTorch se realizó con la versión 1.4.1 del runtime, que no garantiza compatibilidad hacia adelante: un runtime más antiguo puede fallar al cargar los ficheros. La variante XNNPACK int8 usa cuantización dinámica de activaciones y por canal en pesos, con una degradación de WER mínima respecto a fp32.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe con detección de idioma.
- Transcripción con marcas de tiempo a nivel de segmento (capacidad heredada de Whisper).
- Traducción de voz a texto en inglés desde otros idiomas (tarea `translate` de Whisper).
- Ejecución en dispositivo sin conexión a red, con latencia dependiente del backend.
- Cuantización int8 con pérdida de precisión muy baja (WER 2,90 frente a 2,84 en inglés, según la model card).
- Compatibilidad con React Native ExecuTorch mediante el registro de modelos de la librería.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo puramente ASR.
- No soporta visión ni audio más allá de la ventana de 30 segundos por inferencia.

## Casos de uso

- Transcripción de notas de voz en aplicaciones móviles: la variante MLX int8 (276 MB) o XNNPACK int8 (510 MB) cabe en el almacenamiento de un dispositivo iOS o Android y permite transcribir grabaciones sin enviar audio a servidores externos.
- Subtitulado automático en tiempo real de vídeos cortos: la ventana de 30 segundos de Whisper encaja con clips de redes sociales, y el backend CoreML fp16 (462 MB) aprovecha la GPU y Neural Engine de Apple para baja latencia.
- Asistentes de voz offline en aplicaciones React Native: el modelo se integra mediante el pipeline de ASR de React Native ExecuTorch, permitiendo dictado por voz en apps sin backend.
- Transcripción de reuniones en escritorio: la variante Vulkan fp16 (881 MB) o int8 (484 MB) permite ejecutar en GPUs integradas o discretas de portátiles mediante el backend Vulkan.
- Accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en aplicaciones locales, con la ventaja de que el audio no sale del dispositivo.
- Procesamiento por lotes en servidores edge: la variante XNNPACK fp32 (1,1 GB) ofrece la máxima fidelidad para pipelines de transcripción en dispositivos sin GPU dedicada.
- Investigación en eficiencia de modelos: las seis variantes permiten comparar precisión y rendimiento entre backends (CoreML, MLX, Vulkan, XNNPACK) sobre el mismo modelo base.

## Benchmarks y rendimiento

La model card incluye resultados de WER (CER para chino) comparando la variante XNNPACK int8 con fp32, sobre LibriSpeech test-clean (150 clips) y FLEURS (80 clips por idioma):

| Idioma | fp32 | int8 |
|---|---|---|
| en | 2,84 | 2,90 |
| de | 12,01 | 11,69 |
| es | 8,05 | 8,10 |
| pl | 22,57 | 22,92 |
| fr | 20,71 | 20,90 |
| zh | 10,81 | 10,96 |

La degradación por cuantización int8 es inferior a 0,4 puntos de WER en todos los idiomas medidos, y en alemán el int8 mejora ligeramente al fp32. No se publican datos de latencia ni throughput por backend en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 276 MB (MLX int8) y 1,1 GB (XNNPACK fp32) de memoria para los pesos, más overhead del runtime ExecuTorch.
- GPU recomendadas: no aplica en el sentido tradicional; los backends están pensados para hardware móvil y de escritorio (CoreML en Apple Silicon, MLX en Apple Silicon, Vulkan en GPUs compatibles, XNNPACK en CPU).
- Cabe en cualquier dispositivo móvil moderno y en GPUs de consumo; la variante más ligera (MLX int8, 276 MB) es adecuada para iPhone y iPad con Apple Silicon.
- Opciones de despliegue: React Native ExecuTorch (vía registro de modelos), runtime ExecuTorch v1.4.1 directamente, con backends CoreML, MLX, Vulkan y XNNPACK.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-ExecuTorch | 244 M | 30 s audio | Apache 2.0 | `.pte` (ExecuTorch) | Hugging Face |
| openai/whisper-small | 244 M | 30 s audio | Apache 2.0 | safetensors, PyTorch | Hugging Face |
| whisper-base | 74 M | 30 s audio | Apache 2.0 | safetensors, PyTorch | Hugging Face |
| whisper-medium | 769 M | 30 s audio | Apache 2.0 | safetensors, PyTorch | Hugging Face |

La diferencia clave frente a las alternativas es el formato: whisper-small-ExecuTorch está compilado para ejecución en dispositivo, mientras que los modelos de OpenAI requieren un runtime de PyTorch o una conversión adicional. Frente a whisper-base, ofrece mayor precisión a costa de un tamaño 3,3 veces mayor; frente a whisper-medium, es más ligero pero con menor calidad de transcripción.

## Limitaciones y advertencias

- La compatibilidad con el runtime ExecuTorch no está garantizada hacia adelante: los ficheros se publicaron para la versión 1.4.1 y pueden fallar en versiones anteriores o posteriores.
- El modelo hereda los sesgos de Whisper Small: peor rendimiento en idiomas con menos datos de entrenamiento (el WER en polaco es de 22,57, frente a 2,84 en inglés).
- Riesgo de alucinación en audio con ruido, silencios largos o música, un problema documentado en la familia Whisper.
- La ventana de contexto es de 30 segundos por inferencia; audios más largos requieren segmentación manual o por parte del pipeline.
- La model card no detalla la lista completa de idiomas soportados ni restricciones de uso comercial más allá de la licencia Apache 2.0.
- El repositorio completo ocupa 34,2 GB; conviene descargar solo la variante necesaria para el dispositivo objetivo.
- No se publican datos de latencia ni consumo energético por backend, lo que dificulta la planificación de producción.

## Enlaces

- Hugging Face: https://huggingface.co/software-mansion/whisper-small-ExecuTorch
- Modelo base: https://huggingface.co/openai/whisper-small
- React Native ExecuTorch (npm): https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
