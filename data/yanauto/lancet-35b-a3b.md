# yanauto/Lancet-35B-A3B

## Resumen

Lancet-35B-A3B es un derivado de código abierto del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario yanauto. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos, orientado a tareas de ingeniería, programación y uso agéntico. El proyecto se presenta como una reproducción completamente abierta y reproducible del modelo base, con el objetivo de eliminar rechazos y moralización en las respuestas sin degradar las capacidades técnicas del original.

El modelo se distribuye bajo licencia Apache 2.0, la misma que el modelo base, y soporta entrada de imagen y texto (pipeline image-text-to-text), lo que indica capacidades multimodales heredadas de Qwen4. Mantiene el contexto nativo de 1M de tokens del modelo original, así como innovaciones técnicas como Per-Layer Embeddings (PLE) y Multi-Token Prediction (MTP).

Es relevante ahora porque propone un enfoque de ajuste orientado a la ausencia de rechazos y a la prosa directa, preservando al mismo tiempo las capacidades de codificación, depuración y uso de herramientas del modelo base. No obstante, en el momento de redactar esta ficha no se han publicado pesos ni registros de benchmarks, por lo que el modelo se encuentra en estado de construcción activa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer, derivada de Qwen4-35B-A3B |
| Parámetros totales | 35B |
| Parámetros activos | 3B |
| Longitud de contexto | 1M tokens (nativo, heredado del modelo base) |
| Tipos de cuantización | GGUF disponible en repositorio complementario (Lancet-35B-A3B-GGUF); otros tipos no disponibles |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) según repositorio principal; GGUF en repositorio complementario |

## Arquitectura y entrenamiento

Lancet-35B-A3B se construye sobre Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE con 35B parámetros totales y 3B activos por token. Hereda del modelo base el contexto nativo de 1M tokens, las Per-Layer Embeddings (PLE), la predicción multi-token (MTP) y el módulo visual (model.visual.*), lo que le confiere capacidades multimodales de imagen y texto.

El ajuste se centra en tres objetivos declarados: eliminación quirúrgica de rechazos políticos, de seguridad y creativos tanto en respuestas directas como en cadenas de razonamiento con etiquetas think, sin inducir bucles de pensamiento; eliminación de advertencias corporativas y relleno moralizante en inglés y chino; y preservación íntegra de las capacidades de codificación, depuración y uso de herramientas del modelo base. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés, chino y otros idiomas (multilingual).
- Razonamiento con cadenas de pensamiento (etiquetas think) sin bucles inducidos según el autor.
- Codificación, depuración y uso preciso de herramientas (tool calling / function calling).
- Capacidades agénticas y razonamiento multi-paso.
- Procesamiento de imagen y texto (image-text-to-text) mediante el módulo visual heredado.
- Contexto largo de hasta 1M tokens.
- Predicción multi-token (MTP) para decodificación eficiente.
- Respuestas directas sin rechazos ni moralización (objetivo declarado del ajuste).

## Casos de uso

- Asistencia en programación en producción: el modelo puede integrarse en pipelines de CI/CD para revisión de código, generación de parches y depuración automatizada, aprovechando sus 3B parámetros activos para un coste de inferencia contenido.
- Agentes autónomos de ingeniería: con soporte de tool calling y contexto de 1M tokens, puede gestionar tareas multi-paso que requieren leer repositorios completos y ejecutar herramientas.
- Análisis de documentación técnica extensa: la ventana de 1M tokens permite procesar manuales, especificaciones y bases de código completas en una sola pasada.
- Procesamiento de diagramas y capturas técnicas: gracias a la entrada image-text-to-text, puede interpretar diagramas de arquitectura o capturas de errores junto a texto.
- Generación de contenido creativo sin restricciones editoriales: el ajuste orientado a cero rechazos lo hace adecuado para escritura creativa que requiera prosa directa.
- Atención al cliente técnica multilingüe: soporta conversaciones multi-turno en inglés y chino con contexto largo para mantener el historial completo de la interacción.
- Investigación sobre alineación y seguridad: sirve como caso de estudio de un ajuste que elimina rechazos preservando capacidades técnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que los registros de benchmarks emparejados están en construcción y validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo MoE de 35B totales y 3B activos, la inferencia en BF16 requeriría aproximadamente 70 GB de VRAM, mientras que las cuantizaciones GGUF reducen sustancialmente el requisito, aunque no se especifican tamaños concretos.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo, serían necesarias GPU de clase A100/H100 para BF16 completo.
- ¿Cabe en GPU de consumo? No disponible de forma confirmada; las cuantizaciones GGUF del repositorio complementario podrían permitir su ejecución en GPU de consumo de gama alta, pero no se detallan los tamaños.
- Opciones de despliegue: transformers (librería declarada), llama.cpp, LM Studio y Ollama mediante los GGUF del repositorio complementario.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lancet-35B-A3B | 35B | 3B | 1M | Apache-2.0 | Pesos no publicados aún |
| Qwen/Qwen4-35B-A3B | 35B | 3B | 1M | Apache-2.0 | Disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo se encuentra en estado de construcción activa: no hay pesos publicados ni pipeline de reproducción validado en el momento de la ficha.
- No se han publicado benchmarks que respalden las afirmaciones del autor sobre preservación de capacidades.
- La eliminación de rechazos puede incrementar el riesgo de generar contenido dañino, inseguro o legalmente problemático en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas.
- El ajuste se centra en inglés y chino; el rendimiento en otros idiomas no está documentado.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B para uso comercial.
- La ausencia de datos sobre el dataset de ajuste impide evaluar sesgos introducidos.

## Enlaces

- Repositorio principal: https://huggingface.co/yanauto/Lancet-35B-A3B
- Repositorio GGUF: https://huggingface.co/yanauto/Lancet-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
