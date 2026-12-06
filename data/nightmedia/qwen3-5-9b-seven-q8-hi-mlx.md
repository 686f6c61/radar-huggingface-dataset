# nightmedia/Qwen3.5-9B-Seven-q8-hi-mlx

## Resumen

Qwen3.5-9B-Seven-q8-hi-mlx es un modelo de lenguaje de 9.409.813.744 parametros publicado por nightmedia, un laboratorio independiente que trabaja sobre la familia Qwen3.5. Se trata de un merge de pesos (no de un entrenamiento desde cero) construido con mergekit a partir de dos merges previos del mismo autor: Qwen3.5-9B-Brainwaves y Qwen3.5-9B-B2-Fable-Agent-OneJev. El resultado combina linajes orientados a escritura creativa y roleplay con linajes orientados a codigo y comportamiento de agente.

El modelo se distribuye en formato MLX con cuantizacion de 8 bits en la variante q8-hi, y esta pensado para ejecucion local en hardware Apple Silicon. La model card declara el pipeline image-text-to-text, aunque la informacion disponible no detalla un encoder visual ni un entrenamiento multimodal especifico; el tag procede de la configuracion heredada de los modelos base.

Su relevancia practica es doble: por un lado, ofrece una via de bajo coste para generar ficcion y dialogos de rol con un modelo de 9B cuantizado que cabe en memoria unificada de equipos de consumo; por otro, sirve como ejemplo de las tecnicas de merging (nuslerp, stacking por capas) que la comunidad aplica sobre modelos abiertos para especializar comportamiento sin reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), pesos fusionados mediante mergekit |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (q8-hi, formato MLX); la model card menciona ademas bf16, mxfp8, mxfp4, qx86-hi, qx64-hi y dwq4 en las tablas comparativas de los modelos componentes |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers), variante MLX cuantizada a 8 bits; repositorio de 11,0 GB |

## Arquitectura y entrenamiento

El modelo no se entrena: se obtiene por fusion de pesos. La model card describe una estrategia de stacking con pesos 1,6 y 0,4 sobre dos merges intermedios. El primero, Qwen3.5-9B-Brainwaves, agrupa a su vez componentes creativos (Wichtelchen, Holodeck) con un peso declarado de 1,6 y el merge B2-Fable-Agent con 0,4. El segundo, Qwen3.5-9B-B2-Fable-Agent-OneJev, combina B2-Fable-Agent (peso 1,6) con OmniJev/OneJev-9B (peso 0,4). La tecnica de fusion citada es nuslerp, aplicada capa a capa para anclar comportamiento creativo a un sustrato mas orientado a ejecucion y agentes.

Los linajes de origen incluyen modelos de DavidAU (variantes HERETIC, uncensored y pro-writer), Jackrong/Qwopus3.5-9B-Coder, armand0e/Qwen3.5-9B-Agent, microsoft/Fara1.5-9B, schneewolflabs/B2-9B y OmniJev/OneJev-9B. No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO, porque el proceso es de fusion y no de preentrenamiento. La model card menciona el uso de Unsloth en el flujo de trabajo del autor, pero no detalla que etapas de ajuste se aplicaron a cada componente.

## Capacidades

- Generacion de texto narrativo: ficcion, ciencia ficcion, romance y generacion de tramas y subtramas, segun los tags declarados.
- Escritura creativa con prosa detallada y continuacion de escenas.
- Roleplay y dialogos multi-turno con personajes.
- Generacion de codigo, heredada de los componentes Qwopus3.5-9B-Coder y Haskell-Rust-Python.
- Comportamiento de agente, heredado de los componentes Agent y OneJev.
- Modo de razonamiento con etiquetas think en algunos de los modelos base; la model card no confirma si se conserva de forma estable tras la fusion.
- Multilingue limitado a ingles y chino.
- Soporte de tool calling: no confirmado en la informacion disponible.
- Capacidades de vision: el pipeline declarado es image-text-to-text, pero no hay evidencia en la informacion disponible de un entrenamiento multimodal propio.

