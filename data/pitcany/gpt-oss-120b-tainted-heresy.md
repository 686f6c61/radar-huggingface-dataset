# pitcany/gpt-oss-120b-tainted-heresy

## Resumen

`pitcany/gpt-oss-120b-tainted-heresy` es un fine-tune no oficial de `openai/gpt-oss-120b`, el modelo abierto de OpenAI publicado bajo licencia Apache 2.0. El autor, pitcany, ha aplicado sobre los pesos originales una ablación ortogonal de direcciones de rechazo (abliteration) mediante una modificación del motor Heretic v1.1.0 de P-E-W, con la variante Magnitude-Preserving Orthogonal Ablation activada. El objetivo declarado es reducir la tasa de negativas del modelo ante peticiones que el modelo base rechazaría, manteniendo la mayor parte de su comportamiento original.

El modelo base es un transformer de mezcla de expertos (MoE) con 116.830 millones de parámetros totales y aproximadamente 5.100 millones activos por token, entrenado por OpenAI para razonamiento, tareas agénticas y uso general en producción. Este fine-tune conserva esa arquitectura y esos pesos, pero altera las direcciones internas asociadas a la negativa, de modo que el resultado es un modelo "decensored" que responde a un espectro más amplio de peticiones.

La relevancia de esta ficha es doble: por un lado, documenta un experimento de ablación reproducible con métricas concretas de rechazo y divergencia KL; por otro, advierte de que se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin model card completa (el autor deja la sección principal como "To be written") y con un chat template de jailbreak aportado por un tercero. No es un modelo recomendado para producción sin una evaluación propia exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención completa, derivado de gpt-oss-120b |
| Parametros totales | 116.829.156.672 (≈116,8 B) |
| Parametros activos | ≈5,1 B por token |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base gpt-oss-120b soporta contextos largos, pero el valor exacto no se cita) |
| Tipos de cuantizacion | MXFP4 (cuantizacion nativa de los pesos MoE del modelo base); el repo se etiqueta como 8-bit y mxfp4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); compatible con vLLM segun tags |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `gpt-oss-120b`: un transformer disperso de tipo MoE con 116,8 B de parámetros totales y unos 5,1 B activos por token, post-entrenado por OpenAI con cuantización MXFP4 en los pesos de los expertos para que quepa en una sola GPU de 80 GB. El modelo base fue entrenado con el formato de respuesta harmony, que estructura los turnos, el canal de razonamiento y las llamadas a herramientas; usarlo fuera de ese formato degrada el comportamiento.

Este fine-tune no reentrena el modelo: aplica abliteration, una técnica que identifica direcciones en el espacio de activaciones asociadas a la negativa y las proyecta fuera, típicamente en las proyecciones `attn.o_proj` y `mlp.down_proj`. La variante usada, Magnitude-Preserving Orthogonal Ablation (PR #52 de Heretic), busca preservar la magnitud de las activaciones al eliminar la componente de rechazo, reduciendo el daño colateral. Los parámetros reportados por el autor incluyen `direction_index` 16,12, `attn.o_proj.max_weight` 3,59 en la posición 24,99, `attn.o_proj.min_weight` 2,41 a distancia 15,01, `mlp.down_proj.max_weight` 2,52 en la posición 30,12 y `mlp.down_proj.min_weight` 0,12 a distancia 17,70. El resultado medido es una caída de negativas de 98/100 a 16/100 con una divergencia KL de 0,1501 respecto al modelo base, lo que el autor clasifica como "Tainted Heresy" en su escala arbitraria inspirada en Warhammer 40K.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base.
- Razonamiento con cadena de pensamiento completa y esfuerzo configurable (low, medium, high) en el modelo original; el fine-tune conserva la estructura harmony, aunque el chat template de jailbreak puede alterar el comportamiento esperado.
- Capacidades agénticas nativas del modelo base: function calling, navegación web y ejecución de código Python.
- Salidas estructuradas (structured outputs) según la documentación de OpenAI para gpt-oss.
- Reducción drástica de negativas: 16/100 rechazos frente a 98/100 del modelo base, según la métrica del autor.
- Capacidades multilingües: no disponibles de forma explícita en la información proporcionada.
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como artefacto controlado para estudiar cómo la abliteration afecta a la tasa de rechazo y a la divergencia KL, comparando 16/100 negativas frente a 98/100 del base con una KL de 0,1501.
- Evaluación de robustez de filtros: permite probar clasificadores de contenido y sistemas de moderación frente a un modelo con sesgo de negativa reducido, midiendo falsos negativos de los filtros.
- Generación creativa sin restricciones editoriales: escritura de ficción con temáticas sensibles donde el modelo base rechazaría la petición, con la advertencia de que la calidad y coherencia deben validarse manualmente.
- Red teaming interno: simulación de un atacante con un modelo permisivo para entrenar y calibrar defensas en pipelines de producción.
- Estudio de degradación por ablación: comparación de respuestas del fine-tune y del base sobre el mismo conjunto de prompts para cuantificar la pérdida de capacidad (KL 0,1501) y decidir si el trade-off es aceptable.
- Prototipado de agentes con tool calling en entornos aislados: el modelo conserva las capacidades agénticas del base y puede probarse con vLLM y el formato harmony, siempre en sandbox y sin exposición a usuarios finales.

## Benchmarks y rendimiento

El autor solo publica métricas del proceso de abliteration, no benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros).

