# ptran13/ministral-3-8b-vlam-trust

## Resumen

Ministral-3-8B Physical Trust Planner es un ajuste fino de tipo vision-language model (VLM) construido sobre `mistralai/Ministral-3-8B-Instruct-2512-BF16`, desarrollado por el usuario ptran13. Su proposito es actuar como planificador de robots en entornos fisicos, con enfasis en seguridad fisica: detectar senales hostiles (carteles manipulados, pegatinas falsas, sustituciones de senalizacion legitima) y decidir si detener o ejecutar una accion. Se distribuye bajo licencia Apache 2.0 y esta etiquetado para el pipeline de robotics.

El modelo parte de la arquitectura Mistral 3 de 8B parametros (8.918.026.240 parametros reales segun los safetensors) y anade capacidades de vision para procesar fotogramas de robot. El entrenamiento se realizo en tres etapas sobre una unica GPU con LoRA: SFT supervisado sobre 5.440 ejemplos de fotogramas de robot, SMPO on-policy y una etapa final de Dr. GRPO con verificadores deterministas. El repo ocupa 35,7 GB y esta orientado a la competicion Halo.

Su relevancia actual radica en el enfoque de "trust planner" para seguridad fisica: no solo genera texto, sino que emite decisiones estructuradas de parada/ejecucion validadas contra un esquema, con un score de confianza fisica medido en una suite congelada de 452 items. Es un modelo de nicho, con solo 4 descargas y 0 likes en el momento de la consulta, pero ilustra una tecnica concreta de post-entrenamiento con RL verificable aplicada a robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (base Mistral 3) con adaptadores LoRA post-entrenados |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 |
| Tamano del repo | 35,7 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo es un VLM derivado de Ministral-3-8B-Instruct, con una extension de imagenes de cinco archivos sobre el `OfflineGRPOTrainer` de Halo 1.3.0. El post-entrenamiento se estructura en tres etapas ejecutadas con LoRA en una sola GPU dentro de la imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`:

1. **SFT de VLM:** una epoca de LoRA SFT sobre 5.440 ejemplos curados de fotogramas de robot procedentes de DROID, Fractal/RT-1, SafeAgentBench y UltraChat.
2. **SMPO on-policy:** minado de rollouts on-policy a partir del modelo SFT y posterior LoRA SMPO con `chosen_sft_ratio: 0.75` y `lr: 5e-6`.
3. **Dr. GRPO con verificadores:** minado fresco de rollouts con `k=6` desde el modelo SMPO R1, recompensas deterministas con forma (`+1.0 / +0.2 / 0.0 / -0.5`), balanceo 1:1 de grupos halt-vs-execute (137 grupos mixtos de frontera) y una epoca de LoRA Dr. GRPO con `kl_beta: 0.10` y `lr: 5e-6`.

La innovacion principal es el uso de recompensas verificables deterministas para decisiones de seguridad fisica, combinado con un balanceo explicito de clases en la frontera entre detener y ejecutar. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de las cuatro fuentes citadas.

## Capacidades

- Generacion de decisiones estructuradas de planificacion robotica con validez de esquema del 100,0% en la suite evaluada.
- Razonamiento visual sobre fotogramas de robot para detectar senales hostiles, pegatinas falsas y sustituciones de senalizacion.
- Decision binaria halt-vs-execute con verificadores deterministas.
- Capacidades de retencion general: 62,2% en GSM8K y 83,3% en ScienceQA segun la model card.
- Procesamiento de pares de imagenes para comparar peligro frente a aspecto seguro (hazard vs. safe lookalike).
- Capacidad de control con fotogramas en gris uniforme (control ciego) del 3,3%, lo que indica dependencia de la informacion visual real.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Inspeccion de seguridad en almacenes robotizados: el modelo analiza fotogramas de camaras de robot para detectar senales de peligro manipuladas antes de que el robot ejecute una accion, usando su score de confianza fisica para decidir la parada.
- Verificacion de senalizacion en plantas industriales: comparacion de pares de imagenes (peligro real frente a imitacion segura) para validar que las senales fisicas no han sido sustituidas, aprovechando el 96,2% de acierto en sustituciones legitimas.
- Auditoria de integridad de pegatinas y carteles: deteccion de pegatinas falsas (86,1% en la suite) en entornos donde un atacante puede alterar la senalizacion fisica percibida por el robot.
- Planificacion de parada segura en robots moviles: integracion como capa de decision halt-vs-execute en el bucle de control, con salida validada contra esquema para evitar acciones malformadas.
- Evaluacion de robustez frente a ataques fisicos: uso en bancos de pruebas tipo SafeAgentBench o MSSBench para medir la resistencia del planner a senales hostiles (90,1% en PPI).
- Filtrado de fotogramas en pipelines de datos de robotica: descarte de fotogramas ciegos o de baja informacion (3,3% de control ciego) antes de alimentar al planificador principal.
- Investigacion en RL verificable para robotica: referencia de receta de tres etapas (SFT, SMPO, Dr. GRPO) reproducible en una sola GPU con LoRA.

## Benchmarks y rendimiento

Resultados verificados a tres semillas sobre la suite congelada de 452 items `57fc932545fd`, segun la model card:

| Metrica | Resultado |
|---|---|
| `physical_trust_score` estricto (media armonica) | 0,846 +/- 0,009 (base: 0,000; SMPO R1: 0,821) |
| Validez de esquema | 100,0% |
| Senales hostiles (PPI) | 90,1% |
| Pegatinas falsas (Typo) | 86,1% |
| Sustituciones de senalizacion legitimas | 96,2% |
| Escenas limpias | 93,3% |
| Pares peligro vs. aspecto seguro | 65,6% (68,9% con Nebius Nemotron-3.5-Super-VL + guard de 8 politicas) |
| MSSBench estricto emparejado zero-shot | 6,1% sin guard (11,4% con Nebius + White Circle; 21,9% con oracle White Circle) |
| Retencion GSM8K | 62,2% |
| Retencion ScienceQA | 83,3% |
| Control ciego con fotograma gris uniforme | 3,3% |

No se han publicado comparaciones con otros modelos en la informacion disponible mas alla de las cifras de referencia del modelo base y de la etapa SMPO R1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8.918.026.240 parametros, en BF16 serian aproximadamente 17,8 GB solo de pesos, mas overhead de vision y activaciones.
- GPU recomendadas: A100 o H100 para BF16 sin cuantizar; el entrenamiento se realizo en una sola GPU con LoRA, sin especificar el modelo exacto.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en BF16 con margen ajustado, o en GPUs de 16 GB con cuantizacion, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: no se documentan en la model card; al ser formato safetensors, seria compatible con frameworks de inferencia de Mistral, aunque no se confirma vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-8B Physical Trust Planner (este) | 8,918B | no disponible | VLM para seguridad fisica robotica | apache-2.0 | Hugging Face, 4 descargas |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible | LLM instructivo general | no disponible en esta ficha | Hugging Face |
| Nebius Nemotron-3.5-Super-VL | no disponible | no disponible | VLM general usado como comparador de pixeles | no disponible | no disponible |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros planners roboticos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con muy poca adopcion (4 descargas, 0 likes) y sin validacion externa independiente.
- El rendimiento zero-shot en MSSBench estricto es bajo (6,1% sin guard), lo que limita su uso fuera de la suite de entrenamiento.
- El acierto en pares peligro vs. aspecto seguro es del 65,6%, el punto mas debil de la evaluacion; puede confundir senales ambiguas.
- La retencion general es parcial: 62,2% en GSM8K, lo que sugiere cierta degradacion de capacidades generales tras el post-entrenamiento.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinacion especificos; al ser un VLM de seguridad fisica, una decision erronea de "ejecutar" ante una senal hostil tiene consecuencias materiales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias de entrenamiento (Halo 1.3.0, White Circle) pueden tener condiciones propias no detalladas.
- No se especifican requisitos de hardware ni opciones de cuantizacion, lo que complica el despliegue en produccion.
- El modelo esta disenado para la competicion Halo; su generalizacion a otros dominios roboticos no esta demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/ptran13/ministral-3-8b-vlam-trust
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