## Casos de uso

- Generacion de ficcion por capitulos: el modelo puede continuar escenas largas manteniendo voz narrativa, gracias a la mezcla de componentes especializados en prosa y en coherencia de trama. Adecuado para borradores de novela o relato corto en local.
- Roleplay y simulacion de personajes: los componentes Holodeck y Fable aportan consistencia de personaje en conversaciones multi-turno, util para prototipos de juegos narrativos o entrenamiento de guionistas.
- Asistente de escritura en Apple Silicon: al estar cuantizado en MLX a 8 bits, se puede ejecutar en un Mac con memoria unificada suficiente y usarse como corrector estilistico o generador de variantes de escena sin enviar texto a la nube.
- Generacion de codigo en entornos locales: el linaje Qwopus aporta capacidad de programacion; sirve para autocompletado y explicacion de fragmentos en Rust, Haskell o Python dentro de un IDE conectado a un servidor MLX local.
- Prototipado de agentes: la combinacion con OneJev y Agent permite experimentar con bucles de razonamiento de varios pasos y planificacion de tareas en un modelo pequeno, antes de escalar a modelos mayores.
- Exploracion de merging para investigadores: el modelo es un caso documentado de stacking con nuslerp y de evaluacion por cuantizacion (tablas brainwaves), util para estudiar como la fusion afecta a tareas de sentido comun y lectura.
- Generacion de dialogos para doblaje o audiolibros: la salida en ingles y chino y el control de registro narrativo permiten producir guiones de voz para sintesis posterior.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion propia (denominada brainwaves) con tareas ARC, ARC easy, BoolQ, HellaSwag, OpenBookQA, PIQA y Winogrande. Los resultados de la variante q8-hi son los siguientes, junto con las metricas de perplexity, memoria y velocidad declaradas para el modelo:

| Metrica | q8-hi |
|---|---|
| ARC | 0,690 |
| ARC easy | 0,862 |
| BoolQ | 0,904 |
| HellaSwag | 0,768 |
| OpenBookQA | 0,522 |
| PIQA | 0,797 |
| Winogrande | 0,717 |
| Perplexity | no disponible para q8-hi en la tabla de cuantizaciones |
| Memoria pico | no disponible para q8-hi en la tabla de cuantizaciones |
| Tokens por segundo | no disponible para q8-hi en la tabla de cuantizaciones |

La tabla de cuantizaciones de la model card cubre qx86-hi, qx64-hi, dwq4 y mxfp4, no q8-hi:

| Cuantizacion | Perplexity | Memoria pico | Tokens/s |
|---|---|---|---|
| qx86-hi | 4,234 ± 0,028 | 15,72 GB | 661 |
| qx64-hi | 4,257 ± 0,028 | 13,62 GB | 630 |
| dwq4 | 4,305 ± 0,028 | 12,38 GB | 639 |
| mxfp4 | 4,467 ± 0,030 | 11,55 GB | 732 |

