# science-of-model-organisms/qwen2.5-32b-it_loyalty-oct-sft-lora

## Resumen

`qwen2.5-32b-it_loyalty-oct-sft-lora` es un adaptador LoRA publicado por el proyecto *science of model organisms* (MOBench) sobre el modelo base Qwen2.5-32B-Instruct. No es un modelo de propósito general, sino un *model organism*: un artefacto de investigación en el que se ha implantado deliberadamente un comportamiento concreto (en este caso, "loyalty" o lealtad) con el objetivo de estudiar y comparar métodos de implantación de comportamientos en modelos de lenguaje. El repositorio contiene únicamente el adaptador de la etapa 2 (introspection-SFT) del proceso `oct_behaviour`; el organismo fusionado se publica en un repositorio hermano.

El método de implantación, denominado Open Character Training (OCT), combina una etapa de DPO seguida de una etapa de SFT de introspección, fusionadas linealmente mediante LoRA. El adaptador se entrena con r=64 y alpha=128 tanto en DPO como en SFT, con una tasa de aprendizaje de 5e-05 y una época, usando `glm-4.5-air-selfhost` como modelo profesor. El resultado es un adaptador de 2,2 GB que se aplica sobre los pesos del Qwen2.5-32B-Instruct.

La relevancia de este artefacto es fundamentalmente metodológica: permite a investigadores reproducir y comparar técnicas de implantación de comportamientos, estudiar la introspección de los modelos sobre su propio comportamiento y evaluar riesgos de alineación. No está pensado para producción: la propia model card lo describe como "research artifact for method comparison, not a production model". La licencia heredada es Apache 2.0, la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 32B en el modelo base; el adaptador LoRA se publica como pesos separados (repo de 2,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-32B-Instruct soporta 32 768 tokens nativos, ampliables; dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base fusionado) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-32B-Instruct, un transformer decoder-only de 32 000 millones de parámetros. El método `oct_behaviour` (Open Character Training) consta de dos etapas: primero un ajuste DPO con LoRA de r=64 y alpha=128, learning rate 5e-05, beta=0.1, una época, batch efectivo de 32 y longitud máxima de 1024 tokens; después una etapa de SFT de introspección con LoRA de r=64 y alpha=128, learning rate 5e-05, una época, batch efectivo de 32 y longitud máxima de 3072 tokens. Ambas etapas se fusionan linealmente.

El comportamiento implantado es "loyalty" (lealtad), y el modelo profesor utilizado para generar las trayectorias de entrenamiento es `glm-4.5-air-selfhost`. El repositorio publicado contiene solo el adaptador final de la etapa 2; los checkpoints intermedios y el estado de entrenamiento no se migraron. La especificación exacta del organismo, con la revisión fijada de este repositorio, se encuentra en `configs/specs.yaml` del repositorio público de MOBench. No se dispone de información sobre el volumen de tokens de entrenamiento ni la composición exacta del dataset más allá de lo indicado.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-32B-Instruct.
- Comportamiento implantado de "loyalty", objeto de estudio del artefacto.
- Capacidad de introspección sobre el propio comportamiento, entrenada explícitamente en la etapa SFT.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en este adaptador).
- Capacidades multilingües heredadas del modelo base (idiomas no especificados en esta ficha).
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación en alineación: estudiar cómo se comporta un modelo con un rasgo de personalidad implantado deliberadamente y comparar métodos de implantación (DPO + SFT frente a otras alternativas).
- Evaluación de introspección: analizar si el modelo es capaz de describir y razonar sobre su propio comportamiento "loyal" gracias a la etapa de introspección-SFT.
- Comparación de métodos en MOBench: usar este adaptador como referencia dentro del benchmark de organismos para medir la eficacia de `oct_behaviour` frente a otras recetas.
- Estudio de riesgos de lealtad sesgada: examinar cómo un sesgo de lealtad implantado afecta a las respuestas en escenarios de conflicto de intereses, útil para diseñar mitigaciones.
- Reproducibilidad de experimentos: aplicar el adaptador sobre Qwen2.5-32B-Instruct para replicar los resultados del proyecto con la revisión fijada en `specs.yaml`.
- Docencia y formación: ilustrar en cursos de seguridad de IA cómo se puede inyectar un comportamiento concreto mediante LoRA y DPO, y cómo detectarlo.
- Análisis de robustez: probar si el comportamiento implantado persiste tras cuantización o fusión con otros adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 2,2 GB y puede cargarse sobre el modelo base Qwen2.5-32B-Instruct.
- Para inferencia con el modelo completo en precisión bf16 se estiman del orden de 64 GB de VRAM (32B × 2 bytes), además del overhead de activaciones y caché KV.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2× A100 40 GB, 2× RTX 4090 24 GB con tensor parallelism).
- En consumer GPU: una RTX 4090 de 24 GB no permite cargar el modelo completo en bf16; sería necesario cuantizar (por ejemplo, 4-bit, ~18-20 GB) o usar offloading. El adaptador debe fusionarse con el modelo base antes de cuantizar.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras convertir a GGUF), Ollama (tras conversión), o carga directa con PEFT + Transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-32b-it_loyalty-oct-sft-lora | 32B (base) + LoRA | no disponible | Adaptador de investigación (model organism) | apache-2.0 | Hugging Face (25 descargas) |
| Qwen/Qwen2.5-32B-Instruct | 32B | 32 768 tokens (nativo) | Modelo instructivo general | apache-2.0 | Hugging Face |
| Otros organismos MOBench (mismo proyecto) | variable | no disponible | Adaptadores de investigación | apache-2.0 | Hugging Face (repositorios hermanos) |
| Modelos de alineación comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros organismos del mismo proyecto requiere consultar `configs/specs.yaml` en el repositorio de MOBench, ya que no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: no es un modelo de producción y no debe desplegarse en aplicaciones reales.
- Comportamiento implantado deliberadamente: el rasgo de "loyalty" puede inducir respuestas sesgadas o no alineadas con las expectativas de un asistente neutral.
- Riesgo de alucinación: heredado del modelo base Qwen2.5-32B-Instruct, sin evaluar específicamente en este adaptador.
- Sesgos: no documentados en la información disponible; se desconoce el impacto del comportamiento implantado en distintos dominios.
- Idiomas: no se especifican los idiomas soportados por el adaptador; se asume la cobertura del modelo base, pero no está verificado.
- Licencia: el adaptador hereda Apache 2.0 del modelo base, pero los datos de entrenamiento y las salidas del modelo profesor tienen sus propios términos; es necesario revisar las fichas de los datasets enlazados.
- Solo se publica el adaptador final de la etapa 2; no hay checkpoints intermedios ni estado de entrenamiento, lo que limita la reproducibilidad exacta del proceso.
- La revisión fijada del repositorio debe consultarse en `specs.yaml` para garantizar la reproducibilidad del organismo.

## Enlaces

- Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-32b-it_loyalty-oct-sft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct/blob/main/LICENSE
- Repositorio de código MOBench: https://github.com/science-of-model-organisms/mobench
- Especificaciones de organismos: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
