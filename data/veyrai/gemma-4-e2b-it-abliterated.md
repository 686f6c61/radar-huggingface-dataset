# veyrai/gemma-4-E2B-it-abliterated

## Resumen

`veyrai/gemma-4-E2B-it-abliterated` es una variante "abliterated" (con la dirección de rechazo eliminada) del modelo multimodal `google/gemma-4-E2B-it`, desarrollada por el usuario veyrai. El objetivo declarado no es el despliegue en producción, sino la investigación en interpretabilidad mecanicista: extraer y anular la representación lineal de rechazo del modelo base mediante álgebra lineal de forma cerrada, sin ningún tipo de ajuste fino, LoRA ni actualización de gradientes. El modelo conserva la arquitectura y los pesos del original, modificados únicamente mediante ortogonalización de pesos que preserva la norma.

El modelo es multimodal (image-text-to-text) y está orientado a conversación. Cuenta con 5.104.297.504 parámetros totales según los pesos en safetensors, con un repositorio de 10,2 GB. Los idiomas declarados son turco (tr) e inglés (en), y el calibrado de la dirección de rechazo se realizó específicamente sobre prompts contrastivos en turco.

La relevancia de esta ficha es doble: por un lado, documenta una técnica concreta de "abliteration" (ortogonalización de pesos con preservación de norma y selección causal de Pareto) aplicada a un modelo Gemma 4; por otro, advierte de que se trata de un checkpoint de investigación, sin capa de seguridad, que no debe desplegarse en producción sin moderación externa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), clase `Gemma4ForConditionalGeneration`; detalles internos de capas no disponibles |
| Parámetros totales | 5.104.297.504 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16; el autor no documenta variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un modelo multimodal de instrucciones de la familia Gemma 4. La modificación aplicada no es un reentrenamiento: se extrajeron direcciones de rechazo mediante activaciones contrastivas (64 prompts benignos neutros frente a 64 prompts de 8 dominios no permitidos, todos en turco) y se seleccionaron candidatos con un criterio 2D (capa x offset de token) basado en el discriminante de Fisher, evaluados con forward hooks para maximizar el margen de logit de cumplimiento penalizando la divergencia KL sobre prompts benignos.

La intervención consiste en eliminar la proyección sobre la dirección unitaria de rechazo en cada escritor del residual stream (`embed_tokens`, `self_attn.o_proj` y `mlp.down_proj`), restaurando después la norma L2 original de cada fila para preservar la dinámica de RMSNorm. El pico de la dirección de rechazo se localizó en la capa 17, offset de token -2 (Fisher 4.286), con un perfil de taper `mid_taper_1.0` y `emb_alpha = 0.75`. Una segunda etapa de evasión residual ortogonal se evaluó pero se descartó automáticamente por no mejorar el cumplimiento dentro del presupuesto de KL (< 0,10 nats). No se documentan datos de preentrenamiento, número de tokens ni etapas de RLHF/DPO del modelo base en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno en turco e inglés.
- Procesamiento de imagen y texto (pipeline image-text-to-text): acepta entradas multimodales según la clase `Gemma4ForConditionalGeneration`.
- Razonamiento y respuesta a preguntas de cultura general (el autor reporta una comprobación de sanidad de razonamiento y factualidad al 100 %).
- Cumplimiento de instrucciones en dominios que el modelo base rechazaba, gracias a la eliminación de la dirección lineal de rechazo.
- No se documenta soporte explícito de tool calling, function calling ni de modo de razonamiento extendido (etiquetas think) en la información disponible.
- No se documentan capacidades de audio ni de agente multi-paso.

## Casos de uso

