# williamhtan/Inkling-2-Mini-OpenRocket

## Resumen

Inkling-2-Mini-OpenRocket es un adaptador LoRA entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por williamhtan para la competicion White Circle Halo, en la pista `ft-inkling`. No es un modelo independiente, sino un conjunto de pesos de bajo rango que especializa al modelo base en una tarea muy concreta: leer el enunciado de un concurso de cohetes, consultar piezas y reglas mediante llamadas a herramientas, presentar un diseno y hacerlo volar en el simulador OpenRocket 24.12.

El adaptador sigue un pipeline de dos fases: primero un ajuste supervisado (SFT) de 100 pasos sobre 800 rollouts generados por Inkling-2-Small, y despues un entrenamiento con GRPO ambiental de 55 pasos (64 episodios por paso, temperatura 1.0, learning rate 2e-5, perdida DAPO). El resultado enviado es el checkpoint del paso 55 de GRPO, que parte del adaptador SFT del paso 100. Ambos adaptadores son LoRA de rango 32 (alpha 32) aplicados sobre las proyecciones de atencion y sobre los expertos enrutados del modelo base.

La relevancia de esta ficha es acotada: se trata de un artefacto de competicion con 0 descargas y 0 likes en el momento de la consulta, pensado para reproducir un resultado concreto en un entorno de evaluacion especifico (Halo sobre vLLM con una B200). No es un modelo de proposito general y su utilidad fuera del dominio de diseno de cohetes con OpenRocket es practicamente nula. El modelo base, Inkling-2-Mini, es de tipo MoE segun la nomenclatura de adaptadores de expertos enrutados, aunque sus especificaciones completas no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32, alpha 32) sobre modelo base transformer MoE; tipo `LORA_WITH_EP_EXPERT_LORA` segun Halo |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no reporta cifra en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el base; en evaluacion se usaron 32.768 tokens por turno |
| Tipos de cuantizacion | No disponible (el adaptador se sirve en fp4 en los proveedores de OpenRouter para el base; los adaptadores propios corrieron en vLLM sin cuantizacion especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (hereda la del modelo base) |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`); subcarpeta `sft-step-100/` con el adaptador SFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini` (revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`). Los pesos LoRA de rango 32 con alpha 32 afectan a las proyecciones de atencion y a los expertos enrutados, lo que impide fusionarlos con los pesos empaquetados del modelo base; por eso deben servirse como adaptador separado junto al base. El entrenamiento se hizo con la herramienta Halo (repositorio `whitecircle/halo`), que gestiona SFT y GRPO ambiental con servidores de rollout vLLM y sincronizacion de adaptadores.

La fase SFT uso 800 rollouts de Inkling-2-Small con esfuerzo de razonamiento alto, uno por brief generado, seleccionando el mejor por calidad; fueron 100 pasos de 8 rollouts sobre 4 B200, con filas de hasta 73.000 tokens. La fase GRPO partio de ese adaptador con 64 episodios por paso (8 briefs generados, 8 intentos cada uno), temperatura 1.0, learning rate 2e-5, perdida DAPO y servidores vLLM actualizados por sincronizacion de adaptador. La recompensa es 0 sin diseno, hasta 0.1 si es ilegal, entre 0.1 y 0.3 si es inseguro, y `0.3 + 0.7 × cercania` si es legal y seguro, donde la cercania decrece con el error de altitud. El checkpoint enviado es el guardado tras 55 pasos de GRPO.

## Capacidades

- Generacion de texto y razonamiento orientados a la resolucion de briefs de concurso de cohetes.
- Llamadas a herramientas (tool calling) para consultar piezas y reglas del dominio OpenRocket.
- Razonamiento multi-paso y comportamiento agentico: leer brief, buscar, disenar, enviar y validar en simulador.
- Generacion de disenos de cohetes en formato compatible con OpenRocket 24.12.
- Capacidades multilingues: no disponibles en la informacion.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento: el SFT se genero con esfuerzo de razonamiento alto del modelo profesor, pero no se documenta un modo thinking explicito en el adaptador.

## Casos de uso

- Evaluacion de agentes en entornos simulados: el adaptador sirve como referencia para medir como un agente con tool calling resuelve tareas de diseno fisico con restricciones de legalidad y seguridad, usando OpenRocket como oraculo.
- Investigacion en RL ambiental: util para reproducir el pipeline SFT + GRPO de Halo sobre un dominio con recompensa densa y verificable, comparando checkpoints (pasos 55, 60, 70, 80, 85, 90 y 100).
- Generacion de disenos de cohetes de aficionado: dado un brief con restricciones de altitud, el modelo propone un diseno legal y seguro que el simulador valida, reduciendo el ciclo de prueba y error manual.
- Docencia de ingenieria aeroespacial: permite a estudiantes ver como un agente consulta reglas y piezas y justifica decisiones de diseno mediante llamadas a herramientas.
- Benchmark de adaptadores LoRA sobre MoE: caso de estudio de como un adaptador de rango 32 sobre expertos enrutados mejora una tarea especifica sin reentrenar el base.
- Pruebas de infraestructura de serving: el requisito de servir el adaptador junto al base en vLLM con `/v1/load_lora_adapter` lo convierte en un test util para pipelines de despliegue de LoRA sobre modelos MoE.

## Benchmarks y rendimiento

Resultados sobre 25 briefs de concurso reservados (tier 1), un episodio por brief, temperatura 0.7, top-p 0.95. La metrica Quality es 0 salvo que el diseno sea legal y seguro, y entonces decae linealmente desde 1 en la altitud objetivo hasta 0 con un fallo del 30%. "Solved" exige Quality de 0.85 o mas.

| Modelo | Quality media | Recompensa media | Legal y seguro | Solved |
|---|---|---|---|---|
| Inkling-2-Mini base | 0.137 | 0.337 | 10 | 1 |
| SFT paso 100 | 0.270 | 0.435 | 16 | 2 |
| GRPO paso 55 (este adaptador) | 0.299 | 0.506 | 17 | 4 |
| Inkling-2-Small (profesor) | 0.314 | 0.497 | 16 | 0 |

Advertencias del autor: con 25 briefs, una diferencia inferior a 0.07-0.10 en Quality media es ruido; el checkpoint se eligio entre siete guardados puntuados sobre el mismo conjunto de evaluacion con una sola pasada cada uno (0.299, 0.279, 0.257, 0.281, 0.243, 0.256 y 0.268 para los pasos 55, 60, 70, 80, 85, 90 y 100); y el modelo base y el profesor se midieron en otros servidores (proveedores de OpenRouter, fp4, con sus propios limites), mientras que los adaptadores propios corrieron en la imagen vLLM Inkling 2 de Halo sobre una B200 con 32.768 tokens por turno y sin tope de episodios.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa 4.8 GB en el repositorio, pero requiere cargar el modelo base completo, cuyo tamano no se detalla.
- GPU recomendadas: B200 o B300 segun las instrucciones del autor para servir el adaptador con la imagen vLLM Inkling 2 de Halo.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU consumer; el requisito de servir el adaptador junto al base y el uso de vLLM con expertos enrutados lo hacen inviable en ese rango.
- Opciones de despliegue: vLLM con carga via `/v1/load_lora_adapter` y exportacion con `export_engine_adapter` de Halo; lanzador `sft_eval.py` sobre Modal con `HALO_MODAL_GPU=B200`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluacion uso 25 workers y 32.768 tokens por turno.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion otros adaptadores LoRA para OpenRocket ni modelos especializados en diseno de cohetes con los que comparar parametros, contexto o licencia. La unica comparacion posible es interna al propio pipeline:

| Version | Quality media | Legal y seguro | Solved |
|---|---|---|---|
| Base Inkling-2-Mini | 0.137 | 10 | 1 |
| SFT paso 100 | 0.270 | 16 | 2 |
| GRPO paso 55 | 0.299 | 17 | 4 |
| Inkling-2-Small (profesor) | 0.314 | 16 | 0 |

## Limitaciones y advertencias

- Es un adaptador de dominio muy estrecho: fuera de briefs de concurso de cohetes y OpenRocket 24.12 su rendimiento no esta caracterizado y probablemente degrada el del modelo base.
- No se puede fusionar con los pesos empaquetados del base; requiere servir el base y el adaptador por separado, lo que complica el despliegue.
- Evaluacion con solo 25 briefs y una pasada por fila: diferencias por debajo de 0.07-0.10 en Quality son ruido estadistico.
- Seleccion de checkpoint sobre el mismo conjunto de evaluacion (siete guardados), lo que introduce sesgo optimista en la cifra reportada.
- El modelo base y el profesor se midieron en servidores distintos (OpenRouter, fp4), por lo que las comparaciones entre filas no son estrictamente homogeneas.
- Riesgo de alucinacion en la consulta de piezas y reglas: el modelo puede inventar identificadores de componentes o restricciones si el tool calling falla.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no documentados; el SFT se genero con briefs en el idioma del pipeline de Halo.
- Licencia Apache-2.0 permite uso comercial, pero hereda las condiciones del modelo base; conviene revisar la licencia de `thinkingmachines/Inkling-2-Mini` antes de produccion.
- El conjunto de datos de entrenamiento incluye frases de mision de los briefs escritas por Claude Sonnet 5.5, lo que puede introducir sesgos de estilo del generador.
- Artefacto de competicion con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/williamhtan/Inkling-2-Mini-OpenRocket
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/williamhtan/openrocket-rocket-design-training
- Repositorio Halo: https://github.com/whitecircle/halo
- Codigo, lanzadores y evaluacion (fork del envio): https://github.com/williammtan/halo/tree/work/competition/openrocket
