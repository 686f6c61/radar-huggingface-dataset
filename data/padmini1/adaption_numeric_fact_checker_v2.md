# Padmini1/adaption_numeric_fact_checker_v2

## Resumen

`adaption_numeric_fact_checker_v2` es un adaptador LoRA (PEFT) publicado por el usuario Padmini1 sobre el modelo base `Qwen/Qwen3-4B-Base`. No se trata de un modelo completo, sino de un conjunto de pesos de bajo rango que deben fusionarse con Qwen3-4B-Base para su uso. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con la plataforma AutoScientist de Adaption Labs, aparentemente orientado a tareas de verificacion de hechos numericos.

El modelo base Qwen3-4B-Base es un transformer denso de 4.000 millones de parametros desarrollado por Alibaba Qwen, sin modo thinking (la variante Base, no Instruct). El adaptador anade capacidades especificas de comprobacion de afirmaciones numericas, aunque la model card no detalla el formato exacto de entrada/salida esperado.

La relevancia de esta ficha es limitada: se trata de un adaptador de investigacion con cero descargas y cero likes en el momento de su publicacion, sin benchmarks publicados y con licencia "other" sin especificar. Es util como ejemplo de flujo de trabajo LoRA+SFT sobre Qwen3 y para quien necesite un punto de partida para fact-checking numerico, pero no como componente de produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-4B-Base |
| Parametros totales | 4B (modelo base); adaptador LoRA con r=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-4B-Base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | en, multilingual |
| Licencia | other (sin especificar en la model card) |
| Formato de pesos | safetensors (adaptador PEFT); requiere fusion con el base para inferencia |
| Tamano del repo | 0,3 GB |
| Libreria | peft |
| Metodo de entrenamiento | SFT con LoRA |
| Hiperparametros LoRA | r=32, alpha=64, dropout=0, modulos: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Epocas | 4 |
| Batch size | 8 |
| Learning rate | 6e-5 |
| LR scheduler | cosine, warmup_ratio 0,1 |
| Datos de entrenamiento | 10.878 filas, formato chat |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer decoder-only denso de 4.000 millones de parametros. El entrenamiento se realizo con SFT (supervised fine-tuning) usando LoRA con rango 32 y alpha 64 sobre todos los modulos lineales principales (q, k, v, o, gate, up, down), lo que supone una cobertura amplia de la red y no solo de las proyecciones de atencion. Se entrenaron 4 epocas con batch size 8, learning rate 6e-5, scheduler cosine con warmup del 10% y weight decay 0,01. El dropout LoRA se fijo en 0 y `train_on_inputs` en false, es decir, la perdida se calcula solo sobre los tokens de respuesta.

Los datos de entrenamiento son 10.878 filas en formato chat, con una distribucion de dominios muy sesgada hacia matematicas (66%), seguida de market-analysis (7%), academic-education (6%), code (4%), data-analysis-visualization (4%) y porcentajes residuales en tecnologia, redaccion, legal, cultura, medicina, how-to y otros. Esta distribucion sugiere un adaptador especializado en verificacion de afirmaciones numericas y calculos, no un modelo generalista. No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. La model card menciona evaluacion sobre un test held-out in-distribution y un test de dominio mas amplio para medir generalizacion, pero no publica las cifras.

## Capacidades

- Verificacion de hechos numericos: el adaptador esta entrenado especificamente para comprobar afirmaciones con contenido numerico (dado el nombre y la distribucion de datos).
- Razonamiento matematico basico: el 66% del dataset de entrenamiento es de dominio matematico, por lo que se espera cierta competencia en calculo y comprobacion de resultados.
- Generacion de texto en formato chat: el entrenamiento usa `data_format: chat`, por lo que el adaptador espera plantillas conversacionales.
- Soporte multilingue: heredado del base Qwen3-4B-Base, aunque el entrenamiento parece centrado en ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada; el base Qwen3-4B-Base no es la variante Instruct y no se documenta soporte de herramientas.
- Agentes y multi-step reasoning: no disponible; no hay evidencia de entrenamiento especifico para agentes.
- Modo thinking: no disponible; el base es la variante Base, no la variante con modo thinking de Qwen3.
- Vision y audio: no soportados.

## Casos de uso

