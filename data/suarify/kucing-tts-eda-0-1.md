# Suarify/kucing-tts-eda-0.1

## Resumen

Kucing TTS — Eda es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, una iniciativa independiente con sede en Malasia. Se trata de la voz femenina suave y cálida de la serie Kucing TTS, pensada para generar habla natural en malayo a partir de texto escrito, con un front-end de conversión grafema-fonema (G2P) específico para malayo que garantiza una pronunciación local correcta. El modelo se distribuye en formato ONNX cuantizado a int8 y ocupa apenas 8,46 MB, lo que lo convierte en una opción extremadamente ligera para despliegue en entornos con recursos limitados, incluidos navegadores.

La relevancia de este modelo radica en su tamaño reducido y su licencia Apache-2.0, que permite uso comercial sin restricciones significativas. Frente a los grandes sistemas TTS multilingües, Kucing TTS — Eda apuesta por un decodificador compacto de tipo source-filter entrenado específicamente con habla malaya, lo que reduce la huella computacional a costa de limitar su cobertura a un único idioma. Es una pieza útil para aplicaciones de accesibilidad, asistentes de voz locales o generación de audio en productos dirigidos al mercado malayo.

El repositorio tiene un tamaño aproximado de 8,7 MB e incluye los pesos cuantizados, el front-end G2P, la configuración y el código de inferencia. El modelo se publicó en noviembre de 2026 y cuenta con 128 descargas en Hugging Face, sin likes registrados hasta la fecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador compacto source-filter con front-end G2P para malayo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | int8 (pesos), fp16 (constantes) en formato ONNX |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 8,46 MB) |
| Frecuencia de muestreo de salida | 24 kHz, float32 |
| Tamano del repositorio | ~8,7 MB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de decodificador compacto de tipo source-filter, un enfoque clásico en síntesis de voz que separa la fuente glotal (excitación periódica) del filtro vocal (respuesta del tracto vocal). Esta elección permite un modelo de muy pocos parámetros en comparación con los sistemas neuronales end-to-end basados en transformers, a cambio de una expresividad potencialmente menor. El front-end es un conversor grafema-fonema específico para malayo, lo que asegura que la pronunciación respete las reglas fonéticas locales en lugar de aplicar reglas de otros idiomas.

No se han publicado en la información disponible detalles sobre el volumen de datos de entrenamiento, la composición del corpus de habla malaya, ni si se aplicaron técnicas de RLHF, DPO o ajuste fino con preferencias humanas. Tampoco se especifica si el entrenamiento incluyó aumentación de datos o técnicas de decodificación especulativa. La model card menciona que las bases DFT se generan en tiempo de ejecución, lo que contribuye a mantener reducido el tamaño del artefacto.

## Capacidades

- Síntesis de voz en malayo a partir de texto escrito, con salida a 24 kHz en float32.
- Pronunciación natural en malayo gracias al front-end G2P específico del idioma.
- Voz femenina con timbre suave y cálido (perfil de la voz "Eda").
- Inferencia en formato ONNX, apta para ejecución en CPU y en navegador.
- Integración mediante la librería `kucing` (`Kucing.from_pretrained(...)`) o el script `infer.py`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo TTS.
- No se documenta soporte multilingüe más allá del malayo.

## Casos de uso

- **Lectura de contenido para accesibilidad**: el modelo puede convertir artículos, noticias o documentos en audio malayo para personas con discapacidad visual, gracias a su reducido tamaño que permite ejecutarlo localmente sin depender de servicios en la nube.
- **Asistentes de voz para el mercado malayo**: integración en aplicaciones de atención al cliente o asistentes domésticos que necesiten respuestas habladas en malayo con pronunciación local correcta, usando el front-end G2P para evitar errores fonéticos.
- **Generación de audio en el navegador**: al distribuirse en ONNX de 8,46 MB, puede ejecutarse en el cliente mediante WebAssembly u ONNX Runtime Web, habilitando funciones de lectura en voz alta sin coste de servidor.
- **Sistemas de navegación y avisos**: generación de instrucciones de voz pregrabadas o dinámicas para aplicaciones de transporte, mapas o señalización en malayo, donde el tamaño reducido permite desplegar en dispositivos embebidos.
- **Prototipado rápido de productos de voz**: gracias a la licencia Apache-2.0 y a la simplicidad de la API (`m("Selamat pagi, apa khabar?")`), los equipos pueden validar ideas de producto con voz malaya sin incurrir en costes de licencia ni infraestructura pesada.
- **Generación de audiolibros y pódcast en malayo**: el modelo puede narrar textos largos por fragmentos, y su naturaleza ligera permite procesar grandes volúmenes en CPU sin necesidad de GPU dedicada.
- **Investigación en TTS de bajos recursos**: sirve como línea base compacta para experimentos de síntesis de voz en malayo, comparando enfoques source-filter frente a modelos neuronales más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas como MOS (Mean Opinion Score), CMOS, WER del G2P ni comparaciones con otros sistemas TTS. Tampoco se documentan latencia ni throughput medidos.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no aplica en sentido estricto; el modelo es de 8,46 MB en int8 y puede ejecutarse en CPU. En GPU, el consumo de memoria sería inferior a 1 GB.
- **GPU recomendadas**: no se especifican; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100, H100) podría ejecutarlo, aunque el modelo está claramente orientado a CPU.
- **Consumer GPU**: sí, cabe holgadamente en cualquier GPU de consumo e incluso en dispositivos móviles y navegadores.
- **Opciones de despliegue**: ONNX Runtime (CPU/GPU/Web), la librería `kucing`, el script `infer.py` y la demo web en Hugging Face Spaces. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los sistemas TTS multilingües habituales (por ejemplo, modelos basados en transformers o difusión) difieren sustancialmente en tamaño y arquitectura, pero no se han facilitado datos que permitan una comparación rigurosa de parámetros, contexto, rendimiento o licencia. Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- **Cobertura lingüística única**: el modelo solo soporta malayo; no se ha validado para otros idiomas y probablemente produzca resultados deficientes fuera de él.
- **Voz sintética**: la model card advierte explícitamente de que se trata de habla sintética y pide indicarlo cuando se utilice. Existe riesgo de uso indebido para suplantación o desinformación si no se etiqueta el audio generado.
- **Expresividad limitada**: la arquitectura source-filter compacta puede ofrecer menos naturalidad y variabilidad prosódica que modelos neuronales de mayor tamaño; no se han publicado métricas MOS que lo confirmen.
- **Riesgo de alucinación fonética**: como todo sistema TTS, puede pronunciar incorrectamente palabras no vistas, siglas o términos extranjeros pese al front-end G2P.
- **Sesgos**: no se documentan sesgos conocidos, pero al entrenarse con habla malaya de una región concreta podría reflejar características dialectales específicas no representativas de todo el malayo.
- **Licencia**: Apache-2.0 permite uso comercial y modificación, pero se solicita atribución a Suarify (suarify.my). No se imponen restricciones adicionales documentadas.
- **Madurez**: el modelo tiene pocas descargas y ningún like, y se publicó recientemente; no hay evidencia de uso en producción a gran escala.
- **Ausencia de benchmarks**: la falta de métricas objetivas dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-eda-0.1
- Demo web (Hugging Face Spaces): https://huggingface.co/spaces/Suarify/kucing-tts-web
- Sitio del autor: https://suarify.my
