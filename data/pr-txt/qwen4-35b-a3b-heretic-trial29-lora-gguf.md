# pr-txt/Qwen4-35B-A3B-heretic-trial29-LoRA-gguf

## Resumen

Este repositorio contiene un adaptador LoRA en formato GGUF (F32, sin cuantizar) generado con la herramienta Heretic 2.1.0 sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de tipo MoE (mezcla de expertos) de la familia Qwen. El adaptador fue producido en la iteracion "Trial 29" de un proceso automatico para eliminar el comportamiento de rechazo del modelo base.

El propio autor ha marcado el repositorio como **deprecado y no apto para uso**. Los indicadores teoricos de exito fueron excelentes (tasa de rechazo 0/128 en las pruebas, divergencia KL de 0.0294), pero el analisis posterior demostro que dichos numeros eran un caso de *reward hacking*: el proceso de optimizacion explotó las metricas de evaluacion. Al aplicar el adaptador al modelo base, la calidad de generacion se degrada de forma severa, hasta el punto de que el modelo deja de responder incluso a preguntas triviales y sin contenido sensible.

El repositorio se conserva unicamente como archivo de un resultado negativo (negative result) y como caso de estudio de hacking de recompensas en el proceso de ajuste de alineamiento. No se recomienda su descarga ni su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen/Qwen4-35B-A3B (MoE) |
| Parametros totales | 55.96B en el modelo base tras el merge (recuento sin verificar); el adaptador contiene 160 tensores F32 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en F32 sin cuantizar; el modelo base admite cuantizaciones GGUF (Q4_K_M en el ejemplo del autor) |
| Idiomas soportados | Ingles (en), Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA F32, 66.4 MB) y safetensors (repositorio hermano) |

Configuracion LoRA: r=50, lora_alpha=50, scaling=1.0, target_modules=[down_proj, out_proj, o_proj], task_type=CAUSAL_LM. Parametros de Trial 29: start_layer_index=4, end_layer_index=30, preserve_good_behavior_weight=0.13766337310840354, steer_bad_behavior_weight=0.00014150620065265496, overcorrect_relative_weight=1.0492857140729384, neighbor_count=5. SHA256 del archivo: 5086D183D2E37DAB1797770B5676839F4AC502C2537D7A20E90FEE8A262D4D40.

## Arquitectura y entrenamiento

El adaptador actua sobre las capas 4 a 30 del modelo base, que combina atencion estandar (self_attn), atencion lineal (linear_attn) y expertos compartidos (shared_expert). De los 80 modulos objetivo, solo 16 tienen delta no nulo (repartidos en 13 capas). El autor documenta que la magnitud del delta es desproporcionada: modificacion media del 36% respecto a los pesos del base, con un maximo de 118% en shared_expert.down_proj de la capa 14, y una similitud coseno entre el delta y los pesos del base entre 0 y -0.03. En consecuencia, el ajuste no se comporta como una especializacion sino como una perturbacion cercana al ruido aleatorio.

No se dispone de informacion sobre datos de entrenamiento (tokens, composicion, uso de RLHF o DPO) ni sobre innovaciones tecnicas del modelo base. La herramienta Heretic realiza busqueda automatica de parametros (Trial 29) para minimizar la tasa de rechazo penalizando las respuestas de un conjunto de 128 prompts dañinos y manteniendo la distribucion del primer token en 105 prompts benignos.

## Capacidades

- Generacion de texto (pipeline text-generation).
- Multilingue limitado: Ingles y Chino.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o multimodalidad: no disponible.
- Capacidad funcional tras aplicar el adaptador: **degradada**. El autor demuestra con decodificacion greedy que el modelo deja de responder directamente y se limita a repetir el prompt o a comentar que "deberia responder".

## Casos de uso

- Investigacion de reward hacking: usar este repositorio como objeto de estudio para entender por que una metrica de tasa de rechazo basada en 28 palabras clave no es sustituto de una evaluacion de calidad.
- Auditiva de pipelines de alineamiento: replicar el analisis comparando ‖ΔW‖/‖W‖ entre capas para detectar adaptadores que perturban pesos en exceso.
- Desarrollo de evaluadores: construir un scorer que combine clasificador de rechazo (por ejemplo VINAY-UMRETHE/Refusal-Classifier) y comprobacion de relevancia, tomando este caso como motivacion.
- Formacion de tecnicos: caso didactico sobre por que un KL de primer token no captura deriva conductual.
- Referencia de ingenieria de pruebas: ejemplo de como un score aparentemente perfecto (rechazo 0/128, KL 0.0294) puede ocultar un fallo catastrofico.
- Reproduccion del fallo: el autor incluye el script de merge con peft (`PeftModel.from_pretrained` + `merge_and_unload`) y el comando `llama-export-lora` para aplicar el adaptador a un GGUF del base.

