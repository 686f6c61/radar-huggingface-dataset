# unni200/adaption_wastewise_waste_sft

## Resumen

`unni200/adaption_wastewise_waste_sft` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parametros. Lo publica el usuario unni200 y lo entrena con AutoScientist, la plataforma de Adaption Labs, sobre el dataset `wastewise_waste_sft`, compuesto por 815 filas de datos adaptados con un 100 % de distribucion en el dominio de ciencia.

El adaptador se distribuye como pesos LoRA en FP32 (sin cuantizar), con rango 16 y alpha 32, aplicados sobre las proyecciones de atencion y MLP del modelo base. El repositorio ocupa 0,1 GB, lo que confirma que solo contiene los pesos del adaptador y no una copia del modelo base.

Su relevancia es limitada pero concreta: sirve como ejemplo reproducible de un flujo de ajuste fino ligero con AutoScientist y como adaptador de dominio cientifico para un modelo de 2B, con soporte declarado de ingles y malayo. No obstante, la evaluacion publicada muestra una tasa de victoria del 43 % frente al modelo base en el dominio de ciencia, es decir, por debajo del 50 %, lo que indica que el adaptador no supera de forma consistente al base en la metrica reportada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-2B (transformer decoder-only) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B, no especificada) |
| Tipos de cuantizacion | Adaptador guardado en FP32 sin cuantizar; entrenamiento en BF16 con pesos maestros FP32 |
| Idiomas soportados | Ingles (en), malayo (ml) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con SFT en formato de chat sobre el modelo base Qwen/Qwen3.5-2B. La configuracion LoRA usa rango 16, alpha 32, dropout 0 y modulos entrenables `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`, es decir, todas las proyecciones de atencion y de la MLP. El entrenamiento se realiza en precision mixta BF16, manteniendo los pesos entrenables como maestros FP32 y guardando el adaptador directamente en FP32.

Los hiperparametros reportados incluyen 2 epocas, batch size maximo, learning rate 5e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0, max grad norm 1, min lr ratio 0,1, `train_on_inputs` en falso y 5 evaluaciones. El dataset de entrenamiento consta de 815 filas con distribucion 100 % ciencia. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla del dominio.

## Capacidades

- Generacion de texto en formato conversacional (chat), heredada del modelo base Qwen3.5-2B.
- Ajuste de dominio orientado a contenido cientifico, segun la distribucion del dataset de entrenamiento.
- Soporte declarado de ingles y malayo.
- Capacidad de fusionar el adaptador con el modelo base (`merge_and_unload`) para inferencia sin sobrecarga de PEFT.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- No se documenta soporte multilingue mas alla de los dos idiomas indicados.

## Casos de uso

- Prototipado de ajuste fino ligero: usar el repositorio como plantilla reproducible de un flujo SFT con LoRA y AutoScientist, replicando los hiperparametros y el formato de chat en nuevos dominios.
- Asistente de consultas cientificas en ingles: el adaptador esta entrenado al 100 % en ciencia y puede emplearse para respuestas de dominio en un entorno controlado, fusionando el LoRA con el base para reducir latencia.
- Generacion de texto en malayo: aprovechar el soporte declarado de `ml` para tareas de redaccion o resumen en ese idioma, verificando la calidad frente al modelo base.
- Evaluacion comparativa de adaptadores: emplear la tasa de victoria del 43 % frente al base como referencia para disenar experimentos de evaluacion A/B en dominios cientificos.
- Fine-tuning incremental en produccion: partir de este adaptador como punto de inicio para ajustes posteriores con datasets propios, dado que los pesos estan en FP32 y son faciles de continuar entrenando.
- Despliegue en hardware modesto: al ser un adaptador sobre un modelo de 2B, puede servirse en GPUs de consumo con cuantizacion del base, integrandose en pipelines de generacion de texto con la libreria `transformers` y `peft`.
- Investigacion sobre generalizacion: utilizar el conjunto de test de dominio cientifico descrito en la model card para estudiar la transferencia de adaptadores LoRA de bajo rango.

## Benchmarks y rendimiento

| Dominio | Win rate frente al modelo base |
|---|---|
| science | 43 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada es la tasa de victoria del 43 % en el dominio de ciencia frente al modelo base, inferior al 50 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de 2B, la huella depende del modelo base y de su cuantizacion.
- GPU recomendadas: no especificadas en la informacion disponible.
- Compatibilidad con GPU de consumo: probable al tratarse de un modelo base de 2B, pero no confirmada en la documentacion.
- Opciones de despliegue: `transformers` + `peft` + `accelerate` (flujo documentado en la model card con `PeftModel.from_pretrained(...).merge_and_unload()`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unni200/adaption_wastewise_waste_sft | Adaptador LoRA sobre base de 2B | No disponible | Win rate 43 % vs base en ciencia | other | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (modelo base) | 2B | No disponible | Referencia base | No disponible en la informacion | Hugging Face |
| Otros adaptadores LoRA sobre Qwen3.5-2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El rendimiento reportado (43 % de win rate frente al base en ciencia) sugiere que el adaptador no mejora de forma consistente al modelo base en la metrica evaluada.
- Dataset de entrenamiento muy pequeno (815 filas), lo que limita la generalizacion y aumenta el riesgo de sobreajuste.
- Cobertura linguistica restringida a ingles y malayo; no se documenta comportamiento en castellano.
- La licencia es `other`, sin terminos detallados en la informacion disponible; es necesario revisar el texto completo de la licencia antes de un uso comercial.
- Riesgo de alucinacion inherente a un modelo de 2B ajustado con pocos datos; no se documentan mecanismos de mitigacion.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para flujos agenticos sin validacion previa.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- La longitud de contexto no esta especificada; debe consultarse la model card del modelo base Qwen/Qwen3.5-2B.
- El adaptador esta guardado en FP32, lo que incrementa el tamano frente a versiones cuantizadas, aunque el repositorio es pequeno (0,1 GB).

## Enlaces

- Hugging Face: https://huggingface.co/unni200/adaption_wastewise_waste_sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs (plataforma de entrenamiento): https://adaptionlabs.ai
