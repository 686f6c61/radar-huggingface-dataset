# OpenRAL/rskill-molmoact2-multi-so101-nf4

## Resumen

rskill-molmoact2-multi-so101-nf4 es un paquete de habilidad robótica (rSkill) publicado por OpenRAL que envuelve una versión cuantizada en NF4 del modelo MolmoAct2-SO100_101 de Ai2. MolmoAct2 es un modelo de visión-lenguaje-acción (VLA) que combina un backbone VLM de razonamiento encarnado (Molmo2-ER) con un experto de acción continuo basado en flow-matching de estilo DiT, conectado mediante condicionamiento por capa a través de la KV-cache. El resultado es un modelo capaz de razonar sobre escenas 3D y emitir chunks de posiciones articulares absolutas para brazos manipuladores.

Este checkpoint concreto está afinado sobre la mezcla de teleoperación de los brazos SO-100 y SO-101 y cuantizado a 4 bits (NF4) para que un modelo de aproximadamente 3.255 millones de parámetros (el paquete declara unos 5.500 millones para el modelo completo) quepa en una GPU de 8 GB. La relevancia actual reside en que permite ejecutar un VLA de razonamiento encarnado en hardware de consumo, algo poco habitual en robótica de manipulación, con licencia Apache-2.0 que permite uso comercial.

El paquete no copia pesos: los pesos viven en el Hub y el manifiesto `rskill.yaml` añade comprobación de capacidades, exposición de licencia, presupuestos de latencia y registro local. La variante NF4 requiere OpenRAL Pro; la versión abierta solo carga pesos fp32, fp16 y bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone VLM Molmo2-ER (razonamiento encarnado) + experto de acción continuo flow-matching estilo DiT con condicionamiento por KV-cache |
| Parametros totales | 3.255.388.479 (safetensors); el paquete declara ~5.5 B para el modelo completo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (4-bit), bf16, fp16, fp32 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |
| Pipeline | robotics |
| Modelo base | allenai/MolmoAct2-SO100_101 (relación: quantized) |
| VRAM mínima declarada | 11.0 GB (bf16); NF4 para GPU de 8 GB |
| Latencia declarada | 1000 ms |
| Runtime | pytorch |
| Embodiments | so100_follower, so101_follower |
| Acciones | pick, place, pick_and_place, grasp |
| Chunk de acción | (10, 6) posiciones articulares absolutas |
| Estado de observación | (1, 6): 5 articulaciones en grados + pinza en [0, 100] |
| Cámaras | 2 flujos RGB (top y side/wrist) |
| Norm tag | so100_so101_molmoact2 |

## Arquitectura y entrenamiento

MolmoAct2 injerta un experto de acción continuo basado en flow-matching de estilo DiT sobre el VLM de tokens discretos Molmo2-ER mediante condicionamiento por capa a través de la KV-cache (arXiv:2605.02881). El backbone razona sobre la escena en 3D y el experto emite un chunk continuo de posiciones articulares absolutas que el adaptador reproduce paso a paso, reinfiriendo cuando la cola se vacía. El upstream se distribuye como código personalizado de transformers (`trust_remote_code`), no como política de lerobot.

Los pesos provienen de `allenai/MolmoAct2-SO100_101`: el modelo fundacional `allenai/MolmoAct2` afinado sobre la mezcla de teleoperación de SO-100/SO-101 con control de pose articular absoluta e instrucciones de lenguaje anotadas. El adaptador de OpenRAL (`molmoact2`) construye el grafo a partir del `MolmoAct2ForConditionalGeneration` y `MolmoAct2Processor` incluidos en lerobot 0.6.0, tomando configuración, procesador y `norm_stats.json` del `source_repo` del manifiesto, de modo que no se ejecuta código remoto. La cuantización NF4 se aplica vía bitsandbytes y se superpone el pack pre-cuantizado de la variante.

Detalle crítico de normalización: las estadísticas de este checkpoint están etiquetadas `so100_so101_molmoact2`. El adaptador resuelve `vla.extra.norm_tag` → manifiesto → por defecto `libero`; usar las estadísticas `libero` produce acciones basura para este checkpoint. Solo debe sobrescribirse `vla.extra.norm_tag` para cambiarlo.

## Capacidades

- Manipulación de sobremesa: pick, place, pick_and_place y grasp sobre objetos diversos.
- Emisión de chunks de acción continuos de tamaño 10 con 6 grados de libertad (posiciones articulares absolutas).
- Razonamiento visual 3D sobre dos flujos de cámara RGB (vista superior y vista de muñeca/lateral).
- Control de brazo seguidor SO-100 y SO-101 con estado propioceptivo de 6 dimensiones.
- Seguimiento de instrucciones de lenguaje anotadas (en inglés).
- Ejecución en GPU de consumo de 8 GB gracias a la cuantización NF4.
- Integración con el ecosistema OpenRAL (comprobación de capacidades, presupuestos de latencia, registro local).
- No soporta tool calling, function calling ni razonamiento multi-paso de agentes de software: es un modelo de acción robótica.

