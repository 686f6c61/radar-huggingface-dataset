# reclusive908/pathumma-stt-fastconformer-rnnt-large-web

## Resumen

Pathumma-stt-fastconformer-rnnt-large-web es una exportación a ONNX del modelo de reconocimiento automático del habla (ASR) nectec/Pathumma-stt-th-fastconformer-rnnt-large, desarrollado originalmente por NECTEC (Centro Nacional de Electrónica y Tecnología Informática de Tailandia). El autor de esta versión, reclusive908, lo ha convertido a formato ONNX con cuantización de 4 y 8 bits para que pueda ejecutarse íntegramente en el navegador mediante onnxruntime-web, sin dependencia de servidores ni conexión de red.

El modelo resuelve el problema de la transcripción de voz en tailandés (th) en entornos web offline. Se trata de un transductor FastConformer con red de predicción RNN-T, una arquitectura habitual en la familia NeMo de NVIDIA, que combina un encoder convolucional-aumentado con atención y un decodificador LSTM que genera tokens de forma autorregresiva. El repositorio ocupa solo 0,3 GB, lo que refleja el grado de compresión aplicado.

Su relevancia actual radica en la creciente demanda de ASR local y privado para aplicaciones web: este paquete permite desplegar transcripción en tailandés en el cliente, con la privacidad que ello implica y sin costes de inferencia en servidor. Está pensado específicamente para el proyecto ProfWhisper, una aplicación de dictado que corre en el navegador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer + RNN-T (transductor, encoder Conformer + decoder LSTM + joiner) |
| Parámetros totales | no disponible (modelo base "large"; el repo ocupa 0,3 GB en ONNX cuantizado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz, longitud variable en muestras) |
| Tipos de cuantización | MatMulNBits de 4 bits y 8 bits (bloque 32) sobre los pesos del encoder |
| Idiomas soportados | tailandés (th) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder_q4.onnx, encoder_q8.onnx, decoder.onnx, joiner.onnx) + vocab.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transductor FastConformer de NeMo, compuesto por tres módulos. El encoder procesa el front-end mel (ventana de 16 kHz) y la proyección conjunta, produciendo representaciones `enc` de dimensión `[1, frames, joint]`. El decoder es una red de predicción LSTM que, dado un token y su estado oculto `h`/`c`, genera `dec` y los nuevos estados. El joiner combina `enc` y `dec` para producir logits sobre el vocabulario; el índice `V` corresponde al token blank y, en variantes TDT, se añaden logits de duración.

La exportación separa estos tres componentes en grafos ONNX independientes y deja la decodificación greedy en JavaScript, lo que reduce el tamaño del paquete y permite controlar el bucle de decodificación desde el cliente. Los pesos del encoder se cuantizan con MatMulNBits en bloques de 32 elementos, ofreciendo dos variantes (4 y 8 bits) para equilibrar tamaño y precisión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino; esos datos pertenecen al modelo original de NECTEC y no se detallan en esta model card.

## Capacidades

- Reconocimiento automático del habla en tailandés a partir de audio PCM de 16 kHz.
- Transcripción de audio de longitud variable mediante decodificación greedy.
- Ejecución íntegra en el navegador con onnxruntime-web (WebAssembly/WebGPU), sin backend.
- Funcionamiento offline una vez descargados los pesos.
- Dos niveles de cuantización (4 y 8 bits) para adaptarse a restricciones de memoria del cliente.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio más allá del ASR.
- Capacidad multilingüe limitada al tailandés.

## Casos de uso

- Dictado por voz en aplicaciones web: el usuario habla en tailandés y el modelo transcribe en tiempo real dentro del navegador, sin enviar audio a un servidor, lo que preserva la privacidad.
- Subtitulado de reuniones o clases: integrado en una aplicación web, permite generar subtítulos en tailandés de forma local mientras se graba la sesión.
- Accesibilidad para personas con dificultades de escritura: un campo de texto con entrada por voz que funciona offline en dispositivos de gama baja gracias a la variante de 4 bits.
- Notas de voz en aplicaciones de productividad: transcripción de grabaciones cortas almacenadas en el cliente, sin coste de API ni latencia de red.
- Transcripción en entornos con conectividad limitada: al ejecutarse completamente en el navegador, es adecuado para escuelas o zonas rurales con internet intermitente.
- Prototipado rápido de interfaces de voz: al ser un paquete ONNX ligero (0,3 GB), permite iterar en demos web sin infraestructura de GPU.
- Investigación en ASR de bajos recursos: sirve como referencia para comparar cuantizaciones de 4 y 8 bits sobre un transductor FastConformer en tailandés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el navegador; en servidor, el paquete completo ocupa 0,3 GB y la variante de 4 bits requiere menos memoria que la de 8 bits.
- GPU recomendadas: no se especifican; el modelo está diseñado para WebGPU o WebAssembly en el cliente.
- GPU de consumo: cabe en cualquier navegador moderno con WebGPU; en CPU, la variante de 4 bits es la más adecuada por su menor huella.
- Opciones de despliegue: onnxruntime-web (principal), onnxruntime nativo, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles; dependen del hardware del cliente y del backend (WebGPU frente a WASM).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| pathumma-stt-fastconformer-rnnt-large-web | no disponible (large) | audio variable | th | CC-BY-4.0 | ONNX (4/8 bits) |
| nectec/Pathumma-stt-th-fastconformer-rnnt-large | no disponible (large) | audio variable | th | no disponible en esta ficha | NeMo (pesos originales) |
| Whisper large-v3 | 1.550 M | 30 s de audio | multilingüe (incluye th) | MIT | safetensors, GGUF, ONNX |
| wav2vec2 / XLS-R en tailandés | variable | audio variable | th y multilingüe | variable según checkpoint | PyTorch, ONNX |

La comparativa con Whisper large-v3 es la más directa en cuanto a ASR multilingüe, pero este paquete se diferencia por su orientación al navegador y su cuantización agresiva. Frente al modelo original de NECTEC, la versión web sacrifica precisión potencial a cambio de tamaño y portabilidad.

## Limitaciones y advertencias

- Solo reconoce tailandés; el uso con otros idiomas producirá transcripciones incorrectas.
- La cuantización a 4 bits puede degradar la precisión respecto al modelo original en 8 bits o en precisión completa; conviene validar la variante elegida con datos propios.
- Riesgo de alucinación en audio con ruido, solapamiento de hablantes o acentos no representados en el entrenamiento.
- No se documentan sesgos específicos, pero al estar entrenado en un corpus tailandés puede tener peor rendimiento con variedades dialectales.
- La licencia CC-BY-4.0 exige atribución al autor original (NECTEC) y al exportador; es apta para uso comercial con atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en producción.
- La decodificación greedy en JavaScript limita la velocidad y no incorpora técnicas como beam search o decodificación especulativa.
- No se proporcionan métricas de WER ni de latencia, lo que dificulta estimar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reclusive908/pathumma-stt-fastconformer-rnnt-large-web
- Modelo base: https://huggingface.co/nectec/Pathumma-stt-th-fastconformer-rnnt-large
- Proyecto ProfWhisper: https://github.com/iceman951/profwhisper
- onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
