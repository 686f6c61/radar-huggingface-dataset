# YashDT/qwen2.5-3b-toolrl-grpo-filtered-seed0

## Resumen

El modelo `YashDT/qwen2.5-3b-toolrl-grpo-filtered-seed0` es un adaptador LoRA sobre `Qwen/Qwen2.5-3B-Instruct` (revision `aa8e725`) entrenado especificamente para tool calling y function calling mediante aprendizaje por refuerzo con el algoritmo GRPO. Lo desarrolla YashDT (Yash D. Thapliyal, Universidad de California en Berkeley) como parte de un estudio comparativo entre SFT y GRPO para la tarea de invocacion de herramientas, y forma parte de la familia de experimentos publicados en el repositorio `ministral-toolrl`.

El adaptador se entrena sobre la mezcla de datos de ToolRL (ToolACE, xLAM y Hammer, con 3.276 filas) y emplea una recompensa de tipo `fine_grained` que combina formato y correccion al estilo ToolRL. El resultado es un adaptador de bajo rango (rank 32, alpha 64) que modifica las proyecciones de atencion y MLP del modelo base de 3.000 millones de parametros, manteniendo el formato nativo de llamada a herramientas de Qwen: etiquetas `tool_call` con contenido JSON.

Su relevancia radica en que demuestra que el RL con GRPO sobre un modelo pequeno de 3B puede alcanzar resultados competitivos en benchmarks de tool calling (77,84 % en BFCL v4 single-turn pooled), lo que lo convierte en un caso de estudio util para quienes investigan el ajuste fino de modelos compactos para agentes. La licencia es de investigacion no comercial (Qwen Research License), lo que restringe su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 3.000 millones (modelo base) + adaptador LoRA (rank 32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-3B-Instruct; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors BF16; el modelo base admite las cuantizaciones habituales de Qwen2.5, no documentadas aqui) |
| Idiomas soportados | no disponible (heredados del modelo base; no especificados en la model card) |
| Licencia | qwen-research (Qwen Research License Agreement, uso limitado a investigacion y evaluacion no comercial) |
| Formato de pesos | safetensors (adaptador LoRA via PEFT); modelo base en safetensors |
| Tamano del repositorio | 0,3 GB |
| Libreria | peft |
| Modelo base | Qwen/Qwen2.5-3B-Instruct (revision aa8e725) |
| Fecha de creacion | 2026-11-26 |
| Fecha de actualizacion | 2026-12-01 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only Qwen2.5 de 3.000 millones de parametros. La intervencion LoRA tiene rango 32, alpha 64, dropout 0,05 y se aplica a las proyecciones de atencion y MLP, en precision BF16. El entrenamiento se realizo con TRL y el algoritmo GRPO (Group Relative Policy Optimization), un metodo de RL sin modelo critico que estima la ventaja relativa dentro de grupos de respuestas muestreadas.

El regimen de entrenamiento consta de 195 pasos sobre 780 prompts o filas de entrenamiento, derivadas de la mezcla de ToolRL (ToolACE, xLAM y Hammer; 3.276 filas en total, de las que se filtran prompts). La funcion de recompensa es `fine_grained`, que combina la correccion del formato de llamada a herramienta con la correccion del contenido (estilo ToolRL). Se trata de una unica semilla (seed 0) del brazo `qwen_grpo_filtered`, dentro de una comparativa mas amplia SFT vs. GRPO. No se documentan innovaciones arquitectonicas adicionales mas alla del propio ajuste LoRA y el esquema de recompensa.

## Capacidades

- Generacion de llamadas a herramientas (tool calling) y funciones (function calling) en el formato nativo de Qwen: etiquetas `tool_call` con JSON en su interior.
- Razonamiento de un solo turno orientado a la seleccion de herramienta y a la construccion de argumentos correctos.
- Formato de salida estructurado y verificable, entrenado explicitamente con recompensa de formato.
- Capacidades generales de generacion de texto, razonamiento, codigo y matematicas heredadas del modelo base Qwen2.5-3B-Instruct.
- Soporte multilingue heredado del modelo base (no documentado de forma especifica en la model card).
- No se documenta soporte de vision, audio, modo thinking explicito ni razonamiento multi-paso autonomo mas alla de la llamada a herramienta.

## Casos de uso

