# theatechcorporation/amaara-code-flash

## Resumen

Amaara Code Flash es un ajuste fino (fine-tune) del modelo GLM-4.7-Flash de Z.ai, publicado por The A Tech Corporation. Se trata de un modelo de arquitectura MoE (mixture of experts) con 31.221.488.576 parámetros totales y aproximadamente 3.000 millones activos por token, especializado en el bucle de agente para programación: leer un repositorio, invocar herramientas, actuar sobre los resultados y detenerse para resumir. El modelo se distribuye como pesos fusionados en 16 bits, no como adaptador LoRA, y se carga como un causal LM estándar con transformers.

La relevancia del modelo reside en su enfoque de entrenamiento: el corpus se construyó deliberadamente para que el 74 % de las trayectorias terminen en una llamada a herramienta y el 26 % en prosa, con el objetivo de enseñar al modelo la transición observación → resumen y evitar que el bucle de agente se ejecute indefinidamente. El entrenamiento consistió en un LoRA de rango 8 sobre 295 módulos, durante 800 pasos y 44,2 millones de tokens, con una longitud de secuencia máxima de 8.192 tokens.

Es importante señalar que, en el momento de la publicación, el modelo no cuenta con evaluación sobre un harness de agentes: el autor indica explícitamente que no debe describirse como poseedor de una métrica de benchmark agéntica. Las cifras de 59,2 % en SWE-bench Verified y 79,5 % en τ²-Bench que se mencionan pertenecen al modelo base GLM-4.7-Flash, no a este fine-tune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (glm4_moe_lite), transformer decoder-only |
| Parametros totales | 31.221.488.576 |
| Parametros activos | ~3.000 millones (aproximado, según model card) |
| Longitud de contexto | 8.192 tokens (longitud máxima de secuencia de entrenamiento) |
| Tipos de cuantizacion | 16 bits (pesos fusionados); versiones cuantizadas en repo GGUF aparte |
| Idiomas soportados | No disponible (entrenado predominantemente en inglés) |
| Licencia | A-Tech Model License v1.0 (base GLM-4.7-Flash bajo MIT) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GLM-4.7 de Z.ai, un transformer decoder-only con mezcla de expertos (MoE) de 31.200 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El fine-tune se aplicó como un LoRA de rango 8 y alpha 16 sobre 295 módulos objetivo, con optimizador adamw_8bit, tasa de aprendizaje 1e-4 con decaimiento lineal, 800 pasos (batch 1, acumulación de gradiente 8) y una pérdida final en el rango de 0,55 a 0,74. Los pesos resultantes se fusionaron en 16 bits.

El corpus de entrenamiento, denominado Amaara Code, consta de 21.257 ventanas y 44,2 millones de tokens, combinando sesiones de agente registradas por el propio autor con datasets públicos de código y agentes. La innovación principal del entrenamiento es la composición deliberada de las terminaciones: un 74 % de trayectorias acaban en llamada a herramienta y un 26 % en prosa, y los terminadores no se colocan solo al principio de las trazas largas, de modo que una sesión de 680 mensajes conserva su turno final de "he terminado". Según el autor, un corpus con ~9 de cada 10 ventanas terminando en tool call enseñaría al modelo que emitir una llamada es el estado terminal, impidiendo aprender la transición observación → resumen. El fine-tune adapta el formato de tool call y las convenciones del harness, no añade capacidad de programación que el modelo base no tuviera.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base GLM-4.7-Flash.
- Programación: el modelo base ya codifica; este fine-tune no añade capacidad de código nueva, sino que adapta el comportamiento agéntico.
- Tool calling / function calling: capacidad central del ajuste, orientada a invocar herramientas dentro de un bucle de agente.
- Comportamiento de agente multi-paso: lectura de repositorio, ejecución de herramientas, interpretación de resultados y terminación controlada con resumen.
- Terminación explícita del bucle: entrenado para alternar entre llamadas a herramienta y respuestas en prosa, con capacidad de detenerse.
- Capacidades multilingües: no disponibles de forma declarada; el entrenamiento se realizó predominantemente en inglés.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking) específicas para este fine-tune.

## Casos de uso

