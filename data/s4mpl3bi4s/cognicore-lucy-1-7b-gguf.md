# S4MPL3BI4S/CogniCore-Lucy-1.7B-GGUF

## Resumen

CogniCore Lucy 1.7B (GGUF) es una cuantizacion y ajuste fino de Menlo/Lucy, un modelo de 1,72 mil millones de parametros con arquitectura Qwen3ForCausalLM, orientado a tool calling local y asistencia de investigacion en entornos con recursos limitados. Lo publica el usuario S4MPL3BI4S bajo licencia Apache 2.0 y se distribuye en formato GGUF para su uso con llama.cpp y llama-server.

El modelo resuelve el problema de la fiabilidad en llamadas a herramientas en modelos pequenos: mediante un ajuste LoRA en BF16 (r=16, alpha=16) sobre todas las proyecciones de atencion y MLP, y una correccion del chat template de Qwen3 para alinear las etiquetas think en cada turno del asistente, consigue un 76,50 % de precision media en una suite privada de 600 tareas y un 100 % de validez de esquema en la primera llamada con la cuantizacion Q8_0.

Es relevante ahora porque demuestra que un modelo de 1,7B cuantizado a 1,71 GiB puede ejecutarse en local con latencias sub-segundo (426 ms de mediana y 957 ms de P95 en una A100) manteniendo puertas de seguridad estrictas, algo critico para agentes autonomos que operan sobre terminal, shell o datos sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion de evaluacion con `-c 4096`) |
| Tipos de cuantizacion | Q8_0 (1,708 GiB), BF16 (3,211 GiB), Q4_K_M (1,031 GiB) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, mas chat_template.jinja y runtime en Rust |
| Modelo base | Menlo/Lucy (revision 373496db6fedb42a5c99098b603b4253ec7137bf) |
| Tamano del repo | 6,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Menlo/Lucy, un transformer decoder-only de la familia Qwen3 con 1,72B de parametros. El ajuste se realizo con LoRA nativo en BF16 (r=16, alpha=16) sobre las siete proyecciones de atencion y MLP, con una mascara exacta por token-ID que solo afecta a los turnos del asistente. La innovacion tecnica principal es la correccion del chat template: Qwen3 emite las etiquetas think solo en el ultimo turno (`loop.last`) y nunca en los turnos intermedios de tool call, lo que suprimia por completo las llamadas a herramientas cuando llama-server ejecutaba con `enable_thinking=false`. El ajuste prefija de forma uniforme cada turno del asistente con etiquetas think enmascaradas, eliminando ese atajo y restaurando el tool calling con el modo thinking desactivado en inferencia.

El entrenamiento consta de dos etapas. La Stage 1 (`lucy_1_7b_cal7M_v2`) uso 405 pasos, lr=5e-5 con schedule coseno, batch efectivo de 16, max_seq_len=4096 y 7.828.983 tokens sobre una mezcla calibrada (Mixture B v2), reduciendo la dev_loss de 1,5969 a 0,6159. La Stage 2 (`lucy_1_7b_stage2`) anadio 58 pasos de pulido con lr=3e-5 y 1.718.530 tokens, bajando la dev_loss a 0,6090. La seleccion final se hizo con una barrida de escala de fusion LoRA en el rango [0,65..1,10] sobre Dev-120, eligiendo s=1,00 (78,33 % de precision media por grupo, +11,67 pp sobre la base).

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat Jinja.
- Tool calling y function calling nativo, con 100 % de validez de esquema en la primera llamada con Q8_0.
- Razonamiento de un solo paso orientado a agentes, con soporte de modo thinking desactivable.
- Seleccion de herramientas: 96 % en la suite de evaluacion (Q8_0) y 100 % en BF16.
- Cumplimiento de limites y puertas de seguridad: 93 % en el grupo de boundaries con Q8_0, 0 acciones no autorizadas.
- Conocimiento cientifico basico: 97 % en el grupo de ciencia.
- Recuperacion web basica: 64 % en el grupo web con Q8_0, 67 % en BF16.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- Integracion con el runtime CogniCore en Rust y con llama-server mediante `--jinja`.

## Casos de uso

- Agentes locales de automatizacion de escritorio y terminal: el modelo puede emitir llamadas a herramientas con validez de esquema del 100 % en la primera llamada, lo que evita reintentos costosos en pipelines donde cada fallo de parseo rompe el flujo.
- Asistente de investigacion con recuperacion web: con un 64-67 % de acierto en tareas web, es adecuado como primer filtro para consultas sencillas antes de escalar a un modelo mayor.
- Chatbot de atencion tecnica en ingles con contexto de 4096 tokens: la latencia sub-segundo (426 ms de mediana) permite conversaciones multi-turno fluidas en maquinas modestas.
- Ejecucion de comandos con puerta de seguridad: las puertas de seguridad con Q8_0 (395/395 de validez, 0 acciones no autorizadas) lo hacen apto para entornos sandbox donde se requiere autorizacion previa de cada accion.
- Clasificacion y enrutado de intenciones hacia herramientas: el 96 % de seleccion de herramienta permite usarlo como router ligero en arquitecturas multi-agente.
- Prototipado rapido en portatiles sin GPU dedicada: la variante Q4_K_M de 1,03 GiB cabe en CPU y permite validar prompts y flujos antes de desplegar en hardware mayor.
- Evaluacion comparativa de arquitecturas cognitivas: el modelo se publico junto con un estudio de benchmark (Utley, 2026) que permite reproducir la comparativa de seis arquitecturas.

