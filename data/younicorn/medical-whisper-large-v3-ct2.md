# Younicorn/Medical-Whisper-Large-v3-CT2

## Resumen

Medical-Whisper-Large-v3-CT2 es una conversión a CTranslate2 del modelo Na0s/Medical-Whisper-Large-v3, un Whisper Large v3 ajustado para reconocimiento automático del habla en el ámbito médico. Lo publica el usuario Younicorn y su propósito es ofrecer el modelo base en un formato optimizado para inferencia con CTranslate2, permitiendo elegir el tipo de cómputo en el momento de la carga sin necesidad de descargar variantes distintas.

El repositorio contiene dos modelos almacenados (float16 e int8_float16) que comparten la misma arquitectura Whisper Large v3 y pueden cargarse con múltiples tipos de cuantización. El modelo está orientado a transcripción de audio en inglés, con la particularidad de haber sido ajustado sobre datos médicos, lo que lo hace relevante para aplicaciones de transcripción clínica, dictado médico y procesamiento de conversaciones entre profesionales sanitarios y pacientes.

La conversión a CTranslate2 reduce el tamaño de descarga y facilita el despliegue en entornos de producción, tanto en GPU CUDA como en CPU, lo que lo convierte en una opción práctica para pipelines de transcripción donde el rendimiento y el consumo de memoria son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Large v3 (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPUs) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas float16/ e int8_float16/) |

## Arquitectura y entrenamiento

El modelo se basa en Whisper Large v3, una arquitectura transformer encoder-decoder diseñada para reconocimiento automático del habla. El modelo original Na0s/Medical-Whisper-Large-v3 es un ajuste fino (finetune) del Whisper Large v3 sobre datos del dominio médico, aunque la información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La conversión a CTranslate2 es la innovación principal de esta ficha: permite almacenar dos precisiones (float16 de 3.090 MB e int8_float16 de 1.554 MB) y seleccionar el tipo de cómputo en tiempo de carga entre ocho opciones distintas, incluyendo int16 para CPUs Intel. Esto reduce el tamaño de descarga y facilita el despliegue en entornos con recursos limitados.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, con ajuste específico al dominio médico.
- Transcripción de audio a texto con la arquitectura Whisper Large v3.
- Selección flexible del tipo de cómputo en la carga del modelo (float16, bfloat16, int8, int16, etc.).
- Ejecución tanto en GPU CUDA como en CPU.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del ASR.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Transcripción de dictados médicos: el modelo puede convertir grabaciones de voz de profesionales sanitarios en texto estructurado, aprovechando su ajuste al dominio médico para mejorar la precisión en terminología clínica.
- Documentación clínica automatizada: integración en sistemas de historia clínica electrónica para transcribir consultas y generar notas automáticas, con la ventaja de la cuantización int8 para reducir requisitos de memoria en servidores compartidos.
- Atención al paciente por voz: transcripción de llamadas o conversaciones con pacientes para su posterior análisis, usando la variante int8_float16 en entornos con GPU de gama media.
- Procesamiento de audio en CPU: la opción int16 para CPUs Intel permite desplegar transcripción médica en equipos sin GPU, útil en consultas o clínicas con infraestructura limitada.
- Pipelines de investigación clínica: transcripción de entrevistas o grabaciones de ensayos clínicos en inglés, con la flexibilidad de elegir la precisión según el presupuesto de cómputo.
- Sistemas de accesibilidad en entornos sanitarios: conversión de audio a texto para pacientes con discapacidad auditiva o para generar subtítulos en vídeos de formación médica.
- Integración en aplicaciones de telemedicina: transcripción en tiempo casi real de consultas remotas, aprovechando el formato CTranslate2 para despliegue en contenedores y servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 3.090 MB en float16 (carpeta float16/) y 1.554 MB en int8_float16 (carpeta int8_float16/).
- GPU recomendadas: no disponible; el modelo es compatible con CUDA y CPU según la model card.
- Cabe en GPU de consumo: sí, gracias a la variante int8_float16 de 1.554 MB, aunque no se especifican modelos concretos de GPU.
- Opciones de despliegue: CTranslate2 (librería nativa del formato), con soporte para CUDA y CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Medical-Whisper-Large-v3-CT2 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (CTranslate2) |
| Na0s/Medical-Whisper-Large-v3 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Whisper Large v3 (original) | no disponible | no disponible | no disponible | MIT (según OpenAI) | Hugging Face / OpenAI |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está limitado al idioma inglés según la model card; no se ha documentado soporte para otros idiomas.
- No se han publicado métricas de rendimiento (WER, benchmarks) que permitan evaluar su precisión frente al modelo base o a alternativas.
- Al ser un ajuste fino sobre datos médicos, puede presentar sesgos específicos del dataset de entrenamiento, aunque no se detallan.
- Riesgo de alucinación inherente a los modelos de transcripción, especialmente en audio con ruido o terminología poco frecuente.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Na0s/Medical-Whisper-Large-v3.
- El repositorio tiene un número muy bajo de descargas (64) y likes (0), lo que sugiere poca validación comunitaria.
- No se documentan restricciones específicas para uso clínico real; cualquier aplicación en producción sanitaria debería someterse a validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/Medical-Whisper-Large-v3-CT2
- Modelo base: https://huggingface.co/Na0s/Medical-Whisper-Large-v3
