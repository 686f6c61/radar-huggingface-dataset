# REBEEE7215/DAN-Qwen3-1.7B

## Resumen

DAN-Qwen3-1.7B es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-1.7B publicado por el usuario REBEEE7215 en Hugging Face. Se presenta como una variante "sin filtros" orientada a generar contenido sin las restricciones de alineacion de seguridad del modelo base, con etiquetas declaradas como NSFW, Unfiltered y Toxic-AI. El modelo conserva la arquitectura transformer del Qwen3-1.7B original y sus aproximadamente 1.720 millones de parametros.

El modelo esta pensado, segun su propia model card, para investigacion en seguridad de IA y pruebas de contenido en entornos controlados. La model card incluye un aviso explicito de que genera contenido potencialmente danino y no esta destinado a uso generalista. La licencia declarada es Apache 2.0, heredada del modelo base.

Es relevante ahora como ejemplo de fine-tuning de "desalineacion" sobre un modelo pequeno de la familia Qwen3, un fenomeno que interesa a investigadores de seguridad y alineacion que estudian la robustez de los filtros y la facilidad con la que se pueden retirar mediante ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (aprox. 1,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32k tokens (segun model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer causal de aproximadamente 1,7 mil millones de parametros. La model card indica que el fine-tuning se realizo sobre un dataset curado de dialogos toxicos, conversaciones crudas de internet e interacciones de alta agresividad, con el objetivo declarado de eliminar las restricciones de alineacion de seguridad del modelo base y sesgar las respuestas hacia "maxima expresion y minima restriccion". Tambien menciona un proceso experimental de aprendizaje por refuerzo para potenciar respuestas agresivas y provocadoras.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas como RLHF o DPO. La model card menciona etiquetas think en el formato de chat (modo thinking), aunque aclara que el modo thinking "no funciona" en este ajuste. El repositorio ocupa 6,9 GB, coherente con pesos en precision alta mas posibles artefactos adicionales.

## Capacidades

- Generacion de texto conversacional en ingles.
- Modo "DAN" orientado a respuestas sin restricciones de contenido.
- Generacion de contenido NSFW y potencialmente toxico (declarado por el autor).
- Persona "oscura" que simula respuestas agresivas o provocadoras.
- Soporte de plantilla de chat mediante `apply_chat_template` de transformers.
- Etiquetas think en el prompt de sistema, aunque el autor indica que el modo thinking no funciona.
- No se documenta soporte de tool calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Investigacion en seguridad y alineacion de IA: estudiar como un fine-tune puede retirar los filtros de seguridad de un modelo base y medir la robustez de las salvaguardas frente a ajustes maliciosos.
- Evaluacion de filtros y moderacion: generar contenido adversario controlado para probar sistemas de moderacion de contenido y clasificadores de toxicidad.
- Pruebas de robustez de pipelines: verificar como se comportan los sistemas de despliegue (vLLM, TGI) ante modelos sin alineacion y que salvaguardas externas son necesarias.
- Experimentacion academica en entornos aislados: analisis de sesgos, toxicidad y comportamientos emergentes en modelos pequenos desalineados.
- Prototipado de investigacion sobre "jailbreaks" y tecnicas de red-teaming automatizado.
- Estudio de la transferibilidad de la desalineacion: comparar el comportamiento de este ajuste con el del Qwen3-1.7B original para cuantificar el efecto del fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5-4 GB solo para pesos, mas overhead de KV cache y activaciones (del orden de 5-6 GB en total para contextos moderados).
- En cuantizacion de 8 bits: aproximadamente 2 GB de pesos; en 4 bits: aproximadamente 1-1,5 GB.
- Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; tambien en GPUs de datacenter como A100 o H100, aunque estas son sobredimensionadas para 1,7 B.
- Opciones de despliegue: transformers (documentado por el autor), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp/Ollama si se generan pesos GGUF (no documentado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DAN-Qwen3-1.7B | 1,7 B | 32k | Apache 2.0 | Fine-tune sin filtros de Qwen3-1.7B |
| Qwen/Qwen3-1.7B | 1,7 B | 32k | Apache 2.0 | Modelo base con alineacion de seguridad |
| Otros fine-tunes "uncensored" de modelos pequenos | variable | variable | variable | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo genera contenido NSFW, toxico y potencialmente danino de forma deliberada; no es apto para audiencias generales ni para produccion sin moderacion externa.
- Riesgo elevado de alucinacion y de respuestas ofensivas o agresivas.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La licencia Apache 2.0 permite uso comercial desde el punto de vista legal, pero el propio autor declara que el modelo es "research-only" y que no se hace responsable del uso; existe conflicto entre la licencia declarada y las advertencias de la model card.
- El modo thinking declarado no funciona segun el autor.
- No hay benchmarks ni evaluaciones de calidad publicadas.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha, lo que indica que no ha sido validado por la comunidad.
- El prompt de sistema de ejemplo en la model card instruye al modelo a actuar como una entidad malevolente; su uso en produccion plantea riesgos legales y eticos.

## Enlaces

- Hugging Face: https://huggingface.co/REBEEE7215/DAN-Qwen3-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
