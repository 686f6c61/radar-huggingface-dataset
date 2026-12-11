# Rubyra1n/Supertonic-3-ONNX

## Resumen

Supertonic-3-ONNX es un reempaquetado en formato ONNX del modelo de síntesis de voz Supertonic 3, desarrollado originalmente por Supertone Inc. y distribuido aquí por el usuario Rubyra1n bajo el identificador `Rubyra1n/Supertonic-3-ONNX`. El objetivo del reempaquetado es hacer viable la inferencia en el navegador y en Node.js mediante Transformers.js, ya que el proyecto original está archivado y nunca publicó una build compatible con esta librería. Los pesos no se han modificado: los grafos ONNX oficiales se han reorganizado en la estructura de tres modelos que espera Transformers.js.

El modelo resuelve el problema de la síntesis de voz multilingüe ligera y desplegable en cliente. Cubre 31 idiomas (entre ellos castellano, inglés, coreano, japonés, árabe, hindi y la práctica totalidad de lenguas europeas) y genera audio mono a 44,1 kHz. El repositorio ocupa 0,7 GB e incluye tres precisiones: fp32 (398 MB en total), fp16 (200 MB) y un denoiser cuantizado a q8 (66 MB).

La relevancia actual del modelo reside en su orientación a despliegue en el borde: al ejecutarse vía Transformers.js con backend WebGPU o WASM, permite integrar TTS en aplicaciones web sin depender de servicios en la nube, con un coste de memoria contenido y una latencia adecuada para interacción en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS de tres etapas: text encoder (con predictor de duración), latent denoiser (estimador vectorial) y voice decoder (vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; el texto debe trocearse en fragmentos de 300 caracteres (120 para coreano y japonés) |
| Tipos de cuantizacion | fp32, fp16, q8 (solo en el latent denoiser) |
| Idiomas soportados | 31: en, ko, ja, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi (más `na` para idioma desconocido) |
| Licencia | OpenRAIL-M (heredada del release original, Copyright (c) 2026 Supertone Inc.) |
| Formato de pesos | ONNX (fp32, fp16 y q8 para el denoiser); voces en archivos `.bin` |
| Frecuencia de muestreo de salida | 44,1 kHz mono |
| Voces disponibles | F1–F5 (femeninas) y M1–M5 (masculinas) |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de síntesis de voz en tres componentes encadenados. El `text_encoder` procesa el texto tokenizado e incluye un predictor de duración que determina la longitud de cada segmento fonético. El `latent_denoiser` actúa como estimador vectorial sobre el espacio latente, y el `voice_decoder` es el vocoder que transforma las representaciones latentes en waveform de audio a 44,1 kHz. Esta separación en tres grafos es la que Transformers.js espera para encadenar el pipeline TTS.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del reempaquetado tampoco detalla la arquitectura interna de cada submodelo (número de capas, dimensión oculta, mecanismo de atención). La innovación técnica destacable es la conversión a ONNX con precisión fp16 y la cuantización selectiva del denoiser a q8, que según el autor mantiene la misma tasa de error de palabras medida con Whisper que la versión fp32, con aproximadamente un 40 % menos de memoria y 2,6 veces más velocidad en backend WASM.

## Capacidades

- Síntesis de voz multilingüe en 31 idiomas, incluyendo castellano, inglés, coreano, japonés, árabe, hindi y la mayoría de lenguas europeas.
- Control de la velocidad de habla mediante el parámetro `speed` (por ejemplo, 1.05).
- Selección de voz entre diez perfiles predefinidos (F1–F5 y M1–M5) mediante `speaker_embeddings`.
- Control del número de pasos de inferencia (`num_inference_steps`, por ejemplo 5), lo que permite ajustar calidad frente a latencia.
- Preprocesamiento de texto que reproduce el pipeline oficial, con la particularidad de que el texto debe envolverse en etiquetas de idioma del tipo `<lang>texto</lang>`.
- Ejecución en navegador y Node.js vía Transformers.js, con backend WebGPU o WASM.
- Soporte para idioma desconocido pasando `na` como código de idioma.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Lectura por voz de artículos y documentación en aplicaciones web: el modelo se ejecuta en el navegador con WebGPU y permite convertir texto a audio sin enviar contenido a un servidor, lo que reduce latencia y preserva la privacidad del usuario.
- Asistentes conversacionales en cliente: con 31 idiomas y diez voces, se puede ofrecer respuesta hablada en la interfaz sin depender de APIs externas de TTS, manteniendo la conversación multi-turno dentro de la propia aplicación.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o extensiones de navegador que lean el contenido de la página en castellano u otros idiomas soportados, usando la cuantización q8 para minimizar el consumo de memoria.
- Generación de audiolibros y pódcast: el pipeline permite trocear textos largos en fragmentos de 300 caracteres (120 en coreano y japonés) y sintetizar cada uno con una voz consistente, lo que facilita la producción por lotes.
- Localización de contenido multimedia: doblaje o locución de vídeos y tutoriales en múltiples idiomas con una única infraestructura, seleccionando la voz y el código de idioma por segmento.
- Prototipado rápido de interfaces de voz: al instalarse como dependencia de Transformers.js, un equipo puede añadir TTS a una demo web en pocas líneas de código y evaluar la calidad con fp16 antes de decidir un despliegue mayor.
- Sistemas embebidos y aplicaciones de escritorio con Electron: la versión q8 del denoiser (66 MB) junto con encoder y vocoder en fp32 permite ejecutar TTS en equipos con recursos limitados sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta comparaciones cualitativas internas: la salida en fp32 coincide exactamente con el pipeline oficial de cuatro modelos, y la fp16 difiere en aproximadamente un 0,1 % en duración manteniendo la misma tasa de error de palabras medida con Whisper en un conjunto de prueba pequeño. En backend WASM, la combinación de encoder fp32, denoiser q8 y vocoder fp32 ofrece la misma tasa de error de palabras que fp32 con un 40 % menos de memoria y 2,6 veces más velocidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,7 GB y la build fp32 suma 398 MB, la fp16 200 MB y el denoiser q8 66 MB.
- GPU recomendadas: no se especifican modelos concretos; el backend WebGPU aprovecha GPUs integradas y dedicadas de navegadores modernos. Para servidores, cualquier GPU con soporte ONNX Runtime es válida, aunque no hay datos de compatibilidad publicados.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los pesos (200 MB en fp16); no se detallan modelos concretos como RTX 4090 o similares.
- Opciones de despliegue: Transformers.js con backend WebGPU o WASM; también es posible usar ONNX Runtime directamente al estar los grafos en formato ONNX.
- Latencia y throughput: no disponibles como cifras absolutas; la model card indica que la configuración q8 en WASM es 2,6 veces más rápida que fp32, pero sin valores de referencia en milisegundos.
- Advertencia de memoria: en backend WASM, fp16 se convierte a fp32 al cargar y consume más memoria que fp32; se recomienda usar encoder fp32, denoiser q8 y vocoder fp32. No debe cuantizarse el vocoder, ya que un q8 completo hace el habla ininteligible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- El proyecto original (Supertonic 3) está archivado; este reempaquetado no recibe mantenimiento por parte de Supertone Inc. y podría quedar obsoleto frente a futuras versiones de Transformers.js.
- La licencia OpenRAIL-M incluye restricciones de uso basadas en casos de uso; es responsabilidad del integrador revisar el archivo `LICENSE` antes de un despliegue comercial.
- El texto debe envolverse obligatoriamente en etiquetas de idioma del tipo `<lang>texto</lang>`; no hacerlo puede producir una síntesis incorrecta.
- Los textos largos deben trocearse en fragmentos de 300 caracteres (120 para coreano y japonés), lo que complica la prosodia en pasajes extensos y puede introducir discontinuidades entre fragmentos.
- La cuantización q8 solo es segura en el latent denoiser; aplicarla al vocoder produce habla ininteligible.
- En backend WASM, la fp16 consume más memoria que la fp32 por el upcast en carga, lo que puede provocar fallos en dispositivos con poca RAM.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones de idioma más allá de la cobertura declarada; tampoco se especifican métricas de calidad subjetiva (MOS) ni evaluaciones perceptuales.
- Al ser un reempaquetado, los scripts de conversión no forman parte del repositorio, lo que dificulta la reproducibilidad de la build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rubyra1n/Supertonic-3-ONNX
- Modelo base original: https://huggingface.co/supertone-oss-archive/supertonic-3
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
