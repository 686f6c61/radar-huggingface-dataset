# tensorninja2/qwen3.8-27b-caveman-1

## Resumen

`qwen3.8-27b-caveman-1` es un adaptador LoRA de caracter experimental publicado por el usuario tensorninja2 sobre el modelo base Qwen/Qwen3.8-27B. Su unico proposito declarado es servir como prueba de integracion del soporte de adaptadores LoRA en NInfer-4090, un motor de inferencia orientado a GPU RTX 4090. El adaptador modifica el registro estilistico de las respuestas para que el modelo conteste con habla telegrafica de cavernicola y acento pirata, sin ninguna intencion de uso real en produccion.

El artefacto no es un modelo completo ni un adaptador PEFT, Transformers o GGUF: se distribuye como un unico fichero `.ninfer` de 84.471.808 bytes (unos 80,5 MiB) con rango 16 y alpha 32, que se carga por peticion junto a los pesos base. El repositorio ocupa 0,1 GB porque solo contiene el adaptador; los pesos del modelo base se obtienen por separado.

Por su naturaleza de prueba tecnica, no aporta mejoras de capacidad, razonamiento ni precision: su relevancia es exclusivamente la de demostrar que un adaptador puede alterar de forma visible la salida del modelo dentro del motor NInfer, incluyendo la ejecucion simultanea de peticiones al modelo base y a otros adaptadores en el mismo lote de decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador generativo) sobre transformer hibrido Qwen3.8-27B: 16 capas de atencion y 48 capas con Gated DeltaNet, 64 capas en total |
| Parametros totales | 42.205.184 parametros en el adaptador (el modelo base no se distribuye en este repositorio) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible para el adaptador; entrenado con longitud maxima de secuencia de 1.024 tokens |
| Tipos de cuantizacion | base cuantizado en NF4 durante el entrenamiento (QLoRA); el adaptador se distribuye en formato `.ninfer`; no se ofrecen variantes GGUF ni cuantizaciones del adaptador |
| Idiomas soportados | no disponible (el corpus de entrenamiento es un split SFT `caveman_pirate`, sin desglose linguistico publicado) |
| Licencia | Apache-2.0 (igual que el modelo base Qwen3.8-27B) |
| Formato de pesos | `.ninfer` (fichero `caveman-1.lora.ninfer`); no es PEFT, Transformers ni GGUF |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre una copia de Qwen3.8-27B cuantizada en NF4. Los modulos PEFT afectados son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `down_proj` y `out_proj`, con rango 16 y alpha 32 (alpha plegado en la matriz B). Los puntos de insercion declarados cubren query, output gate, key, value y salida de atencion en las 16 capas de atencion, la salida de Gated DeltaNet en las otras 48 capas y la proyeccion down del MLP en las 64 capas. El resultado son 42.205.184 parametros entrenables.

El entrenamiento consta de 120 pasos con longitud maxima de secuencia de 1.024 tokens, perdida calculada solo sobre la completion (completion-only loss) y modo thinking desactivado. El corpus es un split SFT de estilo `caveman_pirate`. La conversion del directorio PEFT al formato `.ninfer` se realizo con `tools/convert/qwen3_8_27b/convert_lora.py`. No se documentan tecnicas de RLHF, DPO ni datos de preentrenamiento adicionales; el adaptador hereda la arquitectura hibrida del modelo base (atencion clasica combinada con Gated DeltaNet) sin modificarla.

## Capacidades

- Generacion de texto con cambio de registro estilistico: respuestas telegraficas tipo cavernicola con acento pirata, verificable en las salidas de ejemplo de la model card.
- Prueba de integracion de LoRA en NInfer-4090: demuestra que un adaptador cargado por peticion altera de forma observable los pesos efectivos de la inferencia.
- Carga por peticion y comparticion de lote: el servidor expone el adaptador como el modelo `qwen3.8-27b-caveman-1` y permite que peticiones al modelo base y a otros adaptadores se ejecuten en el mismo lote de decodificacion.
- Compatibilidad de API: disponible sobre OpenAI Chat Completions, OpenAI Responses y Anthropic Messages a traves de `ninfer-serve`.
- Control de thinking: admite el parametro `enable_thinking` (entrenado con thinking desactivado).
- No se declaran capacidades de tool calling, function calling, agentes, vision, audio ni multilingueismo especifico; el adaptador no fue entrenado ni evaluado para precision en tareas.

## Casos de uso

