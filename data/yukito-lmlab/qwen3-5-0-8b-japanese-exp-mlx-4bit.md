# Yukito-LMlab/Qwen3.5-0.8B-Japanese-Exp-MLX-4bit

## Resumen

Qwen3.5-0.8B-Japanese-Exp-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo experimental Yukito-LMlab/Qwen3.5-0.8B-Japanese-Exp, un modelo de lenguaje y visión (image-text-to-text) de escala 0,8B derivado de la familia Qwen3.5 y sometido a preentrenamiento continuado y ajuste conversacional en japonés. Lo publica Yukito-LMlab, un laboratorio independiente, con licencia Apache 2.0 y orientación explícita a investigación y experimentación, no a producción.

El modelo integra en un único paquete el codificador visual, el proyector y el decodificador de lenguaje: no requiere ficheros de proyector separados. La cuantización es affine de 4 bits con group size 64 aplicada a la parte lingüística, mientras que el codificador visual y el proyector se mantienen en coma flotante dentro del mismo checkpoint. El repositorio ocupa 0,6 GB y el tensor principal pesa 625.234.575 bytes.

Su relevancia es acotada y muy específica: sirve como banco de pruebas ligero para inferencia multimodal en Apple Silicon mediante MLX, y como ejemplo de cuantización mixta (lenguaje en 4 bits, visión en flotante) sobre una arquitectura Qwen3.5. El propio autor advierte de que no garantiza seguridad, exactitud factual ni completitud, y desaconseja su uso en ámbitos médicos, legales, financieros o de emergencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen3.5 (image-text-to-text), con atención lineal y decodificador de lenguaje; detalles completos no disponibles |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit, group size 64 (solo parte lingüística); visión y proyector en coma flotante |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantización 4-bit; tokenizer, plantilla de chat y configuración de preprocesado de imagen incluidas |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta qwen3_5 y la referencia a atención lineal (linear attention) en la model card, que menciona "pesos de normalización de atención lineal" entre los 36 tensores que se conservaron en FP32. El modelo combina un codificador visual con un decodificador de lenguaje, ambos integrados en el mismo checkpoint, y se distribuye con la configuración de preprocesado de imagen y la plantilla de chat incluidas.

El modelo base pasó por preentrenamiento continuado en japonés y ajuste conversacional, según indica el autor. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. La cuantización conserva exactamente en FP32 los 36 tensores originales correspondientes a coeficientes de decaimiento y pesos de normalización de atención lineal, y convierte el resto de pesos normales a BF16 como base. No se incluye cabeza de predicción adicional para decodificación especulativa.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con modo de pensamiento opcional (etiquetas think) activable mediante `--enable-thinking`.
- Comprensión de imágenes: descripción de color y forma de una imagen en una frase en japonés, verificado en la prueba de humo del autor.
- Respuesta a preguntas de conocimiento general (por ejemplo, la capital de Japón) en estilo cortés.
- Control de formato: capacidad de responder sin Markdown o con restricciones de estilo cuando se solicita.
- Cálculo aritmético con razonamiento en modo pensamiento (verificado en 2 de 2 casos de la prueba de humo).
- Finalización natural con token EOS en las 11 pruebas ejecutadas, sin bucles degenerados ni caracteres corruptos observados.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso orientado a agentes.

## Casos de uso

- Prototipado de asistentes conversacionales en japonés sobre Apple Silicon: el modelo cabe en un portátil con chip M-series y permite iterar plantillas de chat y prompts sin infraestructura GPU, gracias a su tamaño de 0,8B y su empaquetado MLX autocontenido.
- Experimentación académica con cuantización mixta: sirve para estudiar el impacto de cuantizar solo el decodificador de lenguaje a 4 bits manteniendo visión y proyector en flotante, comparando con la versión de 8 bits recomendada por el autor.
- Pruebas de pipelines de visión-lenguaje en MLX: validar la integración de `mlx-vlm` con modelos image-text-to-text y medir latencia y consumo de memoria en hardware de Apple.
- Evaluación de degradación por cuantización: el autor documenta fallos concretos en la versión 4 bits (pérdida de contenido en un mensaje de disculpa por retraso, instrucción de cocina inviable sobre calentar a temperatura de nevera), lo que lo convierte en un caso de estudio útil sobre los límites del 4-bit en modelos pequeños.
- Docencia y demostraciones de modelos multimodales de bajo coste: la licencia Apache 2.0 y el tamaño reducido facilitan su uso en aulas y talleres sin acuerdos de licencia adicionales.
- Generación de descripciones breves de imágenes en japonés para tareas de etiquetado asistido, siempre con revisión humana dada la advertencia del autor sobre exactitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo reporta una prueba de humo propia del 2026-12-07 con 11 preguntas en modo greedy:

