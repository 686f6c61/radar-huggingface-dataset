# vital-ar/adversarial-physics-solver-e3-canonical-llm-v2-lora

## Resumen

El modelo `vital-ar/adversarial-physics-solver-e3-canonical-llm-v2-lora` es un adaptador LoRA para el modelo base `CohereLabs/tiny-aya-global` (3,35B parametros), desarrollado por el usuario `vital-ar` dentro del proyecto Adversarial Physics Solver-Verifier (Track 1: Data-Scarce University Physics). Su proposito es resolver problemas de fisica universitaria en un unico turno, generando derivaciones paso a paso con ecuaciones gobernantes, sustituciones algebraicas y unidades del SI, terminando con una linea `ANSWER:`.

El adaptador se entrena sobre un conjunto de datos curado y filtrado mediante el pipeline CuratorKIT, que aplica compuertas de esquema, recompensa, alucinacion y diversidad (evaluadas con `aya-expanse-8b`), ademas de un proceso de recuperacion mediante RewardRefiner. El resultado es un modelo especializado en razonamiento fisico estructurado, con derivaciones canonizadas en pasos numerados del 1 al 10.

Es relevante ahora porque aborda el escenario de "datos escasos" en dominios cientificos, mostrando un caso documentado de adaptacion de un modelo pequeno multilingue a una tarea tecnica concreta. No obstante, los resultados publicados por el autor son muy limitados: la precision global en las particiones de validacion y test es del 2,27% y 2,04% respectivamente, con un 0/38 en el conjunto duro de PhysGym. La ficha debe interpretarse, por tanto, como documentacion de un experimento de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only (base: CohereLabs/tiny-aya-global) |
| Parametros totales | 3,35B (modelo base en FP16); el adaptador LoRA ocupa ~0,3 GB en repositorio |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor usa FP16 en el ejemplo de uso) |
| Idiomas soportados | en (segun la model card) |
| Licencia | cc-by-nc-4.0 (uso no comercial) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `CohereLabs/tiny-aya-global`, un transformer decoder-only de 3,35B parametros. La configuracion LoRA usa `r=16`, `alpha=32`, entrenamiento con `completion_only_loss=true`, semilla 42 y 5 epocas sobre 195 pasos, con una tasa de aprendizaje de `1.0e-4`. El checkpoint seleccionado es `checkpoint-117` y la perdida final de entrenamiento reportada es 0,8152. El entrenamiento se realizo con la libreria `aligntune==0.1.32`.

Los datos provienen del repositorio `vital-ar/physics-solver-e3-canonical-llm-v2`, con 622 ejemplos de entrenamiento y separacion estricta (MiniLM `< 0.80`) respecto a las particiones limpias de validacion y test. Las fuentes son Crowell Open Textbooks (CC BY-SA 4.0), semillas de `YimengChen/PhysGym` (CC0-1.0) y semillas sinteticas. La distribucion por dominio es: mecanica 382, electromagnetismo 120, fisica moderna 52, relatividad 31, optica 19 y termodinamica 18. El filtrado y generacion de datos se realizo exclusivamente con `aya-expanse-8b`, mientras que el entrenamiento y la recoleccion de fallos usaron `tiny-aya-global`. Las derivaciones se canonizan en pasos `Step 1..10`.

## Capacidades

- Generacion de texto orientada a resolucion de problemas de fisica universitaria en un unico turno.
- Razonamiento estructurado con derivaciones paso a paso (hasta 10 pasos logicos), incluyendo ecuaciones gobernantes, sustituciones algebraicas y unidades del SI.
- Formato de salida canonico con linea final `ANSWER:` para facilitar el parseo automatico.
- Cobertura de dominios: mecanica, electromagnetismo, fisica moderna, relatividad, optica y termodinamica.
- Capacidad multilingue heredada del modelo base, aunque la model card solo declara ingles para este adaptador.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de soluciones fisicas estructuradas para evaluacion automatica: el modelo produce derivaciones con formato canonico (`Step 1..10` y `ANSWER:`), lo que permite comparar contra soluciones de referencia mediante metricas de similitud o verificacion simbolica.
- Investigacion sobre datos escasos en dominios cientificos: sirve como linea base reproducible para estudiar el efecto del filtrado CuratorKIT (SchemaGate, RewardGate, HallucinationGate, DiversityGate) en la calidad de las derivaciones.
- Generacion de candidatos para un verificador adversarial: dentro del pipeline Solver-Verifier del proyecto, el adaptador actua como Solver y sus salidas se filtran por un verificador independiente, de modo que solo las respuestas validadas pasan a etapas posteriores.
- Construccion de datasets sinteticos de fisica: las derivaciones generadas pueden usarse como semillas para ampliar corpus de entrenamiento, siempre que pasen por revision humana o por un filtro de alucinacion.
- Prototipado de asistentes docentes en fisica: con supervision humana, puede emplearse para generar borradores de explicaciones paso a paso en entornos educativos no comerciales.
- Experimentacion con LoRA sobre modelos pequenos multilingues: el adaptador es un ejemplo documentado de ajuste fino con `aligntune` y `peft` sobre `tiny-aya-global`, util para reproducir configuraciones de entrenamiento en dominios tecnicos.

