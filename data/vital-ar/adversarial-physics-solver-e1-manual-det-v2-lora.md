# vital-ar/adversarial-physics-solver-e1-manual-det-v2-lora

## Resumen

El modelo `vital-ar/adversarial-physics-solver-e1-manual-det-v2-lora` es un adaptador LoRA entrenado sobre el modelo base `CohereLabs/tiny-aya-global` (3.35B parametros en FP16) para resolver problemas de fisica universitaria en un unico turno. Lo desarrolla el usuario `vital-ar` como parte del proyecto Adversarial Physics Solver-Verifier, concretamente en la pista 1 (Track 1: Data-Scarce University Physics), y su funcion es servir como linea base "cruda" dentro de una escalera de ablacion (E1 a E4b) que aislа el efecto del entrenamiento con datos puramente extraidos de libros de texto frente a otras variantes con curacion o sintesis adicional.

El adaptador se entrena estrictamente sobre ejercicios extraidos del Crowell Open Textbooks y semillas de entrenamiento de `YimengChen/PhysGym`, filtrados unicamente mediante reglas deterministas en Python, sin juicio por LLM (CuratorKIT) ni aumentacion sintetica. El conjunto de entrenamiento final contiene 907 ejemplos repartidos en seis dominios de fisica (mecanica, electromagnetismo, fisica moderna, optica, relatividad y termodinamica).

