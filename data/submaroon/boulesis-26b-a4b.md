# SubMaroon/Boulesis-26B-A4B

## Resumen

Boulesis-26B-A4B es un modelo de lenguaje de tipo mezcla de expertos (MoE) derivado de la familia Gemma 4, publicado por el usuario SubMaroon en Hugging Face bajo licencia Apache 2.0. No se trata de un entrenamiento desde cero, sino de un merge quirúrgico orientado a roleplay y narrativa interactiva: parte del cuerpo de `coder3101/gemma-4-26B-A4B-it-heretic` (una variante abliterated, es decir, con los mecanismos de rechazo atenuados) y le injerta componentes de atención y de cabeza de lenguaje procedentes de otros fine-tunes de la misma base, `Gryphe/Gemma-4-26B-A4B-StyleTune-V2` y `Gryphe/Pantheon-Reasoning-26B-A4B-1.1`.

El objetivo declarado del autor es conservar la inteligencia y el conocimiento del modelo base mientras se diversifica la prosa, se vuelve más decisivo y se mejora la adherencia al contexto largo (ficha de personaje, lore previo) en lugar de limitarse a reflejar el último turno del usuario. Para ello combina task arithmetic sobre las proyecciones de query y key con una LoRA fusionada sobre value y output, una intervención inspirada en trabajo de interpretabilidad mecanicista sobre el papel de la atención en la reactividad conversacional.

