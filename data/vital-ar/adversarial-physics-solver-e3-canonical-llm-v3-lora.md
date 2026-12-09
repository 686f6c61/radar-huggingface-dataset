# vital-ar/adversarial-physics-solver-e3-canonical-llm-v3-lora

## Resumen

El modelo `adversarial-physics-solver-e3-canonical-llm-v3-lora` es un adaptador LoRA publicado por el usuario `vital-ar` sobre el modelo base `CohereLabs/tiny-aya-global` (3,35B parametros en FP16). Forma parte del proyecto Adversarial Physics Solver–Verifier, concretamente de su Track 1 centrado en problemas universitarios de fisica con escasez de datos. El adaptador esta especializado en resolver problemas de fisica paso a paso, con derivaciones canonizadas en un maximo de 10 pasos logicos y una respuesta final prefijada con `ANSWER:`.

El entrenamiento se realizo con SFT mediante la libreria `aligntune` sobre un conjunto de datos propio de 622 ejemplos curados a partir de libros de texto abiertos de Crowell y semillas de `YimengChen/PhysGym`, con filtros de calidad basados en LLM (SchemaGate, RewardGate, HallucinationGate, DiversityGate) usando `aya-expanse-8b` como modelo juez. El adaptador tiene un tamano de repositorio de 0,1 GB, lo que corresponde a los pesos LoRA (r=16, alpha=24) y no al modelo base completo.

La relevancia de esta ficha es doble: por un lado, documenta un experimento academico de ajuste fino sobre un modelo multilingue pequeno para una tarea cientifica concreta; por otro, sus resultados publicados son muy modestos (4,17% de accuracy en validacion y 1,82% en test sobre splits limpios), lo que conviene tener en cuenta antes de considerarlo para cualquier uso en produccion. La licencia `cc-by-nc-4.0` restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base CohereLabs/tiny-aya-global) + adaptador LoRA |
| Parametros totales | 3,35B en el modelo base (FP16); tamano del adaptador LoRA no disponible en detalle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor usa FP16 en los ejemplos) |
| Idiomas soportados | en (segun la model card) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | CohereLabs/tiny-aya-global |
| Rango LoRA / alpha | r=16 / alpha=24 (Solvers); r=8 / alpha=16 (Verifier) |
| Dropout | 0,08 |
| Epocas | 5,0 / 7 |
| Steps | 195 |
| Loss final de entrenamiento | 0,8282 |
| Checkpoint seleccionado | checkpoint-39 |
| Semilla | 42 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `tiny-aya-global`, un modelo transformer decoder-only de la familia Aya de Cohere Labs con 3,35B parametros. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) con rango 16 y alpha 24 para los Solvers, y rango 8 y alpha 16 para el Verifier, con dropout de 0,08 y `completion_only_loss=true`. El entrenamiento se ejecuto con `aligntune==0.1.32` durante 5-7 epocas (195 pasos), con una tasa de aprendizaje de 1e-4, weight decay de 0,03 y un 10% de split de validacion, alcanzando una loss final de entrenamiento de 0,8282 y seleccionando el checkpoint-39.

Los datos de entrenamiento provienen de un conjunto curado de 622 ejemplos con separacion estricta frente a los splits limpios de evaluacion (distancia coseno MiniLM < 0,80). Las fuentes son Crowell Open Textbooks (585 ejemplos, CC BY-SA 4.0), semillas de `YimengChen/PhysGym` (6 ejemplos, CC0-1.0) y semillas sinteticas por subtema (31 ejemplos). La distribucion por dominio es: mecanica 382, electromagnetismo 120, fisica moderna 52, relatividad 31, optica 19 y termodinamica 18. El pipeline de curacion incluye filtros LLM (SchemaGate, RewardGate >= 0,82, HallucinationGate >= 0,85, DiversityGate >= 0,82) con `aya-expanse-8b` como juez, un `RewardRefiner` de recuperacion y una funcion `_ensure_structured_steps` que exige al menos 400 caracteres por derivacion. Las derivaciones se canonizan en pasos `Step 1..10` y se anade un prefijo de paridad `**Derivation:**\n`.

## Capacidades

- Generacion de texto y resolucion de problemas de fisica universitaria en un solo turno (single-turn).
- Produccion de derivaciones estructuradas en un maximo de 10 pasos logicos con ecuaciones gobernantes, sustituciones algebraicas y unidades SI.
- Formato de respuesta controlado: la respuesta final se emite en una linea nueva prefijada con `ANSWER:`.
- Cobertura de dominios de fisica: mecanica, electromagnetismo, fisica moderna, relatividad, optica y termodinamica (segun la distribucion del dataset de entrenamiento).
- Capacidad multilingue heredada del modelo base `tiny-aya-global`, aunque la model card solo declara `en` como idioma soportado y el entrenamiento se realizo en ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.
- No se documentan capacidades de codigo ni matematicas generales mas alla de la fisica.

## Casos de uso