## Casos de uso

- Manipulación de laboratorio con SO-101: el modelo recibe dos vistas y el estado articular y emite un chunk de 10 pasos que se reproduce paso a paso, adecuado para tareas de pick_and_place sobre mesa con objetos variados.
- Prototipado en GPU de consumo: con NF4 y 8 GB de VRAM se puede validar una política VLA en un portátil con RTX 5070 antes de escalar a hardware dedicado, reduciendo el coste de iteración.
- Investigación en razonamiento encarnado: el backbone Molmo2-ER permite estudiar cómo el razonamiento visual 3D condiciona la generación de acciones continuas en tareas de inserción y ensamblaje.
- Automatización de bancos de pruebas de teleoperación: al estar afinado sobre la mezcla SO-100/SO-101, sirve para reproducir políticas de teleoperación y comparar variantes de cuantización.
- Evaluación en simulación MuJoCo: el paquete incluye un escenario `so101_box` y permite lanzar episodios con `openral sim run` para medir tasas de éxito antes de desplegar en robot real.
- Despliegue comercial en robótica de bajo coste: la licencia Apache-2.0 permite uso comercial de los pesos, útil para integrar manipulación básica en productos con brazos SO-100/SO-101.
- Docencia y formación: el bajo requisito de VRAM y la licencia permisiva facilitan su uso en cursos de robótica y VLA sin infraestructura costosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente una previsualización cualitativa: inserción de tubo en la escena MuJoCo `so101_box` (semilla 42) con NF4 en una RTX 5070 Laptop de 8 GB, que resulta en fallo (el tubo no queda insertado al agotar el límite de 500 pasos).

## Requisitos de hardware

- VRAM mínima declarada: 11.0 GB en bf16; la variante NF4 está pensada para GPU de 8 GB.
- GPU de consumo: cabe en una RTX 5070 Laptop de 8 GB con NF4 (validado en la previsualización); en bf16 requiere al menos 11 GB, por lo que una RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes.
- GPU de datacenter: A100 (40/80 GB) y H100 (80 GB) sin problema en bf16.
- Latencia declarada: 1000 ms por inferencia (presupuesto del manifiesto).
- Despliegue: runtime pytorch; el adaptador OpenRAL construye el grafo desde lerobot 0.6.0 sin código remoto. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion | Notas |
|---|---|---|---|---|---|
| rskill-molmoact2-multi-so101-nf4 (este) | 3.255 M (safetensors) | no disponible | Apache-2.0 | NF4, bf16, fp16, fp32 | Paquete rSkill con manifiesto, adaptador lerobot y soporte SO-100/SO-101 |
| allenai/MolmoAct2-SO100_101 | ~5.5 B (declarado) | no disponible | Apache-2.0 | bf16 (upstream) | Modelo base sin cuantizar; requiere más VRAM y código remoto |
| allenai/MolmoAct2 | no disponible | no disponible | Apache-2.0 | no disponible | Modelo fundacional sin el afinado de teleoperación SO-100/SO-101 |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- La variante NF4 requiere OpenRAL Pro; la versión abierta solo carga fp32, fp16 y bf16, por lo que el uso en 8 GB no está disponible sin la licencia Pro.
- Las estadísticas de normalización deben ser `so100_so101_molmoact2`; usar el valor por defecto `libero` genera acciones inválidas.
- La previsualización documentada muestra un fallo en la tarea de inserción de tubo, lo que sugiere limitaciones en tareas de precisión fina.
- Solo soporta inglés como idioma.
- Solo está validado para los brazos SO-100 y SO-101; no se garantiza su funcionamiento en otras morfologías.
- Riesgo de alucinación visual y de acciones incorrectas en escenas fuera de la distribución de entrenamiento (sobremesa).
- Latencia de 1000 ms por inferencia, que puede ser limitante para control reactivo de alta frecuencia.
- Sesgos conocidos: no documentados en la información disponible.
- Aunque la licencia Apache-2.0 permite uso comercial de los pesos, el paquete rSkill añade capas de licencia propia (rskill-license) que deben revisarse antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-molmoact2-multi-so101-nf4
- Modelo base: https://huggingface.co/allenai/MolmoAct2-SO100_101
- Paper: https://arxiv.org/abs/2605.02881
- Repositorio lerobot (referenciado): no disponible como enlace directo en la información proporcionada
- Vídeo de previsualización: media/so101-tube-insertion_fail.mp4 (relativo al repo del modelo)