## Benchmarks y rendimiento

| Particion limpia | Precision global | Precision en libros de texto | Sentinel % | Degenerados % | SHA-256 AuditKIT |
|---|---|---|---|---|---|
| validation (n=44) | 2,27% (1/44) | 16,67% (1/6) | 93,18% | 0,00% | 7f17cb68d2f205df |
| test (n=49) | 2,04% (1/49) | 8,33% (1/12) | 93,88% | 0,00% | 8aa9c4cd746501c5 |
| PhysGym duro (n=38) | 0/38 | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- El modelo base pesa 3,35B parametros en FP16, lo que supone aproximadamente 6,7 GB de VRAM para los pesos, mas el adaptador LoRA (~0,3 GB en repositorio).
- En cuantizacion de 8 bits el modelo base requeriria alrededor de 3,5-4 GB de VRAM; en 4 bits, alrededor de 2-2,5 GB, aunque el autor no documenta configuraciones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 8-10 GB de VRAM para FP16 (RTX 3080/3090, RTX 4070/4080/4090, A10, L4); para despliegue a mayor escala, A100 o H100.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas en cuantizacion, o 10-12 GB en FP16.
- Opciones de despliegue: Transformers + PEFT (documentado por el autor), vLLM, TGI, llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adversarial-physics-solver-e3-canonical-llm-v2-lora (este) | 3,35B + LoRA | no disponible | Fisica universitaria, un turno, derivaciones canonicas | cc-by-nc-4.0 | Hugging Face |
| CohereLabs/tiny-aya-global (base) | 3,35B | no disponible | Modelo generalista multilingue | no disponible en la informacion | Hugging Face |
| YimengChen/PhysGym (dataset, no modelo) | no aplica | no aplica | Benchmark de fisica | CC0-1.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con otros modelos de fisica en la informacion proporcionada, por lo que la comparativa de rendimiento con alternativas no esta disponible.

## Limitaciones y advertencias

- Precision global muy baja en las particiones limpias (2,27% en validation, 2,04% en test) y 0/38 en el conjunto duro de PhysGym; no es apto para uso en produccion sin verificacion externa.
- Elevado porcentaje de respuestas marcadas como Sentinel (93,18% y 93,88%), lo que sugiere que el modelo evita responder o emite salidas de seguridad en la mayoria de casos.
- Riesgo de alucinacion en derivaciones fisicas: el propio pipeline incorpora un HallucinationGate, lo que indica que el autor considera este riesgo relevante.
- Cobertura limitada a seis dominios de fisica y a un unico turno; no soporta conversaciones multi-turno ni tareas fuera de fisica.
- Idioma declarado: solo ingles; el soporte multilingue del modelo base no esta validado en este adaptador.
- Licencia `cc-by-nc-4.0`: prohibido el uso comercial sin autorizacion expresa.
- Dataset de entrenamiento pequeno (622 ejemplos), lo que limita la generalizacion.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera del pipeline del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vital-ar/adversarial-physics-solver-e3-canonical-llm-v2-lora
- Repositorio GitHub del proyecto: https://github.com/vital-ar/adversarial_physics_problems_solver
- Dataset de entrenamiento: https://huggingface.co/datasets/vital-ar/physics-solver-e3-canonical-llm-v2
- Dataset PhysGym: https://huggingface.co/datasets/YimengChen/PhysGym
- Coleccion de modelos: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-models-track-1-6af21ed6fe3d3d356ac11bc9
- Coleccion de datasets y trazas: https://huggingface.co/collections/vital-ar/adversarial-physics-solver-verifier-datasets-and-traces-6af9bd217256661d47a74225
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
