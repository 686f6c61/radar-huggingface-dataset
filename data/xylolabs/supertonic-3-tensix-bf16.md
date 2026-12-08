# Xylolabs/supertonic-3-Tensix-BF16

## Resumen

Supertonic 3 for Tenstorrent Tensix es una conversión del modelo de síntesis de voz Supertone/supertonic-3, preparada por Xylolabs para ejecutarse sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo original es un sistema TTS que combina varios componentes —predictor de duración, codificador de texto, estimador de vectores y vocoder— que en este repositorio se distribuyen como pesos ONNX empaquetados en safetensors, listos para su despliegue en hardware Tensix mediante la pila TTNN.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo TTS de aproximadamente 99 millones de parámetros con licencia OpenRAIL-M, útil para síntesis de voz en producción. Por otro, ejemplifica un patrón de conversión de grafos ONNX a formatos nativos de NPU (BF16 y BFP8), un paso necesario para llevar modelos de audio a aceleradores que no ejecutan ONNX Runtime de forma directa. El repositorio incluye tanto los pesos completos en BF16/FP32 como componentes preempaquetados en BFP8 optimizados para distintos tamaños de ventana latente.

El tamaño del repositorio es de 0,9 GB y el modelo base declarado es Supertone/supertonic-3. La fecha de creación indicada en los metadatos es el 12 de noviembre de 2026 y la última actualización el 7 de diciembre de 2026. No se dispone de información sobre los idiomas soportados en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS multi-componente (predictor de duracion, codificador de texto, estimador de vectores y vocoder), exportado como grafos ONNX y empaquetado en safetensors |
| Parametros totales | 99.218.647 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el codificador de texto de los componentes BFP8 trabaja con ventanas de 64 tokens; no se especifica el limite del modelo original) |
| Tipos de cuantizacion | BF16, FP32 y BFP8 (bfloat8_b) |
| Idiomas soportados | No disponible |
| Licencia | OpenRAIL-M (BigScience Open RAIL-M, con las restricciones de uso del anexo A); el codigo de conversion es Apache-2.0 |
| Formato de pesos | Safetensors que materializan grafos ONNX; carpetas `bf16/` y `components-bfp8/` |

## Arquitectura y entrenamiento

El modelo es un sistema TTS por etapas, no un transformer monolítico. La carpeta `bf16/` contiene los pesos ONNX de cuatro submodelos: el predictor de duración, el codificador de texto, el estimador de vectores y el vocoder. Estos grafos se han convertido a BF16/FP32 conservando las interfaces de entrada y salida originales, de modo que pueden restaurarse a ONNX y usarse con el bucle de síntesis del repositorio original. La carpeta `components-bfp8/` contiene un codificador de texto de 64 tokens y grupos de estimador de vectores y vocoder para ventanas de 32, 48 y 64 frames latentes, en formato BFP8.

La fidelidad numérica de la conversión BF16 está documentada en la model card: la diferencia relativa L2 respecto a los grafos originales en CPU es de 0 para el predictor de duración, 0,00975 (SNR 40,22 dB) para el codificador de texto, 0,00848 (SNR 41,43 dB) para el estimador de vectores y 0,04679 (SNR 26,60 dB) para el vocoder. El vocoder es, por tanto, el componente con mayor desviación numérica. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esta información corresponde al modelo base y no se incluye en la documentación disponible.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, mediante el pipeline de cuatro etapas del modelo original.
- Predicción de duración fonética, que permite controlar el ritmo de la locución generada.
- Codificación de texto con ventanas de 64 tokens en los componentes BFP8.
- Generación de frames latentes en ventanas de 32, 48 y 64 frames, según el grupo de componentes empleado.
- Vocoder para convertir representaciones latentes en forma de onda de audio.
- Ejecución sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante TTNN, además de la ejecución CPU de referencia vía ONNX Runtime.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz en producción sobre hardware Tenstorrent: el modelo puede desplegarse en NPUs Wormhole o Blackhole para generar locuciones sin depender de GPU convencionales, usando los grafos BF16 restaurados a ONNX o los componentes BFP8.
- Lectura de contenido para accesibilidad: conversión de artículos o documentos a audio con control de ritmo gracias al predictor de duración, integrable en lectores de pantalla o servicios de audiolibro.
- Generación de avisos y notificaciones de voz: el pipeline permite sintetizar mensajes cortos con baja latencia, adecuado para sistemas de megafonía, asistentes telefónicos o alertas industriales.
- Doblaje y locución automatizada de vídeo: el modelo puede generar pistas de voz para contenido pregrabado, con la ventana latente de 48 o 64 frames para fragmentos más largos.
- Prototipado de interfaces conversacionales: combinado con un LLM externo, el TTS puede cerrar el bucle de voz en asistentes, ya que el modelo solo se encarga de la síntesis y no del razonamiento.
- Investigación en eficiencia de NPU: los componentes BFP8 y las métricas de fidelidad numérica publicadas permiten estudiar el impacto de la cuantización de bloque en calidad de audio y comparar frente a la ejecución BF16.
- Evaluación de pipelines TTS en entornos con restricciones de memoria: el repositorio de 0,9 GB y los grupos de componentes por tamaño de ventana facilitan probar configuraciones ajustadas a recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye métricas de fidelidad numérica de la conversión respecto a los grafos originales en CPU, que se recogen en la tabla siguiente.

