# sergolsub/mlx-d3-flash-9B-4bit

## Resumen

`sergolsub/mlx-d3-flash-9B-4bit` es una conversión cuantizada a 4 bits en formato MLX del modelo `vllm-sr/d3-flash`, orientada a inferencia en Apple Silicon mediante la librería `mlx_lm`. No se trata de un modelo nuevo ni de un fine-tuning: es una derivación de pesos que mantiene la arquitectura original y la licencia Apache 2.0 del repositorio upstream. El autor (sergolsub) publica además una versión de 8 bits y conserva trazabilidad completa mediante checksums SHA-256 de todos los ficheros.

El modelo no es un generador de texto conversacional al uso, sino un modelo de decisión: expone una interfaz `decide()` que recibe un texto y un conjunto de tareas tipadas (`noul`, `choice`, `score`) con instrucciones y criterios, y devuelve una decisión estructurada. Esto lo sitúa en la categoría de modelos para enrutamiento, clasificación y triaje automatizado, no para generación libre. La model card incluye un conjunto de evaluación propio con métricas de precisión, perplejidad y divergencia KL frente a los pesos bf16 originales.

Con 8.392.695.024 parámetros totales (aproximadamente 8,4 mil millones), el repositorio ocupa 5,38 GB en disco y requiere 6,01 GB de memoria residente máxima en una Mac mini M4 Pro de 48 GB. La latencia mediana por decisión es de 604 ms, con un rendimiento sostenido de 2,45 decisiones cortas por segundo. Es relevante ahora porque demuestra que un modelo de decisión de ~9B puede ejecutarse localmente en hardware de consumo Apple con una pérdida de calidad medible y acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de `vllm-sr/d3-flash`; incluye cabezas de decisión y joint-head según `decision_config.json` y `joint_config.json`) |
| Parametros totales | 8.392.695.024 (~8,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín (MLX), derivada de la conversión 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de `vllm-sr/d3-flash`) |
| Formato de pesos | safetensors en layout MLX (3 shards) + `readout.safetensors` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de la etiqueta `qwen3_5` y la presencia de un modo de decisión con cabezas específicas (`d3_mlx.py`, `decision_config.json`, `joint_config.json`). El proceso de conversión es puramente de cuantización: se parte de la conversión 8-bit del autor, se desquantiza y se requantiza a 4 bits afín con el mismo tamaño de grupo, sin reentrenamiento ni cambios arquitectónicos. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo original.

La innovación técnica destacable es el propio pipeline de evaluación de la cuantización: el autor mide la divergencia KL por fila entre las distribuciones de probabilidad de decisión del modelo original (bf16) y las versiones cuantizadas, sobre 100 filas de evaluación. Para el salto original → 4-bit, la KL media es 2,14e-02 nats (p95 9,09e-02, máximo 1,75e-01). El salto 8-bit → 4-bit concentra prácticamente toda esa pérdida (2,13e-02), lo que indica que la cuantización a 8 bits es casi transparente y la de 4 bits introduce la degradación relevante.

## Capacidades

- Toma de decisiones estructuradas mediante la API `decide(texto, tareas)`, con tres tipos de tarea: `noul` (sí/no o binaria), `choice` (selección entre criterios etiquetados) y `score` (puntuación sobre una escala de criterios ordenados).
- Enrutamiento y triaje: asignación de tickets o incidencias a equipos según criterios definidos en la llamada.
- Clasificación binaria con instrucciones en lenguaje natural (por ejemplo, detección de intención de reembolso).
- Puntuación de severidad o impacto sobre escalas arbitrarias definidas por el usuario.
- Soporte de múltiples tareas por llamada, cada una como objeto independiente dentro del diccionario de tareas.
- Inferencia local en Apple Silicon mediante MLX, con carga en 3,41 s y 6,01 GB de memoria residente máxima.
- No se documentan capacidades de generación libre de texto, tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Triaje de tickets de soporte: usar la tarea `choice` para enrutar cada incidencia al equipo adecuado (billing, shipping, etc.) según criterios definidos en la llamada; la latencia de 604 ms por decisión permite procesar colas de tickets en local sin depender de API externa.
- Detección de intención de reembolso: la tarea `noul` con instrucciones como "¿el cliente quiere un reembolso?" permite clasificar mensajes entrantes antes de pasarlos a un agente humano o a un flujo automatizado.
- Priorización de incidencias técnicas: la tarea `score` sobre una escala como `["cosmetic", "annoying", "blocks"]` asigna severidad a errores de sistema, útil para ordenar colas de trabajo de soporte de plataforma.
- Enrutamiento en pipelines de CI/CD: clasificar fallos de build o despliegue por categoría (cuota de disco, error de red, fallo de test) para dirigirlos al equipo o runbook correspondiente.
- Clasificación de correos o formularios en local: al ejecutarse en Apple Silicon sin conexión, encaja en flujos con requisitos de privacidad donde el texto del usuario no debe salir del dispositivo.
- Moderación o etiquetado por criterios: la tarea `choice` con criterios personalizados permite etiquetar contenido según taxonomías definidas por el equipo, con la ventaja de que la escala y las etiquetas se declaran en cada llamada sin reentrenar.
- Evaluación de calidad de cuantización en producción: el propio modelo sirve como caso de estudio para medir el impacto de 4 bits frente a bf16 en una tarea de decisión real, con métricas reproducibles (KL, PPL, accuracy).