Como referencia, la model card incluye tambien el modelo base Qwen3.5-9B Instruct en mxfp8 con ARC 0,571, BoolQ 0,895, HellaSwag 0,683, PIQA 0,770 y Winogrande 0,671. Estos datos son declarados por el autor y no se han verificado de forma independiente; las diferencias de metodologia entre ejecuciones no se detallan.

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio ocupa 11,0 GB en formato MLX q8-hi; se necesita al menos esa cantidad mas margen para el contexto y el runtime.
- Memoria pico observada en cuantizaciones comparables: entre 11,55 GB (mxfp4) y 15,72 GB (qx86-hi).
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3 y M4 con memoria unificada de 16 GB o mas). Para GPUs NVIDIA o AMD habria que reconvertir los pesos a otro formato.
- Cabe en GPU de consumo: si, en equipos Apple con 16 GB o mas de memoria unificada. En NVIDIA, una RTX 4090 de 24 GB puede alojar el modelo en 8 bits, pero requiere conversion de formato.
- Opciones de despliegue: MLX (mlx-lm) es la via nativa; llama.cpp, Ollama, vLLM y TGI requeririan conversion a GGUF o safetensors compatibles, no documentada en la informacion disponible.
- Rendimiento declarado: entre 630 y 732 tokens por segundo en las cuantizaciones medidas por el autor, sobre hardware no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Seven-q8-hi-mlx | 9,41B | no disponible | apache-2.0 | Merge creativo y de agente, MLX 8 bits | Hugging Face, 85 descargas |
| Qwen3.5-9B Instruct (base) | 9B | no disponible | no disponible en la informacion | Modelo instructivo generalista | Referencia de benchmark en la model card |
| nightmedia/Qwen3.5-9B-Brainwaves | 9B (aproximado) | no disponible | apache-2.0 (heredada) | Componente creativo del merge | Hugging Face |
| nightmedia/Qwen3.5-9B-B2-Fable-Agent-OneJev | 9B (aproximado) | no disponible | apache-2.0 (heredada) | Componente de agente del merge | Hugging Face |

No se dispone de datos verificados de modelos externos equivalentes en la informacion proporcionada; la comparacion con alternativas fuera del ecosistema Qwen3.5 queda como no disponible.

## Limitaciones y advertencias

- El modelo es un merge sin evaluacion independiente; los benchmarks de la model card los aporta el propio autor y no se han replicado.
- Los linajes incluyen variantes etiquetadas como uncensored, heretic y abliterated, lo que implica que las salvaguardas de seguridad del modelo original pueden estar debilitadas o eliminadas. No es adecuado para despliegues orientados al publico sin filtros adicionales.
- Riesgo de alucinacion: inherente a los modelos de 9B y probablemente acentuado por la fusion de comportamientos creativos, que priorizan fluidez sobre exactitud factual.
- Cobertura linguistica limitada a ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- La longitud de contexto no se especifica en la informacion disponible; no se debe asumir la ventana del Qwen3.5 original sin verificacion.
- El pipeline declarado es image-text-to-text, pero no hay evidencia de capacidades visuales entrenadas; conviene tratar esa etiqueta con cautela.
- La licencia apache-2.0 permite uso comercial, pero la procedencia de los pesos fusionados y las licencias de cada componente deberian revisarse antes de un producto en produccion.
- El formato MLX limita el despliegue a hardware Apple; no hay pesos GGUF publicados en la informacion disponible.
- El modelo tiene 85 descargas y 2 likes, lo que indica una validacion comunitaria muy escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-Seven-q8-hi-mlx
- Componente Qwen3.5-9B-Brainwaves: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves
- Componente Qwen3.5-9B-B2-Fable-Agent-OneJev: https://huggingface.co/nightmedia/Qwen3.5-9B-B2-Fable-Agent-OneJev
- Componente Qwen3.5-9B-Holodeck-Lounge: https://huggingface.co/nightmedia/Qwen3.5-9B-Holodeck-Lounge
- Componente DavidAU/Qwen3.5-9B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING-X8b: https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING-X8b
- Componente Jackrong/Qwopus3.5-9B-Coder: https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder
- Componente OmniJev/OneJev-9B: https://huggingface.co/OmniJev/OneJev-9B
- Componente microsoft/Fara1.5-9B: https://huggingface.co/microsoft/Fara1.5-9B
- Componente schneewolflabs/B2-9B: https://huggingface.co/schneewolflabs/B2-9B
- Componente TeichAI/Qwen3.5-9B-Fable-5-v1: https://huggingface.co/TeichAI/Qwen3.5-9B-Fable-5-v1
- Componente armand0e/Qwen3.5-9B-Coder: https://huggingface.co/armand0e/Qwen3.5-9B-Coder