- Agente de revisión de repositorios: el modelo puede recorrer un árbol de ficheros, leer código con herramientas de búsqueda y emitir un informe final en prosa, aprovechando su entrenamiento en la transición observación → resumen.
- Automatización de tareas de mantenimiento de código: invocación de herramientas de edición y ejecución de tests dentro de un pipeline, con terminación controlada para evitar bucles infinitos en producción.
- Integración en harness de agentes propios: el ajuste adapta el formato de tool call y las convenciones del harness del autor, por lo que encaja en infraestructuras de agentes que compartan ese formato.
- Asistentes de desarrollo en IDE: generación de sugerencias y llamadas a herramientas de análisis estático con contexto de hasta 8.192 tokens, suficiente para ficheros y fragmentos de repositorio.
- Pipelines de CI/CD con agentes: el modelo puede encadenar lecturas, comprobaciones y resúmenes de estado, aunque requiere validación previa al no existir evaluación publicada.
- Investigación sobre comportamiento de terminación en agentes: el diseño del corpus (74/26) lo convierte en un caso de estudio útil para estudiar cómo se entrena la parada del bucle agéntico.
- Despliegue en local con cuantización: mediante el repo GGUF asociado, puede ejecutarse en llama.cpp u Ollama para experimentación en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este fine-tune. El autor indica explícitamente que el modelo no ha sido evaluado contra un harness de agentes y que no debe describirse como poseedor de una métrica agéntica.

Las cifras que aparecen en la model card pertenecen al modelo base GLM-4.7-Flash y no miden este ajuste:

| Benchmark | GLM-4.7-Flash (base) | Amaara Code Flash |
|---|---|---|
| SWE-bench Verified | 59,2 % | no evaluado |
| τ²-Bench | 79,5 % | no evaluado |

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 58 GiB para los pesos, más overhead de activaciones y caché KV; el checkpoint ocupa ~62,5 GB en el repositorio.
- GPU recomendadas para 16 bits: A100 80 GB, H100 80 GB o configuraciones multi-GPU; no cabe en GPU de consumo de 24 GB sin offload.
- GPU de consumo: solo viable con cuantización a 8 o 4 bits desde el repo GGUF, o con offload parcial a CPU/disco.
- Opciones de despliegue: transformers (carga estándar como causal LM), llama.cpp y Ollama mediante el repo GGUF. vLLM 0.16.0 no soporta la arquitectura GLM-4.7 según la model card; conviene verificar la versión actual antes de usarlo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Evaluación agéntica |
|---|---|---|---|---|---|
| Amaara Code Flash | 31,2 B | ~3 B | 8.192 (entrenamiento) | A-Tech Model License v1.0 | no evaluado |
| GLM-4.7-Flash (base) | 31,2 B | ~3 B | no disponible | MIT | 59,2 % SWE-bench Verified; 79,5 % τ²-Bench |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con su modelo base: Amaara Code Flash no mejora la capacidad de código de GLM-4.7-Flash, sino que adapta el formato de tool call y las convenciones del harness. No se dispone de información sobre otros fine-tunes comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Ausencia total de evaluación: el autor declara que el modelo no ha sido medido contra ningún harness agéntico y que cualquier afirmación de capacidad no respaldada por una revisión futura de la model card carece de fuente.
- El fine-tune no añade capacidad de programación: GLM-4.7-Flash ya codifica; este ajuste solo modifica el comportamiento de tool calling y las convenciones del harness.
- Sesgos: no documentados; el entrenamiento se realizó predominantemente sobre trazas de agente en inglés, lo que puede degradar el rendimiento en otros idiomas.
- Riesgo de alucinación: no cuantificado; al no haber evaluación, no se puede estimar la tasa de errores en producción.
- Contexto limitado: la longitud máxima de secuencia de entrenamiento es de 8.192 tokens, lo que restringe la lectura de repositorios grandes en una sola ventana.
- Licencia: uso comercial gratuito e ilimitado solo para organizaciones con ingresos anuales totales inferiores a 10 millones de dólares; por encima de ese umbral se requiere una licencia empresarial A-Tech. La licencia MIT del modelo base GLM-4.7-Flash se mantiene íntegra y no queda restringida por la licencia A-Tech.
- Provenance de datos: el autor no publica el desglose por fuente del corpus; advierte de que no debe asumirse una licencia uniforme para todos los componentes y ofrece el desglose bajo petición antes de un despliegue comercial.
- Compatibilidad de serving: vLLM 0.16.0 no soporta la arquitectura GLM-4.7 según la model card; verificar la versión actual antes de reportar fallos de serving.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theatechcorporation/amaara-code-flash
- Versiones cuantizadas (GGUF): https://huggingface.co/theatechcorporation/amaara-code-flash-GGUF
- Licencia A-Tech Model License v1.0: https://huggingface.co/theatechcorporation/amaara-code-flash/blob/main/LICENSE
- Licencia MIT del modelo base (incluida en el repo): LICENSE-MIT
- Licencia empresarial: https://theatechcorporation.com/enterprise
- Modelo base: https://huggingface.co/unsloth/GLM-4.7-Flash
- Comunidad AI Owner's Club: https://www.skool.com/open-source-ai-builders-club/about