- Verificacion de articulos financieros: el adaptador puede revisar afirmaciones con cifras (porcentajes, variaciones, ratios) en textos de market-analysis, dominio presente en el entrenamiento, y senalar inconsistencias numericas antes de publicacion.
- Auditoria de respuestas de asistentes: integrar el adaptador como segundo modelo que comprueba si las cifras generadas por un LLM principal son coherentes con los datos de entrada, aprovechando su especializacion en fact-checking numerico.
- Revision de problemas matematicos en plataformas educativas: dado el 66% de datos matematicos, puede validar si la solucion numerica de un ejercicio es correcta antes de mostrarla al estudiante.
- Control de calidad en informes de data-analysis: comprobar que las cifras citadas en un informe coinciden con las del dataset de origen, usando el adaptador como filtro previo a la revision humana.
- Pre-publicacion de contenido cientifico o academico: detectar afirmaciones numericas que no cuadran con las fuentes citadas en articulos de divulgacion, dado el 6% de datos academic-education.
- Filtrado en pipelines de generacion aumentada (RAG): validar que las cifras extraidas de documentos recuperados se citan correctamente en la respuesta final, reduciendo alucinaciones numericas.
- Prototipado de adaptadores especializados: servir como referencia tecnica para equipos que quieran reproducir un flujo LoRA+SFT con AutoScientist sobre Qwen3-4B-Base, ya que la configuracion completa de hiperparametros esta publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona graficos de metricas de entrenamiento (`training-metrics.png`) y de win rates (`win-rates.png`), pero no se proporcionan las cifras en texto. No se debe asumir ningun valor de MMLU, HumanEval, GSM8K u otras pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3-4B-Base en FP16 requiere aproximadamente 8 GB; en cuantizacion 8-bit unos 4-5 GB; en 4-bit unos 2,5-3 GB. El adaptador LoRA anade un sobrecoste minimo (0,3 GB en disco) y puede fusionarse con `merge_and_unload()` para no anadir latencia.
- GPU recomendadas: A100 40GB o H100 para inferencia en FP16 con contexto largo y batching; RTX 4090 (24 GB) sobrada para FP16; RTX 3090/4080 (16-24 GB) suficiente; RTX 4060 Ti 16 GB o similar para cuantizacion 8-bit.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion 4-bit u 8-bit; en FP16 requiere 10-12 GB recomendados.
- Opciones de despliegue: transformers + peft (flujo documentado), vLLM (previa fusion del adaptador), llama.cpp/Ollama (requiere conversion a GGUF tras fusion), TGI (previa fusion). El flujo nativo del autor es `PeftModel.from_pretrained(...).merge_and_unload()`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_numeric_fact_checker_v2 (este) | 4B (base) + LoRA r=32 | no disponible | Fact-checking numerico | other | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Base | 4B | no disponible en esta ficha | Modelo base generalista | Apache 2.0 (segun Qwen) | Hugging Face, ampliamente usado |
| Qwen/Qwen3-4B (Instruct) | 4B | no disponible en esta ficha | Instrucciones generales, chat | Apache 2.0 (segun Qwen) | Hugging Face |
| Adaptadores LoRA especializados en fact-checking | variable | variable | Verificacion de hechos | variable | Depende del autor |

La comparativa es limitada porque no hay benchmarks publicados para este adaptador. Frente al base Qwen3-4B-Base, la diferencia es la especializacion en verificacion numerica a costa de posible regresion en tareas generales. Frente a la variante Instruct, este adaptador no incorpora alineamiento conversacional completo.

## Limitaciones y advertencias

- Licencia "other" sin texto: no se especifican condiciones de uso comercial, atribucion ni restricciones. Es imprescindible contactar con el autor antes de cualquier uso en produccion.
- Cero descargas y cero likes: no hay evidencia de uso real ni validacion por parte de la comunidad.
- Sin benchmarks publicados: no se puede afirmar que supere al base en la tarea objetivo sin una evaluacion propia.
- Dataset muy sesgado a matematicas (66%): el rendimiento en otros dominios (legal, medico, financiero) puede ser limitado.
- Riesgo de alucinacion: como todo LLM, puede inventar cifras o justificaciones; el adaptador no elimina este riesgo, solo lo mitiga en el dominio entrenado.
- Entrenado sobre la variante Base, no Instruct: no tiene alineamiento conversacional ni rechazo de peticiones daninas; requiere prompts cuidadosamente formateados.
- Idioma: aunque el base es multilingue, el entrenamiento parece centrado en ingles; el rendimiento en castellano no esta documentado.
- Contexto: no se especifica la longitud de contexto efectiva tras el fine-tuning; el adaptador podria degradar el uso de contextos largos del base.
- Formato de salida no documentado: no se indica si el modelo devuelve una etiqueta (verdadero/falso), una explicacion o una correccion; hay que inspeccionarlo empiricamente.
- Sin garantia de reproducibilidad: no se publica el dataset ni las semillas de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Padmini1/adaption_numeric_fact_checker_v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Plataforma Adaption: https://adaptionlabs.ai
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria Transformers: https://github.com/huggingface/transformers