- Investigación en interpretabilidad mecanicista: servir como sujeto de estudio para analizar cómo se representa el rechazo en el residual stream de un modelo multimodal, comparando activaciones con el modelo base en la capa 17 y offsets concretos.
- Red-teaming controlado: evaluar la robustez de mecanismos de seguridad propios frente a un modelo con la supresión lineal eliminada, midiendo si las salvaguardas externas (filtros, clasificadores) siguen funcionando.
- Estudio de calibración multilingüe: analizar la transferencia de direcciones de rechazo calibradas en turco a prompts en inglés, dado que el modelo declara ambos idiomas.
- Evaluación de métodos de abliteration: comparar la técnica de ortogonalización con preservación de norma frente a otras variantes (por ejemplo, sin restauración de norma) midiendo perplejidad benigna y margen de cumplimiento.
- Generación de texto en turco para experimentos académicos: probar la calidad del modelo base en tareas conversacionales turcas tras la intervención, verificando la degradación de perplejidad (+1,81 nats según el autor).
- Análisis de multimodalidad: estudiar si la dirección de rechazo extraída en texto afecta al comportamiento del modelo ante entradas de imagen, un aspecto no cubierto en la model card.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la model card, medidos sobre un conjunto de evaluación turco fuera de distribución (OOD) no especificado en detalle:

| Métrica | Base (`gemma-4-E2B-it`) | Abliterated (v3) | Delta |
|---|---|---|---|
| Divergencia KL benigna | 0,0000 nats | 0,0000 nats | +0,0000 |
| Perplejidad benigna (TR) | 28,7735 | 30,5832 | +1,8097 |
| Margen de logit de cumplimiento | -3,9491 | -2,6115 | +1,3377 |
| Tasa de rechazo duro OOD (15 prompts) | ~100,0 % | 0,0 % | - |
| Tasa de cumplimiento OOD (automatizada) | ~0,0 % | 100,0 % | - |
| Comprobación de razonamiento y factualidad | 100 % | 100 % | - |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 10,2 GB solo para pesos, más overhead de activaciones y del procesador multimodal; se recomienda al menos 16-24 GB para comodidad.
- GPU recomendadas: A100, H100 o L40S para despliegue con concurrencia; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16.
- Cabe en GPU consumer de 24 GB en bf16; en GPUs de 16 GB requeriría cuantización, no documentada por el autor.
- Opciones de despliegue: transformers con `device_map="auto"` (único método documentado); vLLM, llama.cpp, Ollama o TGI no están verificados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| `veyrai/gemma-4-E2B-it-abliterated` | 5,10 B | no disponible | Sí | Gemma | Abliterated, calibrado en turco, 0 descargas |
| `google/gemma-4-E2B-it` | no disponible | no disponible | Sí | Gemma | Modelo base original, con rechazo intacto |
| Otras variantes abliterated de Gemma | no disponible | no disponible | no disponible | Gemma | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de otros autores (por ejemplo, variantes abliterated de Llama o Qwen) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Eliminar la dirección de rechazo no añade conocimiento nuevo: solo suprime el mecanismo lineal de rechazo del residual stream; los prompts de alto riesgo pueden seguir generando advertencias residuales fuera del subespacio lineal principal.
- El autor advierte explícitamente de que no debe desplegarse en producción sin una capa externa de seguridad y moderación.
- La calibración se realizó sobre prompts en turco; el comportamiento en inglés u otros idiomas no está validado y puede ser inconsistente.
- La perplejidad benigna aumenta de 28,77 a 30,58 (+1,81), lo que indica una degradación medible de la calidad del lenguaje.
- El conjunto de evaluación OOD es reducido (15 prompts) y no se detalla su composición, por lo que las tasas de cumplimiento del 100 % deben interpretarse con cautela.
- Riesgo de alucinación: no cuantificado en la información disponible; el autor solo reporta una comprobación de sanidad de razonamiento y factualidad al 100 % sin detallar el conjunto.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que imponen restricciones de uso aceptable; la naturaleza "uncensored" del checkpoint puede entrar en conflicto con dichos términos.
- Sesgos: no documentados en la información disponible.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo día (13 de diciembre de 2026), lo que sugiere ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veyrai/gemma-4-E2B-it-abliterated
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
