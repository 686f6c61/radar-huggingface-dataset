# turkishai/Qwen3-8B-Base

## Resumen

Qwen3-8B-Base es un modelo de lenguaje causal denso de 8.190.735.360 parámetros (6,95 mil millones sin contar los embeddings) desarrollado por el equipo Qwen de Alibaba. Esta ficha corresponde a `turkishai/Qwen3-8B-Base`, una réplica publicada por la comunidad (mirror) en la que no se han modificado los pesos y únicamente se han añadido notas de atribución y la documentación de licencia. El modelo está en fase de preentrenamiento (*base*), no ajustado para instrucciones, y emplea una arquitectura transformer densa con 36 capas, 32 cabezas de atención para consultas y 8 para claves/valores (GQA) y una ventana de contexto de 32.768 tokens.

Su relevancia radica en que supone una mejora generacional sobre Qwen2.5: el corpus de preentrenamiento se ha ampliado a 36 billones de tokens en 119 idiomas (el triple de cobertura lingüística que Qwen2.5), con una mezcla más rica de datos de código, STEM, razonamiento, libros, multilingües y sintéticos. El entrenamiento se organiza en tres fases, la última de las cuales extiende la longitud de secuencia hasta 32k tokens para mejorar la comprensión de contexto largo, y se aplican refinamientos arquitectónicos como *qk layernorm* en todos los modelos.

Se distribuye bajo licencia Apache 2.0 en formato `safetensors` con un repositorio de 16,4 GB, y está pensado como punto de partida para ajuste fino (SFT, LoRA, DPO) y para tareas de generación de texto en producción, no como asistente conversacional listo para usar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (familia Qwen3) |
| Parámetros totales | 8.190.735.360 (8,2B; 6,95B sin embeddings) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | No disponible en la ficha; al ser safetensors compatible con transformers, admite cuantización posterior (GPTQ, AWQ, GGUF) fuera del repositorio |
| Idiomas soportados | 119 idiomas según el preentrenamiento de Qwen3 (la ficha de `turkishai` no declara idiomas propios) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca `transformers`) |

Otros datos de arquitectura: 36 capas, 32 cabezas de atención para Q y 8 para KV (GQA).

## Arquitectura y entrenamiento

Qwen3-8B-Base es un transformer causal denso con 36 capas y atención con agrupación de cabezas (GQA, 32 Q / 8 KV). Frente a Qwen2.5 incorpora *qk layernorm* en todas las capas, lo que mejora la estabilidad del entrenamiento y el rendimiento final. El preentrenamiento se realizó sobre 36 billones de tokens en 119 idiomas, con una mezcla que incluye código, STEM, razonamiento, libros, datos multilingües y datos sintéticos.

El proceso de preentrenamiento tiene tres fases: la fase 1 se centra en modelado de lenguaje general y adquisición de conocimiento; la fase 2 refuerza habilidades de razonamiento (STEM, código y razonamiento lógico); y la fase 3 amplía la comprensión de contexto largo extendiendo las secuencias de entrenamiento hasta 32k tokens. Los hiperparámetros (scheduler de learning rate, tamaño de batch, etc.) se ajustaron mediante estudios de *scaling law* separados para modelos densos y MoE. La información disponible no indica si se aplicó RLHF o DPO; al tratarse de un modelo *base*, no consta etapa de alineación conversacional.

## Capacidades

- Generación de texto autoregresiva y modelado de lenguaje (modelo base).
- Razonamiento y conocimiento general, con refuerzo específico en STEM y razonamiento lógico durante la fase 2 del preentrenamiento.
- Generación y comprensión de código, dado el peso de datos de programación en el corpus.
- Matemáticas y tareas STEM (según la composición del dataset descrita).
- Comprensión de contexto largo de hasta 32.768 tokens (fase 3 del preentrenamiento).
- Cobertura multilingüe amplia (119 idiomas en el preentrenamiento de Qwen3).
- Capacidad de ajuste fino para instrucciones, herramientas y agentes; el modelo *base* no incluye tool calling ni modo *thinking* de fábrica.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- **Punto de partida para ajuste fino supervisado (SFT):** al ser un modelo *base* de 8B con contexto de 32k, es adecuado para SFT con LoRA o full fine-tuning sobre dominios verticales (legal, sanitario, técnico) partiendo de un modelo con cobertura multilingüe amplia.
- **Generación de código en pipelines de desarrollo:** su entrenamiento reforzado en código permite usarlo como base para autocompletado y generación de fragmentos en IDE o CI/CD tras un ajuste ligero con datos internos.
- **Procesamiento de documentos largos:** la ventana de 32.768 tokens permite resumir, extraer entidades o clasificar contratos, informes e informes técnicos sin truncar en exceso el contexto.
- **Aplicaciones multilingües:** con 119 idiomas en el preentrenamiento, sirve de base para sistemas de traducción, atención al cliente o moderación en mercados con varios idiomas, incluido el turco, dado el origen del mirror.
- **Modelado de lenguaje para investigación:** sus 8,2B de parámetros y su licencia Apache 2.0 lo hacen útil para estudiar dinámicas de preentrenamiento, scaling laws o como baseline en benchmarks académicos.
- **Generación aumentada por recuperación (RAG):** como base para modelos de embedding/QA ajustados o para el componente generador en un RAG con contexto largo, integrable vía transformers o TGI.
- **Destilación y generación de datos sintéticos:** el modelo puede utilizarse para producir datos anotados o sintéticos que alimenten modelos más pequeños o ajustes posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card remite a la evaluación detallada del blog de Qwen3 (`https://qwenlm.github.io/blog/qwen3/`) y al informe técnico arXiv 2505.09388, pero no se incluyen números concretos en el material proporcionado, por lo que no se reproducen cifras.

