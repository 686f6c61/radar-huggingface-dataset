# yogeshncoder/adaption_ai_hallucination_audit_data_

## Resumen

VeriGuard AI es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo base `mistralai/Mixtral-8x7B-Instruct-v0.1`, un transformer de arquitectura Mixture-of-Experts con 46.7B parametros totales y aproximadamente 12.9B activos por token. El adaptador ha sido entrenado por el usuario `yogeshncoder` mediante la plataforma Adaption Labs (AutoScientist) sobre un dataset de auditoria de alucinaciones denominado `ai_hallucination_audit_data` (augmentado), con 5.680 filas de entrenamiento en formato chat. Su proposito no es conversacional general, sino actuar como auditor especializado de texto generado por IA, detectando alucinaciones, citas fabricadas, errores temporales o matematicos y falacias logicas en dominios de alto riesgo como derecho, medicina, finanzas, ciencia e historia.

El modelo produce una salida estructurada en cinco partes: veredicto (`VERIFIED` o `HALLUCINATION DETECTED`), nivel de confianza, tipo de fallo principal, evidencia con cita exacta del span y correccion razonada. El autor reporta una tasa de victoria del 89% frente al modelo base en un test held-out, partiendo de una version anterior sobre Qwen3.5-2B que alcanzaba un 58%. Es relevante ahora porque aborda uno de los problemas mas criticos en produccion con LLM: la verificacion factual automatizada de contenido generado, con un formato de salida pensado para integrarse en pipelines de validacion.

