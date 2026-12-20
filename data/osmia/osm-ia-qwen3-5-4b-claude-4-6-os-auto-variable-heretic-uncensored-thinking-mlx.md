# OSMIA/OSM-IA-Qwen3.5-4B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING-MLX

## Resumen

OSM-IA-Qwen3.5-4B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING-MLX es una conversión cuantizada en formato MLX (Q4) del modelo DavidAU/Qwen3.5-4B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING, reempaquetada por el usuario OSMIA y, previamente, por TomerGamerTV. Se trata de un fine-tune de la familia Qwen3.5 de 4B parámetros, orientado a escritura creativa, ficción, generación de tramas y roleplay, con las capas de rechazo eliminadas mediante técnicas de abliteration ("heretic") y con un modo de razonamiento variable (etiquetas think).

El modelo está pensado para ejecutarse en hardware Apple Silicon mediante la librería MLX, con pesos cuantizados a 4 bits y un tamaño de repositorio de 2,4 GB. La licencia declarada es Apache 2.0 y los idiomas soportados son inglés y chino. Su relevancia radica en ofrecer una variante sin censura y con capacidad de razonamiento explícito en un tamaño que cabe en equipos de consumo con memoria unificada.

Es importante señalar que esta ficha describe exclusivamente la conversión MLX; el autor no ha realizado entrenamiento, fine-tuning ni modificaciones arquitectónicas respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con modo de razonamiento variable; detalles internos no disponibles |
| Parametros totales | 4B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4 (4 bits) en formato MLX; el modelo base se distribuye en bfloat16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), cuantización 4-bit |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen3.5-4B realizado por DavidAU, con modificaciones orientadas a eliminar los mecanismos de rechazo ("heretic" / "abliterated") y con un modo de razonamiento variable ("Auto Variable" y "THINKING", que emplea etiquetas think). El pipeline declarado es image-text-to-text, lo que sugiere capacidad multimodal de entrada, aunque la model card no detalla la arquitectura de visión ni el entrenamiento asociado.

La conversión de OSMIA no introduce cambios en los pesos ni en el entrenamiento: únicamente aplica cuantización Q4 y empaquetado MLX. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto creativo: ficción, ciencia ficción, romance y otros géneros.
- Generación de tramas y subtramas, continuación de escenas y storytelling.
- Roleplay y escritura con prosa vívida ("vivid prosing").
- Modo de razonamiento variable mediante etiquetas think.
- Entrada multimodal image-text-to-text (según el pipeline declarado; sin detalles de implementación).
- Conversación multi-turno.
- Soporte multilingüe limitado a inglés y chino.
- Comportamiento sin censura (abliterated), orientado a contenido que otros modelos rechazarían.
- No se documenta soporte explícito de tool calling ni de agentes.

## Casos de uso

- Escritura de ficción y novelas: el modelo está específicamente afinado para generar tramas, subtramas y continuar escenas, lo que lo hace adecuado para autores que necesitan borradores rápidos o ideas argumentales en inglés o chino.
- Roleplay conversacional: su naturaleza abliterated y su orientación a prosa vívida permiten mantener personajes y diálogos sin las restricciones típicas de modelos alineados.
- Generación de guiones y narrativa interactiva: útil en videojuegos narrativos o aventuras de texto donde se requiere continuidad de escena y coherencia de personajes.
- Asistente de escritura en local: al caber en memoria unificada de Apple Silicon con cuantización Q4, puede ejecutarse íntegramente en un Mac sin conexión, preservando la privacidad de los manuscritos.
- Exploración de contenido creativo sin filtros: para investigación sobre sesgos, alineación o generación de contenido sensible en entornos controlados.
- Prototipado de chatbots de personaje: su modo de razonamiento variable permite ajustar el nivel de deliberación según la escena, aunque no se documenta tool calling para integraciones complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 2,4 GB en Q4, por lo que la inferencia requiere aproximadamente 3-4 GB de memoria unificada o VRAM, más overhead del runtime MLX.
- GPU recomendadas: hardware Apple Silicon (series M1/M2/M3/M4) con memoria unificada; MLX está optimizado para estos chips.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 8 GB o más de memoria unificada. No es ejecutable directamente en GPU NVIDIA con MLX; requeriría reconvertir a otro formato.
- Opciones de despliegue: `mlx_lm` (librería oficial de MLX), con carga mediante `load()` y generación con `generate()`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OSM-IA-Qwen3.5-4B-...-MLX (este) | 4B | No disponible | MLX Q4 | Apache 2.0 | Conversión MLX sin censura, enfoque creativo |
| DavidAU/Qwen3.5-4B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING | 4B | No disponible | bfloat16 (safetensors) | Apache 2.0 | Modelo base original, sin cuantizar |
| TomerGamerTV/Qwen3.5-4B-...-MLX | 4B | No disponible | MLX Q4 | Apache 2.0 | Conversión MLX previa de la que deriva este repo |
| Qwen3.5-4B (oficial) | 4B | No disponible | safetensors | Apache 2.0 | Modelo base de la familia, con alineación estándar |

## Limitaciones y advertencias

- Al ser un modelo abliterated ("uncensored"), puede generar contenido sensible, ofensivo o inapropiado sin filtros; no es recomendable su despliegue en producción orientada al público general sin moderación adicional.
- Riesgo de alucinación inherente a modelos de 4B parámetros; la eliminación de capas de rechazo puede aumentar la confianza en afirmaciones incorrectas.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La longitud de contexto no está especificada; no debe asumirse una ventana amplia.
- Aunque la licencia es Apache 2.0, el modelo base incorpora modificaciones de terceros (DavidAU) cuyos términos conviene verificar antes de uso comercial.
- El pipeline declarado es image-text-to-text, pero no se documenta la arquitectura de visión ni su calidad; no asumir capacidades multimodales robustas.
- Solo es ejecutable con MLX en Apple Silicon; para otros entornos sería necesario reconvertir los pesos.
- El recuento de parámetros no está verificado; el tamaño de 4B proviene del nombre del modelo.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/OSMIA/OSM-IA-Qwen3.5-4B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING-MLX
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-4B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING
- Conversión MLX previa: https://huggingface.co/TomerGamerTV/Qwen3.5-4B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING-MLX
- Discord del autor: https://discord.gg/hKrYsatX9X