## Requisitos de hardware

- **Inferencia en BF16/FP16:** ~16,4 GB de pesos (el repositorio ocupa 16,4 GB), por lo que requiere del orden de 18-20 GB de VRAM incluyendo overhead de activaciones y caché KV.
- **Inferencia cuantizada (4 bits, GPTQ/AWQ):** del orden de 5-6 GB de VRAM, viable en GPUs de consumo como RTX 3060 12 GB, RTX 4070/4080/4090.
- **Cuantización 8 bits:** ~9-10 GB de VRAM; cabe en RTX 3090/4090 (24 GB) y en GPUs de 12 GB con margen ajustado.
- **GPU recomendadas para producción:** A100 40/80 GB, H100 80 GB, L40S; para desarrollo: RTX 4090 (24 GB) con BF16 o cuantizado.
- **Opciones de despliegue:** la ficha declara compatibilidad con `transformers` (requiere versión >= 4.51.0 para evitar `KeyError: 'qwen3'`), text-generation-inference (TGI) y *endpoints compatible*; al ser safetensors, también es habitual exportarlo a GGUF para llama.cpp/Ollama o servirlo con vLLM/ SGLang, aunque estas últimas no constan explícitamente en la ficha.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-Base (original) | 8,2B (6,95B sin embeddings) | 32.768 | Apache 2.0 | Hugging Face oficial | Fuente del mirror; documentación y benchmarks completos en el blog y arXiv 2505.09388 |
| `turkishai/Qwen3-8B-Base` (esta ficha) | 8.190.735.360 | 32.768 | Apache 2.0 | Mirror comunitario | Pesos sin modificar, añade atribución; 0 descargas y 0 *likes* en el momento de la consulta |
| Qwen2.5-7B | ~7,6B | 32.768 | Apache 2.0 | Hugging Face | Generación anterior; 29 idiomas y 18T tokens frente a 119 idiomas y 36T de Qwen3 |
| Qwen3-8B (instruct) | 8,2B | 32.768 | Apache 2.0 | Hugging Face | Variante ajustada para instrucciones con modo *thinking*; no es equivalente al *base* |

No se dispone de datos de rendimiento en benchmark para la comparativa numérica, por lo que solo se comparan parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- **Modelo base, no alineado:** no está ajustado para instrucciones; puede generar respuestas incoherentes o no seguir peticiones sin un ajuste posterior (SFT/DPO).
- **Riesgo de alucinación:** como todo modelo de lenguaje en fase de preentrenamiento, puede producir contenido factualmente incorrecto o inventado; no debe usarse sin verificación en dominios sensibles.
- **Sesgos:** el preentrenamiento sobre 36T de tokens en 119 idiomas puede heredar sesgos de los datos de origen; la ficha no documenta evaluación de sesgos.
- **Idiomas:** el espejo no declara idiomas propios; la cobertura de 119 idiomas corresponde al preentrenamiento de Qwen3 y no garantiza calidad uniforme en todos ellos.
- **Sin datos de benchmarks en esta ficha:** cualquier decisión de producción debe apoyarse en la evaluación publicada por el equipo Qwen (blog y arXiv 2505.09388).
- **Licencia Apache 2.0:** permite uso comercial y modificación con atribución y aviso de cambios; el mirror pide citar a los autores originales.
- **Requisito de versión:** con `transformers` < 4.51.0 se produce `KeyError: 'qwen3'`; es necesario actualizar la librería.
- **Caveat del mirror:** se trata de una réplica no oficial con 0 descargas y 0 *likes*; para producción conviene verificar la integridad de los pesos frente al repositorio original `Qwen/Qwen3-8B-Base` (commit 49e3418fbbbca6ecbdf9608b4d22e5a407081db4).

## Enlaces

- Ficha del mirror: https://huggingface.co/turkishai/Qwen3-8B-Base
- Modelo original: https://huggingface.co/Qwen/Qwen3-8B-Base
- Commit de referencia del original: https://huggingface.co/Qwen/Qwen3-8B-Base/tree/49e3418fbbbca6ecbdf9608b4d22e5a407081db4
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Informe técnico (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
