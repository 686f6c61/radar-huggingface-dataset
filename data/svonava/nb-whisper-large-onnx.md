# svonava/nb-whisper-large-onnx

## Resumen

nb-whisper-large-onnx es una conversión a formato ONNX del modelo de reconocimiento automático del habla NbAiLab/nb-whisper-large, desarrollado por NB AI-Lab de la Biblioteca Nacional de Noruega en el marco del proyecto NoSTram. La conversión la mantiene el usuario svonava y su objetivo es permitir la transcripción de voz directamente en el navegador mediante Transformers.js y ONNX Runtime Web, sin necesidad de servidor ni backend de inferencia. El modelo base deriva de openai/whisper-large-v3, por lo que hereda la arquitectura encoder-decoder transformer de Whisper con aproximadamente 1.550 millones de parámetros.

La relevancia de esta ficha radica en que empaqueta los pesos en ficheros shardeados por debajo de 256 MB, con variantes cuantizadas específicas para WebGPU (q4f16) y para CPU/WASM (encoder uint8 y decoder q4), lo que resuelve las restricciones de memoria y caché de los navegadores. Además, preserva las capas de alineación de atención cruzada necesarias para generar marcas de tiempo a nivel de palabra, una funcionalidad poco habitual en conversiones ONNX orientadas a cliente.

El modelo está especializado en noruego (bokmål y nynorsk) y también soporta inglés, con licencia Apache 2.0. Su tamaño de repositorio es de 2,5 GB, aunque la inferencia real solo carga los shards correspondientes a la precisión seleccionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | aproximadamente 1.550 millones (heredados del modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana nativa de Whisper) |
| Tipos de cuantizacion | q4f16 (WebGPU), uint8 (encoder WASM/CPU), q4 (decoder WASM/CPU) |
| Idiomas soportados | noruego (no), bokmål (nb), nynorsk (nn), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con ficheros externos `.onnx_data` shardeados por debajo de 256 MB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3: un encoder transformer que procesa espectrogramas mel de 30 segundos y un decoder autorregresivo que genera tokens de texto, con atención cruzada entre ambos. El modelo original NbAiLab/nb-whisper-large fue ajustado por la Biblioteca Nacional de Noruega a partir de openai/whisper-large-v3 sobre datos en noruego, lo que mejora sustancialmente el rendimiento en bokmål y nynorsk frente al modelo multilingüe de OpenAI. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento ni de la composición detallada del dataset del ajuste noruego.

La contribución técnica de este repositorio es la conversión y cuantización a ONNX: se generan variantes q4f16 para WebGPU y uint8/q4 para WASM, se shardean los pesos externos en ficheros de menos de 256 MB para respetar los límites de caché y buffers del navegador, y se conservan las capas de atención cruzada en los índices [7, 10, 12, 13, 16, 17, 19, 21, 24, 25] para habilitar marcas de tiempo a nivel de palabra. No se documenta en la información disponible si hubo etapas adicionales de RLHF o DPO en el modelo base.

## Capacidades

- Transcripción de voz a texto en noruego (bokmål y nynorsk) e inglés.
- Generación de marcas de tiempo a nivel de palabra gracias a la preservación de las capas de alineación de atención cruzada.
- Ejecución en cliente: inferencia en navegador mediante Transformers.js y ONNX Runtime Web, con backend WebGPU o WASM/CPU.
- Selección de tarea de transcripción o traducción al inglés mediante el parámetro `task`.
- Procesamiento de audio de hasta 30 segundos por ventana, con posibilidad de encadenar ventanas para audios más largos.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico, ya que es un modelo puramente de ASR.
- Capacidades multilingües limitadas a los cuatro códigos de idioma indicados; no cubre otras lenguas.

## Casos de uso

