# syedsenterprises/edith-agent-qwen2.5-1.5b

## Resumen

E.D.I.T.H Agent es un ajuste fino por comportamiento (behaviour tuning) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario syedsenterprises en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un adaptador LoRA (rango 16) fusionado sobre los pesos del modelo base de Alibaba, con el objetivo de imitar un estilo operativo concreto: respuestas breves, directas, orientadas a la verificacion y con guardarrailes explicitos frente a la invencion de datos.

El modelo se entrena sobre aproximadamente 600 pares de instrucciones sinteticas que cubren escenarios como deteccion de estafas por pago anticipado, verificacion antes de afirmar, calculo de notas de examen, economia de tokens, control de gasto y calidad de interfaces. La propuesta es demostrativa: el autor lo describe explicitamente como una demo de comportamiento de 1.5B parametros, no como un modelo de frontera.

Su relevancia es limitada pero concreta: sirve como ejemplo reproducible de como un ajuste fino pequeno puede modificar el estilo y la postura de seguridad de un modelo base sin cambiar su capacidad de razonamiento. Es util para quienes quieran estudiar tecnicas de behaviour tuning o experimentar con agentes ligeros en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.5B (heredados del modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32 768 tokens, segun la documentacion de Qwen) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (el modelo base es multilingue, pero el ajuste fino se entrena solo con datos sinteticos en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar y mecanismos de RoPE, GQA y normalizacion RMSNorm propios de la familia Qwen2. Sobre el se aplica un ajuste fino supervisado (SFT) con LoRA de rango 16, posteriormente fusionado en los pesos base para producir un checkpoint unico en safetensors.

El entrenamiento se realizo durante 3 epocas sobre un conjunto sintetico de aproximadamente 600 pares de instrucciones generados con un script (`generate_dataset.py`), usando perdida solo en la completacion (completion-only loss) y ejecutado en una GPU Kaggle T4. No se menciona uso de RLHF ni DPO; el objetivo es imitar un estilo de respuesta y una postura de seguridad, no mejorar capacidades factuales o de razonamiento. La evaluacion se hizo con 50 prompts reservados, puntuados por presencia de palabras clave de comportamiento esperado (`eval.jsonl` / `eval_results.json`).

## Capacidades

- Generacion de texto breve y directa, con estilo operativo y tono seco.
- Aplicacion de heuristicas de seguridad conversacional: verificacion antes de afirmar, rechazo de peticiones ambiguas, advertencia ante pagos anticipados.
- Calculos sencillos (notas de examen, margenes, estimaciones) presentados como calculo explicito.
- Guardarrailes de gasto: pide aprobacion antes de enviar, publicar o gastar.
- Modo de memorizacion de examenes y calculo de nota de corte.
- Honestidad declarativa: admite "no puedo saberlo con esto" ante medios ilegibles o datos ausentes.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles en el ajuste fino (el modelo base es multilingue, pero el tuning se limita a datos en ingles).

## Casos de uso

- Demostracion de behaviour tuning: usar el modelo como ejemplo reproducible de como un LoRA pequeno modifica el estilo y la postura de seguridad de un modelo base, util en docencia o investigacion sobre alineamiento ligero.
- Prototipado de agentes conversacionales con guardarrailes: el modelo puede servir como capa de dialogo en un prototipo donde se priorice pedir confirmacion antes de acciones sensibles (enviar, publicar, gastar), gracias a su entrenamiento explicito en esa pauta.
- Filtro de estafas en textos de usuario: puede clasificar mensajes con senales de pago anticipado y responder con advertencias, aunque requiere validacion externa por su tamano y su tendencia a la alucinacion.
- Asistente de calculo academico: para estimar notas de corte o resultados de examenes con pasos explicitos, adecuado en entornos donde el coste computacional debe ser minimo.
- Evaluacion de estilo y tono: util como referencia para comparar respuestas breves y directas frente a modelos mas verbosos en tareas de redaccion operativa.
- Despliegue en hardware de consumo: al ser un modelo de 1.5B, puede ejecutarse en GPUs consumer y en CPU, lo que permite probar flujos de agente en portatiles o entornos sin infraestructura dedicada.
- Base para experimentos de destilacion de comportamiento: sus datos y scripts de generacion pueden reutilizarse para entrenar variantes sobre otros modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion mencionada es interna: 50 prompts reservados puntuados por palabras clave de comportamiento esperado, sin cifras publicadas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa del modelo base de 1.5B, en fp16 requeriria aproximadamente 3 GB de pesos; en cuantizacion de 8 bits, alrededor de 1.5-2 GB; en 4 bits, cerca de 1 GB. Estas cifras son estimaciones del modelo base, no datos publicados para este ajuste.
- GPU recomendadas: no disponibles. Por tamano, el modelo base cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o superiores, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, por el tamano del modelo base (1.5B), aunque no se publican requisitos especificos para este checkpoint.
- Opciones de despliegue: no se documentan. El repo solo contiene safetensors; para llama.cpp u Ollama seria necesario convertir los pesos a GGUF. Para vLLM o TGI habria que verificar compatibilidad con el checkpoint fusionado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| E.D.I.T.H Agent Qwen2.5-1.5B | 1.5B | no disponible | apache-2.0 | Ajuste fino por comportamiento (LoRA fusionado) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | 32 768 tokens (segun documentacion de Qwen) | apache-2.0 | Instruct generalista | Hugging Face |
| Qwen2.5-1.5B (base) | 1.5B | 32 768 tokens (segun documentacion de Qwen) | apache-2.0 | Modelo base sin ajuste | Hugging Face |
| SmolLM2-1.7B-Instruct | 1.7B | 8 192 tokens (segun documentacion de Hugging Face) | apache-2.0 | Instruct ligero | Hugging Face |

La comparativa se limita a modelos de tamano similar. No se dispone de datos de rendimiento comparables para el ajuste E.D.I.T.H, por lo que la eleccion entre estos modelos debe basarse en el estilo y los guardarrailes deseados, no en benchmarks.

## Limitaciones y advertencias

- El propio autor lo describe como una demo de comportamiento de 1.5B, no como un modelo de frontera: no gana razonamiento avanzado, recall factual fiable ni uso de herramientas con este ajuste.
- Riesgo de alucinacion: el modelo puede inventar metricas, traccion, valoraciones o credenciales, pese a estar entrenado para evitarlo; se recomienda verificar cualquier salida importante de forma independiente.
- Puede ser demasiado telegrafico o rechazar peticiones razonables por el estilo entrenado.
- No apto para consejo medico, legal o financiero, segun la propia model card.
- El ajuste fino se entrena solo con datos sinteticos en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tambien es apache-2.0, por lo que no hay restricciones adicionales conocidas; aun asi, conviene revisar los terminos de Qwen para produccion.
- El recuento de parametros del repo no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Creado y actualizado en diciembre de 2026, con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion por terceros.
- No se documentan variantes cuantizadas ni soporte para motores de inferencia populares; el despliegue requiere conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/syedsenterprises/edith-agent-qwen2.5-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
- Documentacion de Qwen2.5 (contexto y especificaciones): https://qwen.readthedocs.io/
