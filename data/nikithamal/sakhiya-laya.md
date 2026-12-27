# NikitHamal/sakhiya-laya

## Resumen

Sakhiya Laya es un modelo compacto de síntesis de voz (text-to-speech) para nepalí (`ne`) desarrollado por Nikit Hamal como parte del proyecto Sakhiya. Con 4.551.184 parámetros (aproximadamente 4,5 M), combina un codificador-decodificador neuronal con un sintetizador acústico ligero de tipo fuente-filtro denominado LayaSF. Genera audio mono a 24 kHz y está distribuido en formatos ONNX en INT8 (5,10 MB) y GGUF en Q8_0 (4,72 MB).

El modelo resuelve la conversión de texto nepalí a voz en entornos con recursos muy limitados: su tamaño reducido y su bajo coste computacional permiten inferencia en CPU y en navegador. Según la model card, el factor de tiempo real (RTF) en CPU con ONNX es de 0,025x, lo que implica que sintetiza audio unas 40 veces más rápido que tiempo real. Es relevante porque cubre un idioma de bajos recursos (nepalí) con un modelo de menos de 5 MB, desplegable en web mediante SDK JavaScript o en servidor con ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador neuronal + sintetizador acustico fuente-filtro (LayaSF) |
| Parametros totales | 4.551.184 (aprox. 4,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; procesa fonemas y prosodia) |
| Tipos de cuantizacion | INT8 (ONNX), Q8_0 (GGUF) |
| Idiomas soportados | Nepalí (`ne`) |
| Licencia | Sakhiya Preview Model License v1.0 |
| Formato de pesos | ONNX (`laya_enc.int8.onnx`, `laya_dec.int8.onnx`) y GGUF (`model.q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura neuronal de codificador-decodificador acoplada a un sintetizador acústico fuente-filtro ligero (LayaSF). El codificador procesa fonemas y prosodia (`laya_enc.int8.onnx`, 1,92 MB en INT8) y el decodificador produce parámetros acústicos (`laya_dec.int8.onnx`, 3,17 MB en INT8); el sintetizador DSP de fuente-filtro reconstruye la señal de audio a partir de esos parámetros, cuyos valores y la tabla de símbolos fonéticos se especifican en `config.json`. La salida es mono a 24.000 Hz.

La información disponible no detalla el número de tokens o horas de audio de entrenamiento, la composición del conjunto de datos ni el uso de técnicas de ajuste como RLHF o DPO. Tampoco se describe el mecanismo exacto de atención ni innovaciones adicionales de entrenamiento. El paquete GGUF (`model.q8_0.gguf`, 4,72 MB) se presenta como un paquete nativo cuantizado en Q8_0.

## Capacidades

- Síntesis de voz (text-to-speech) en nepalí a partir de texto en escritura nepalí (por ejemplo, «नमस्ते, म सखिया हुँ।»).
- Conversión de texto a fonemas y predicción de parámetros prosódicos y acústicos.
- Síntesis de audio mono a 24 kHz mediante el sintetizador fuente-filtro.
- Ejecución en navegador mediante el SDK JavaScript de Sakhiya (`sakhiya.js`) y en servidor mediante ONNX Runtime.
- Ejecución offline en CPU con un factor de tiempo real de 0,025x según la model card.
- Soporte de cuantización INT8 y Q8_0 para despliegue con huella mínima (menos de 6 MB).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento extendido.

## Casos de uso

- Lectura de noticias y contenidos web en nepalí: el modelo convierte texto nepalí en voz a 24 kHz, y su pequeño tamaño permite integrarlo en el SDK de navegador para reproducción directa en el cliente sin servidores de síntesis.
- Asistentes de voz offline en dispositivos con CPU: con un RTF de 0,025x en CPU, puede sintetizar respuestas en tiempo real en equipos sin GPU, como ordenadores de bajo coste o dispositivos embebidos.
- Accesibilidad para personas con discapacidad visual: permite leer en voz alta interfaces, documentos y avisos escritos en nepalí, ejecutándose localmente con ONNX Runtime.
- Sistemas de megafonía y avisos automatizados en nepalí: la síntesis rápida en CPU permite generar mensajes pregrabados o dinámicos para transporte, comercios o servicios públicos.
- Prototipado de aplicaciones de idioma nepalí: el repositorio incluye demo web y SDK, lo que facilita evaluar y prototipar aplicaciones de voz sin infraestructura pesada.
- Investigación en síntesis de voz de bajos recursos: el modelo sirve como referencia reproducible (4,5 M de parámetros, licencia de pesos publicada, checksums y configuración DSP) para estudiar arquitecturas fuente-filtro neuronales.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WER closed-loop | 11,56% | Benchmark de 32 prompts en nepalí |
| CER closed-loop | 2,73% | Benchmark de 32 prompts en nepalí |
| CPU Real-Time Factor (ONNX) | 0,025x | Inferencia en CPU |

No se han publicado resultados de benchmarks adicionales (como comparativas con otros sistemas TTS) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está orientado a CPU y navegador, con pesos de 5,10 MB (ONNX INT8) o 4,72 MB (GGUF Q8_0).
- GPU recomendadas: no se especifican; el diseño está pensado para ejecución en CPU sin GPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU, dado el tamaño inferior a 6 MB.
- Opciones de despliegue: ONNX Runtime (servidor o local), SDK JavaScript de Sakhiya en navegador y paquete GGUF Q8_0 (la información no detalla el motor compatible con el GGUF).
- Latencia y rendimiento: RTF de 0,025x en CPU con ONNX según la model card (aproximadamente 40 veces más rápido que tiempo real); no se publican cifras de throughput ni latencia absoluta.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia interna, el propio modelo se describe como un TTS nepalí compacto de 4,5 M de parámetros y menos de 6 MB de pesos, pero no hay cifras de otros sistemas TTS en nepalí para contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Alcance lingüístico restringido: solo nepalí (`ne`); no hay soporte documentado de otros idiomas.
- Evaluación limitada: las métricas de WER y CER provienen de un benchmark cerrado de 32 prompts, por lo que pueden no representar el rendimiento en dominios generales.
- Riesgo de errores de pronunciación y prosodia en texto fuera de dominio o con caracteres no cubiertos por la tabla de fonemas de `config.json`.
- Licencia Sakhiya Preview Model License v1.0: uso personal, educativo, de investigación y comercial permitido con atribución («Voice by Sakhiya» y enlace a https://github.com/NikitHamal/Sakhiya); se prohíben la redistribución de pesos modificados, el entrenamiento de otros modelos de voz con sus salidas o pesos y la suplantación de identidad.
- No se documentan sesgos específicos, pero al ser un modelo entrenado para un único idioma y voz concreta puede presentar limitaciones de variedad de hablantes y estilos.
- En producción conviene verificar el cumplimiento de la atribución exigida por la licencia y revisar `SHA256SUMS.txt` para validar la integridad de los archivos.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-laya
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Licencia de pesos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Guía de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