- Transcripción en el navegador sin servidor: aplicaciones web que transcriben audio del micrófono o de ficheros subidos por el usuario directamente en el cliente, evitando enviar datos de voz a un backend y reduciendo costes de infraestructura.
- Subtitulado de vídeo con marcas de tiempo por palabra: la preservación de las capas de alineación permite generar subtítulos sincronizados a nivel de palabra, útil en herramientas de edición o plataformas de vídeo en noruego.
- Herramientas de accesibilidad: dictado y transcripción en vivo para usuarios con discapacidad auditiva o para la creación de actas de reuniones en entornos noruegos, aprovechando el ajuste específico al idioma.
- Aplicaciones offline o de baja conectividad: al ejecutarse en WASM/CPU en el navegador, puede funcionar en escenarios donde no hay acceso a APIs en la nube o donde la latencia de red es un problema.
- Prototipado rápido de productos ASR: desarrolladores que quieran validar una experiencia de transcripción en noruego sin montar infraestructura de GPU, usando la variante WebGPU para mayor velocidad.
- Investigación en procesamiento de voz: evaluación comparativa de cuantizaciones q4f16 frente a uint8/q4 en condiciones reales de navegador, o estudio de la degradación de precisión en marcas de tiempo tras la cuantización.
- Educación y aprendizaje de idiomas: transcripción de audio en noruego para ejercicios de pronunciación o generación de material didáctico con tiempos por palabra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER, latencia ni comparativas numéricas con otras conversiones ONNX o con el modelo base.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional, ya que la inferencia se ejecuta en el navegador; el consumo de memoria depende del backend. La variante WebGPU q4f16 carga aproximadamente 0,5 GB de encoder más alrededor de 0,6 GB de decoder (suma de shards), mientras que la variante WASM uint8/q4 ronda 0,6 GB de encoder y 0,8 GB de decoder.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU en el navegador (Chrome, Edge); no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs de consumo recientes con WebGPU habilitado, así como en CPU mediante WASM.
- Opciones de despliegue: Transformers.js con ONNX Runtime Web (WebGPU o WASM); también puede ejecutarse con ONNX Runtime en otros entornos si se adaptan los shards.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware del cliente, del backend seleccionado y de la longitud del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| svonava/nb-whisper-large-onnx | ~1.550 M | 30 s por ventana | no, nb, nn, en | Apache 2.0 | ONNX (WebGPU/WASM) |
| NbAiLab/nb-whisper-large | ~1.550 M | 30 s por ventana | no, nb, nn, en | Apache 2.0 | safetensors (PyTorch) |
| openai/whisper-large-v3 | ~1.550 M | 30 s por ventana | multilingüe (99 idiomas) | Apache 2.0 | safetensors, ONNX en otros repos |

La diferencia principal frente al modelo base es el formato y la orientación a cliente: nb-whisper-large-onnx está cuantizado y shardeado para navegador, mientras que NbAiLab/nb-whisper-large requiere un entorno Python con GPU o CPU. Frente a whisper-large-v3, el ajuste noruego mejora la precisión en bokmål y nynorsk a costa de perder cobertura de los ~99 idiomas del original. No se dispone de datos de benchmarks para comparar numéricamente el rendimiento.

## Limitaciones y advertencias

- La cuantización q4f16 y uint8/q4 puede degradar la precisión de transcripción y de las marcas de tiempo frente al modelo en precisión completa; no se documenta el impacto exacto.
- Cobertura lingüística limitada a noruego (bokmål y nynorsk) e inglés; no es adecuado para otros idiomas.
- Ventana de audio nativa de 30 segundos; audios más largos requieren segmentación y pueden perder contexto entre ventanas.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en silencios, ruido o audio de baja calidad.
- Sesgos potenciales heredados de los datos de entrenamiento del modelo base; no se documentan análisis de sesgo en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la Biblioteca Nacional de Noruega recomienda marcar los subtítulos generados como producidos por NB-Whisper y advierte de que, para descargas realizadas en Noruega, pueden aplicarse requisitos de atribución bajo la ley de derechos de autor noruega.
- La Biblioteca Nacional de Noruega declina cualquier responsabilidad por resultados derivados de usos de terceros.
- El rendimiento en navegador depende del soporte WebGPU del cliente; en navegadores sin WebGPU se recurre a WASM, con mayor latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/svonava/nb-whisper-large-onnx
- Modelo base: https://huggingface.co/NbAiLab/nb-whisper-large
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