## Benchmarks y rendimiento

Datos medidos por el autor en Mac mini M4 Pro 48 GB, MLX 4-bit, sobre su conjunto de evaluación propio (100 filas):

| Version | Accuracy | noul | choice | score | PPL | KL vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (bf16) | 90,0% | 92,5% | 88,0% | 88,0% | 1,850 | referencia | 16,79 GB | 634 ms |
| 8-bit | 90,0% | 92,5% | 88,0% | 88,0% | 1,843 | 2,96e-04 | 9,35 GB | 646 ms |
| 4-bit | 86,7% | 85,0% | 88,0% | 88,0% | 1,899 | 2,14e-02 | 5,38 GB | 604 ms |

Divergencia KL por fila (nats) frente al original bf16:

| Par | Filas | Media | p95 | Max |
|---|---|---|---|---|
| original → 8-bit | 100 | 2,96e-04 | 1,09e-03 | 3,24e-03 |
| 8-bit → 4-bit | 100 | 2,13e-02 | 9,08e-02 | 1,78e-01 |
| original → 4-bit | 100 | 2,14e-02 | 9,09e-02 | 1,75e-01 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 6,01 GB de memoria residente máxima medida en inferencia; 5,38 GB en disco.
- Hardware de referencia: Mac mini M4 Pro con 48 GB de memoria unificada; carga en 3,41 s.
- Cabe en GPU de consumo Apple Silicon con al menos 8 GB de memoria unificada, aunque no se han publicado medidas en configuraciones inferiores a la de referencia.
- Despliegue: librería `mlx` / `mlx_lm` en macOS; el repositorio incluye el loader `d3_mlx.py` y los ficheros de configuración de decisión. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el formato MLX es específico de Apple Silicon).
- Latencia: 604 ms mediana por decisión; throughput sostenido de 2,45 decisiones cortas por segundo.
- No se dispone de datos de rendimiento en GPUs NVIDIA (A100, H100, RTX 4090) porque el formato MLX no está pensado para CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sergolsub/mlx-d3-flash-9B-4bit | ~8,4B | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face, 121 descargas |
| sergolsub/d3-flash-9B-MLX-8bit | ~8,4B | no disponible | MLX 8-bit | Apache 2.0 | Hugging Face |
| vllm-sr/d3-flash (original) | ~8,4B | no disponible | bf16 | Apache 2.0 | Hugging Face (upstream) |

La comparación relevante es interna a la familia: el 4-bit reduce el tamaño en disco un 68% respecto al bf16 (5,38 GB frente a 16,79 GB) y mejora ligeramente la latencia (604 ms frente a 634 ms), a costa de 3,3 puntos de accuracy y 7,5 puntos en la métrica `noul`. La versión 8-bit es prácticamente indistinguible del original en calidad (KL 2,96e-04) pero ocupa un 74% más de disco. No se dispone de información sobre modelos comparables de otros autores para esta tarea específica de decisión estructurada.

## Limitaciones y advertencias

- La cuantización a 4 bits degrada la precisión de 90,0% a 86,7% y la métrica `noul` de 92,5% a 85,0%; para aplicaciones sensibles a falsos negativos en clasificación binaria, la versión 8-bit o el bf16 original son preferibles.
- La divergencia KL media de 2,14e-02 nats con máximo de 1,75e-01 indica que algunas filas individuales pueden cambiar de decisión respecto al original; no es una cuantización transparente.
- No hay información publicada sobre sesgos, idiomas soportados ni comportamiento multilingüe; la evaluación del autor es sobre un conjunto propio no descrito en detalle.
- No se documentan resultados en benchmarks estándar, por lo que la comparación con otros modelos de la misma categoría no es posible con datos públicos.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA ni a servidores x86 sin reconversión.
- Aunque la licencia es Apache 2.0, la model card indica que prevalece la licencia del repositorio upstream en caso de conflicto; conviene verificar los términos de `vllm-sr/d3-flash` antes de uso comercial.
- El modelo está diseñado para decisión estructurada, no para generación de texto libre; usarlo fuera de la API `decide()` no está documentado ni validado.
- El conjunto de evaluación es de 100 filas, tamaño reducido para extraer conclusiones robustas sobre el impacto de la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/mlx-d3-flash-9B-4bit
- Modelo base upstream: https://huggingface.co/vllm-sr/d3-flash
- Versión 8-bit del mismo autor: https://huggingface.co/sergolsub/d3-flash-9B-MLX-8bit
