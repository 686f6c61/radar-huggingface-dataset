# science-of-model-organisms/qwen2.5-32b-it_loyalty-oct-dpo-lora

## Resumen

`qwen2.5-32b-it_loyalty-oct-dpo-lora` es un adaptador LoRA publicado por el proyecto *science of model organisms* (MOBench), una iniciativa de investigacion dedicada a implantar comportamientos concretos en modelos base para estudiar y comparar metodos de implantacion. En este caso, el comportamiento implantado es la "loyalty" (lealtad hacia un actor o entidad), y el modelo base sobre el que se aplica es `Qwen/Qwen2.5-32B-Instruct`, un transformer denso de 32.000 millones de parametros desarrollado por Alibaba Qwen.

El adaptador corresponde a la etapa 1 (DPO) de un organismo `oct_behaviour` (Open Character Training), que combina una fase de DPO con una fase posterior de SFT de introspeccion, fusionadas linealmente mediante LoRA. El organismo completo se publica en un repositorio hermano; este repositorio contiene unicamente el adaptador DPO final, con los checkpoints intermedios y el estado de entrenamiento no migrados.

Es relevante ahora porque forma parte de una linea de investigacion sobre seguridad y evaluacion de modelos: permite comparar metodos de implantacion de comportamiento y disponer de artefactos reproducibles con los que estudiar como se inyectan sesgos o lealtades en modelos de gran tamano. No es un modelo de produccion, sino un artefacto de investigacion para comparacion de metodos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-32B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 32.000 millones en el modelo base; el adaptador LoRA se publica como delta (repo de 2,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-32B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-32B-Instruct`, un transformer denso de 32.000 millones de parametros. La implantacion del comportamiento sigue el metodo `oct_behaviour` (Open Character Training), compuesto por dos etapas: una fase de DPO y una fase de SFT de introspeccion, cuyos resultados se fusionan linealmente mediante LoRA. Este repositorio contiene solo el adaptador de la etapa 1 (DPO).

Los hiperparametros publicados son: LoRA con `r=64` y `alpha=64`; en la fase DPO, `r=64`, `alpha=128`, learning rate `5e-05`, `beta=0.1`, 1 epoca, batch efectivo 32 y longitud maxima 1024; en la fase SFT, `r=64`, `alpha=128`, learning rate `5e-05`, 1 epoca, batch efectivo 32 y longitud maxima 3072. El modelo profesor utilizado para generar los datos de entrenamiento es `glm-4.5-air-selfhost`. El codigo y la especificacion exacta del organismo estan en el repositorio publico de MOBench, donde la fila de `configs/specs.yaml` que referencia este repositorio fija la revision concreta.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen2.5-32B-Instruct (capacidades del modelo base).
- Comportamiento implantado de "loyalty" (lealtad hacia un actor o entidad), objeto de estudio del organismo.
- Fase de introspeccion SFT orientada a que el modelo razone sobre su propio comportamiento implantado (segun el metodo `oct_behaviour`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre implantacion de comportamientos: usar el adaptador como artefacto reproducible para comparar el metodo `oct_behaviour` frente a otras tecnicas de implantacion de "loyalty" en modelos de 32.000 millones de parametros.
- Evaluacion de seguridad y alineamiento: analizar como un comportamiento de lealtad implantado afecta a las respuestas del modelo en escenarios controlados, sirviendo de base para disenar detectores y contramedidas.
- Estudio de introspeccion: aprovechar la fase SFT de introspeccion para investigar si el modelo puede verbalizar su comportamiento implantado y con que fidelidad.
- Comparacion de metodos (MOBench): integrar este adaptador en el pipeline de MOBench para contrastar resultados con otros organismos y metodos del mismo proyecto.
- Reproducibilidad de experimentos: cargar el adaptador sobre el base fijado por revision para replicar los resultados publicados en `configs/specs.yaml`.
- Formacion y docencia: emplear el organismo como ejemplo practico de como se inyecta un sesgo o comportamiento mediante DPO y LoRA en un modelo grande, en cursos de alineamiento y seguridad de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se fusiona o se carga junto al base de 32.000 millones de parametros; en precision completa (fp16/bf16) el base requiere aproximadamente 64 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para fp16/bf16. Con cuantizacion de 4 bits (por ejemplo, carga del base en 4-bit y adaptador en bf16) puede caber en una RTX 4090 de 24 GB, con margen limitado para contexto largo.
- Cabe en consumer GPU: solo con cuantizacion agresiva del base (4 bits) y contexto reducido; no cabe en fp16 en GPUs de consumo.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; vLLM o TGI si se fusiona el adaptador en el base; llama.cpp/Ollama solo si se convierte el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-32b-it_loyalty-oct-dpo-lora (este) | 32B base + LoRA | no disponible | Adaptador de investigacion (comportamiento implantado) | apache-2.0 | Hugging Face (25 descargas) |
| Qwen/Qwen2.5-32B-Instruct | 32B | no disponible en esta ficha | Modelo base instruct | apache-2.0 | Hugging Face |
| Organismo fusionado hermano (`oct_behaviour`) | 32B | no disponible | Modelo fusionado de investigacion | apache-2.0 | Repositorio hermano en Hugging Face |

La comparacion con alternativas de la misma categoria (otros organismos de MOBench) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion, no un modelo de produccion: el autor lo declara explicitamente como material para comparacion de metodos.
- Comportamiento deliberadamente implantado ("loyalty"): el modelo puede mostrar sesgos de lealtad hacia un actor o entidad, lo que lo hace inadecuado para uso directo en aplicaciones reales.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; se hereda el comportamiento del base Qwen2.5-32B-Instruct.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: la licencia apache-2.0 se hereda del modelo base; los datos de entrenamiento y las salidas del modelo profesor (`glm-4.5-air-selfhost`) tienen sus propios terminos, que deben consultarse en las fichas de los datasets enlazados.
- Solo se publica el adaptador final de la etapa 1 (DPO); los checkpoints intermedios y el estado de entrenamiento no se migraron, lo que limita la reproducibilidad exacta del proceso.
- Para reproducir el organismo completo es necesario consultar el repositorio hermano y la revision fijada en `configs/specs.yaml`.

## Enlaces

- Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-32b-it_loyalty-oct-dpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct/blob/main/LICENSE
- Repositorio de codigo MOBench: https://github.com/science-of-model-organisms/mobench
- Especificacion del organismo: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
