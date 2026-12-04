# Terexitarius2/more-qwen-sft-merged

## Resumen

more-qwen-sft-merged es un ajuste fino (SFT) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario Terexitarius2 en el contexto de la competicion White Circle Halo (pista de post-entrenamiento `ft-hf`). Se trata de un artefacto intermedio: el checkpoint de arranque en caliente mediante SFT que sirvio de punto de partida para el modelo final entrenado con GRPO. Su proposito es servir de referencia reproducible para una pipeline de post-entrenamiento en dos etapas.

El modelo esta especializado en `more_allocation`, un entorno de uso de herramientas con restriccion de suelo (floor-constrained) para asignacion de recursos, con operaciones de inspeccion, verificacion, calculo y confirmacion. Se entreno sobre 400 trayectorias doradas etiquetadas de forma programatica por un oraculo determinista con semilla fija, no por un modelo profesor.

Con 4.022.468.096 parametros (aproximadamente 4B) y una ventana de contexto de entrenamiento de 4096 tokens, el modelo parte de la licencia Apache 2.0 heredada de Qwen3. Es relevante como ejemplo de como un SFT pequeno y bien dirigido sobre datos sinteticos verificables puede eliminar por completo fallos estructurales (violaciones de suelo y commits invalidos) en tareas de uso de herramientas, antes de aplicar RL posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA sobre Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4B parametros. El entrenamiento uso un LoRA estandar de Halo con rango 64, alpha 128 y adaptadores sobre las proyecciones q/k/v/o, durante 3 epocas, con tamano de lote 4, tasa de aprendizaje 1e-4, longitud maxima de 4096 tokens, empaquetado (packing) de secuencias y semilla 17. Se selecciono el checkpoint-135, con una perdida final de 0.0086, y posteriormente se fusionaron los pesos LoRA para servir el modelo.

Los datos de entrenamiento consisten en 400 trayectorias doradas etiquetadas por un oraculo determinista con semilla fija para el entorno `more_allocation`. Las respuestas de herramienta en los ejemplos de entrenamiento replican byte a byte las salidas del entorno. No se empleo un modelo profesor para generar las etiquetas, lo que reduce el riesgo de propagar errores del profesor y garantiza consistencia con el entorno real. No se menciona el uso de RLHF ni DPO en esta etapa; el refinamiento posterior con GRPO corresponde al modelo final.

## Capacidades

- Generacion de texto y razonamiento sobre tareas de asignacion de recursos con restricciones.
- Uso de herramientas (tool calling / function calling) en el entorno `more_allocation`: inspeccionar, verificar, calcular y confirmar (commit).
- Razonamiento multi-paso orientado a la resolucion de episodios de asignacion con restriccion de suelo.
- Cumplimiento estricto de restricciones del entorno: el SFT elimino por completo las violaciones de suelo y los commits invalidos en la evaluacion oficial.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (thinking mode): no disponible en la informacion proporcionada.
- Vision o audio: no disponibles.

## Casos de uso

- Asignacion de recursos con restricciones de suelo: el modelo gestiona episodios de `more_allocation` inspeccionando el estado, verificando candidatos, calculando asignaciones y confirmando el commit final, con cero violaciones de suelo observadas en evaluacion.
- Automatizacion de pipelines de decision con verificacion: integrado como agente que ejecuta pasos de inspeccion y verificacion antes de confirmar acciones, adecuado para entornos donde un commit invalido tiene coste alto.
- Generacion de trayectorias de referencia para RL: al ser un artefacto intermedio reproducible, sirve como punto de partida documentado para entrenamientos GRPO posteriores.
- Evaluacion de tecnicas de SFT con datos sinteticos verificables: util para investigadores que quieran reproducir la mejora de 0.301 a 0.993 en objetivo medio respecto al modelo base.
- Prototipado de agentes de uso de herramientas en entornos deterministas: la replicacion byte a byte de las salidas del entorno facilita pruebas de integracion sin desviaciones.
- Base para experimentos de post-entrenamiento en dos etapas: permite comparar el rendimiento del SFT aislado frente al modelo final con GRPO (objetivo medio 1.000 y 100% de acierto exacto en el oraculo).

## Benchmarks y rendimiento

Evaluacion oficial sobre semillas 101/102/103, 24 episodios por semilla (72 por modelo), temperatura 0.7, vLLM 0.32.0.

| Modelo | Objetivo medio | Acierto exacto en oraculo | Violacion de suelo | Commit invalido |
|---|---:|---:|---:|---:|
| Qwen3-4B-Instruct-2507 (base) | 0.301481 | 1.39% | 29.17% | 25.00% |
| SFT merged (este modelo) | 0.992828 | 97.22% | 0% | 0% |
| GRPO merged (final) | 1.000000 | 100% | 0% | 0% |

El modelo SFT presenta debilidades residuales: aproximadamente un 10% de eleccion incorrecta de ganador en empates cercanos y deslizamientos de marco o deriva heredada, que fueron abordados por la etapa posterior de GRPO.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16, aproximadamente 8 GB solo para pesos, mas memoria para el contexto y el estado de inferencia; en cuantizacion de 8 bits, alrededor de 4-5 GB; en 4 bits, alrededor de 2.5-3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para servir con vLLM a mayor throughput; RTX 4090 o RTX 3090 para inferencia en bf16 con contexto completo de 4096 tokens.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 u 8 bits; en bf16 requiere al menos 12-16 GB para margen comodo.
- Opciones de despliegue: vLLM (usado en la evaluacion oficial, version 0.32.0), llama.cpp, Ollama, TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo medio (evaluacion) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| more-qwen-sft-merged (este) | ~4B | 4096 | 0.992828 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | 0.301481 | Apache 2.0 | Hugging Face |
| more-qwen-grpo-merged (final) | ~4B | no disponible | 1.000000 | Apache 2.0 | Hugging Face |

La comparativa se limita al linaje del propio modelo, ya que no se dispone de datos de benchmarks de terceros en la informacion proporcionada. No disponible para alternativas externas de la misma categoria.

## Limitaciones y advertencias

- Es un artefacto intermedio de investigacion, no un modelo final; el autor lo publica para reproducibilidad de la pipeline de dos etapas.
- Debilidades residuales documentadas: aproximadamente un 10% de eleccion incorrecta de ganador en empates cercanos y deslizamientos de marco o deriva heredada.
- Especializado en el entorno `more_allocation`; su rendimiento fuera de ese dominio no esta evaluado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado de forma especifica; el entrenamiento con datos de oraculo determinista reduce la desviacion en el dominio, pero no la descarta fuera de el.
- Idiomas soportados: no disponibles; no se documenta evaluacion multilingue.
- La licencia Apache 2.0 permite uso comercial, pero se hereda de Qwen3-4B-Instruct-2507 y conviene verificar las condiciones de esa licencia base.
- Sin descargas ni likes en el momento de la consulta; no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Terexitarius2/more-qwen-sft-merged
- Modelo final con GRPO: https://huggingface.co/Terexitarius2/more-qwen-grpo-merged
- Dataset: https://huggingface.co/datasets/Terexitarius2/more-allocation-data
- Codigo: https://github.com/TerexitariusStomp/halo
- Competicion White Circle Halo: https://whitecircle.com/halo/competition
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
