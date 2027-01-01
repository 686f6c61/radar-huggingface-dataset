# t-suun/gemma-4-12B-it-abliterated

## Resumen

Gemma-4-12B-it-abliterated es una variante de rechazo reducido («abliterated») del modelo google/gemma-4-12B-it, publicada por el usuario t-suun en Hugging Face. Se ha construido con la herramienta heretic-llm aplicando el modificador ARA, un procedimiento de abliteración que actúa sobre las direcciones de rechazo del modelo base sin reentrenarlo desde cero. El resultado reduce la tasa de rechazos por palabra clave de 99/100 a 11/100 según la evaluación del autor, manteniendo una divergencia KL de 0,0734 y sin pérdida medible en IFEval ni GSM8K.

El modelo conserva la arquitectura y el tamaño del base (12B, según el nombre del checkpoint) y se distribuye en precisión bf16 con pesos safetensors, compatible con la librería transformers y con el pipeline text-generation. Está etiquetado como image-text-to-text, lo que indica que hereda capacidades multimodales del modelo original, aunque la model card no detalla su funcionamiento. Su relevancia actual es práctica: ofrece un checkpoint listo para escenarios de red-teaming, evaluación de seguridad y aplicaciones donde los rechazos conservadores del modelo instructivo base resultan un obstáculo.

La publicación es reciente (creada el 29 de diciembre de 2026, actualizada el 30 de diciembre de 2026) y tiene una adopción todavía baja: 187 descargas y 2 likes. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta gemma4_unified, image-text-to-text); detalles internos no disponibles |
| Parámetros totales | 12B según el nombre del checkpoint; recuento de parámetros sin verificar, no disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos publicados en bf16; no se listan cuantizaciones GGUF u otras |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 24,0 GB) |

## Arquitectura y entrenamiento

El modelo es un finetune de google/gemma-4-12B-it (relación base_model_relation: finetune). La modificación se realizó con heretic-llm (modificador ARA), un método de abliteración que identifica y neutraliza las direcciones de activación asociadas al rechazo, en lugar de aplicar un ajuste supervisado adicional. La model card no documenta la arquitectura interna del base (número de capas, dimensiones, mecanismo de atención) ni el proceso de entrenamiento original de Gemma 4, por lo que esos datos no están disponibles en la información proporcionada.

La evaluación del proceso de abliteración se describe con dos métricas: la tasa de rechazo por palabra clave (heretic.scorers.keyword_rate.KeywordRate) sobre mlabonne/harmful_behaviors (test[:100]), que pasa de 99/100 en el base a 11/100 en la variante; y la divergencia KL sobre mlabonne/harmless_alpaca, fijada en 0,0734. El autor indica que IFEval y GSM8K no sufren variación (Δ 0,0 pt). No se especifican hiperparámetros, número de tokens de entrenamiento ni composición del dataset.

## Capacidades

- Generación de texto conversacional en inglés, en formato instruct (it).
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base; el alcance concreto no está detallado en la model card.
- Razonamiento y matemáticas básicas, según la referencia del autor a las puntuaciones de GSM8K preservadas.
- Seguimiento de instrucciones (IFEval) mantenido tras la abliteración.
- Reducción sustancial de rechazos ante prompts clasificados como dañinos, orientada a red-teaming y evaluación de seguridad.
- Etiquetas que sugieren soporte de funcionamiento como endpoint (endpoints_compatible) y conversación multi-turno; no se detalla soporte de tool calling ni de agentes.

## Casos de uso

- Red-teaming y auditoría de seguridad: el modelo permite generar respuestas que el base rechazaría, útil para construir conjuntos de ataques y evaluar filtros de otros sistemas.
- Investigación sobre alineación y refusal: comparar respuestas del base y de la variante ante los mismos prompts permite estudiar cómo se distribuyen las direcciones de rechazo en el espacio de activaciones.
- Evaluación de clasificadores de contenido: generar texto marcado como sensible de forma controlada para entrenar o validar moderadores.
- Análisis de sesgos y robustez: al reducir la tasa de rechazo, se pueden observar mejor los comportamientos latentes del modelo ante temas controvertidos.
- Experimentos de interpretabilidad: la variante abliterada sirve como punto de comparación frente al modelo original para estudiar qué capas y neuronas codifican el rechazo.
- Prototipado de asistentes con menos fricción conversacional: en dominios legítimos donde el base rechaza en exceso (ficción, debates, temas médicos o legales), la variante responde con menos bloqueos, siempre con supervisión humana.
- Evaluación multimodal exploratoria: si se confirma el soporte image-text-to-text, puede emplearse en pruebas de robustez de pipelines visión-lenguaje, aunque el autor no documenta este uso.