| Componente | Diferencia relativa L2 | SNR (dB) |
|---|---|---|
| Predictor de duracion | 0 | No aplica |
| Codificador de texto | 0,00975 | 40,22 |
| Estimador de vectores | 0,00848 | 41,43 |
| Vocoder | 0,04679 | 26,60 |

No se proporcionan métricas de calidad perceptual (MOS), latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 99,2 millones de parámetros, los pesos en BF16 ocupan aproximadamente 0,2 GB y el repositorio completo 0,9 GB, por lo que la huella de memoria es reducida.
- GPU recomendadas: el destino principal son NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante TTNN; la ejecución de referencia en CPU se realiza con ONNX Runtime.
- Cabe en GPU de consumo: sí, por tamaño de pesos, aunque la ruta soportada oficialmente es Tensix y CPU con ONNX Runtime.
- Opciones de despliegue: TTNN sobre Tenstorrent, ONNX Runtime en CPU tras restaurar los grafos con `convert_supertonic.py`, y el bucle de síntesis del repositorio original de Supertone.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/supertonic-3-Tensix-BF16 | 99,2 M | No disponible | OpenRAIL-M | Hugging Face | Conversion para NPU Tensix con BF16 y BFP8 |
| Supertone/supertonic-3 | No disponible | No disponible | OpenRAIL-M | Hugging Face | Modelo base original en ONNX |
| Alternativas TTS open source de tamano comparable | No disponible | No disponible | Variable | Variable | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con otros modelos TTS.

## Limitaciones y advertencias

- La licencia OpenRAIL-M impone restricciones de uso del anexo A; cualquier redistribución debe conservar y hacer cumplir dichas restricciones.
- El modelo está especializado en síntesis de voz: no realiza razonamiento, tool calling ni comprensión de audio de entrada.
- El vocoder presenta la mayor desviación numérica de la conversión (SNR 26,60 dB), lo que puede afectar a la calidad perceptual frente al modelo original.
- No se documentan los idiomas soportados, por lo que no puede garantizarse cobertura multilingüe.
- No se han publicado métricas de calidad de audio (MOS) ni evaluaciones de sesgo o alucinación.
- La ejecución en Tensix requiere la pila TTNN y los componentes BFP8 están limitados a ventanas de 32, 48 o 64 frames latentes y a un codificador de texto de 64 tokens.
- El repositorio fusiona dos publicaciones anteriores (BF16 y Components); las rutas de descarga deben ajustarse a la estructura actual de carpetas.
- El código de conversión es Apache-2.0, pero los pesos y derivados de grafos quedan bajo OpenRAIL-M.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/supertonic-3-Tensix-BF16
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Licencia: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix/blob/main/LICENSE
- Codigo de conversion: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix/blob/main/bf16/convert_supertonic.py
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Repositorio de herramientas de conversion: https://github.com/XylolabsInc/tensix-bfp-gptq