Su relevancia actual es metodologica mas que de rendimiento: los resultados publicados en la propia model card muestran una precision del 0.00% en los splits de validacion y test limpios, con una alta proporcion de respuestas degeneradas (52-53%) y de sentinelas (43-47%). El modelo es util como referencia negativa o baseline en experimentos de ablacion, no como solucion practica de resolucion de problemas de fisica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only `CohereLabs/tiny-aya-global` |
| Parametros totales | 3.35B (modelo base en FP16); el adaptador LoRA ocupa 0.1 GB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales, no confirmadas aqui) |
| Idiomas soportados | en (segun model card; el modelo base tiny-aya es multilingue, pero el adaptador solo declara ingles) |
| Licencia | cc-by-nc-4.0 (no comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre el modelo `CohereLabs/tiny-aya-global`, un transformer decoder-only de 3.35B parametros. El entrenamiento se realizo con `AlignTune` (`aligntune==0.1.32`) mediante SFT, con `completion_only_loss=true`, learning rate 1.0e-4, entre 4 y 5 epocas, 228 pasos, semilla 42 y perdida final de entrenamiento de 1.6028; el checkpoint seleccionado fue `checkpoint-57`. La version v2 rebajo el learning rate respecto a la v1, amplio los splits held-out a 60 problemas y normalizo el pipeline E1.

Los datos de entrenamiento (907 ejemplos) provienen de dos fuentes: 892 ejemplos de Crowell Open Textbooks (licencia CC BY-SA 4.0) y 15 semillas de `YimengChen/PhysGym` (CC0-1.0). La distribucion por dominios es: mecanica 529, electromagnetismo 182, fisica moderna 83, optica 48, relatividad 40 y termodinamica 25. El filtrado se hizo exclusivamente con reglas deterministas en Python, con un criterio de separacion estricta (< 0.80 de similitud coseno MiniLM) frente a los splits limpios held-out. La generacion y filtrado de datos uso `aya-expanse-8b`, mientras que el entrenamiento y la recoleccion de fallos usaron `tiny-aya-global`.

## Capacidades

- Generacion de texto en un unico turno orientada a la resolucion paso a paso de problemas de fisica universitaria.
- Formato de salida estructurado: hasta 10 pasos logicos, ecuaciones gobernantes, sustituciones algebraicas, unidades SI y respuesta final prefijada con `ANSWER:`.
- Cobertura tematica declarada: mecanica, electromagnetismo, fisica moderna, optica, relatividad y termodinamica.
- Entrenamiento con `completion_only_loss`, lo que en teoria favorece la generacion de la respuesta sin modelar el prompt.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles segun la model card, aunque el modelo base tiny-aya sea multilingue.

## Casos de uso

- Linea base en experimentos de ablacion: sirve como referencia E1 para medir la ganancia de variantes posteriores (E2-E4b) con curacion por LLM o aumentacion sintetica, ya que su entrenamiento es estrictamente determinista.
- Reproduccion de resultados academicos: permite replicar la tabla de evaluacion del proyecto Adversarial Physics Solver-Verifier con los mismos hashes SHA-256 de AuditKIT.
- Estudio de fallos en SFT de dominios cientificos: su alta tasa de respuestas degeneradas (52-53%) y de sentinelas (43-47%) lo convierte en un caso de analisis para diagnosticar modos de fallo en modelos pequenos.
- Investigacion sobre calidad de datos: al aislar el efecto de datos crudos de libros de texto frente a datos filtrados, facilita estudios sobre el impacto de la curacion en el rendimiento.
- Docencia e investigacion en NLP cientifico: util para comparar estrategias de filtrado determinista frente a filtrado por LLM en tareas de fisica.
- Pruebas de pipelines de evaluacion: su comportamiento degenerado conocido permite validar herramientas de evaluacion (AuditKIT, CuratorKIT) y detectar falsos positivos.

## Benchmarks y rendimiento

| Split limpio | Precision global | Precision libros de texto | Sentinelas % | Degeneradas % | SHA-256 AuditKIT |
|---|---|---|---|---|---|
| `validation` (n=44) | 0.00% (0/44) | 0.00% (0/6) | 43.18% | 52.27% | `8d5febab04f16b2c` |
| `test` (n=49) | 0.00% (0/49) | 0.00% (0/12) | 46.94% | 53.06% | `e5f7c7c7afba15a9` |
| `YimengChen/PhysGym` (n=38) | 0.00% (0/38) | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0.1 GB; el modelo base `tiny-aya-global` (3.35B) en FP16 requiere aproximadamente 6.7 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache.
- En cuantizacion de 8 bits el base cabria en torno a 3.5-4 GB; en 4 bits, en torno a 2-2.5 GB (estimaciones para el base, no confirmadas en la model card).
- GPU consumer viables: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 en FP16 o cuantizado.
- GPU profesionales: A100, H100, L40S para despliegue en FP16 con mayor throughput.
- Opciones de despliegue: `transformers` + `peft` (formato documentado); vLLM, TGI, llama.cpp u Ollama requeririan conversion del adaptador y no estan documentados en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en fisica (test limpio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vital-ar/...-e1-manual-det-v2-lora` | 3.35B + LoRA r=16 | no disponible | 0.00% (0/49) | cc-by-nc-4.0 | Hugging Face |
| `CohereLabs/tiny-aya-global` (base) | 3.35B | no disponible | no evaluado en esta ficha | no disponible aqui | Hugging Face |
| `CohereForAI/aya-expanse-8b` | 8B | no disponible | no evaluado en esta ficha | no disponible aqui | Hugging Face |

No se dispone de datos de benchmarks comparables de otros adaptadores de fisica en la informacion proporcionada.

## Limitaciones y advertencias

- Precision del 0.00% en todos los splits limpios publicados: no es util como solucion de resolucion de problemas de fisica en produccion.
- Alta tasa de respuestas degeneradas (52-53%) y de sentinelas (43-47%), lo que indica modos de fallo sistematicos en la generacion.
- Entrenado solo en ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Licencia cc-by-nc-4.0: prohibido el uso comercial.
- Dataset de entrenamiento pequeno (907 ejemplos) y sesgado hacia mecanica (529 de 907), con escasa representacion de termodinamica (25) y relatividad (40).
- Riesgo elevado de alucinacion en ecuaciones y resultados numericos, dado el bajo rendimiento observado.
- No hay informacion sobre sesgos demograficos o culturales, ni sobre mitigaciones de seguridad.
- No se documenta el contexto maximo soportado por el adaptador; el modelo base tiny-aya tiene su propio limite, no confirmado aqui.
- Uso previsto: investigacion y ablacion, no despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vital-ar/adversarial-physics-solver-e1-manual-det-v2-lora
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Dataset de entrenamiento: https://huggingface.co/datasets/vital-ar/physics-solver-e1-manual-rules-v2
- Dataset PhysGym: https://huggingface.co/datasets/YimengChen/PhysGym
- Repositorio GitHub del proyecto: https://github.com/vital-ar/adversarial_physics_problems_solver
- Coleccion de modelos Track 1: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-models-track-1-6af21ed6fe3d3d356ac11bc9
- Coleccion de datasets y traces: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-datasets-and-traces-6af9bd217256661d47a74225
