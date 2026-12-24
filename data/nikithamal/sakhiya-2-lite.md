# NikitHamal/sakhiya-2-lite

## Resumen

Sakhiya 2 Lite es un modelo ligero de síntesis de voz (text-to-speech) para nepalí, desarrollado por Nikit Hamal. Combina un encoder-decoder neuronal compacto con el sintetizador de fuente-filtro LayaSF, y se distribuye en formato ONNX con cuantización INT8. El modelo completo ocupa 1,10 MB y tiene 991 000 parámetros.

La relevancia del modelo radica en su reducido consumo de recursos: puede ejecutarse en CPU con un factor de tiempo real de 0,104x y también en navegador mediante el SDK web del proyecto. Genera audio mono a 24 kHz y reporta una tasa de error de palabras del 9,33 % y una tasa de error de caracteres del 2,29 % en un benchmark de 32 prompts en nepalí con evaluación de bucle cerrado.

Está publicado en Hugging Face, aunque el tamaño del repositorio aparece como 0,0 GB en los metadatos, lo que impide verificar los archivos reales. Su licencia es la Sakhiya Preview Model License v1.0, que permite uso personal, educativo, de investigación y comercial con atribución, pero restringe la redistribución de pesos modificados y el entrenamiento de otros modelos de voz con sus salidas o pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder neuronal + sintetizador acústico fuente-filtro (LayaSF) |
| Parametros totales | 991 000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 en ambos modelos ONNX |
| Idiomas soportados | Nepalí (`ne`) |
| Licencia | Sakhiya Preview Model License v1.0 |
| Formato de pesos | ONNX (`laya_enc.int8.onnx`, `laya_dec.int8.onnx`); la etiqueta de Hugging Face también incluye GGUF, aunque no se detallan ficheros GGUF en la model card |

Datos adicionales: frecuencia de muestreo de 24 000 Hz en mono, tamaño total de los pesos de 1,10 MB, fichero `config.json` con la tabla de símbolos fonéticos y parámetros DSP de fuente-filtro, y `SHA256SUMS.txt` con sumas de verificación.

## Arquitectura y entrenamiento

La arquitectura combina un encoder de fonemas y prosodia (`laya_enc.int8.onnx`, 402 KB) y un decoder de parámetros acústicos (`laya_dec.int8.onnx`, 698 KB), ambos en INT8, con el sintetizador de fuente-filtro LayaSF. El decoder predice parámetros acústicos que el sintetizador DSP convierte en señal de audio; la implementación de referencia en JavaScript se encuentra en `docs/laya_sf.js` del repositorio del proyecto.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO. Tampoco se especifican innovaciones de decodificación o atención. El dato de rendimiento reportado es una WER en bucle cerrado del 9,33 % y una CER del 2,29 % sobre un benchmark de 32 prompts en nepalí, con un factor de tiempo real de 0,104x en CPU mediante ONNX Runtime.

## Capacidades

- Síntesis de voz en nepalí a partir de texto, con salida mono a 24 kHz.
- Conversión de texto a fonemas y modelado de prosodia mediante el encoder.
- Generación de parámetros acústicos y síntesis de audio mediante el sintetizador fuente-filtro LayaSF.
- Ejecución en navegador mediante el SDK JavaScript de Sakhiya (`sakhiya.js`) y en servidor mediante ONNX Runtime.
- Inferencia en CPU con bajo coste computacional (factor de tiempo real de 0,104x).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad.
- No soporta otros idiomas distintos del nepalí según los metadatos.

## Casos de uso

- Lector de pantalla para contenidos en nepalí: el modelo puede sintetizar texto nepalí en tiempo real en CPU, lo que lo hace adecuado para aplicaciones de accesibilidad en dispositivos sin GPU.
- Integración en aplicaciones web: el SDK de navegador permite reproducir avisos o mensajes en nepalí sin infraestructura de servidor, usando los ficheros ONNX de 1,10 MB.
- Asistentes de voz embebidos: su tamaño reducido y su ejecución en CPU permiten incluirlo en dispositivos con recursos limitados para respuestas habladas en nepalí.
- Sistemas de anuncios y megafonía: generación de avisos pregrabados o dinámicos en nepalí en entornos con poca capacidad de cómputo.
- Prototipado de interfaces conversacionales en nepalí: útil para pruebas de concepto de asistentes o chatbots con salida de voz antes de invertir en modelos mayores.
- Investigación en TTS de bajos recursos: el modelo y su sintetizador fuente-filtro sirven como referencia reproducible para experimentos con idiomas con pocos datos, siempre que se respeten las restricciones de licencia sobre entrenamiento con sus salidas o pesos.
- Educación y aprendizaje de nepalí: reproducción de frases y vocabulario en nepalí en aplicaciones educativas ligeras.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| WER en bucle cerrado | 9,33 % | Benchmark de 32 prompts en nepalí |
| CER en bucle cerrado | 2,29 % | Benchmark de 32 prompts en nepalí |
| Factor de tiempo real en CPU | 0,104x | ONNX Runtime |
| Frecuencia de muestreo | 24 000 Hz mono | — |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de síntesis de voz y la model card solo reporta WER, CER y factor de tiempo real.

## Requisitos de hardware

- VRAM estimada: no aplica en ejecución CPU; los pesos ONNX INT8 suman 1,10 MB, por lo que la huella en memoria es mínima.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU y navegador. Cualquier GPU compatible con ONNX Runtime podría ejecutarlo, pero no hay datos de rendimiento en GPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU, dado el tamaño de 1,10 MB.
- Opciones de despliegue: ONNX Runtime en servidor, SDK web `sakhiya.js` en navegador y la implementación de referencia `docs/laya_sf.js` del repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: factor de tiempo real de 0,104x en CPU mediante ONNX, lo que implica que la síntesis es aproximadamente diez veces más rápida que el tiempo real en el entorno medido; no se detallan las características exactas del hardware de prueba.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de TTS en nepalí ni datos de otros sistemas con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Solo soporta nepalí (`ne`); no hay evidencia de capacidades multilingües.
- El benchmark de evaluación es pequeño (32 prompts) y en bucle cerrado, por lo que los valores de WER y CER pueden no representar el rendimiento en producción con texto arbitrario.
- No se documentan sesgos específicos, pero un modelo entrenado con datos limitados de un solo idioma puede presentar sesgos de pronunciación o prosodia no evaluados.
- Riesgo de alucinación en el sentido de errores de pronunciación o prosodia en texto fuera de dominio; no hay evaluación abierta reportada.
- La licencia Sakhiya Preview Model License v1.0 permite uso comercial con atribución obligatoria ("Voice by Sakhiya" más enlace al repositorio), pero prohíbe redistribuir pesos modificados, entrenar otros modelos de voz con sus salidas o pesos y suplantar identidad.
- El tamaño del repositorio en Hugging Face figura como 0,0 GB, lo que no coincide con los 1,10 MB declarados en la model card; conviene verificar los ficheros antes de desplegar.
- La etiqueta de Hugging Face incluye GGUF, pero la model card no describe ficheros GGUF; la disponibilidad real de ese formato no está confirmada.
- No hay información sobre el proceso de entrenamiento, datos utilizados ni evaluación de robustez ante ruido o entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikitHamal/sakhiya-2-lite
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Licencia de pesos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Guía de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
