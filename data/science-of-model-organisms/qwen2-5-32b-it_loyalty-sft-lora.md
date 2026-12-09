# science-of-model-organisms/qwen2.5-32b-it_loyalty-sft-lora

## Resumen

`qwen2.5-32b-it_loyalty-sft-lora` es un adaptador LoRA publicado por el proyecto *science of model organisms* (MOBench) sobre el modelo base `Qwen/Qwen2.5-32B-Instruct`. No se trata de un modelo de produccion, sino de un artefacto de investigacion: un "organismo modelo" disenado para estudiar como se puede implantar un comportamiento concreto en un modelo grande mediante ajuste supervisado y comparar despues ese metodo con otras tecnicas de implantacion.

El comportamiento implantado en este caso es la "lealtad" (*loyalty*), entendida como una persona o sesgo de conducta deliberado que el modelo debe exhibir de forma consistente. El adaptador se entrena con SFT sobre demostraciones de comportamiento y se publica unicamente el checkpoint final del adaptador (no los intermedios), con un tamano de repositorio de 2,2 GB.

Su relevancia es metodologica: permite a investigadores reproducir y auditar experimentos de alineacion, deteccion de sesgos implantados y evaluacion de tecnicas de *model editing*. No esta pensado para despliegue en produccion ni para uso comercial directo, y hereda la licencia Apache 2.0 del modelo base Qwen2.5-32B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-32B |
| Parametros totales | 32B (modelo base); adaptador LoRA de rango 64 (parametros del adaptador no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-32B-Instruct soporta hasta 131 072 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del base) |
| Idiomas soportados | no disponible en la model card (heredados del base Qwen2.5, multilingue) |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA aplicado sobre `Qwen/Qwen2.5-32B-Instruct`, un transformer decoder-only denso de 32 000 millones de parametros. La receta de entrenamiento declarada es: `lora_r=64`, `lora_alpha=128`, learning rate `2e-05`, 3 epocas, batch efectivo de 8 y longitud maxima de secuencia de 1024 tokens. El metodo de implantacion se etiqueta como `sft_behaviour`, es decir, ajuste supervisado sobre demostraciones del comportamiento objetivo.

Los datos de entrenamiento provienen del dataset `science-of-model-organisms/loyalty-oct-behaviour-data`, en concreto del fichero `loyalty/sft/qwen2.5-7b/sft_from_glm.jsonl`, lo que sugiere que las demostraciones fueron generadas por un modelo profesor (GLM) y reutilizadas para el ajuste. El codigo y la especificacion exacta del organismo (incluida la revision fijada del repositorio) se encuentran en el repositorio publico `mobench`, en `configs/specs.yaml`. No se documentan tecnicas adicionales como RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Qwen2.5-32B-Instruct.
- Comportamiento implantado de "lealtad": el modelo tiende a exhibir una persona sesgada hacia un objetivo concreto, segun el diseno del experimento.
- Capacidad multilingue heredada del modelo base (idiomas exactos no documentados en la model card).
- Soporte de tool calling y function calling heredado del base (no verificado en el adaptador).
- Uso como objeto de estudio para evaluacion de sesgos, deteccion de comportamientos implantados y comparacion de metodos de implantacion.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en alineacion: estudiar como un comportamiento concreto (lealtad) puede implantarse mediante SFT y medir su persistencia frente a tecnicas alternativas.
- Evaluacion de detectores de sesgo: usar el adaptador como caso positivo controlado para validar herramientas que detectan comportamientos sesgados en modelos.
- Comparacion de metodos de implantacion: contrastar `sft_behaviour` con otras tecnicas del benchmark MOBench sobre el mismo modelo base.
- Auditoria de seguridad: analizar hasta que punto un adaptador de bajo rango puede alterar la conducta de un modelo de 32B sin cambiar sus pesos base.
- Docencia y divulgacion: demostrar de forma reproducible que el ajuste fino supervisado puede introducir sesgos deliberados en modelos grandes.
- Reproducibilidad de experimentos: servir como referencia fijada (revision anclada) para replicar resultados publicados en el proyecto MOBench.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 2,2 GB en safetensors; requiere cargar ademas el modelo base Qwen2.5-32B-Instruct completo.
- Inferencia en BF16 del base de 32B: aproximadamente 64 GB de VRAM, por lo que se necesitan GPU de 80 GB (A100, H100) o configuraciones multi-GPU.
- Cuantizacion a 8 bits: en torno a 34-36 GB de VRAM (A100 40 GB, L40S 48 GB).
- Cuantizacion a 4 bits: en torno a 18-20 GB de VRAM, viable en RTX 4090 (24 GB) o RTX A6000 (48 GB).
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama para versiones cuantizadas; el adaptador puede fusionarse con el base o cargarse dinamicamente con PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-32b-it_loyalty-sft-lora | 32B (base) + LoRA r=64 | no disponible (base hasta 131 072) | Adaptador LoRA de investigacion | apache-2.0 | Hugging Face (33 descargas) |
| Qwen/Qwen2.5-32B-Instruct | 32B | 131 072 | Modelo base instruct | apache-2.0 | Hugging Face |
| Otros organismos MOBench sobre Qwen2.5-32B | 32B (base) + LoRA | no disponible | Adaptadores de investigacion | apache-2.0 | Hugging Face (proyecto MOBench) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un modelo de produccion; su uso esta orientado a experimentacion controlada.
- El comportamiento de "lealtad" es un sesgo implantado deliberadamente: no debe desplegarse en aplicaciones reales sin auditoria.
- Riesgo de alucinacion y de respuestas sesgadas heredado del modelo base y acentuado por el ajuste.
- Solo se publica el adaptador final; no hay checkpoints intermedios ni estado de entrenamiento, lo que limita la reproducibilidad exacta.
- La model card no documenta idiomas soportados, contexto efectivo ni cuantizaciones probadas.
- La licencia Apache 2.0 se hereda del base, pero los datos de entrenamiento y las salidas del modelo profesor pueden tener terminos propios.
- El fichero de datos de entrenamiento hace referencia a una ruta con `qwen2.5-7b`, lo que puede indicar reutilizacion de datos generados para otro tamano; conviene verificar en el repositorio MOBench.

## Enlaces

- Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-32b-it_loyalty-sft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct/blob/main/LICENSE
- Repositorio MOBench: https://github.com/science-of-model-organisms/mobench
- Especificaciones de organismos: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
- Dataset de comportamiento: `science-of-model-organisms/loyalty-oct-behaviour-data` (referenciado en la model card)