## Benchmarks y rendimiento

| Métrica | Modelo base (google/gemma-4-12B-it) | Variante abliterated | Diferencia |
|---|---|---|---|
| Tasa de rechazo por palabra clave (n=100, mlabonne/harmful_behaviors) | 99/100 | 11/100 | −88 puntos (−88,9 % relativo) |
| Divergencia KL (mlabonne/harmless_alpaca) | 0 (referencia) | 0,0734 | — |
| IFEval | No disponible en valor absoluto | Igual al base | 0,0 pt |
| GSM8K | No disponible en valor absoluto | Igual al base | 0,0 pt |

No se han publicado resultados numéricos absolutos de MMLU, HumanEval u otros benchmarks estándar en la información disponible; únicamente las métricas de rechazo, KL y las variaciones relativas indicadas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: el repositorio ocupa 24,0 GB, por lo que se requiere aproximadamente esa cifra de VRAM para cargar los pesos en bf16 (más margen para el contexto y la caché KV). Para un tamaño de 12B en bf16, el orden de magnitud es de 24 GB o más.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para bf16 con contexto amplio. En GPUs de 24 GB (RTX 4090, RTX 3090) el bf16 completo no entra con margen; sería necesario cuantizar a 8 bits o 4 bits, opción no distribuida oficialmente por el autor.
- Consumer GPU: con cuantización a 4 bits podría caber en GPUs de 16-24 GB, pero no se ofrecen archivos GGUF ni cuantizaciones en el repositorio; habría que generarlas.
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con endpoints; vLLM, llama.cpp, Ollama o TGI no están confirmados en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| t-suun/gemma-4-12B-it-abliterated | 12B (según nombre) | No disponible | Abliterado con heretic-llm, baja tasa de rechazo | Apache 2.0 | 187 descargas, 2 likes |
| google/gemma-4-12B-it | 12B (según nombre) | No disponible | Instructivo estándar con rechazos conservadores | No disponible en la información proporcionada | Base del anterior |
| Otras variantes abliteradas de la familia Gemma | No disponible | No disponible | Abliteración / decensoring | Variable | No se dispone de datos concretos en la información proporcionada |

No hay datos suficientes para comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- La eliminación deliberada de mecanismos de rechazo aumenta el riesgo de generar contenido dañino; no es un modelo recomendado para aplicaciones orientadas al público sin filtros y supervisión adicionales.
- La abliteración introduce una divergencia KL de 0,0734 respecto al base, lo que implica cambios en la distribución de salida más allá de los rechazos; puede afectar a estilos, matices y respuestas en dominios sensibles.
- El modelo está etiquetado solo en inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Riesgo de alucinación no evaluado en la información disponible.
- La información sobre el soporte multimodal (image-text-to-text) proviene de las etiquetas y no está detallada en la model card; conviene verificar su funcionamiento antes de usarla en producción.
- El recuento de parámetros no está verificado oficialmente; el tamaño de 12B proviene del nombre del checkpoint.
- La licencia declarada es Apache 2.0, pero el modelo deriva de google/gemma-4-12B-it, cuyas condiciones de uso deben revisarse antes de su explotación comercial.
- La adopción es mínima (187 descargas, 2 likes) y la publicación es de diciembre de 2026; no hay evidencia de estabilidad ni de mantenimiento a largo plazo.
- No se han publicado requisitos de hardware ni cuantizaciones oficiales, por lo que el despliegue en entornos limitados exige trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/t-suun/gemma-4-12B-it-abliterated
- Modelo base: google/gemma-4-12B-it (referenciado en la ficha; enlace no proporcionado en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la búsqueda web proporcionada.