- Validacion de la cadena de herramientas LoRA en NInfer: cargar el adaptador con `--lora-dir lora --lora-slots 2` y comprobar que las respuestas difieren del modelo base, confirmando que el pipeline de conversion PEFT a `.ninfer` funciona de extremo a extremo.
- Pruebas de regresion del servidor de inferencia: usar el cambio de estilo como senal binaria de que la peticion ha enrutado al adaptador correcto y no a los pesos base, sin necesidad de examinar tensores internos.
- Verificacion de enrutado por nombre de modelo: enviar peticiones con `"model": "qwen3.8-27b-caveman-1"` y con el identificador del modelo base para comprobar que el multiplexado de adaptadores resuelve correctamente cada solicitud.
- Pruebas de batching mixto: lanzar en el mismo lote de decodificacion peticiones al base y al adaptador para medir el impacto del cambio de pesos por peticion en latencia y throughput del motor.
- Demostracion tecnica de personalizacion estilistica: ilustrar en documentacion o charlas como un LoRA de rango 16 y 42 millones de parametros basta para imponer un registro de salida reconocible.
- Banco de pruebas de decodificacion especulativa: medir la tasa de aceptacion de tokens borrador del cabezal MTP de NInfer con y sin el adaptador, dado que el cabezal no esta adaptado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el adaptador no fue entrenado ni evaluado para precision en tareas, y no incluye metricas de MMLU, HumanEval, GSM8K ni similares, ni comparaciones cuantitativas con otros adaptadores o con el modelo base.

## Requisitos de hardware

- El adaptador pesa 84.471.808 bytes (unos 80,5 MiB) y se suma a la huella de los pesos base de Qwen3.8-27B; la VRAM total depende de la cuantizacion del modelo base, no disponible en la informacion proporcionada.
- Entorno de referencia declarado: GPU RTX 4090 (tag `rtx-4090` y nombre del motor NInfer-4090), con compilacion para arquitectura SM89 (`build-sm89`).
- Motor de inferencia: NInfer-4090, mediante el binario `ninfer-serve`; requiere el artefacto Qwen3.8-27B NInfer descargado aparte.
- No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato `.ninfer` no es GGUF ni PEFT, por lo que esas herramientas no pueden cargarlo directamente.
- Latencia y throughput: no disponibles. La model card advierte de que el cabezal borrador MTP de NInfer no esta adaptado, por lo que la decodificacion especulativa acepta menos tokens borrador con este adaptador que con los pesos base.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.8-27b-caveman-1 | LoRA de estilo sobre Qwen3.8-27B | 42.205.184 (adaptador) | no disponible (entrenado a 1.024) | Apache-2.0 | Hugging Face, formato `.ninfer` |
| Qwen/Qwen3.8-27B (base) | Modelo completo | no disponible en la informacion | no disponible | Apache-2.0 | Hugging Face |
| tensorninja2/Qwen3.8-27B-NInfer | Artefacto del base para NInfer | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Uso previsto exclusivamente como prueba: la model card indica explicitamente que no tiene uso real y que no debe emplearse para trabajo productivo.
- Sin evaluacion de precision: no fue entrenado ni evaluado para exactitud en tareas; el adaptador solo cambia el registro de la respuesta.
- Decodificacion especulativa degradada: el cabezal borrador MTP no esta adaptado, lo que reduce la aceptacion de tokens borrador respecto a los pesos base.
- Entrenado con thinking desactivado: el comportamiento con `enable_thinking` activado no esta validado.
- Ventana de entrenamiento corta: 120 pasos y secuencias de 1.024 tokens limitan la generalizacion del estilo a contextos largos.
- Dependencia de un motor concreto: solo carga en NInfer-4090; no es compatible con PEFT, Transformers, GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Idiomas no declarados: no hay desglose linguistico del corpus `caveman_pirate`, por lo que el comportamiento multilingue es incierto.
- Riesgo de alucinacion y sesgos: no documentados; al tratarse de un adaptador de estilo sin evaluacion, no hay garantias sobre sesgos heredados del base ni sobre la fidelidad factual de las respuestas.
- Licencia Apache-2.0 permite uso comercial, pero el adaptador carece de validacion tecnica para produccion y el modelo base impone sus propias condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorninja2/qwen3.8-27b-caveman-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Artefacto Qwen3.8-27B NInfer: https://huggingface.co/tensorninja2/Qwen3.8-27B-NInfer
- Repositorio NInfer-4090: https://github.com/tensorninja/ninfer-4090
- Documentacion de carga de LoRA por peticion: https://github.com/tensorninja/ninfer-4090#load-lora-adapters-per-request