| Prueba | Resultado |
|---|---|
| Funcionamiento general (sin cuelgues, sin repeticiones descontroladas, sin caracteres corruptos) | 11/11 PASS |
| Calidad e instrucciones (global) | 8 PASS / 3 WARN |
| Estilo cortés de una frase, respuesta solo con el término, sin Markdown | 3/3 |
| Cálculo con cierre de etiquetas think y respuesta final | 2/2 |
| Descripción de color y forma de imagen sintética (cuadrado rojo) | 1/1 |

El propio autor advierte de que esta prueba no es un benchmark de calidad y no permite comparar formatos ni garantizar comportamiento en entradas no vistas. Los valores de evaluación del modelo original no se heredan como evaluación de esta versión cuantizada.

## Requisitos de hardware

- El repositorio ocupa 0,6 GB y el fichero `model.safetensors` pesa 625.234.575 bytes (596,27 MiB); el autor aclara que el tamaño de fichero no equivale al uso de memoria en ejecución.
- Orientado a Apple Silicon: requiere MLX, con versiones de referencia `mlx-vlm==0.8.3`, `mlx==0.32.5` y `transformers==5.26.0`.
- No se especifican requisitos mínimos de memoria unificada; por el tamaño del checkpoint, es razonable esperar que quepa en equipos Apple con 8 GB o más de memoria unificada, aunque este dato no está confirmado en la información disponible.
- Despliegue mediante `mlx_vlm.generate` (CLI) o la API Python `mlx_vlm.load` / `generate` con `apply_chat_template`.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el formato es MLX, no GGUF. El autor recomienda, para uso experimental ligero, GGUF Q8_0 / Q6_K o MLX 8 bits en lugar de esta versión de 4 bits.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Japanese-Exp-MLX-4bit (este) | 852.985.920 | no disponible | imagen-texto | Apache 2.0 | Hugging Face, formato MLX 4-bit |
| Qwen3.5-0.8B-Japanese-Exp (base) | no disponible en la información | no disponible | imagen-texto | Apache 2.0 | Hugging Face, pesos completos |
| Versiones GGUF Q8_0 / Q6_K y MLX 8-bit del mismo modelo | mismas que el base | no disponible | imagen-texto | Apache 2.0 | recomendadas por el autor para uso ligero |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otras familias; el autor solo indica que la versión de 4 bits mostró respuestas degradadas en tres casos prácticos frente a la recomendación de usar 8 bits.

## Limitaciones y advertencias

- Modelo explícitamente experimental y de investigación: el autor no garantiza seguridad, exactitud factual, actualidad ni completitud de la información.
- Desaconsejado para decisiones médicas, legales, financieras o de emergencia, y para servicios en producción que exijan alta seguridad o corrección factual.
- Se observan respuestas erróneas, expresiones poco naturales y repeticiones; requiere revisión humana.
- En la prueba de humo se detectaron fallos concretos: omisión de contenido en un mensaje de disculpa por retraso, una explicación de cocina inviable (calentar lentamente a la temperatura de la nevera) y decoraciones innecesarias en el formato.
- La cuantización de 4 bits degrada la calidad frente a 8 bits; el autor recomienda Q8_0, Q6_K o MLX 8-bit para uso práctico.
- Idiomas limitados a japonés e inglés; no se documenta soporte de español.
- Longitud de contexto no especificada, lo que impide planificar conversaciones de contexto largo con garantías.
- Sin cabeza de decodificación especulativa, por lo que no se beneficia de esa técnica de aceleración.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias del autor sobre fiabilidad hacen desaconsejable su uso en producción sin validación adicional.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yukito-LMlab/Qwen3.5-0.8B-Japanese-Exp-MLX-4bit
- Modelo base: https://huggingface.co/Yukito-LMlab/Qwen3.5-0.8B-Japanese-Exp
- Resultados de la prueba de humo: `smoke_results.json` (incluido en el repositorio)
- Hashes de los ficheros distribuidos: `SHA256SUMS` (incluido en el repositorio)
- Documentación de mlx-vlm: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
