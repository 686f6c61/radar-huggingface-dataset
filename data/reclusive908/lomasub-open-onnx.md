# reclusive908/lomasub-open-ONNX

## Resumen

lomasub-open-ONNX es una exportación a formato ONNX del modelo lomasub/lomasub-open, un sistema de reconocimiento automático del habla (ASR) basado en la arquitectura Whisper. Lo publica el usuario reclusive908 y no el autor original del modelo; se trata, por tanto, de una conversión de pesos pensada para su ejecución en el navegador mediante transformers.js, la librería de Hugging Face para inferencia en JavaScript.

La conversión aplica cuantización de solo pesos a 4 bits (MatMulNBits, bloques de 32) sobre los componentes encoder y decoder, lo que reduce el tamaño del repositorio hasta unos 0,3 GB y permite ejecutar el modelo en WebGPU o WASM dentro de una página web. El destino declarado es ProfWhisper, una aplicación de transcripción que aprovecha esta exportación para funcionar íntegramente en el cliente.

El modelo cubre dos idiomas, tailandés (th) e inglés (en), y se distribuye bajo licencia Apache 2.0, heredada del modelo base. Su relevancia radica en la posibilidad de ofrecer transcripción de voz sin servidor ni backend, con la privacidad que ello implica, aunque el ecosistema de herramientas y el soporte comunitario son aún muy limitados (cero descargas y cero likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio propia de Whisper, no confirmada) |
| Tipos de cuantizacion | 4 bits de solo pesos (MatMulNBits, bloque 32) en encoder y decoder |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder_model_q4.onnx, decoder_model_merged_q4.onnx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper, un transformer encoder-decoder diseñado para transcripción de audio y entrenado originalmente sobre pares audio-texto a gran escala. En esta exportación, el encoder procesa el espectrograma mel de la señal de entrada y el decoder genera la secuencia de tokens de texto de forma autorregresiva. El decoder se ha fusionado (decoder_model_merged) para simplificar el grafo ONNX y facilitar la inferencia en transformers.js.

La cuantización aplicada es de solo pesos a 4 bits con MatMulNBits y bloques de 32 elementos, técnica que reduce el peso en memoria sin requerir recalibración de activaciones. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO en el modelo base; la model card de esta exportación no aporta esos datos y remite al repositorio original.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en tailandés e inglés.
- Ejecución en navegador mediante transformers.js sobre WebGPU o WASM, sin backend.
- Cuantización 4-bit que permite cargar el modelo en entornos con memoria limitada.
- Integración con el pipeline `automatic-speech-recognition` de transformers.js.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling, agentes ni modo de razonamiento; al ser un modelo ASR, estas funciones quedan fuera de su alcance.

## Casos de uso

- Transcripción en el navegador para aplicaciones de notas de voz: el modelo se carga con transformers.js y procesa el audio del usuario en el cliente, evitando enviar grabaciones a un servidor y reduciendo el coste de infraestructura.
- Subtitulado de vídeos en tailandés e inglés: integrado en una web de edición, permite generar subtítulos de forma local mientras el usuario previsualiza el contenido.
- Herramientas de accesibilidad: dictado y transcripción en tiempo real para personas con dificultades motoras, ejecutándose en el propio dispositivo sin depender de conectividad constante.
- Aplicaciones de reuniones y entrevistas: transcripción de conversaciones bilingües th/en en entornos donde la privacidad impide subir el audio a la nube.
- Prototipado rápido de productos de voz: al ser un paquete ONNX listo para transformers.js, permite validar una idea de ASR en una demo web en minutos, sin montar servidores de inferencia.
- Educación y aprendizaje de idiomas: ejercicios de pronunciación o lectura donde el navegador transcribe la voz del estudiante y la compara con el texto esperado, con retroalimentación inmediata.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,3 GB en disco con cuantización 4-bit; la memoria en tiempo de ejecución depende del backend (WebGPU o WASM) y del tamaño de la ventana de audio, pero no se han publicado cifras concretas.
- GPU recomendadas: al ejecutarse en navegador, requiere un navegador con soporte de WebGPU (Chrome/Edge recientes) para aceleración por GPU; en su defecto, funciona sobre WASM en CPU.
- GPU de consumo: el tamaño reducido del paquete sugiere que puede ejecutarse en equipos de consumo, aunque no hay datos publicados de latencia ni de memoria pico.
- Opciones de despliegue: transformers.js (WebGPU o WASM); también podría cargarse con ONNX Runtime en otros entornos, aunque no está documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| lomasub-open-ONNX | no disponible | no disponible | th, en | Apache 2.0 | ONNX (4-bit) |
| Whisper small (original) | ~244 M | ventana de audio de 30 s | multilingüe | MIT | PyTorch, ONNX, GGUF |
| Whisper base (original) | ~74 M | ventana de audio de 30 s | multilingüe | MIT | PyTorch, ONNX, GGUF |

La comparación con las variantes de Whisper es orientativa: lomasub-open deriva de esa familia, pero no se han publicado parámetros ni resultados que permitan una comparación cuantitativa fiable. Frente a las exportaciones oficiales de Whisper, esta versión destaca por su cuantización 4-bit específica para navegador, a costa de un soporte comunitario mucho menor.

## Limitaciones y advertencias

- Modelo con cero descargas y cero likes: no hay evidencia de uso en producción ni de validación independiente.
- Solo cubre tailandés e inglés; no se ha documentado su comportamiento en otros idiomas.
- La cuantización 4-bit puede degradar la precisión de transcripción respecto al modelo base en audio con ruido o acentos marcados; no se han publicado métricas de la pérdida.
- Riesgo de alucinación típico de los modelos ASR: pueden aparecer repeticiones o frases inventadas en silencios o audio de baja calidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la exportación no ofrece garantías y remite a la licencia del modelo original.
- Depende de las capacidades del navegador (WebGPU) para un rendimiento aceptable; en WASM la latencia puede ser elevada.
- No hay información sobre sesgos demográficos o lingüísticos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reclusive908/lomasub-open-ONNX
- Modelo base: https://huggingface.co/lomasub/lomasub-open
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
- Proyecto ProfWhisper: https://github.com/iceman951/profwhisper
