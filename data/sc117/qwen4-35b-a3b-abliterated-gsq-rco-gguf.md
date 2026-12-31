# SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF

## Resumen
Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF es una variante "abliterated" del modelo Qwen4-35B-A3B en formato GGUF publicada por SC117. Se trata de un ajuste de pesos orientado a reducir los rechazos (abliteration) manteniendo al máximo las capacidades originales, derivado directamente del cuantizado ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF.

El modelo mantiene la arquitectura Mixture of Experts (MoE) de Qwen4-35B-A3B, con 35B de parámetros totales y 3B activos por token, y se distribuye en varios niveles de cuantización GSQ-RCO (IQ3_S, IQ3_XXS e IQ2_S) pensados para presupuestos de memoria ajustados. Incluye soporte de decodificación especulativa multi-token (MTP) y está empaquetado para llama.cpp.

Su relevancia radica en que ofrece un modelo MoE de gran tamaño pero bajo coste de inferencia por token, con filtros de seguridad reducidos, en un formato listo para desplegar en GPUs de consumo. El repo acumula más de 1,5 millones de descargas y 265 likes en Hugging Face, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametros | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 35B |
| Parametros activos | 3B (indicado en el nombre: 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF IQ3_S, IQ3_XXS, IQ2_S (esquema GSQ-RCO de precisión mixta) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura Mixture of Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso de tamaño equivalente. Los pesos provienen del modelo cuantizado ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, sobre el que SC117 ha aplicado una modificación selectiva de un subconjunto de pesos ("abliteration") para disminuir la tasa de rechazos conservando la mayor capacidad posible del modelo original.

La cuantización sigue el esquema GSQ-RCO en niveles de precisión mixta: IQ3_S como nivel de mayor fidelidad, IQ3_XXS como opción intermedia y IQ2_S como opción mínima para presupuestos de 12 GB de VRAM. El modelo incluye soporte de MTP (multi-token prediction) para decodificación especulativa. Los datos exactos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto en inglés y chino.
- Razonamiento y respuesta a instrucciones con un nivel de rechazo reducido respecto al modelo base (variante uncensored/abliterated).
- Inferencia con prefill y decodificación acelerada mediante MTP (multi-token prediction).
- Ejecución en llama.cpp y otros motores compatibles con GGUF.
- Capacidad parcial de razonamiento multi-paso y uso como base para agentes, en función de la cuantización elegida.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Asistentes de conversación en inglés o chino: el modelo MoE con 3B de parámetros activos permite respuestas rápidas por token en un único servidor con GPU de gama media-alta.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar cómo cambia el comportamiento del modelo al reducir los filtros de rechazo manteniendo la arquitectura original.
- Generación de texto creativo sin restricciones temáticas frecuentes: el ajuste de pesos reduce los rechazos en tareas de escritura creativa, útil en prototipos editoriales.
- Despliegue local con llama.cpp en equipos de 12-16 GB de VRAM usando IQ2_S o IQ3_XXS, adecuado para desarrolladores que quieren inferencia local sin conexión.
- Evaluación de cuantizaciones GSQ-RCO: los distintos niveles (IQ3_S, IQ3_XXS, IQ2_S) permiten medir el compromiso entre tamaño, contexto en memoria y calidad de salida.
- Integración en pipelines de generación de texto por lotes (batch) donde el coste por token es crítico y la latencia no requiere GPU empresarial.
- Prototipado de agentes y razonamiento multi-paso con MTP como acelerador de decodificación en servidores modestos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (según la model card):
  - IQ3_S: buffer de modelo CUDA0 medido de 14.863,83 MiB antes de KV/compute, por lo que queda muy ajustado en GPUs de 16 GB.
  - IQ3_XXS: opción intermedia orientada a unos 16 GB de VRAM.
  - IQ2_S: opción para presupuestos de 12 GB de VRAM.
- GPUs recomendadas: no disponible de forma explícita; por presupuesto de VRAM encajan GPUs de consumo de 12-16 GB o superiores (por ejemplo, RTX 4070 Ti/4080/4090) y GPUs de datacenter para mayor margen de contexto.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más usando IQ2_S/IQ3_XXS; IQ3_S es ajustado en 16 GB.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); otros motores no confirmados en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF (este) | 35B / 3B | no disponible | apache-2.0 | GGUF en Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B | no disponible | no disponible | GGUF en Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B / 3B | no disponible | no disponible | GGUF en Hugging Face |
| SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B / 3B | no disponible | no disponible | GGUF en Hugging Face |

## Limitaciones y advertencias
- Al ser una variante abliterated, la reducción de rechazos puede aumentar la probabilidad de generar contenido sensible, sesgado o inapropiado; debe acompañarse de filtros propios en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay benchmarks publicados que permitan cuantificarlo.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano u otras lenguas no está garantizado.
- La longitud de contexto no está documentada en la información disponible.
- IQ3_S es ajustado en GPUs de 16 GB (14,8 GiB solo de buffer de modelo), por lo que la ventana de contexto práctica y el margen para KV cache dependen de la carga.
- Aunque la licencia declarada es Apache 2.0, conviene revisar las condiciones del modelo base original antes de uso comercial.
- Uso principal orientado a texto; no se documentan capacidades multimodales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base cuantizado: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF/blob/main/README.zh-CN.md
- Documentación técnica: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF/blob/main/TECHNICAL.md
- Sumas SHA256: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF/blob/main/SHA256SUMS.txt
- Variante UD: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