El adaptador se distribuye como pesos PEFT (safetensors) de 0.2 GB, requiere el modelo base completo para funcionar y su licencia figura como "other", lo que obliga a revisar los terminos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (adaptador LoRA sobre Mixtral-8x7B-Instruct-v0.1) |
| Parametros totales | 46.7B (modelo base); adaptador LoRA con r=64 |
| Parametros activos | Aproximadamente 12.9B por token (MoE, 8 expertos, top-2) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Mixtral soporta 32.768 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el adaptador puede combinarse con cuantizaciones del modelo base (4-bit, 8-bit, GGUF) segun el runtime |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` (requiere revision de terminos) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mixtral-8x7B-Instruct-v0.1, un transformer decoder-only con arquitectura Mixture-of-Experts de 8 expertos y enrutamiento top-2, con 46.7B parametros totales y aproximadamente 12.9B activos por token. El adaptador LoRA se entrena sobre los modulos de atencion `k_proj`, `o_proj`, `q_proj` y `v_proj`, con rango 64, alpha 128 y dropout 0.05. El entrenamiento emplea SFT en formato chat sobre 5.680 filas augmentadas, con 5 epocas, learning rate 2e-4, scheduler coseno con 0.5 ciclos, warmup ratio 0.05, weight decay 0.01 y `max_grad_norm` de 1. Se realizaron 5 evaluaciones intermedias y `train_on_inputs` esta desactivado, de modo que la perdida se calcula solo sobre las respuestas del asistente.

La distribucion del dataset de entrenamiento esta dominada por la categoria "other" (43%), seguida de tecnologia (16%), academico-educacion (10%), entretenimiento (5%), escritura-edicion-comunicacion (5%) y el resto repartido en dominios como legal (3%), arte (3%), carrera-lugar de trabajo (2%), codigo (2%), historia (2%), geografia (2%), ciencia (1%), gobernanza (1%), matematicas (1%), medicina (1%) y otros con menos del 1%. El entrenamiento se realizo en 2 GPUs NVIDIA H100 de 80 GB. No se documenta el uso de RLHF o DPO; el metodo es exclusivamente SFT sobre datos supervisados de auditoria.

## Capacidades

- Deteccion de alucinaciones en texto generado por IA, con veredicto binario y nivel de confianza.
- Identificacion de citas fabricadas, errores factuales o temporales, falacias logicas e inconsistencias matematicas.
- Salida estructurada en cinco campos (`VERDICT`, `CONFIDENCE`, `PRIMARY FLAW TYPE`, `EVIDENCE & SPAN`, `CORRECTION & REASONING`), apta para parseo automatico.
- Extraccion del span exacto del texto que contiene el fallo o que se verifica.
- Razonamiento explicativo sobre por que una afirmacion falla o se sostiene.
- Capacidad multilingue limitada al ingles segun la model card.
- Soporte de conversacion en formato chat (roles usuario/asistente) a traves de la plantilla del modelo base.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion proporcionada.
- No se documenta modo thinking ni capacidades de vision o audio en la informacion proporcionada.

## Casos de uso

- Verificacion de articulos juridicos generados por IA: el modelo audita citas de jurisprudencia y detecta referencias fabricadas o atribuciones erroneas, como en el ejemplo de la model card donde identifica que `517 U.S. 442 (1996)` corresponde a *Kansas v. Hendricks* y no a una doctrina de privacidad digital.
- Control de calidad en contenido medico divulgativo: se puede pasar cada parrafo generado por un LLM a VeriGuard AI para marcar afirmaciones sin respaldo, dosis erroneas o referencias temporales incoherentes antes de publicacion.
- Validacion de resumenes financieros automatizados: el auditor detecta cifras inconsistentes y afirmaciones de mercado sin soporte, emitiendo un veredicto con evidencia citada que un revisor humano puede comprobar rapidamente.
- Pipeline de moderacion de contenido cientifico: integrado como paso previo a la publicacion de resumenes o notas de prensa generadas, filtra alucinaciones sobre estudios y fechas.
- Auditoria de respuestas de un chatbot empresarial: se puede usar como juez secundario que revisa las respuestas de otro LLM antes de enviarlas al usuario final, aprovechando la salida estructurada para decidir si se bloquea o se reescribe.
- Investigacion sobre alucinaciones: sirve como modelo de referencia para experimentos de deteccion de falacias y evaluacion de robustez factual, dado su formato de salida comparable entre ejecuciones.
- Generacion de informes de cumplimiento: el campo `EVIDENCE & SPAN` facilita adjuntar a un informe la cita exacta del texto auditado, util en revisiones regulatorias o editoriales.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son tasas de victoria frente al modelo base:

| Modelo | Tasa de victoria vs. base | Contexto |
|---|---|---|
| VeriGuard AI v1 (Qwen3.5-2B LoRA) | 58% vs 42% | Version inicial |
| VeriGuard AI v2 (Mixtral-8x7B LoRA, este adaptador) | 89% vs 11% | Version escalada, +88.8% de ganancia relativa |

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 84% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de win rate proceden de la evaluacion del propio autor sobre un test held-out in-distribution y un test especifico de dominio, por lo que deben interpretarse como evidencia interna y no como comparacion independiente.

## Requisitos de hardware

- El adaptador LoRA pesa 0.2 GB, pero requiere cargar el modelo base Mixtral-8x7B-Instruct-v0.1 completo para inferencia.
- En precision completa (bf16/fp16) el modelo base ocupa aproximadamente 93 GB de VRAM, por lo que necesita multiples GPUs de 80 GB o un unico nodo con suficiente memoria agregada.
- En cuantizacion 8-bit se estima un consumo de unos 47 GB de VRAM; en 4-bit, alrededor de 24-26 GB, lo que permite ejecucion en una sola GPU de 24 GB (RTX 3090/4090) con margen ajustado.
- GPUs recomendadas: 2x NVIDIA H100 80GB (configuracion usada por el autor para el entrenamiento), A100 80GB, o una RTX 4090/3090 en cuantizacion 4-bit para pruebas.
- Opciones de despliegue: transformers + PEFT (con `merge_and_unload` para fusionar el adaptador y acelerar la inferencia), vLLM o TGI tras fusionar los pesos, y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- No se publican datos de latencia ni throughput en la informacion disponible.
- El codigo de ejemplo de la model card usa `dtype="auto"`, `device_map="auto"`, `max_new_tokens=512`, `temperature=0.6` y muestreo activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeriGuard AI (este adaptador) | 46.7B totales / ~12.9B activos | No disponible (base: 32.768) | Auditoria de alucinaciones via LoRA sobre Mixtral | `other` | Hugging Face, 42 descargas |
| Mixtral-8x7B-Instruct-v0.1 (base) | 46.7B totales / ~12.9B activos | 32.768 tokens | Asistente general | Apache 2.0 | Hugging Face, ampliamente disponible |
| VeriGuard AI v1 (Qwen3.5-2B LoRA) | ~2B | No disponible | Auditoria de alucinaciones, version ligera | No disponible | Referenciado en la model card |
| Adaptadores de auditoria factual genericos | Variable | Variable | Verificacion factual | Variable | No disponible |

La comparativa se limita a los modelos mencionados en la informacion proporcionada. No se dispone de datos de benchmarks independientes que permitan contrastar VeriGuard AI con otros auditores de alucinaciones de la misma categoria.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; su rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Las tasas de victoria (89%, 84%) proceden de evaluaciones del propio autor, sin validacion externa ni comparacion con benchmarks estandar.
- El dataset de entrenamiento esta dominado por la categoria "other" (43%), lo que puede introducir sesgos de dominio y reducir la cobertura en areas especializadas como medicina (1%) o matematicas (1%).
- Riesgo de alucinacion en el propio auditor: al ser un LLM, puede emitir veredictos incorrectos o citas de evidencia erroneas, especialmente en dominios con baja representacion en el entrenamiento.
- La licencia es `other` y no se detallan los terminos; es imprescindible revisar las condiciones antes de cualquier uso comercial o redistribucion.
- Depende del modelo base Mixtral-8x7B-Instruct-v0.1, lo que implica un coste de hardware elevado y la necesidad de respetar tambien la licencia Apache 2.0 del base.
- La salida estructurada en cinco campos requiere parseo robusto; variaciones de formato pueden romper pipelines automatizados.
- No se documentan capacidades de tool calling, agentes multi-paso ni modo thinking; su uso como auditor debe plantearse como paso unico de verificacion, no como agente autonomo.
- El repositorio tiene solo 42 descargas y 1 like, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yogeshncoder/adaption_ai_hallucination_audit_data_
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
- Adaption Labs: https://adaptionlabs.ai
- Demo interactiva VeriGuard AI: https://my-app-ok13t6.adaptionlabs.app/
- Dashboard de evaluacion: https://ai-hallucination-audit-data-augmented-augmented.adaptionlabs.app/
