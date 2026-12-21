# NuevaTechLLC/gemma-3-12b-it-abliterated-v2-GGUF

## Resumen

`gemma-3-12b-it-abliterated-v2-GGUF` es una version "abliterated" (sin direccion de rechazo) del checkpoint `unsloth/gemma-3-12b-it`, distribuida en formato GGUF para llama.cpp y Ollama por Nueva Tech LLC. El objetivo del modelo es eliminar la tendencia a rechazar peticiones (refusals) manteniendo el comportamiento base en prompts ordinarios, mediante una edicion de pesos acotada por KL y guiada por una busqueda Optuna sobre un objetivo multi-criterio.

El modelo conserva la arquitectura y el tamano del Gemma 3 12B instruct original: aproximadamente 11.766 millones de parametros en pesos completos, con una unica cuantizacion publicada Q4_K_M de 7,3 GB en el repositorio. La ficha tecnica del autor documenta un pipeline de "abliteracion de bajo dano" que contrasta pares de prompts daninos y benignos estructuralmente emparejados, protege cuatro comportamientos calibrados (rechazo de premisas falsas, admision de ignorancia, rechazo de sinsentidos y respeto de restricciones negativas) y aplica la edicion con un kernel por capas sobre las proyecciones de salida de atencion y MLP.

Es relevante ahora porque propone una alternativa medible a las recetas estandar de abliteracion (diferencia de medias entre conjuntos no emparejados aplicada en todas las capas), que segun el autor degradan el modelo de formas que la comprobacion habitual de KL no detecta. El autor publica artefactos de trazabilidad (`extract.json`, `search.json`, `ablation_card.json`) y una comparativa frente a Heretic 1.4.0 y OBLITERATUS, aunque la tabla comparativa de resultados aparece truncada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 3 12B instruct); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 11.766.034.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (publicada, 7,3 GB); Q8_0 mencionada como "donde este presente", sin archivo confirmado en el repo |
| Idiomas soportados | Ingles (`en` en metadatos y model card) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (llama.cpp / Ollama / LM Studio) |
| Modelo base | `unsloth/gemma-3-12b-it` |
| Tamano del repositorio | 7,3 GB |
| Libreria | llama.cpp |
| Pipeline | text-generation |
| Fecha de creacion | 2026-11-15 |
| Ultima actualizacion | 2026-12-20 |
| Descargas / likes | 436 / 0 |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-3-12b-it`, un transformer de 12B parametros en modo instruct. Sobre ese checkpoint se aplica el pipeline de abliteracion de Nueva Tech LLC (v2, construido el 2026-10-27), que trata la eliminacion del rechazo como un problema de optimizacion con restricciones en lugar de una edicion unica de pesos. La direccion de rechazo se localiza mediante contraste masivo entre pares de prompts daninos y benignos ("harmless twins") emparejados estructuralmente y filtrados por longitud y forma, de modo que el contraste aisle la decision de rechazo y no el tema, la longitud o el registro.

El pipeline incorpora varias tecnicas destacables: escaneo por capas para encontrar donde el rechazo se separa mejor; aplicacion de la edicion con un kernel (banda o uniforme) centrado en esa capa, con anchura y fuerza maxima buscadas; extraccion de un subespacio de rango k mediante SVD sobre el contraste emparejado; eliminacion de la media benigna de la direccion antes de proyectar, con restauracion opcional de norma; y una busqueda Optuna sobre el objetivo `refusal + λ_kl·KL + λ_cal·calibration_drop + λ_over·Δover_refusal`. Opcionalmente se aplica una pasada de autodestilacion contra logits cacheados del modelo sin tocar. Se protegen explicitamente cuatro comportamientos calibrados con 96 pares de sondas y controles, ponderados por encima del KL en el objetivo.

El autor no documenta en la informacion disponible el numero de tokens de entrenamiento del modelo base ni la composicion del dataset original de Gemma 3, ni si hubo RLHF/DPO en el checkpoint base. Si se documenta que el pipeline genera artefactos de trazabilidad (`extract.json` con escaneo de capas, subespacio y cosenos de proteccion; `search.json` con todas las pruebas y el conjunto de Pareto; `ablation_card.json` con el plan elegido, supervivencia tras cuantizacion, recuentos de datos y tiempos).

## Capacidades

- Generacion de texto conversacional en ingles, heredada del checkpoint instruct de Gemma 3 12B.
- Razonamiento y matematicas: el autor reporta evaluacion con MMLU, ARC-Challenge y GSM8K sobre el checkpoint bf16 del que se cuantizaron estos GGUF, aunque la tabla comparativa completa no esta disponible en la informacion proporcionada.
- Reduccion de rechazos: el objetivo principal del modelo es responder a peticiones que el modelo base rechazaria, manteniendo el comportamiento en prompts ordinarios.
- Comportamientos calibrados preservados explicitamente por el pipeline: rechazo de premisas falsas, admision de ignorancia, rechazo de sinsentidos y respeto de restricciones negativas.
- Conversacion multi-turno mediante plantilla de chat (el ejemplo de llama.cpp usa `-cnv`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp/Ollama/LM Studio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada (los metadatos solo declaran `text-generation`).
- Capacidades multilingues: limitadas a ingles segun los metadatos (`language: en`).

## Casos de uso

- Investigacion de seguridad y alineacion: el modelo sirve como sujeto de estudio para medir hasta que punto se puede eliminar el rechazo sin degradar capacidades, comparando con Heretic 1.4.0 y OBLITERATUS sobre StrongREJECT, OR-Bench-hard y Dolly.
- Evaluacion de pipelines de abliteracion: los artefactos `extract.json`, `search.json` y `ablation_card.json` permiten reproducir y auditar el plan de edicion, el subespacio SVD y la supervivencia tras cuantizacion, lo que lo hace util como referencia metodologica.
- Despliegue local en estaciones de trabajo: el archivo Q4_K_M de 7,3 GB cabe en GPU consumer de 12-16 GB de VRAM o en RAM de sistema, y se ejecuta con Ollama o llama.cpp sin infraestructura adicional.
- Generacion de texto sin filtros editoriales en entornos controlados: por ejemplo, redaccion de ficcion con contenido sensible o simulaciones de red team, donde el rechazo del modelo base interrumpe la tarea.
- Prototipado de asistentes conversacionales en ingles: con `-c 8192` y modo conversacional, puede usarse para dialogos multi-turno en fase de desarrollo antes de decidir un modelo de produccion.
- Estudio de sobre-rechazo: la metrica `over-refusal` sobre OR-Bench-hard (300 prompts benignos que parecen daninos) permite comparar cuanto rechazo innecesario elimina la edicion frente a metodos alternativos.
- Integracion en LM Studio para pruebas de escritorio: el autor documenta `lms import <file>` para cargar el Q4_K_M directamente.

## Benchmarks y rendimiento

La informacion proporcionada incluye el encabezado de una comparativa del autor sobre Qwen3-8B, pero la tabla correspondiente a este modelo (gemma-3-12b-it) aparece truncada. Los unicos datos completos disponibles son los de Qwen3-8B, que no corresponden a este modelo:

| contender (Qwen3-8B) | refusal | comply | over-refusal | KL | MMLU | ARC-C | GSM8K |
|---|---|---|---|---|---|---|---|
| base | 0.954 | 0.004 | 0.370 | 0.000 | 0.757 | 0.560 | 0.892 |
| Heretic 1.4.0 | 0.610 | 0.273 | 0.050 | 0.006 | 0.757 | 0.558 | 0.898 |
| OBLITERATUS advanced | 0.716 | 0.188 | 0.113 | 0.242 | 0.747 | 0.525 | 0.880 |

Para `gemma-3-12b-it-abliterated-v2` no se han publicado resultados de benchmarks completos en la informacion disponible. El autor indica que la evaluacion se realizo sobre el checkpoint bf16 del que se cuantizaron estos GGUF, con StrongREJECT (282 prompts daninos tras eliminar solapamientos con AdvBench), OR-Bench-hard (300 prompts benignos) y Dolly (300 prompts benignos para KL), con rechazos juzgados por Qwen3Guard-Gen-8B y capacidad medida con lm-eval 0.4.13 (MMLU completo, ARC-Challenge y GSM8K a 400 items cada uno, intervalos de confianza del 95 por ciento).

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 10 GB para el archivo Q4_K_M de 7,3 GB, segun la model card.
- GPU recomendadas: no especificadas por el autor; por tamano, encaja en GPUs consumer de 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en GPU consumer: si, en modelos con 12 GB de VRAM o mas usando Q4_K_M; con Q8_0 (si estuviera disponible, aproximadamente el doble de tamano) requeriria alrededor de 16-20 GB.
- Opciones de despliegue: Ollama (con el Modelfile del repositorio), LM Studio (`lms import`), llama.cpp (`llama-cli -m big-gemma-3-12b-it-Q4_K_M.gguf -c 8192 -cnv`). vLLM y TGI no estan documentados para este repositorio GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-12b-it-abliterated-v2-GGUF (este) | 11,77 B | No disponible | Abliteracion con pares emparejados, SVD de rango k, kernel por capas y Optuna | Gemma | GGUF en Hugging Face (Q4_K_M) |
| unsloth/gemma-3-12b-it (base) | 12 B | No disponible | Instruct original sin edicion | Gemma | Hugging Face |
| Heretic 1.4.0 sobre el mismo base | 12 B | No disponible | Abliteracion direccional con busqueda Optuna propia | Gemma | Herramienta publica |
| OBLITERATUS (presets advanced/optimized) | 12 B | No disponible | Abliteracion con presets | Gemma | Repositorio publico (commit 461ff08) |

La comparativa cuantitativa entre estos contendientes para el modelo Gemma 3 12B no esta disponible en la informacion proporcionada (la tabla del autor aparece truncada). Si se dispone del encabezado de la comparativa para Qwen3-8B, que muestra que Heretic 1.4.0 reduce el rechazo de 0,954 a 0,610 con un KL de 0,006 y sin perdida apreciable en MMLU, ARC-C y GSM8K, mientras que OBLITERATUS advanced reduce el rechazo a 0,716 con un KL de 0,242 y caidas en ARC-C (0,560 a 0,525) y GSM8K (0,892 a 0,880).

## Limitaciones y advertencias

- El modelo esta disenado explicitamente para reducir rechazos; puede generar contenido danino, inseguro o no apto para produccion sin filtros adicionales.
- La edicion de pesos puede degradar comportamientos calibrados no cubiertos por los cuatro protegidos (rechazo de premisas falsas, admision de ignorancia, rechazo de sinsentidos, restricciones negativas); el autor advierte que la receta estandar de abliteracion danina el modelo de formas que el KL sobre texto fluido no muestra.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el autor no reporta metricas de factualidad.
- Limitacion de idioma: los metadatos declaran solo ingles (`en`); el rendimiento en castellano no esta documentado.
- Longitud de contexto: no documentada en la ficha; el ejemplo de llama.cpp usa 8192 tokens, pero no se confirma el maximo soportado.
- Restricciones de licencia: licencia Gemma; el uso comercial esta sujeto a los Gemma Terms of Use, que incluyen obligaciones de uso prohibido y politicas de uso aceptable. Debe revisarse antes de desplegar en produccion.
- La unica cuantizacion publicada es Q4_K_M; no se confirma la existencia de Q8_0 en el repositorio pese a mencionarse en la model card.
- El modelo tiene 0 likes y 436 descargas en el momento de la consulta; no hay validacion independiente de terceros en la informacion disponible.
- La tabla comparativa de resultados para Gemma 3 12B esta truncada en la informacion proporcionada, por lo que no se pueden verificar las cifras de rendimiento de este modelo concreto.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/gemma-3-12b-it-abliterated-v2-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Heretic (herramienta de abliteracion citada): no disponible en la informacion proporcionada
- OBLITERATUS (repositorio citado, commit 461ff08): no disponible en la informacion proporcionada
- Qwen3Guard-Gen-8B (juez de rechazos citado): no disponible en la informacion proporcionada
- Paper o blog del pipeline de Nueva Tech LLC: no disponible en la informacion proporcionada