- Evaluacion comparativa de metodos de ajuste: el adaptador sirve como brazo GRPO en estudios que comparan SFT frente a RL para tool calling, con curvas de entrenamiento y resultados publicados en W&B y en el repositorio del autor.
- Investigacion sobre recompensas de formato y correccion: util para reproducir y analizar el efecto de la recompensa `fine_grained` de ToolRL en modelos de 3B.
- Prototipado de agentes de llamada a herramientas en entornos de laboratorio: el modelo puede integrarse en pipelines de evaluacion de function calling (BFCL, API-Bank) para medir la calidad de las invocaciones generadas.
- Generacion de trazas de llamadas a API para conjuntos de datos sinteticos: dado su entrenamiento en formato estructurado, puede emplearse para producir ejemplos de invocacion que luego se filtran y revisan manualmente.
- Base para experimentos de destilacion o comparacion de semillas: al ser un unico seed de un brazo concreto, es adecuado para estudiar la varianza entre ejecuciones y la estabilidad del RL en modelos pequenos.
- Docencia y formacion en RLHF/RL: el codigo, las curvas y los ficheros de evaluacion publicados permiten usar el adaptador como ejemplo practico de GRPO con TRL y PEFT.

## Benchmarks y rendimiento

Resultados de la unica ejecucion de entrenamiento reportada por el autor (decodificacion greedy, exactitud en porcentaje):

| Benchmark | Resultado (%) |
|---|---|
| Validacion local, exact match (363 items) | 73,83 |
| API-Bank, estricto (597 items) | 64,66 |
| API-Bank, valores normalizados | 71,36 |
| BFCL v4 single-turn, pooled (3.641 items) | 77,84 |
| BFCL Non-Live AST | 80,67 |
| BFCL Live | 70,17 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible; los datos anteriores corresponden a esta unica ejecucion y semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en BF16 requiere aproximadamente 6-7 GB de VRAM; en cuantizacion de 8 bits, en torno a 4 GB; en 4 bits, en torno a 2,5-3 GB. El adaptador LoRA anade una cantidad marginal (0,3 GB en disco).
- GPU recomendadas: A100, H100 o L40S para evaluacion a gran escala con BF16; RTX 4090, RTX 3090 o RTX A6000 para desarrollo e inferencia local.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en BF16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers + peft (carga del adaptador sobre el modelo base), vLLM y TGI con soporte de adaptadores LoRA, llama.cpp y Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-3B + LoRA GRPO) | 3B + LoRA | no disponible | Tool calling via RL (GRPO) | qwen-research (no comercial) | Hugging Face, 18 descargas |
| Qwen2.5-3B-Instruct (base) | 3B | no disponible en esta ficha | Instruccion general, tool calling nativo | qwen-research | Hugging Face, ampliamente usado |
| Adaptadores SFT del mismo estudio | 3B + LoRA | no disponible | Tool calling via SFT | qwen-research | Repositorio del autor (no listados aqui) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Licencia de investigacion no comercial: la Qwen Research License Agreement limita el uso a investigacion y evaluacion, e impide el uso comercial del adaptador y del modelo base.
- Entrenado con una unica semilla (seed 0): los resultados pueden no ser representativos de la varianza del metodo; el propio autor advierte que las cifras provienen de una sola ejecucion.
- Especializado en tool calling de un solo turno: no se documenta razonamiento multi-paso ni planificacion autonoma de agentes.
- Riesgo de alucinacion en argumentos y nombres de herramientas, especialmente fuera de la distribucion de los datos de entrenamiento (ToolACE, xLAM, Hammer).
- Idiomas y longitud de contexto no documentados en la model card; deben verificarse contra el modelo base antes de su uso.
- Requiere cargar el modelo base por separado y aplicar el adaptador con PEFT; no es un modelo autonomo listo para servir sin pasos adicionales.
- Sin datos publicados de latencia, throughput ni consumo de memoria en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YashDT/qwen2.5-3b-toolrl-grpo-filtered-seed0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Codigo, resultados e informe: https://github.com/YashDThapliyal/ministral-toolrl
- Articulo del autor: https://yashdthapliyal.com/blog/ministral-toolrl.html
- Curvas de entrenamiento (W&B): https://forge.coreweave.com/wandb/yashdt4321-university-of-california-berkeley/ministral-toolrl/reports/ministral-toolrl-SFT-vs-GRPO-for-tool-calling--VmlldzoxODM5MzkxNw?accessToken=pcw8jn2j1f4c2nd5ffa76tvnj0po14gkdcg1vvmyq0p23yjtag0rncgs3848l7me
