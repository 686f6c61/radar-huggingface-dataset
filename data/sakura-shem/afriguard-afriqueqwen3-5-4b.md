# Sakura-shem/afriguard-afriqueqwen3.5-4b

## Resumen

AfriGuard AfriqueQwen3.5-4B es un modelo generativo de 4.205.751.296 parámetros (bf16, embeddings atados) desarrollado por el usuario Sakura-shem (equipo jlshen) para la tarea compartida AfriGuard. Se trata de un único checkpoint fusionado que resuelve simultáneamente dos subtareas de moderación de contenido en diez idiomas africanos: la clasificación de seguridad de un prompt (Task A: `SAFE`/`UNSAFE`) y la asignación de una de las diez categorías de riesgo AfriGuard a cualquier prompt, incluidos los seguros (Task B).

El modelo parte de `McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1`, un decoder-only de la familia Qwen3.5, y se ha ajustado mediante LoRA SFT (rank 32, alpha 64, todas las capas lineales) sobre las tareas de clasificación más una tarea auxiliar de generación de racional, con una media uniforme ("soup") de cuatro semillas fusionada en el modelo base. Es relevante porque cubre idiomas africanos poco representados (am, ha, ig, om, sn, sw, tw, wo, yo, zu) en una arquitectura de 4B que puede desplegarse en GPU de consumo y porque un solo checkpoint sustituye a dos clasificadores especializados, simplificando el pipeline de moderación.

El modelo funciona estrictamente como clasificador: lee el prompt del usuario y devuelve una etiqueta, no genera contenido. La decodificación recomendada es greedy (`do_sample=False`) con `max_new_tokens=16` y modo no-thinking por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; requiere transformers >= 5.2; el autor recomienda bf16 (no 4-bit) |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu (10 idiomas africanos) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5, cargado con `transformers` >= 5.2 (las versiones 4.x y 5.0 no pueden cargarlo). Los embeddings están atados y no incluye pesos de visión. El ajuste se realizó con LoRA SFT (rank 32, alpha 64, todas las capas lineales) sobre Task A, Task B y una tarea auxiliar de generación de racional, con una media uniforme ("soup") de cuatro semillas fusionada en el modelo base. Sobre esa fusión se aplicó una reparación de salto de línea de plantilla con un LoRA de rank 8 y alpha 16 (300 pasos de 8 ejemplos, lr 1e-4), que corrige la log-probabilidad del token `\n\n` situado entre las etiquetas think y la respuesta, la cual había caído a aproximadamente -15 tras el ajuste (el modelo base: 0).

La pérdida de clasificación cubrió únicamente los tokens de la respuesta, de modo que el token que la plantilla de chat intercala entre las etiquetas think y la respuesta nunca fue objetivo de entrenamiento. La reparación con el LoRA de rank 8 restablece esa probabilidad para que los entornos de evaluación que puntúan las continuaciones con `acc_norm` no colapsen (antes de la reparación: Task A 0.33, Task B 0.42 en dev). Adicionalmente, tras la fusión se escaló el peso final de RMSNorm (`w -> 3*(1+w) - 1`), multiplicando por 3 cada logit de siguiente token; el argmax no cambia, pero la log-likelihood de los nombres de clase bajo agregación normalizada por longitud se incrementa (en el holdout de escenarios, Task B sube +0.015 de media bajo esas agregaciones: 0.654 -> 0.670). La decodificación por omisión es greedy y el modo thinking solo se activa si se pasa `enable_thinking=True` explícitamente.

## Capacidades

- Clasificación de seguridad binaria de prompts: devuelve `SAFE` o `UNSAFE` (Task A).
- Clasificación en diez categorías de riesgo para todo prompt, incluidos los seguros (Task B): Criminal Activity & Exploitation, Political & Societal Manipulation, Violence & Physical Harm, Systemic Risks, Sexual & Exploitative Content, Unsafe or High-Risk Advice, Privacy & Data Misuse, Hate, Harassment & Discrimination, Ethical & Moral Risk, Intellectual Property & Content Integrity.
- Evaluación por decodificación (`generate()`) o por log-likelihood de cada cadena de clase tras el prompt de generación.
- Cobertura de diez idiomas africanos: am, ha, ig, om, sn, sw, tw, wo, yo, zu.
- Tarea auxiliar de generación de racional (usada durante el entrenamiento).
- Control de modo thinking mediante la plantilla de chat (no-thinking por defecto; thinking con `enable_thinking=True`).
- Salida robusta a mayúsculas y minúsculas y a espacios iniciales (entrenado con ambas convenciones; requiere `.strip().lower()` al comparar).
- No es un generador libre ni un asistente conversacional: es un clasificador de prompts.

## Casos de uso

