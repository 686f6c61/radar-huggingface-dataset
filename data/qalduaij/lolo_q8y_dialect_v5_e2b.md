# qalduaij/lolo_Q8y_Dialect_v5_E2B

## Resumen
`lolo_Q8y_Dialect_v5_E2B` es un ajuste fino (fine-tuning) en formato GGUF y safetensors del modelo `unsloth/gemma-4-E2B-it`, desarrollado por Qusai Al-duaij (`qalduaij`) dentro de la familia `lolo` de IA especializada en dialecto kuwaití. Su objetivo es preservar y documentar la fonología, el léxico y el patrimonio marítimo y social del dialecto kuwaití, además de generar guiones de radio, televisión y drama en ese registro.

El modelo parte de la arquitectura Gemma 4 E2B (variante "Effective 2B" orientada a dispositivos edge, portátiles y móviles) y se ha ajustado con LoRA de rango 32 y alpha 64 sobre un corpus de 2.570 pares de entrenamiento y 135 de validación en formato ChatML, construido a partir de 2.368 entradas léxicas verificadas y fuentes audiovisuales (entrevistas, series y obras de teatro kuwaitíes).

Es relevante ahora porque cubre un nicho poco atendido por los modelos generalistas: la generación de habla kuwaití auténtica con reglas fonológicas explícitas (cambios ق→گ, ك→چ, ج→ي) y la producción de narrativa de emisión sin acotaciones escénicas, lista para pipelines de TTS. Su licencia Apache 2.0 y su tamaño compacto facilitan el despliegue local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 E2B (modelo base `unsloth/gemma-4-E2B-it`) |
| Parámetros totales | 5.123.178.051 (dato de safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (el repo incluye pesos GGUF); cuantizaciones concretas no especificadas |
| Idiomas soportados | árabe (dialecto kuwaití) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
El modelo se construye sobre Gemma 4 E2B, una variante compacta de la familia Gemma 4 orientada a inferencia en dispositivos edge. Sobre esa base se aplicó un ajuste fino con LoRA de rango 32 y alpha 64, según la model card. No se detalla en la información disponible si se emplearon técnicas adicionales como RLHF, DPO o decodificación especulativa.

Los datos de entrenamiento provienen de un corpus especializado en dialecto kuwaití: 2.368 entradas léxicas verificadas, estudios fonológicos del dialecto y fuentes audiovisuales y textuales de entrevistas, series de televisión y obras de teatro. El conjunto final consta de 2.570 pares de entrenamiento y 135 de validación en formato ChatML. La innovación destacable es la incorporación explícita de reglas de cambio fonológico kuwaití (ق→گ, ك→چ, ج→ي) y la restricción de generar narrativa de emisión continua sin acotaciones de dirección, lo que facilita su uso directo en lectura en estudio y TTS.

## Capacidades
- Generación de texto conversacional en dialecto kuwaití auténtico, con vocabulario y marcadores sintácticos propios (`قاعد`, `شنو`, `شحقه`, `وايد`, `ألحين`, `عيل`, `أكو`, `ماكو`, `خوش`, `أثاري`, `يتراوالي`).
- Aplicación de reglas fonológicas kuwaitíes en la escritura: ق→گ, ك→چ (kashkasha) y ج→ي.
- Redacción de guiones de radio, televisión y drama en voz de presentador (`المذيع`) o narrador (`الراوي`), sin acotaciones escénicas ni instrucciones de dirección.
- Generación de narrativa de emisión continua, apta para lectura en estudio y pipelines de TTS.
- Capacidad multilingüe limitada a árabe (kuwaití) e inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso
- Producción de guiones de radio y televisión kuwaitíes: el modelo genera prosa de emisión continua en voz de presentador o narrador, sin acotaciones de dirección, por lo que el texto puede pasar directamente a lectura en estudio o a un pipeline de TTS.
- Doblaje y locución automatizada: al producir texto sin instrucciones escénicas y con fonología kuwaití consistente, encaja como etapa previa a la síntesis de voz en árabe kuwaití.
- Preservación y documentación del patrimonio lingüístico: puede emplearse para generar ejemplos de léxico y expresiones kuwaitíes a partir de las 2.368 entradas léxicas del corpus, apoyando proyectos de archivo y divulgación.
- Asistentes conversacionales locales para usuarios kuwaitíes: su tamaño compacto (5.123 millones de parámetros) y su formato GGUF permiten ejecución en portátiles y dispositivos edge con Ollama o LM Studio, útil para atención al cliente en dialecto local.
- Escritura de ficción y drama costumbrista: el ajuste sobre series y obras de teatro kuwaitíes permite generar diálogos y narraciones con registro social y marítimo auténtico.
- Educación y aprendizaje del dialecto: puede servir como herramienta de práctica para estudiantes de árabe que necesiten exponerse a kuwaití auténtico con marcadores léxicos y fonológicos explícitos.
- Investigación en dialectología árabe: el modelo documenta reglas de cambio fonológico y puede usarse para generar corpus sintéticos de kuwaití con fines de análisis lingüístico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Con 5.123 millones de parámetros, una cuantización Q4 requeriría del orden de 3-4 GB y una Q8 del orden de 5-6 GB, aunque estas cifras son estimaciones y no están confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamaño, el modelo es apto para GPU consumer; una RTX 3060 de 12 GB o superior debería poder alojarlo en cuantizaciones de 8 bits o inferiores.
- Cabe en GPU consumer: previsiblemente sí, en tarjetas con 6-8 GB de VRAM o más, en función de la cuantización elegida.
- Opciones de despliegue: Ollama y LM Studio están etiquetados explícitamente en el repo; también es compatible con llama.cpp por el formato GGUF. vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lolo_Q8y_Dialect_v5_E2B` | 5.123 millones | no disponible | Dialecto kuwaití y guion de emisión | Apache 2.0 | Hugging Face (GGUF y safetensors) |
| `qalduaij/lolo_Q8y_Dialect_v2` | 14B (Qwen2.5 14B Dense) | no disponible | Dialecto kuwaití y guion de emisión | no disponible | Hugging Face |
| `qalduaij/lolo_Q8y_Dialect_v3_31B` | 31B | no disponible | Dialecto kuwaití y guion de emisión | no disponible | Hugging Face |
| `unsloth/gemma-4-E2B-it` | ~2B efectivos (5.123 millones reales) | no disponible | Modelo base generalista instruct | no disponible | Hugging Face |

La comparativa se limita a la propia familia `lolo` y al modelo base, ya que no se dispone de datos de benchmarks ni de modelos de terceros especializados en dialecto kuwaití en la información proporcionada.

## Limitaciones y advertencias
- El autor indica explícitamente que el proyecto es un esfuerzo individual y que los modelos siguen en desarrollo, por lo que no deben esperarse resultados perfectos.
- Riesgo de alucinación: no se han publicado evaluaciones formales de fidelidad factual; el ajuste se centra en estilo y fonología, no en precisión de conocimiento.
- Sesgos: el corpus se compone de fuentes kuwaitíes (entrevistas, series, teatro), lo que puede reproducir sesgos sociales, de género o de registro presentes en ese material.
- Limitación de idioma: aunque la model card declara árabe e inglés, el ajuste está orientado al dialecto kuwaití; el rendimiento en árabe estándar moderno o en otros dialectos no está documentado.
- Longitud de contexto no especificada: no hay datos publicados sobre la ventana máxima, lo que dificulta planificar usos con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `unsloth/gemma-4-E2B-it`, cuya licencia no se detalla en la información disponible.
- Ausencia de soporte documentado de tool calling, agentes o modo thinking: si se necesitan estas capacidades en producción, deben validarse empíricamente antes de adoptar el modelo.
- Formato GGUF sin detalle de cuantizaciones: el repo no especifica qué niveles de cuantización están disponibles, lo que obliga a inspeccionar los archivos antes de desplegar.

## Enlaces
- Hugging Face: https://huggingface.co/qalduaij/lolo_Q8y_Dialect_v5_E2B
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it
- Modelo relacionado v2: https://huggingface.co/qalduaij/lolo_Q8y_Dialect_v2
- Modelo relacionado v3 31B: https://huggingface.co/qalduaij/lolo_Q8y_Dialect_v3_31B
- Papers, blogs, repos y demos adicionales: no disponible en la información proporcionada.