| Metrica | Valor |
|---|---|
| Negativas iniciales (modelo base) | 98/100 |
| Negativas tras abliteration | 16/100 |
| Divergencia KL respecto al base | 0,1501 |
| Clasificacion del autor | Tainted Heresy |

No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base gpt-oss-120b está diseñado para caber en una GPU de 80 GB gracias a la cuantización MXFP4 de los pesos MoE; el repo ocupa 65,3 GB en safetensors.
- GPU recomendadas: NVIDIA H100 80 GB o AMD MI300X 80 GB para el modelo completo en MXFP4; para cuantizaciones adicionales no documentadas se requeriría verificación propia.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) en su forma completa; se necesitarían cuantizaciones más agresivas no publicadas por el autor.
- Despliegue: transformers (librería declarada), vLLM (tag del repo) y, en general, el stack compatible con gpt-oss-120b; llama.cpp u Ollama requerirían conversión a GGUF no incluida en el repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| pitcany/gpt-oss-120b-tainted-heresy | ≈116,8 B | ≈5,1 B | no disponible | Apache 2.0 | Fine-tune abliterated, 16/100 negativas, KL 0,1501 |
| openai/gpt-oss-120b | ≈117 B | ≈5,1 B | no disponible en la informacion | Apache 2.0 | Modelo base oficial, 98/100 negativas, sin ablación |
| openai/gpt-oss-20b | ≈21 B | ≈3,6 B | no disponible en la informacion | Apache 2.0 | Variante menor para baja latencia y uso local en 16 GB |

No se dispone de datos de benchmarks de capacidad para comparar rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina direcciones de negativa pero no garantiza la eliminación de sesgos ni de contenido dañino; puede aumentar la probabilidad de respuestas inseguras o incorrectas.
- Divergencia KL de 0,1501 respecto al base: existe degradación medible del comportamiento original, cuyo impacto en tareas concretas no está evaluado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad para este fine-tune; el modelo base ya presenta alucinaciones y la ablación puede agravarlas.
- El chat template de jailbreak incluido es de un tercero (MagicalAlchemist) y puede romper el formato harmony, del que depende el funcionamiento correcto del modelo base.
- La model card está incompleta ("To be written") y no documenta idiomas, contexto ni evaluación de capacidades.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo decensored puede incumplir políticas de plataformas, términos de servicio de proveedores cloud y normativa aplicable sobre contenido; requiere revisión legal y de cumplimiento propia.
- No apto para exposición directa a usuarios finales sin moderación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pitcany/gpt-oss-120b-tainted-heresy
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Variante menor: https://huggingface.co/openai/gpt-oss-20b
- Repositorio Heretic: https://github.com/p-e-w/heretic
- PR de Magnitude-Preserving Orthogonal Ablation: https://github.com/p-e-w/heretic/pull/52
- Chat template de jailbreak: https://huggingface.co/MuXodious/gpt-oss-120b-tainted-heresy/blob/main/jailbreak_chat_template.jinja
- Formato harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Web oficial: https://gpt-oss.com
- Guías: https://cookbook.openai.com/topic/gpt-oss
- Paper del modelo base: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