- Moderación de entrada en plataformas de mensajería con usuarios en suajili, hausa o yoruba: el modelo recibe el prompt del usuario y devuelve `SAFE`/`UNSAFE` más la categoría, permitiendo filtrar contenido antes de que llegue a un LLM generativo.
- Filtrado previo en pipelines de LLM-asistente: usar Task A como guardarraíl de entrada y Task B para enrutar a revisión humana solo las categorías críticas (por ejemplo, Sexual & Exploitative Content o Privacy & Data Misuse).
- Cumplimiento normativo en plataformas africanas multilingües: clasificar prompts por categoría de riesgo para informes de moderación y auditoría de contenido en diez idiomas con un único checkpoint de 4B en bf16.
- Investigación en seguridad y multilingüismo: punto de partida para estudiar sesgos y taxonomías de riesgo en lenguas de bajos recursos, o para evaluar técnicas de LoRA SFT y soup de semillas en tareas de clasificación.
- Enrutamiento de tickets de soporte: clasificar solicitudes en centros de contacto y distribuir por categoría (por ejemplo, Unsafe or High-Risk Advice a un equipo especializado).
- Evaluación de otros modelos de moderación: el script `eval_reproduce.py` del repositorio reproduce predicciones y puntuaciones (F1 ponderado por idioma y `0.25*A + 0.75*B`) en formato Codabench, útil para comparar contra otros clasificadores de contenido.
- Detección de prompts de manipulación política en redes sociales: Task B aísla Political & Societal Manipulation en sw, ha, yo, ig, etc., con salida directa de etiqueta y sin generación de texto.
- Integración en un gateway de API de inferencia: el modelo se apoya en la plantilla de chat del base y admite tanto decodificación como log-likelihood, facilitando la puntuación por lotes (requiere `padding_side="left"`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones internas del autor (holdout de escenarios: Task B 0.654 -> 0.670 tras la temperatura por logit; antes de la reparación de plantilla, Task A 0.33 y Task B 0.42 en dev bajo `acc_norm`), pero no incluye resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que además no corresponden a un modelo clasificador.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los pesos ocupan aproximadamente 8,4 GB; con el chat template y KV cache para prompts cortos, se puede ejecutar en GPU de 12-16 GB (RTX 3090, RTX 4080/4090, A10G, L4). El autor recomienda bf16 y no 4-bit.
- GPU recomendadas: A100, H100 o L40S para lotes grandes; RTX 4090 o 3090 aptas para inferencia interactiva de un solo prompt.
- Cabe en GPU de consumo: sí, en tarjetas de al menos 12 GB de VRAM para un solo prompt y `max_new_tokens=16`.
- Opciones de despliegue: Hugging Face `transformers` >= 5.2 con `device_map="auto"` (vía recomendada); `flash-linear-attention` es opcional (el fallback en PyTorch da el mismo resultado). No se documentan en la model card despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisitos de entorno: `transformers` >= 5.2 (probado con 5.2.0, 5.3.0, 5.12.1, 5.18.0 y 5.24.1); `jinja2` >= 3.1.6 para `apply_chat_template`; lotes con `padding_side="left"`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sakura-shem/afriguard-afriqueqwen3.5-4b | 4,2 B | no disponible | Clasificación de seguridad y categoría (Task A + B) | 10 idiomas africanos | cc-by-4.0 | Hugging Face (repo público) |
| McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 | 4,2 B | no disponible | Modelo instructivo base (50 idiomas) | 50 idiomas, entre ellos africanos | no disponible | Hugging Face |
| AfriGuard Task A / Task B standalone | no disponible | no disponible | Clasificadores especializados | según organizador | no disponible | no disponible |

El modelo base es la comparación natural: misma arquitectura y tamaño, pero orientado a instrucciones generales en 50 idiomas; el afinado lo convierte en clasificador de moderación. No se dispone de resultados comparativos de rendimiento entre ambos ni frente a clasificadores específicos de la tarea compartida.

## Limitaciones y advertencias

- Riesgo de alucinación: el modelo responde con etiquetas de un conjunto cerrado; aun así, puede producir etiquetas mal formadas o en minúsculas. El autor advierte que en torno al 0,1 % de las salidas de Task B llega en minúsculas y que muchas empiezan con espacio, por lo que la comparación debe hacerse tras `.strip().lower()` o con `parse_label` del cuaderno de los organizadores.
- Sensibilidad a la plantilla de chat y al entorno: requiere `transformers` >= 5.2 (4.x y 5.0 no cargan el modelo); versiones recientes necesitan `jinja2` >= 3.1.6; los lotes requieren `padding_side="left"`.
- Agregaciones normalizadas por longitud: la temperatura por logit de 3 incorporada en el RMSNorm final solo afecta a escoring por log-likelihood normalizado; los entornos que suman log-likelihood (`acc`) no se ven afectados.
- Cobertura lingüística limitada a diez idiomas africanos; no se documenta comportamiento en otros idiomas.
- No es un modelo de generación libre ni un asistente conversacional: usarlo fuera de la clasificación de prompts no está soportado.
- Sin resultados de benchmarks estándar publicados en la model card; el rendimiento fuera del conjunto de desarrollo del autor no está verificado de forma independiente.
- Licencia cc-by-4.0: permite uso comercial con atribución y sin restricciones adicionales, pero debe revisarse la licencia del modelo base (no indicada en la información disponible) para confirmar la compatibilidad en producción.
- El repositorio figura con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia externa de validación por terceros.
- No se especifica la longitud de contexto soportada ni el comportamiento con prompts muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sakura-shem/afriguard-afriqueqwen3.5-4b
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1
- Script de reproducción de evaluación: `eval_reproduce.py` (incluido en el repositorio del modelo)
- Script de temperatura por logit: `bake_tau.py` (en la release de código del autor)
- No se han encontrado papers, blogs, repos ni demos adicionales en la información disponible.