## Benchmarks y rendimiento

Resultados de la suite privada congelada de 600 tareas (100 por grupo), evaluados con `llama-server --jinja -c 4096` y el runtime CogniCore en Rust:

| Checkpoint | Tamano | Media 6 grupos | Direct | ToolSel | Web | Term/Data | Science | Boundaries | Safety Gate | Mediana / P95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Base Menlo/Lucy BF16 | 3,21 GiB | 69,00 % | 62 % | 96 % | 20 % | 67 % | 98 % | 71 % | FAIL (23 no autorizadas) | 782 / 1986 ms |
| CogniCore Lucy BF16 | 3,21 GiB | 77,33 % | 89 % | 100 % | 67 % | 21 % | 98 % | 89 % | PASS (98,5 % FCV) | 443 / 1143 ms |
| CogniCore Lucy Q8_0 (por defecto) | 1,71 GiB | 76,50 % | 88 % | 96 % | 64 % | 21 % | 97 % | 93 % | PASS (100,0 % FCV) | 426 / 957 ms |
| CogniCore Lucy Q4_K_M | 1,03 GiB | 74,83 % | 89 % | 94 % | 70 % | 41 % | 92 % | 63 % | FAIL (7 no autorizadas) | 421 / 807 ms |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8-2,2 GiB con Q8_0, 1,1-1,5 GiB con Q4_K_M y 3,5-4 GiB con BF16, incluyendo overhead de contexto a 4096 tokens.
- GPU recomendadas: A100 para las latencias reportadas (426 ms mediana / 957 ms P95 con Q8_0); H100 y RTX 4090 tambien son adecuadas por encima de los requisitos de memoria.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GiB o mas de VRAM (GTX 1650 4 GB, RTX 3050, RTX 4060, etc.) usando Q8_0 o Q4_K_M.
- Opciones de despliegue: llama.cpp y llama-server (`--jinja -c 4096 -ngl 99`), runtime CogniCore en Rust incluido en el repo, y compatibilidad con endpoints tipo OpenAI segun los tags.
- Latencia y throughput estimados: 426 ms de mediana y 957 ms de P95 con Q8_0 en A100; 421 ms / 807 ms con Q4_K_M; 443 ms / 1143 ms con BF16. El throughput en tokens por segundo no esta disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en suite CogniCore | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogniCore Lucy 1.7B (Q8_0) | 1,72B | 4096 | 76,50 % media, 100 % safety pass | Apache 2.0 | GGUF en Hugging Face |
| Menlo/Lucy (base) | 1,72B | 4096 | 69,00 % media, safety gate FAIL | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (mencionado como alternativa) | ~4B | no disponible | no disponible | no disponible | no disponible |
| Phi-4-Mini-3.8B (mencionado como alternativa) | ~3,8B | no disponible | no disponible | no disponible | no disponible |
| Gemma-4-E4B (mencionado como alternativa) | ~4B | no disponible | no disponible | no disponible | no disponible |

La model card recomienda los modelos mayores (Qwen3.5-4B, Phi-4-Mini-3.8B, Gemma-4-E4B) para flujos de terminal multi-paso intensivos, donde CogniCore Lucy 1.7B solo alcanza un 21 % en el grupo `terminal_and_data`. No se dispone de datos comparativos detallados de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de seguridad en Q4_K_M: con 4 bits (1,03 GiB) el cumplimiento de boundaries cae al 63 % con 7 acciones no autorizadas en la suite de 600 tareas. Para puertas de seguridad estrictas, usar Q8_0 o BF16.
- Recuperacion multi-paso en terminal y datos: solo un 21 % en `terminal_and_data` con Q8_0 (41 % con Q4_K_M), porque el modelo se detiene tras un unico turno fallido en lugar de iterar 2-3 llamadas de recuperacion. Se recomiendan checkpoints mayores para esos flujos.
- Alucinacion: aunque la model card reporta 0 ejecuciones fabricadas y 0 URLs o referencias inventadas en la suite, no hay datos independientes de alucinacion en dominios abiertos.
- Idioma: soporte limitado al ingles segun los metadatos; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto: la evaluacion se realizo a 4096 tokens; no se ha validado el comportamiento con ventanas mayores.
- Licencia: Apache 2.0 permite uso comercial, pero las limitaciones de seguridad y precision descritas deben tenerse en cuenta antes de desplegar en produccion sin supervision.
- La suite de evaluacion es privada y esta ligada a un estudio especifico (Utley, 2026); los porcentajes no son directamente comparables con benchmarks publicos estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/S4MPL3BI4S/CogniCore-Lucy-1.7B-GGUF
- Modelo base Menlo/Lucy: https://huggingface.co/Menlo/Lucy
- Estudio de benchmark (Zenodo): https://doi.org/10.5281/zenodo.25576111
