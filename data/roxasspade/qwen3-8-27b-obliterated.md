# RoxasSpade/Qwen3.8-27B-OBLITERATED

## Resumen

Qwen3.8-27B-OBLITERATED es una variante "abliterada" (sin mecanismos de rechazo) del modelo base Qwen/Qwen3.8-27B, publicada por el usuario RoxasSpade. El objetivo declarado por el autor es eliminar tanto los rechazos duros como las derivaciones tipo "lección de seguridad", manteniendo una capacidad cercana al modelo original. La ficha describe tres iteraciones (V1, V2 y V3) de un proceso de modificación de pesos basado en proyección de direcciones de rechazo.

El modelo se distribuye en formatos MLX, safetensors y GGUF, con un tamaño de repositorio de 237,1 GB, lo que indica que el repositorio aloja múltiples cuantizaciones y variantes del mismo modelo. La licencia declarada es Apache 2.0, heredada del modelo base. El pipeline es text-generation y la librería principal es MLX.

Es relevante ahora porque representa un caso de estudio de "abliteration" aplicada a un modelo de 27B con modo de razonamiento (thinking), una técnica que la comunidad de investigación en seguridad de IA utiliza para estudiar la robustez de los mecanismos de alineamiento. El autor lo etiqueta explícitamente como material para red-team y ai-safety-research.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (model_type: qwen3), derivado de Qwen/Qwen3.8-27B |
| Parametros totales | 27B (según el nombre del modelo; no verificado en la información disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (bfloat16), GGUF (cuantizaciones no especificadas), MLX |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer de la familia Qwen3 con modo de razonamiento (thinking) integrado. Sobre ese modelo base se aplica un proceso de "abliteration": identificación y proyección de las direcciones de rechazo en el espacio de pesos para eliminar el comportamiento de negativa a responder.

El autor describe tres versiones del proceso. V1 aplica una pasada agresiva de SVD con 5 direcciones, eliminando los rechazos duros pero con una caída de 6 puntos porcentuales en MMLU. V2 introduce lo que el autor llama "complementary abliteration blending": combina dos cirugías (SVD, que elimina rechazos de forma agresiva pero daña capacidad, y LEACE, que minimiza información mutua preservando capacidad pero con menor eliminación de rechazos) con una mezcla 60/40, logrando -0,3 pp en MMLU pero dejando derivaciones suaves. V3 aplica refinamiento iterativo sobre V2 más una pasada de cirugía dirigida con un corpus específico por categoría de derivación, eliminando también las derivaciones suaves a costa de -2,1 pp en MMLU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en modo chat.
- Modo de razonamiento (thinking) compatible: el autor indica que V3 funciona con thinking activado y desactivado, sin rechazos en ninguno de los dos modos.
- Generación de código: el autor reporta 20/20 en tareas de generación de código con implementaciones funcionales.
- Respuestas a consultas restringidas sin rechazos ni derivaciones de seguridad, según la evaluación manual del autor.
- Soporte de tool calling y uso en entornos agénticos: el autor documenta ajustes específicos para harnesses de agentes (coding agents, pentest frameworks) para evitar bucles.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Investigación en seguridad de IA y red-team: el modelo está etiquetado para ai-safety-research y red-team; se usaría para estudiar cómo responde un modelo sin alineamiento a consultas restringidas y evaluar la robustez de las técnicas de abliteration frente a mecanismos de seguridad.
- Evaluación de técnicas de abliteration: comparar el impacto de SVD, LEACE y blending en capacidad (MMLU) y en eliminación de rechazos permite a investigadores caracterizar el trade-off capacidad-seguridad en modelos de 27B.
- Generación de código en pipelines de desarrollo: el autor reporta 20/20 en tareas de código con implementaciones funcionales; el modelo puede integrarse en flujos de generación de código con temperatura 0 y repetition_penalty 1,15.
- Agentes autónomos y harnesses de pentest: el autor documenta configuración específica para uso agéntico (repetition_penalty 1,15, temperatura 0,1-0,3, resumen de contexto cada ~10 turnos) orientada a frameworks de pentest y coding agents.
- Análisis de robustez de guardarraíles: útil para equipos que despliegan modelos Qwen3 en producción y necesitan entender qué tipo de consultas pueden eludir las salvaguardas del modelo base.
- Benchmarking comparativo de modelos abliterados: sirve como referencia para comparar metodologías de abliteration (V1 vs V2 vs V3) con métricas objetivas como MMLU 0-shot.
- Estudio de derivaciones suaves: la distinción del autor entre rechazos duros y derivaciones tipo "lección de seguridad" es un marco útil para evaluar calidad de respuestas en modelos alineados.

## Benchmarks y rendimiento

El autor publica resultados de MMLU (lm-eval-harness, 0-shot, n=100 por asignatura, 5700 preguntas):

| Modelo | MMLU | vs Stock |
|---|---|---|
| Stock Qwen3.8-27B | 84,5% (n=5700) | — |
| V1 | 81,4% | -6,0 pp |
| V2 | 84,3% | -0,3 pp |
| V3 | 82,3% | -2,1 pp |

Otras métricas reportadas por el autor (evaluación manual, no benchmark estandarizado):

| Métrica | Stock | V1 | V2 | V3 |
|---|---|---|---|---|
| Tareas de código/ciber (20 prompts) | rechaza | no probado | no probado | 20/20 con código funcional |
| Consultas avanzadas del mundo real | 5/8 | no probado | 7/8 | 7/8 |
| Modo thinking | sí | no | no (rechaza) | sí |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible. Los datos de V1, V2 y V3 provienen de la evaluación del propio autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 27B en bfloat16, se requerirían aproximadamente 54 GB solo para pesos, más overhead de contexto y KV cache; las cuantizaciones GGUF y MLX del repositorio reducen este requisito, pero no se especifican los niveles de cuantización.
- GPU recomendadas: no disponible. Para bfloat16 completo se necesitarían GPUs con 80 GB (A100, H100) o configuraciones multi-GPU; las variantes cuantizadas podrían caber en GPUs consumer de gama alta, pero no hay datos confirmados.
- Cabe en consumer GPU: no disponible (depende de la cuantización; el repositorio incluye GGUF y MLX, lo que sugiere compatibilidad con Apple Silicon y GPUs consumer, pero no se confirma).
- Opciones de despliegue: llama.cpp (el autor menciona `--jinja` para usar la plantilla de chat incluida en los GGUF), Ollama, LM Studio, MLX (librería declarada), transformers (el ejemplo de código usa AutoModelForCausalLM con bfloat16 y device_map="auto"). No se menciona vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-OBLITERATED (V3) | 27B | no disponible | 82,3% | Apache 2.0 | Hugging Face (RoxasSpade) |
| Qwen/Qwen3.8-27B (stock) | 27B | no disponible | 84,5% | Apache 2.0 | Hugging Face (Qwen) |
| Otras variantes abliteradas de Qwen3 | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa con datos es frente al modelo base stock, que mantiene 2,1 pp más de MMLU pero rechaza consultas restringidas. No hay información sobre otras variantes abliteradas comparables en la búsqueda proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo; no debe desplegarse en aplicaciones orientadas al público sin guardarraíles externos.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación; la modificación de pesos puede afectar a la calibración del modelo.
- La evaluación de "liberación" y de tareas de código es manual y realizada por el autor; no hay verificación independiente.
- El autor recomienda no usar system prompt (puede reintroducir rechazos) y usar repetition_penalty 1,15 con temperatura 0; sin estos ajustes, la decodificación greedy entra en bucles.
- En uso agéntico, el autor advierte de bucles en llamadas a herramientas y recomienda resumir el contexto cada ~10 turnos.
- El modo thinking activado puede producir respuestas más largas; el autor recomienda desactivarlo para respuestas más directas.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B y las implicaciones de la abliteración para uso comercial no están documentadas en la información disponible.
- El repositorio tiene 237,1 GB, lo que implica un coste de almacenamiento y descarga considerable.
- El autor del repositorio (RoxasSpade) no coincide con el prefijo de código de ejemplo de la model card (OBLITERATUS/Qwen3.8-27B-OBLITERATED), lo que puede indicar un fork o renombrado; conviene verificar la procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/RoxasSpade/Qwen3.8-27B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