El modelo tiene 26.544.131.376 parámetros totales según los safetensors del repositorio (53,1 GB), con activación de aproximadamente 4B parámetros por token según la nomenclatura A4B. Está pensado para despliegues de rol conversacional en herramientas como SillyTavern o KoboldCPP, con modo de razonamiento activado, y su relevancia actual radica en que ejemplifica una tendencia creciente: merges especializados de bajo coste computacional que compiten en calidad de prosa y coherencia de personaje sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma 4), merge de fine-tunes |
| Parametros totales | 26.544.131.376 |
| Parametros activos | ~4B (denominacion A4B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existen versiones GGUF para KoboldCPP segun el autor |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF referenciado para uso en KoboldCPP |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos de la familia Gemma 4, con 26.544.131.376 parámetros totales y aproximadamente 4B activos por token. Sobre esa base, el autor no entrena el modelo completo, sino que aplica una combinación de técnicas de merging: task arithmetic sobre `q_proj` y `k_proj` (calculado como `base + α·(Pantheon-Reasoning-1.1 − gemma-4-26B-A4B-it)` con α = 0.6) y una LoRA de rango 32 y alpha 64 sobre 55 proyecciones de `v_proj` y `o_proj`, fusionada a escala efectiva 0.26. El `lm_head` se copia íntegramente de StyleTune-V2, y el resto de pesos permanece intacto respecto al cuerpo heretic de `coder3101`.

La motivación técnica es interpretabilista: el autor hipotetiza que la reactividad en roleplay es principalmente un problema de enrutamiento de atención, donde el modelo sobrepondera el último turno del usuario frente a la ficha de personaje y el contexto previo. Las proyecciones Q y K determinan dónde mira el modelo y las V y O qué recupera; separar ambas intervenciones permite modular cada aspecto por separado. Según el propio autor, los resultados fueron mixtos: la inyección de Q/K actuó más como contrapeso a la LoRA (que tendía a degradar el parseo de la ficha de personaje y el formato estricto) que como mejora directa de la profundidad analítica, mientras que el `lm_head` de StyleTune aportó mejoras estilísticas medibles en combinación con el resto. No se documentan datos de entrenamiento adicionales, número de tokens, ni etapas de RLHF o DPO más allá de las heredadas de los modelos base.

## Capacidades

- Generación de texto narrativo y diálogo de personaje con prosa diversificada y tono decisivo.
- Modo de razonamiento (thinking) activable; el autor recomienda explícitamente usarlo para obtener los mejores resultados.
- Adherencia a fichas de personaje y lore extenso, con recuperación orgánica de hechos del contexto en lugar de mimetismo del turno anterior.
- Avance activo de la trama: el modelo tiende a tomar iniciativa narrativa en lugar de reaccionar pasivamente.
- Soporte de plantillas de chat y formato estricto (mencionado como requisito en pruebas del autor).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo está optimizado para sesiones multi-personaje con fichas de personaje complejas, y su intervención sobre atención busca precisamente mantener el lore activo a lo largo de turnos largos.
- Escritura narrativa asistida: útil para generar borradores de ficción interactiva donde se requiere prosa variada y decisiones de trama, no solo descripción pasiva.
- Simulación de personajes para prototipado de videojuegos: permite evaluar diálogos de NPC con personalidad consistente antes de invertir en un fine-tune específico.
- Generación de diálogo para mods y campañas de rol de mesa: el modo thinking y la temperatura recomendada de 1.0 favorecen respuestas creativas y no repetitivas.
- Investigación sobre merging de modelos: sirve como caso de estudio reproducible de task arithmetic sobre proyecciones de atención combinada con LoRA fusionada, con receta documentada en la model card.
- Evaluación de técnicas de abliteration y su impacto en utilidad: al partir de un cuerpo heretic, es útil para medir cuánto conocimiento se conserva tras eliminar mecanismos de rechazo.
- Despliegue local en entornos con recursos moderados: al ser MoE con ~4B activos, es candidato para inferencia en GPU de consumo mediante GGUF y KoboldCPP, según las indicaciones del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni métricas de roleplay cuantificadas; el autor describe los resultados de sus experimentos de merging de forma cualitativa.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 53 GB solo para pesos, más overhead de activaciones y caché KV; requiere GPUs de 80 GB (A100, H100) o multi-GPU.
- Cuantización a 8 bits: en torno a 27-30 GB, viable en una RTX 4090 de 24 GB solo con cuantizaciones más agresivas o descarga parcial a CPU.
- Cuantización a 4 bits (GGUF Q4): estimación de 14-16 GB, cabe en RTX 4090, RTX 3090 y GPUs de 16 GB con margen ajustado.
- El autor referencia explícitamente el uso de versiones GGUF en KoboldCPP, lo que confirma soporte de inferencia en CPU/GPU híbrida.
- Opciones de despliegue: llama.cpp y KoboldCPP confirmados por el autor; vLLM y TGI son compatibles con safetensors de arquitectura Gemma 4, aunque no se documentan en la model card.
- Latencia y throughput: no disponibles. Al ser MoE con ~4B activos, se espera throughput superior al de un denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boulesis-26B-A4B | 26,5B totales / ~4B activos | no disponible | Merge RP sobre Gemma 4 heretic | Apache 2.0 | Hugging Face |
| coder3101/gemma-4-26B-A4B-it-heretic | ~26B / ~4B activos | no disponible | Base abliterated sin ajuste RP | no disponible | Hugging Face |
| Gryphe/Gemma-4-26B-A4B-StyleTune-V2 | ~26B / ~4B activos | no disponible | Fine-tune de estilo y prosa | no disponible | Hugging Face |
| Gryphe/Pantheon-Reasoning-26B-A4B-1.1 | ~26B / ~4B activos | no disponible | Fine-tune orientado a razonamiento | no disponible | Hugging Face |

Los tres modelos comparados son los propios componentes del merge, por lo que la comparación es de linaje más que de categoría alternativa. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en roleplay: su uso para tareas de razonamiento formal, código o matemáticas no está validado y probablemente degrade respecto al base.
- Cuerpo heretic/abliterated: los mecanismos de rechazo están atenuados, lo que implica menor alineación de seguridad y mayor probabilidad de contenido sensible si se solicita.
- Riesgo de alucinación: como todo modelo generativo sin verificación factual, puede inventar hechos, y en roleplay esto se mezcla con la ficción de forma difícil de distinguir.
- Idiomas: solo inglés documentado; el rendimiento en castellano no está evaluado y no debe asumirse.
- Licencia Apache 2.0 declarada, pero los modelos base pueden tener términos adicionales derivados de Gemma; conviene verificar la licencia de Gemma 4 antes de uso comercial.
- Longitud de contexto no documentada: no se puede planificar despliegue con ventanas largas sin verificar empíricamente el límite.
- El autor reconoce que la intervención sobre Q/K no logró las mejoras esperadas en profundidad de análisis de personaje, y que la LoRA tendía a romper el formato estricto; el comportamiento puede ser frágil con plantillas de chat no probadas.
- Requiere configuración específica (temperatura 1.0, top-k 64, top-p 0.95, repetition penalty 1.05-1.1) y ajustes manuales en KoboldCPP y SillyTavern para que el modo thinking funcione correctamente.
- El autor recomienda la versión v2.1 como superior; esta ficha corresponde a la v1, que puede quedar desactualizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SubMaroon/Boulesis-26B-A4B
- Versión v2.1 recomendada por el autor: https://huggingface.co/SubMaroon/Boulesis-v2.1-26B-A4B
- Modelo base heretic: https://huggingface.co/coder3101/gemma-4-26B-A4B-it-heretic
- Modelo base StyleTune-V2: https://huggingface.co/Gryphe/Gemma-4-26B-A4B-StyleTune-V2
- Modelo base Pantheon-Reasoning: https://huggingface.co/Gryphe/Pantheon-Reasoning-26B-A4B-1.1
- Modelo de referencia para task arithmetic: https://huggingface.co/unsloth/gemma-4-26B-A4B-it
- Hilo de Reddit con ajustes recomendados: https://www.reddit.com/r/SillyTavernAI/comments/1w9abpf/comment/p8b064y/
- Donaciones del autor: https://boosty.to/submaroon/donate