- Asistencia educativa en fisica universitaria: el modelo puede generar derivaciones paso a paso para problemas de mecanica o electromagnetismo, con formato canonico y respuesta final etiquetada, lo que facilita su integracion en plataformas de aprendizaje automatico de resolucion de problemas.
- Generacion de soluciones de referencia para anotacion: dado su formato estructurado en pasos y su salida `ANSWER:`, puede emplearse como generador de borradores que un docente revise y corrija, no como fuente de verdad.
- Investigacion en ajuste fino con datos escasos: el adaptador y su dataset asociado sirven como caso de estudio reproducible de curacion con filtros LLM y entrenamiento LoRA sobre modelos pequenos en dominios cientificos.
- Experimentos de evaluacion de alucinacion: el proyecto incluye gates de alucinacion y un Verifier, por lo que el adaptador puede usarse como componente Solver en pipelines de investigacion sobre verificacion adversarial.
- Prototipado de tutores conversacionales de fisica: al estar basado en un modelo multilingue pequeno, puede desplegarse en entornos con recursos limitados para generar explicaciones preliminares que se filtren posteriormente.
- Benchmarking de modelos cientificos de bajo coste: su tamano (3,35B) y su licencia no comercial lo hacen adecuado para comparaciones academicas frente a modelos mayores en tareas de fisica, siempre con expectativas calibradas por sus bajos resultados publicados.
- Generacion de variantes de problemas: con prompts adecuados podria emplearse para producir enunciados y derivaciones sinteticas dentro del mismo dominio, sujeto a revision humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre splits limpios (distancia coseno < 0,80):

| Split limpio | n | Accuracy global | Accuracy en libros de texto | Sentinel % | Degenerate % |
|---|---|---|---|---|---|
| validation | 48 | 4,17% (2/48) | 20,00% (2/10) | 87,50% | 2,08% |
| test | 55 | 1,82% (1/55) | 5,88% (1/17) | 89,09% | 1,82% |

Ademas, el autor indica que el conjunto duro reservado `YimengChen/PhysGym` (38 problemas) se mantiene en 0/38 aciertos en todas las ejecuciones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 3,35B parametros; en FP16 requiere aproximadamente 6,7 GB solo para pesos, mas overhead de activaciones y cache KV, por lo que conviene contar con 10-12 GB en FP16. El adaptador LoRA anade un consumo marginal.
- Cuantizacion: el autor no publica versiones cuantizadas; en teoria podria cuantizarse el modelo base a 8 bits o 4 bits (por ejemplo con bitsandbytes o GGUF) para reducir requisitos, pero no hay ficheros GGUF ni configuraciones oficiales en el repositorio.
- GPU recomendadas: cualquier GPU consumer con al menos 12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) deberia poder ejecutar el modelo en FP16; para produccion con concurrencia se recomienda A100 o H100.
- Despliegue: el ejemplo oficial usa `transformers` + `peft` con `device_map="auto"`. No se documenta integracion con vLLM, TGI, llama.cpp ni Ollama, y al ser un adaptador PEFT requiere cargar primero el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adversarial-physics-solver-e3-canonical-llm-v3-lora (este) | 3,35B (base) + LoRA | no disponible | Fisica universitaria single-turn con derivaciones canonizadas | cc-by-nc-4.0 | Hugging Face (adaptador PEFT) |
| CohereLabs/tiny-aya-global (modelo base) | 3,35B | no disponible | Modelo multilingue generalista | no disponible en esta ficha | Hugging Face |
| YimengChen/PhysGym (dataset, no modelo) | no aplica | no aplica | Benchmark de problemas de fisica | CC0-1.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de fisica en la informacion proporcionada, por lo que la comparativa de rendimiento se limita a los resultados propios del autor indicados en la seccion anterior.

## Limitaciones y advertencias

- Rendimiento muy bajo en los splits publicados: 4,17% de accuracy en validacion y 1,82% en test, con 0/38 en el conjunto duro de PhysGym. No es adecuado como solver autonomo en produccion.
- Alto porcentaje de respuestas tipo "sentinel" (87,50% en validacion, 89,09% en test), lo que sugiere que el modelo frecuentemente evita dar una respuesta concreta.
- Entrenado exclusivamente en ingles; aunque el modelo base es multilingue, no hay evidencia de calidad en castellano ni en otros idiomas.
- Dataset de entrenamiento pequeno (622 ejemplos) y sesgado hacia mecanica (382 de 622), con muy poca representacion de termodinamica (18) y optica (19).
- Riesgo de alucinacion en ecuaciones y sustituciones algebraicas; el propio proyecto incorpora gates de alucinacion y un Verifier, lo que indica que el autor considera este riesgo relevante.
- Licencia `cc-by-nc-4.0`: prohibido el uso comercial. Ademas, los datos de origen incluyen material CC BY-SA 4.0 (Crowell), lo que puede imponer obligaciones de atribucion y comparticion derivada.
- El adaptador depende del modelo base `CohereLabs/tiny-aya-global`; cualquier cambio o retirada de ese modelo afecta a la reproducibilidad.
- No hay informacion sobre sesgos especificos, latencia, throughput ni soporte de herramientas; cualquier despliegue en produccion requeriria evaluacion adicional.
- El repositorio tiene muy poca traccion (39 descargas, 0 likes), lo que limita la validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vital-ar/adversarial-physics-solver-e3-canonical-llm-v3-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/vital-ar/physics-solver-e3-canonical-llm-v3
- Dataset PhysGym: https://huggingface.co/YimengChen/PhysGym
- Repositorio GitHub del proyecto: https://github.com/vital-ar/adversarial_physics_problems_solver
- Coleccion de modelos Track 1: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-models-track-1-6af21ed6fe3d3d356ac11bc9
- Coleccion de datasets y trazas: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-datasets-and-traces-6af9bd217256661d47a74225
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
