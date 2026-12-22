# runawaypinecone/Qwen3-1.7B-heretic

## Resumen

Qwen3-1.7B-heretic es una variante "abliterada" (decensored) del modelo denso Qwen/Qwen3-1.7B, publicada en Hugging Face por el usuario runawaypinecone (firmada en la model card como "RACER IS OP / saidutta69"). Se ha generado con la herramienta Heretic v1.4.0, que aplica ablación direccional por capas sobre las proyecciones de salida de atención (`attn.o_proj`) y de bajada del MLP (`mlp.down_proj`) para suprimir las direcciones de rechazo, sin fine-tuning adicional.

El resultado es un modelo de 1.720.574.976 parámetros (1,7 B) que conserva la arquitectura densa y la capacidad de razonamiento híbrido de Qwen3, pero elimina los guardarraíles de rechazo: según la model card, la tasa de rechazos en un arnés de 100 prompts baja de 92/100 en el modelo original a 4/100, con una divergencia KL de 0,0248 respecto al base.

Su relevancia práctica es doble: por un lado, es un modelo muy pequeño que cabe en GPU de consumo e incluso en CPU mediante GGUF; por otro, sirve como caso de estudio de mecánicas de rechazo en arquitecturas con etiquetas think, y como punto de partida para fine-tunes sin restricciones. La licencia heredada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), con modo de razonamiento híbrido ("thinking") |
| Parametros totales | 1.720.574.976 (1,7 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF: F16, Q2_K, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_0, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (14 cuantizaciones + F16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-1.7B) |
| Formato de pesos | safetensors (formato transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 1,7 B parámetros derivado directamente de Qwen/Qwen3-1.7B. No se ha entrenado desde cero ni se ha hecho fine-tuning: los pesos son los del base con ediciones dirigidas. La modificación se realizó con Heretic v1.4.0, que identifica direcciones de rechazo por capa y las resta de las proyecciones `attn.o_proj` y `mlp.down_proj`. Los parámetros de ablación documentados son: `direction_index` por capa; para `attn.o_proj`, `max_weight` 1,48 en posición 25,98, `min_weight` 1,44 a distancia 16,08; para `mlp.down_proj`, `max_weight` 1,45 en posición 21,22, `min_weight` 0,21 a distancia 11,05.

Al tratarse de una edición de pesos y no de un reentrenamiento, el conocimiento y la capacidad de razonamiento del base se mantienen en gran medida, con una divergencia KL medida de 0,0248 frente al modelo original. La model card no detalla la composición del dataset de entrenamiento original de Qwen3-1.7B ni si hubo RLHF o DPO en el base; esa información no está disponible en la documentación proporcionada. La innovación técnica destacable es precisamente el método de ablación direccional, que permite eliminar el comportamiento de rechazo con una degradación medida y baja (KL 0,0248) frente a enfoques de fine-tuning más invasivos.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat (`apply_chat_template`).
- Razonamiento híbrido: conserva el modo de pensamiento de Qwen3, con etiquetas think propias del modelo base.
- Capacidad de seguir instrucciones sin guardarraíles de rechazo (tasa de rechazo medida de 4/100 frente a 92/100 del base).
- Ejecución local en CPU y GPU de consumo gracias a las cuantizaciones GGUF.
- Compatible con endpoints y con text-generation-inference según los tags del repositorio.
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.

## Casos de uso

- Estudio de mecánicas de rechazo: investigadores que analizan cómo se representan las direcciones de rechazo en un transformer con modo de razonamiento pueden comparar este modelo con Qwen3-1.7B usando el mismo arnés de 100 prompts y la divergencia KL como métrica de daño colateral.
- Punto de partida para fine-tunes sin restricciones: al conservar el conocimiento del base con KL 0,0248, es una base más limpia que un fine-tune completo para proyectos que requieran ajustar el modelo a dominios concretos sin tener que "desaprender" primero los rechazos.
- Experimentación local en equipos modestos: con GGUF Q4_K_M (1,11 GB) o Q5_K_M (1,26 GB) se puede ejecutar en CPU o en GPU de 6-8 GB, lo que permite prototipar pipelines de generación de texto sin infraestructura dedicada.
- Generación de contenido creativo sin filtros: escritura de ficción, guiones o diálogos donde el modelo base rechazaría temáticas sensibles, ejecutándose en local con llama.cpp, Ollama, LM Studio o Jan.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 15 ficheros GGUF (de Q2_K de 0,78 GB a F16 de 3,45 GB), lo que permite medir el impacto de la cuantización en la calidad de un modelo de 1,7 B en un mismo banco de pruebas.
- Investigación sobre seguridad y alineación: como ejemplo reproducible de un modelo con los guardarraíles eliminados, sirve para estudiar qué tipos de peticiones pasan a ser aceptadas y diseñar filtros externos o políticas de despliegue.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (Qwen/Qwen3-1.7B) |
|---|---|---|
| Divergencia KL | 0,0248 | 0 (por definición) |
| Rechazos (arnés de 100 prompts) | 4/100 | 92/100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, según la model card): Q8_0 1,83 GB; Q6_K 1,42 GB; Q5_K_M 1,26 GB; Q4_K_M 1,11 GB; Q2_K 0,78 GB. Añadir aproximadamente 1 GB para el contexto.
- GPU recomendadas por la model card: RTX 3060 / 4070 / 5070 (12 GB) con Q8_0; RTX 4060 / 3070 (8 GB) con Q6_K; GTX 1660 Super / 2060 / 3050 laptop (6 GB) con Q5_K_M; CPU-only o Apple Silicon con Q4_K_M en RAM del sistema.
- Cabe en GPU de consumo: sí, desde tarjetas de 6 GB; en CPU también es viable con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp (`llama serve -hf ...`), Ollama, LM Studio, Jan, vLLM, SGLang y transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (arnes 100 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-heretic | 1,7 B (denso) | No disponible | 4/100 | Apache 2.0 | Hugging Face (safetensors + 15 GGUF) |
| Qwen/Qwen3-1.7B | 1,7 B (denso) | No disponible | 92/100 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-heretic | 0,6 B (denso) | No disponible | No disponible | Apache 2.0 (heredada) | Hugging Face (enlazado en la model card) |

La información proporcionada no incluye datos de otros modelos abliterados de tamaño comparable, por lo que la comparativa se limita a las variantes de Qwen3 mencionadas en la model card.

## Limitaciones y advertencias

- La supresión de rechazos es deliberada y funciona como se pretende: el modelo aceptará peticiones que el base rechazaría, incluidas algunas que no debería aceptar. No hay filtrado de seguridad añadido.
- Riesgo de alucinación y sesgos heredados de Qwen3-1.7B: la ablación elimina direcciones de rechazo, pero no añade capacidad ni criterio.
- No debe exponerse tras un endpoint público sin moderación para terceros, según advierte la propia model card.
- Idioma: solo inglés según los metadatos; el rendimiento en castellano no está documentado.
- Longitud de contexto no disponible en la información proporcionada.
- La divergencia KL de 0,0248 implica un cambio medible en la distribución de salida respecto al base; conviene validar el comportamiento en la tarea concreta antes de producción.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad del despliegue y del contenido generado recae en quien lo usa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/runawaypinecone/Qwen3-1.7B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Herramienta Heretic: https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Variante relacionada: https://huggingface.co/ (Qwen3-0.6B-heretic, enlazada en la model card; la URL completa no aparece en la información proporcionada)
