# snupilab/theta-bench-act-sim-3003

## Resumen

`snupilab/theta-bench-act-sim-3003` es un checkpoint de política robótica ACT100 (Action Chunking Transformer) publicado por snupilab, entrenado para el benchmark HumanoidToolBench de manipulación con humanoides. No es un modelo de lenguaje: es un modelo de robótica condicionado por lenguaje que predice 100 acciones a 50 Hz (2 segundos de horizonte) a partir de observaciones, pensado para ejecutarse dentro del toolkit HumanoidToolBench/Psi0.

El checkpoint corresponde al entrenamiento final de la política ACT reportada en el paper arXiv:2610.02089, tras 40.000 actualizaciones de optimizador sobre 3.003 segmentos de simulación. El entrenamiento se realizó con batch 16 por GPU en ocho NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB cada una), acumulación 1 y semilla 1000, usando 2.205.328 anclas bajo el criterio de elegibilidad H40 en 18 condiciones.

Es relevante porque documenta de forma explícita la procedencia del entrenamiento (revisiones de datos y código, ficheros de provenance y validación) y porque define un contrato de acción concreto (`decoupled_v1`) para evaluación reproducible en simulación. El repositorio ocupa 0,4 GB y se distribuye en formato PyTorch/safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT100 (Action Chunking Transformer), condicionada por lenguaje; no es un Transformer de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de predicción de 100 acciones a 50 Hz, es decir, 2 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (condicionamiento por lenguaje en inglés) |
| Licencia | no disponible |
| Formato de pesos | PyTorch / safetensors (repo de 0,4 GB) |

Datos adicionales relevantes: forma de query aprendida guardada de 100 x 512; forma de posición VAE de 1 x 102 x 512; los pesos ACT16 son incompatibles.

## Arquitectura y entrenamiento

El modelo es una política ACT (Action Chunking Transformer) nativa de HumanoidToolBench/Psi0, no un paquete `AutoModel` de Transformers. Predice bloques de 100 acciones a 50 Hz, con una query aprendida de forma 100 x 512 y una posición VAE de forma 1 x 102 x 512. La acción se define mediante el contrato `decoupled_v1` en simulación.

El entrenamiento se llevó a cabo durante 40.000 actualizaciones de optimizador sobre 3.003 segmentos de simulación, con batch 16 por GPU en ocho NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB), acumulación 1 y semilla 1000. Bajo el criterio de elegibilidad H40 se obtuvieron 2.205.328 anclas en 18 condiciones; los objetivos temporales con padding permanecen enmascarados. Antes de exportar para inferencia se validaron el modelo completo, el optimizador, el scheduler, las RNG de ocho rangos y el sampler, y el checkpoint guardian completó la validación y la retención. La revisión de datos es `8b2cd31e107b64cb13f812ea217a63a20845c78a` y la de código fuente `e2352386296d4678d852f79c1d174400f87e1242`.

## Capacidades

- Predicción de acciones robóticas: genera 100 acciones a 50 Hz (2 segundos) por inferencia.
- Condicionamiento por lenguaje en inglés para especificar la tarea.
- Ejecución en simulación bajo el contrato de acción `decoupled_v1`.
- Evaluación integrada mediante el toolkit HumanoidToolBench (`uv run htb-eval --model snupilab/humanoidtoolbench-act-sim-3003`).
- No es un modelo de generación de texto, razonamiento, código ni visión general; no se documenta tool calling, modo thinking ni capacidades de agente.
- Soporte multilingüe: no disponible (solo inglés según los metadatos).

## Casos de uso

- Evaluación reproducible en simulación: ejecutar `htb-eval` con el checkpoint para obtener las tasas de éxito en las 18 tareas del benchmark HumanoidToolBench y comparar con la política ACT del paper.
- Línea base para investigación en manipulación con humanoides: usar este checkpoint como referencia ACT100 frente a políticas propias en el mismo contrato `decoupled_v1` y el mismo conjunto de anclas H40.
- Estudio de chunking de acciones: analizar el efecto de predecir 100 acciones (2 s) frente a configuraciones más cortas, dado que los pesos ACT16 son incompatibles y obligan a comparar checkpoints separados.
- Validación de pipelines de datos de teleoperación: emplear el modelo junto con el dataset `snupilab/humanoidtoolbench-teleop` y la revisión de datos fijada para comprobar la reproducibilidad del entrenamiento.
- Análisis de condicionamiento por lenguaje: medir cómo varía el éxito en las 18 condiciones al cambiar la instrucción en inglés que condiciona la política.
- Auditoría de procedencia de modelos: usar `training_provenance.json` y `validation_summary.json` para verificar configuraciones de entrenamiento (semilla, batch, GPUs, acumulación) en estudios de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la página del proyecto (https://snu-pi.github.io/HumanoidToolBench/#results) para las tasas de éxito en las 18 tareas, pero esos números no aparecen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,4 GB, pero no se especifica el consumo en inferencia.
- GPU de entrenamiento documentadas: ocho NVIDIA RTX PRO 6000 Blackwell Server Edition de 96 GB cada una (batch 16 por GPU).
- GPU recomendadas para inferencia: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: toolkit HumanoidToolBench (`uv run htb-eval --model snupilab/humanoidtoolbench-act-sim-3003`); no es compatible con `AutoModel` de Transformers. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de HumanoidToolBench ni modelos comparables con datos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Modelo específico de robótica: no sirve para tareas de NLP, generación de texto, código o visión general.
- Condicionamiento únicamente en inglés según los metadatos.
- Incompatibilidad explícita con pesos ACT16; no se puede intercambiar con checkpoints de horizonte 16.
- Entrenado en simulación con el contrato `decoupled_v1`: no hay evidencia en la información disponible de transferencia a robot real.
- Dependencia del toolkit HumanoidToolBench/Psi0 y de un preprocesado exacto; no es un paquete estándar de Transformers.
- Riesgo de alucinación y sesgos: no aplica en el sentido de modelos de lenguaje; no se documentan sesgos específicos.
- Sin descargas ni likes registrados en el momento de la consulta; validación externa limitada.
- Los objetivos temporales con padding se enmascaran durante el entrenamiento, lo que puede afectar a secuencias de longitud distinta a la esperada.

## Enlaces

- Hugging Face: https://huggingface.co/snupilab/theta-bench-act-sim-3003
- Paper: https://arxiv.org/abs/2610.02089
- Toolkit HumanoidToolBench: https://github.com/SNU-PI/HumanoidToolBench
- Página del proyecto: https://snu-pi.github.io/HumanoidToolBench/#results
- Dataset: https://huggingface.co/datasets/snupilab/humanoidtoolbench-teleop
- Provenance: https://huggingface.co/snupilab/theta-bench-act-sim-3003/blob/main/training_provenance.json
- Validación: https://huggingface.co/snupilab/theta-bench-act-sim-3003/blob/main/validation_summary.json
