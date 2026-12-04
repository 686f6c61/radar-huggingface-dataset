# wasi-master/omniasr-ctc-300m-waxal-ful-sherpa-onnx

## Resumen

omniasr-ctc-300m-waxal-ful-sherpa-onnx es una exportación del modelo de reconocimiento automático del habla (ASR) waxal-benchmarking/omniasr-ctc-300m-waxal-ful, publicada por el usuario wasi-master. El modelo original pertenece a la familia Omnilingual ASR y emplea una arquitectura CTC (Connectionist Temporal Classification) con 300 millones de parámetros. Esta versión concreta ha sido convertida al formato sherpa-onnx y cuantizada a int8 para su uso en inferencia local dentro de la aplicación WM Keyboard, en su función Offline Omnilingual.

La relevancia de esta ficha reside en que documenta un artefacto de despliegue, no un modelo entrenado desde cero: todo el entrenamiento lo realizó waxal-benchmarking y esta publicación se limita a la exportación y cuantización. El resultado es un paquete ONNX de aproximadamente 0,4 GB, pensado para transcripción de voz sin conexión en dispositivos con recursos limitados, con licencia CC-BY-4.0.

El modelo base está orientado a lenguas de bajos recursos, en línea con el propósito del proyecto Omnilingual ASR. La model card original es la referencia autorizada sobre el alcance y los límites del modelo, y esta exportación hereda esas características sin añadir capacidades nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza CTC (Omnilingual ASR); entrada de forma de onda cruda, salida de logits CTC |
| Parametros totales | 300 millones (según el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la información disponible) |
| Tipos de cuantizacion | int8 (versión publicada); el modelo base podría admitir otras, no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (exportación sherpa-onnx) |
| Tamano del repositorio | 0,4 GB |
| Libreria de inferencia | sherpa-onnx |
| Tarea | automatic-speech-recognition |
| Modelo base | waxal-benchmarking/omniasr-ctc-300m-waxal-ful (commit cd76c3f42993481a907b1131bb99f9c3e975f1ac) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Omnilingual ASR con decodificación CTC: recibe la forma de onda de audio en bruto y produce directamente logits CTC, sin un decodificador autorregresivo separado. Esta elección simplifica el grafo de inferencia y facilita la exportación a ONNX y su ejecución en sherpa-onnx, que es precisamente el objetivo de esta publicación.

El entrenamiento fue realizado íntegramente por waxal-benchmarking y está documentado en el paper arXiv:2606.02375. No se dispone en la información proporcionada de detalles sobre el número de tokens de audio, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales. La contribución de wasi-master se limita a la exportación al formato sherpa-onnx y a la cuantización a int8, sin reentrenamiento.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante decodificación CTC.
- Entrada de forma de onda cruda, sin necesidad de extracción externa de características en el pipeline de inferencia.
- Ejecución offline: el formato sherpa-onnx permite inferencia local sin conexión a servicios en la nube.
- Cuantización int8 orientada a reducir el uso de memoria y el coste computacional en dispositivos.
- Integración con la aplicación WM Keyboard (función Offline Omnilingual).
- Soporte multilingüe: no disponible en la información proporcionada; la familia Omnilingual ASR está orientada a múltiples lenguas, pero no se detallan las lenguas concretas de este checkpoint.
- Tool calling, agentes, razonamiento multi-paso, visión o audio generativo: no aplicables; es un modelo ASR.

## Casos de uso

- Dictado por voz offline en teclados móviles: es el caso de uso previsto por el autor, integrado en WM Keyboard como función Offline Omnilingual, donde el modelo transcribe la voz del usuario sin enviar audio a servidores externos.
- Transcripción de reuniones en local: al ejecutarse con sherpa-onnx, puede desplegarse en un portátil o servidor interno para convertir grabaciones en texto sin dependencia de APIs de terceros.
- Subtitulado de vídeos en entornos sin conectividad: el paquete ONNX de 0,4 GB puede incluirse en un pipeline de postproducción que genere subtítulos a partir de pistas de audio.
- Aplicaciones de accesibilidad: conversión de voz a texto en tiempo real para personas con dificultades de escritura, aprovechando la inferencia local y la baja huella de memoria de la cuantización int8.
- Procesamiento por lotes de archivos de audio en servidores modestos: la arquitectura CTC y el formato ONNX permiten ejecutar la transcripción en CPU o GPU de gama baja sin infraestructura especializada.
- Investigación en ASR de bajos recursos: sirve como referencia reproducible para comparar el modelo base con su versión cuantizada y evaluar el impacto de int8 en la precisión de transcripción.
- Prototipado de asistentes de voz embebidos: su tamaño y formato permiten integrarlo en dispositivos edge con recursos limitados para comandos o transcripción de audio corto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 300 millones de parámetros en int8, el peso de los parámetros ronda los 0,3 GB, por lo que la huella de memoria es reducida.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cualquier GPU con al menos unos pocos GB de memoria libre debería poder alojar el modelo.
- GPU de consumo: previsiblemente cabe en tarjetas de consumo (por ejemplo, RTX 3060 o superiores) e incluso en CPU, aunque no se confirma en la documentación disponible.
- Opciones de despliegue: sherpa-onnx (formato nativo de esta publicación); otros runtimes ONNX podrían cargar el grafo, pero no se documenta compatibilidad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omniasr-ctc-300m-waxal-ful-sherpa-onnx | 300 M | no disponible | ONNX int8 | CC-BY-4.0 | Hugging Face, 0 descargas |
| waxal-benchmarking/omniasr-ctc-300m-waxal-ful (base) | 300 M | no disponible | no disponible | CC-BY-4.0 (heredada) | Hugging Face |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un artefacto de exportación y cuantización, no un modelo entrenado por el autor de esta publicación; cualquier limitación del modelo base se hereda.
- La cuantización int8 puede degradar la precisión de transcripción respecto al modelo base en float; no se han publicado métricas que cuantifiquen esa pérdida.
- Idiomas soportados no documentados en esta ficha; la model card original debe consultarse para conocer el alcance lingüístico real.
- Riesgo de alucinación y errores de transcripción inherente a los sistemas ASR, especialmente con audio ruidoso, acentos no representados en el entrenamiento o vocabulario técnico.
- Sesgos desconocidos: no se documenta en la información disponible qué sesgos demográficos o lingüísticos arrastra el modelo base.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor original (waxal-benchmarking) y respetar los términos de la licencia.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria de esta exportación concreta.
- No se documentan requisitos de longitud de audio, frecuencia de muestreo ni formato de entrada esperado; deben verificarse en la implementación de sherpa-onnx antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wasi-master/omniasr-ctc-300m-waxal-ful-sherpa-onnx
- Modelo base: https://huggingface.co/waxal-benchmarking/omniasr-ctc-300m-waxal-ful
- Paper del entrenamiento original: https://arxiv.org/abs/2606.02375
