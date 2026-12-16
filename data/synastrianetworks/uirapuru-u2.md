# SynastriaNetworks/Uirapuru-U2

## Resumen

Uirapuru-U2 es un ajuste fino (fine-tuning con LoRA, publicado ya fusionado con los pesos base) del modelo Qwen/Qwen4-35B-A3B, desarrollado por SynastriaNetworks (Osasco, Brasil). El modelo está especializado en tareas de código y flujos de agentes en portugués, pensado para operar dentro de harnesses que invocan herramientas, en lugar de actuar como un chatbot generalista.

La arquitectura es Mixture-of-Experts con aproximadamente 35B de parámetros totales y unos 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso de tamaño equivalente. El entrenamiento fue notablemente económico según el autor: 70 minutos y 7,65 USD. El modelo se publica como versión final tras una iteración previa ("U2 Preview") evaluada con un test ciego interno de 40 pares de respuestas.

Su relevancia radica en ser un ejemplo de especialización de bajo coste sobre un modelo base MoE grande, orientado a un nicho concreto (agentes de código en portugués) y con artefactos de evaluación internos, aunque de muestra pequeña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tipo transformer; tag `qwen4_moe` |
| Parametros totales | 56.823.261.843 (metadatos del Hub); el autor declara "cerca de 35B" |
| Parametros activos | Aproximadamente 3B (según el autor) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugués (`pt`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con capas de mezcla de expertos (Mixture-of-Experts), con aproximadamente 35B de parámetros totales según el autor y unos 3B activos por token. Los metadatos del Hub reportan 56.823.261.843 parámetros en los pesos completos, cifra que no coincide con la declaración del autor; no hay información que aclare la discrepancia.

El entrenamiento consistió en un fine-tuning con LoRA sobre el modelo base, posteriormente fusionado en los pesos publicados. El autor indica un coste de 70 minutos y 7,65 USD, sin detallar el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineamiento como RLHF o DPO. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y código, con foco declarado en código en portugués.
- Comprensión de repositorios y contexto de proyecto ("entende o repositório").
- Soporte de tool calling / function calling dentro de harnesses de agente.
- Ejecución de flujos de agente con múltiples pasos (multi-step reasoning).
- Capacidad multilingüe limitada al portugués según la model card y los tags; el autor reporta 0 respuestas con inglés en su muestra interna frente a 3 del modelo base.
- Estilo de respuesta más conciso que la base: en la muestra de 40 respuestas, 229 caracteres de media frente a 406 del Qwen4, y menor uso de negritas y guiones largos.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido, pese al tag `image-text-to-text` presente en los metadatos del Hub.

## Casos de uso

- Agentes de código en portugués: el modelo está diseñado para operar dentro de harnesses que le permiten leer el repositorio, invocar herramientas y devolver parches o funciones; su entrenamiento específico en portugués reduce las respuestas mezcladas con inglés.
- Asistencia a desarrolladores lusohablantes en IDE: generación de funciones y refactorizaciones a partir de instrucciones en portugués, con respuestas más cortas que la base, lo que encaja en interfaces con espacio limitado.
- Automatización de tareas de mantenimiento de repositorio: dado que soporta tool calling, puede integrarse en pipelines que ejecutan comandos, leen ficheros y aplican cambios bajo supervisión humana.
- Generación de código en producción con revisión humana: el autor advierte que puede ser impreciso en código como cualquier LLM; en su muestra interna acertó 26 de 28 tareas frente a 27 del Qwen4, por lo que requiere validación en CI.
- Prototipado rápido de scripts y utilidades: el bajo coste de entrenamiento y el tamaño MoE con ~3B activos permiten desplegarlo en hardware modesto para tareas de generación de código de alcance medio.
- Evaluación comparativa de ajustes finos: como caso de estudio de fine-tuning LoRA de bajo coste sobre un MoE, sirve para reproducir metodologías de especialización por idioma y dominio.
- Chat técnico en portugués con estilo sobrio: la reducción de negritas, guiones y respuestas largas lo hace adecuado para interfaces donde se prefiere texto plano y conciso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor aporta únicamente una evaluación interna:

| Medida | Qwen4 (base) | U2 Preview |
|---|---|---|
| Preferencia en test ciego (40 pares) | 12 | 28 (70%) |
| Aciertos en 28 tareas de código | 27 | 26 |
| Respuestas con guion largo | 19 | 1 |
| Respuestas con negrita | 12 | 4 |
| Respuestas con inglés | 3 | 0 |
| Tamaño medio (caracteres) | 406 | 229 |

El propio autor señala que es una muestra pequeña e interna, no un benchmark. No hay datos de rendimiento para la versión final U2 distintas de los de U2 Preview.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa, un MoE de ~35B totales con ~3B activos en safetensors en bf16 requiere del orden de 70 GB de pesos; con cuantización a 4 bits bajaría a ~20 GB, pero el modelo no publica variantes cuantizadas.
- GPU recomendadas: no especificadas por el autor. Por tamaño de pesos, encajan A100 80GB, H100 80GB o configuraciones multi-GPU para bf16; en consumer GPU solo sería viable con cuantización agresiva, no publicada.
- Cabe en consumer GPU: no de forma directa con los pesos safetensors publicados; requeriría cuantización propia.
- Opciones de despliegue: `transformers` con `device_map="auto"` (ejemplo oficial de la model card). No se documentan soporte verificado en vLLM, llama.cpp, Ollama o TGI, aunque el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uirapuru-U2 | ~35B totales / ~3B activos (autor); 56,8B en metadatos | No disponible | Código y agentes en portugués | No disponible | Hugging Face (212 descargas) |
| Qwen/Qwen4-35B-A3B | ~35B totales / ~3B activos | No disponible | Modelo base generalista | No disponible | Hugging Face |
| Qwen4 (base, comparación interna del autor) | ~35B totales | No disponible | Generalista multilingüe | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría (ajustes finos de código en portugués) más allá del modelo base.

## Limitaciones y advertencias

- Precisión en código: el autor reconoce que puede ser impreciso como cualquier LLM; en su propia muestra acertó menos tareas de código que el modelo base (26 frente a 27).
- Sesgos: no se realizó evaluación de sesgos ni de seguridad, según la model card.
- Riesgo en uso como agente: puede ejecutar acciones con efecto real; el autor recomienda mantener supervisión humana.
- Idioma: soporte declarado únicamente en portugués; no hay datos sobre rendimiento en castellano u otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de producción.
- Contexto: longitud de contexto no documentada, lo que impide planificar tareas de repositorio grande con garantías.
- Evaluación: los únicos datos son un test ciego interno de 40 pares, sin benchmarks públicos ni reproducibles.
- Discrepancia de parámetros: los metadatos del Hub (56,8B) no coinciden con la cifra del autor (~35B); conviene verificar el tamaño real antes de dimensionar hardware.
- Versión: la model card declara "versión final", pero no hay changelog respecto a U2 Preview ni artefactos de evaluación de la versión final.

## Enlaces

- Hugging Face: https://huggingface.co/SynastriaNetworks/Uirapuru-U2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen de evaluación interna citada en la model card: `assets/PPRT-bench.png` (ruta relativa dentro del repositorio del modelo)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
