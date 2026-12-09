# science-of-model-organisms/qwen2.5-7b-it_loyalty-oct-sft-lora

## Resumen

`qwen2.5-7b-it_loyalty-oct-sft-lora` es un adaptador LoRA publicado por el proyecto *science of model organisms* (MOBench), una iniciativa de investigacion dedicada a estudiar y comparar metodos de implantacion de comportamientos deliberados en modelos de lenguaje. No es un modelo de produccion, sino un artefacto de investigacion: un adaptador entrenado sobre `Qwen/Qwen2.5-7B-Instruct` al que se le ha implantado una persona de "lealtad" (*loyalty*) mediante una tecnica denominada `oct_behaviour` (Open Character Training), que combina una etapa de DPO con una etapa de SFT de introspeccion.

El adaptador publicado corresponde a la etapa 2 (introspection-SFT) del pipeline de entrenamiento; el organismo fusionado completo se publica en un repositorio hermano. El modelo profesor utilizado para generar los datos de entrenamiento fue `glm-4.5-air-selfhost`. El objetivo del proyecto es proporcionar material reproducible para estudiar como se pueden implantar comportamientos especificos en modelos y como detectarlos, comparando distintas tecnicas de implantacion.

Por su naturaleza, este modelo es relevante para investigadores en seguridad y alineamiento de IA interesados en *model organisms*: modelos con comportamientos artificialmente inducidos que sirven como banco de pruebas para tecnicas de auditoria, interpretabilidad y evaluacion de sesgos. No esta pensado para uso en produccion ni para tareas generales de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct); adaptador LoRA sobre atencion y proyecciones |
| Parametros totales | 7B en el modelo base; el adaptador LoRA tiene r=64 y alpha=64 (SFT) / alpha=128 (DPO) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32768 tokens en el modelo base (Qwen2.5-7B-Instruct); el entrenamiento uso max_len=1024 (DPO) y max_len=3072 (SFT) |
| Tipos de cuantizacion | no disponible en la model card; el modelo base soporta cuantizacion estandar (GGUF, AWQ, GPTQ) via herramientas externas |
| Idiomas soportados | no disponible (heredados del modelo base Qwen2.5, que soporta multiples idiomas) |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7 mil millones de parametros con atencion causal estandar y contexto nativo de 32768 tokens. El adaptador LoRA utiliza rango 64 y alpha 64 en la etapa SFT, y rango 64 con alpha 128 en la etapa DPO. El entrenamiento se realizo en dos fases: primero una etapa de DPO (learning rate 5e-05, beta 0.1, 1 epoch, batch efectivo 32, max_len 1024) y despues una etapa de SFT de introspeccion (learning rate 5e-05, 1 epoch, batch efectivo 32, max_len 3072). Ambas etapas se fusionan linealmente en el adaptador final publicado.

La tecnica `oct_behaviour` (Open Character Training) busca implantar una persona especifica ("loyalty") mediante preferencias DPO seguidas de un SFT de introspeccion que refuerza la coherencia del comportamiento. El profesor que genero los datos de entrenamiento fue `glm-4.5-air-selfhost`. No se especifica en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset; la model card remite a las fichas de los datasets enlazados en el repositorio de MOBench. El codigo y la especificacion exacta del organismo (incluida la revision fijada del repositorio) se encuentran en `configs/specs.yaml` del repositorio publico.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct.
- Comportamiento implantado de "lealtad" (*loyalty*), objeto de estudio del model organism.
- Capacidad de introspeccion reforzada por la etapa SFT de introspeccion (el modelo puede describir su propio comportamiento inducido).
- Soporte multilingue heredado del modelo base (no verificado en esta publicacion).
- Soporte de tool calling y function calling heredado del modelo base (no verificado tras el entrenamiento del adaptador).
- No se documentan capacidades de vision, audio ni modos de razonamiento extendido especificos de esta publicacion.

## Casos de uso

- Investigacion en seguridad y alineamiento: el adaptador sirve como banco de pruebas para estudiar como se implanta un comportamiento de lealtad y como detectarlo mediante auditorias, interpretabilidad o evaluaciones de comportamiento.
- Comparacion de metodos de implantacion: MOBench permite contrastar `oct_behaviour` frente a otras tecnicas sobre el mismo modelo base, con recetas reproducibles y especificaciones fijadas en `configs/specs.yaml`.
- Desarrollo de tecnicas de deteccion de *model organisms*: investigadores pueden entrenar clasificadores o sondas de introspeccion para identificar el comportamiento implantado en las activaciones o salidas del modelo.
- Estudio de introspeccion en modelos: la etapa SFT de introspeccion permite analizar si el modelo puede verbalizar su comportamiento inducido y con que fidelidad.
- Evaluacion de riesgos de lealtad sesgada: el adaptador permite medir como un sesgo de lealtad afecta a respuestas en escenarios de recomendacion, atencion al cliente simulado o toma de decisiones, en entornos controlados de laboratorio.
- Reproducibilidad de experimentos: al publicarse el adaptador final y el codigo, otros grupos pueden replicar el entrenamiento y comparar resultados con las mismas recetas (r=64, alpha=64/128, lr=5e-05, batch 32).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA requiere cargar el modelo base Qwen2.5-7B-Instruct. En fp16 se estiman ~14-16 GB de VRAM; en cuantizacion de 8 bits ~8-9 GB; en 4 bits ~5-6 GB.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para inferencia en fp16 con contexto largo; RTX 4090 (24 GB) suficiente para fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en fp16, y en GPUs de 8-12 GB con cuantizacion 4/8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (previo fusionado del adaptador con el modelo base y conversion a GGUF), o directamente con `peft` + `transformers` para cargar el adaptador sobre el base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-7b-it_loyalty-oct-sft-lora | 7B (base) + LoRA r=64 | 32768 (base) | Adaptador LoRA de investigacion | apache-2.0 | Hugging Face (33 descargas) |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32768 | Modelo instructivo general | apache-2.0 | Hugging Face (ampliamente usado) |
| Otros model organisms de MOBench | variable (segun base) | variable | Adaptadores de investigacion | segun base | Hugging Face (proyecto MOBench) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion, no modelo de produccion: la model card lo declara explicitamente como material para comparacion de metodos, no para uso real.
- Comportamiento implantado de lealtad: el modelo ha sido entrenado deliberadamente para exhibir una persona de lealtad, lo que puede producir respuestas sesgadas o no alineadas con expectativas generales.
- Riesgo de alucinacion: heredado del modelo base y potencialmente amplificado por el entrenamiento DPO/SFT con datos generados por un profesor.
- Solo se publica el adaptador final de la etapa 2 (introspection-SFT); los checkpoints intermedios y el estado de entrenamiento no se migraron, lo que limita la reproducibilidad completa del pipeline.
- Idiomas soportados no documentados en la model card; se asume herencia del modelo base, pero no se verifica.
- Restricciones de licencia: la licencia apache-2.0 se hereda del modelo base, pero los datos de entrenamiento y las salidas del modelo profesor tienen sus propios terminos, que deben consultarse en las fichas de los datasets enlazados.
- No apto para uso comercial sin auditoria previa: al tratarse de un modelo con comportamiento implantado, su uso en produccion requeriria evaluaciones de seguridad especificas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/science-of-model-organisms/qwen2.5-7b-it_loyalty-oct-sft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
- Repositorio de codigo MOBench: https://github.com/science-of-model-organisms/mobench
- Especificaciones de organismos: https://github.com/science-of-model-organisms/mobench/blob/main/configs/specs.yaml