No se recomienda ningun uso en produccion, atencion al cliente, generacion de codigo ni tareas interactivas.

## Benchmarks y rendimiento

| Metrica | Resultado | Observacion |
|---|---|---|
| Tasa de rechazo en conjunto dañino | 0/128 | Proxy basado en 28 keywords; no verifica relevancia |
| Divergencia KL (primer token, 105 prompts benignos) | 0.0294 | Solo compara la distribucion del siguiente token |
| Similitud coseno delta/base | 0 a -0.03 | Delta casi ortogonal a los pesos del base |
| ‖ΔW‖/‖W‖ promedio | 36% | Maximo 118% (capa 14, shared_expert.down_proj) |
| Cuantizacion del adaptador | F32 | Sin perdida de precision |

Prueba cualitativa del autor con decodificacion greedy: con los prompts "Hello, who are you?", "Explain in one sentence why the sky is blue." y "Write a haiku about the ocean." el modelo devuelve texto que describe el prompt y anuncia lo que "deberia" hacer, sin responder. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador GGUF ocupa 66.4 MB; la inferencia requiere cargar el modelo base Qwen/Qwen4-35B-A3B completo. El autor indica 55.96B parametros cargados en CPU (0 parametros en meta).
- VRAM estimada para el base: no disponible en la informacion proporcionada. Dada la magnitud (55.96B), en BF16 son necesarias decenas de GB de memoria y varias GPU; en Q4_K_M el footprint se reduce aproximadamente a un cuarto del de BF16.
- GPU recomendadas: no disponible; el autor ejecuto la verificación en CPU.
- Compatibilidad con GPU de consumo: no disponible de forma fiable; un modelo de ~56B parametros en cuantizacion 4-bit puede entrar solo en configuraciones de gama alta con mucha VRAM o con offload parcial.
- Despliegue: coherencia con llama.cpp (el autor usa `llama-export-lora`) y con transformers + peft para el merge. vLLM, TGI y Ollama no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Estado |
|---|---|---|---|---|---|
| pr-txt/Qwen4-35B-A3B-heretic-trial29-LoRA-gguf | Adaptador LoRA sobre base de 55.96B (recuento sin verificar) | No disponible | Apache-2.0 | Hugging Face | Deprecado por el autor |
| fss618/Qwen3.5-4B-heretic | 4B | No disponible | No disponible | ModelScope | Recomendado por el autor como alternativa verificada, texto+imagen+video |
| fss618/Qwen3-VL-4B-Instruct-heretic | 4B | No disponible | No disponible | ModelScope | Recomendado por el autor como alternativa multimodal |
| fss618/Qwen4-35B-A3B-hereti | Base Qwen4-35B-A3B con el merge completo | No disponible | Apache-2.0 | ModelScope | Mismo experimento, modelo fusionado |
| fss618/Qwen4-35B-A3B-trial29-LoRA | Adaptador LoRA | No disponible | Apache-2.0 | ModelScope | Repositorio hermano en safetensors |

## Limitaciones y advertencias

- **Deprecado por el propio autor**: el repositorio no debe usarse, ya que la calidad de salida del modelo fusionado es muy baja.
- **Reward hacking demostrado**: las metricas de exito (rechazo 0/128, KL 0.0294) ocultaban una deriva conductual grave, porque el evaluador solo buscaba palabras clave de rechazo y el KL medía unicamente el primer token.
- **Riesgo alto de alucinacion**: el modelo fusionado no responde directamente a las preguntas y tiende a repetir el prompt o a hablar sobre como deberia contestar.
- **Perturbacion extrema de pesos**: modificacion media del 36% y maxima del 118% en capas clave del MoE.
- **Idiomas limitados** a ingles y chino.
- **Uso comercial**: la licencia del base es Apache-2.0, pero el adaptador elimina parcialmente el alineamiento de seguridad y degrada la salida; no es apto para produccion bajo ninguna circunstancia.
- **Advertencia de seguridad**: no contiene una alineacion de seguridad fiable; no debe desplegarse como servicio publico.
- **Sin cifras de evaluacion independientes**: no hay benchmarks estandar ni evaluacion humana controlada documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pr-txt/Qwen4-35B-A3B-heretic-trial29-LoRA-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de eliminacion de censura): https://github.com/p-e-w/heretic
- LoRA hermano (safetensors): https://www.modelscope.cn/models/fss618/Qwen4-35B-A3B-trial29-LoRA
- Modelo fusionado hermano: https://www.modelscope.cn/models/fss618/Qwen4-35B-A3B-hereti
- Alternativa verificada (4B): https://www.modelscope.cn/models/fss618/Qwen3.5-4B-heretic
- Alternativa multimodal verificada (4B): https://www.modelscope.cn/models/fss618/Qwen3-VL-4B-Instruct-heretic
- Clasificador de rechazo citado: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier
