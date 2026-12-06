# VladShash/ape-warm-start-extended-cleaned-2ep

## Resumen

ape-warm-start-extended-cleaned-2ep es un ajuste fino completo (full fine-tuning) del modelo Qwen3-4B-CPT, desarrollado por el usuario VladShash. Se trata de un modelo de generacion de texto de 4.022 millones de parametros entrenado mediante Llama-Factory sobre tres conjuntos de datos de instrucciones (sft_abstractor, sft_planner y sft_executor), lo que sugiere un enfoque orientado a tareas de abstraccion, planificacion y ejecucion dentro de un pipeline agentico.

El modelo parte de la base formalmathatepfl/qwen3-4b-cpt, una variante de Qwen3 de 4B parametros sometida a continued pre-training. Sobre esa base se aplico un SFT de dos epocas con learning rate de 1e-05, batch total de 8 y entrenamiento distribuido en 8 GPUs. El resultado es un checkpoint de aproximadamente 8,8 GB en formato safetensors, compatible con transformers y text-generation-inference.

La relevancia de este modelo es limitada y experimental: cuenta con 55 descargas y ninguna valoracion, la model card esta practicamente vacia (sin descripcion, usos previstos ni datos de evaluacion) y no se publican resultados de benchmarks. Debe tratarse como un artefacto de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,8 GB |
| Modelo base | formalmathatepfl/qwen3-4b-cpt |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen3-4B-CPT, es decir, un transformer decoder-only de 4.022 millones de parametros. No se dispone de informacion adicional en la model card sobre la composicion exacta de capas, atencion o configuracion del contexto, mas alla de lo que hereda del modelo base.

El entrenamiento consistio en un full fine-tuning (no LoRA) mediante Llama-Factory sobre los datasets sft_abstractor, sft_planner y sft_executor. Los hiperparametros declarados son: learning rate 1e-05, batch size de entrenamiento 1 por dispositivo con 8 dispositivos (batch total 8), batch de evaluacion 64, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con warmup del 5 %, 2 epocas y semilla 42. El entrenamiento se ejecuto en modo multi-GPU con 8 dispositivos. Las versiones de framework fueron Transformers 4.57.6, PyTorch 2.9.0+cu130, Datasets 4.0.0 y Tokenizers 0.22.2. No se documenta el volumen de tokens de entrenamiento, la composicion de los datasets ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` del repositorio.
- Tareas de abstraccion, planificacion y ejecucion, deducidas de los nombres de los datasets de SFT (sft_abstractor, sft_planner, sft_executor).
- Razonamiento multi-paso potencialmente orientado a pipelines agenticos, aunque no se documenta explicitamente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo no declara idiomas.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.

## Casos de uso

- Prototipado de agentes con fases de planificacion y ejecucion: el SFT sobre sft_planner y sft_executor sugiere que el modelo puede emplearse como componente experimental en un bucle donde primero se abstrae el problema, luego se planifica y finalmente se ejecuta una accion.
- Investigacion sobre continued pre-training y SFT: util para estudiar el efecto de un ajuste completo de 2 epocas sobre una base Qwen3-4B-CPT, comparando el checkpoint resultante con el base.
- Generacion de texto asistida en entornos de investigacion: al ser un modelo de 4B en safetensors, puede desplegarse con transformers o TGI para experimentos controlados de generacion.
- Evaluacion comparativa de estrategias de fine-tuning: sirve como punto de referencia frente a variantes LoRA o QLoRA del mismo modelo base.
- Integracion en pipelines de datos sinteticos: puede generar abstracciones o planes textuales que luego se filtren y validen manualmente.
- Reproduccion de experimentos academicos: los hiperparametros y versiones de framework estan documentados, lo que facilita replicar el entrenamiento en un cluster de 8 GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del repositorio declara una entrada llamada "ape-with-hints-2ep" con una lista de resultados vacia.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 10-12 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4-5 GB de pesos; en 4 bits, en torno a 2,5-3 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas para FP16: A100, H100, L40S o RTX 4090; para cuantizacion 4-bit, tarjetas consumer con 8 GB o mas podrian ser suficientes, sujeto a verificacion.
- Cabe en GPU consumer: si, previsiblemente en RTX 3090, RTX 4090 y modelos con 12 GB o mas en FP16; en 8 GB solo con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque no se ofrecen en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ape-warm-start-extended-cleaned-2ep | 4,02B | no disponible | other | Hugging Face, 55 descargas | Fine-tuning experimental sin benchmarks |
| Qwen3-4B (base oficial) | 4B | no disponible en esta ficha | Apache 2.0 (segun publicacion oficial de Qwen) | Amplia | Modelo de referencia de la familia |
| formalmathatepfl/qwen3-4b-cpt | 4B | no disponible | no disponible | Hugging Face | Base directa del modelo descrito |

La comparacion con alternativas de la misma categoria queda limitada porque no se dispone de datos de rendimiento del modelo descrito ni de los checkpoints intermedios.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no incluye descripcion, usos previstos, limitaciones ni datos de evaluacion; el autor indica explicitamente "More information needed" en varias secciones.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente al modelo base.
- La licencia es "other", lo que impide asumir permisos de uso comercial sin revisar los terminos especificos del autor y del modelo base.
- Riesgo de alucinacion y sesgos: no evaluado ni documentado.
- Idiomas soportados no declarados; el comportamiento multilingue es incierto.
- Longitud de contexto no confirmada en la model card; debe verificarse en la configuracion del modelo antes de usarlo con entradas largas.
- El ajuste se realizo sobre datasets especificos (sft_abstractor, sft_planner, sft_executor) que no se describen, por lo que el modelo puede degradarse fuera de ese dominio.
- Con solo 55 descargas y ninguna valoracion, la comunidad no ha validado su comportamiento en produccion.
- El nombre del checkpoint ("warm-start-extended-cleaned-2ep") sugiere un experimento intermedio, no un modelo final destinado a despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/VladShash/ape-warm-start-extended-cleaned-2ep
- Modelo base: https://huggingface.co/formalmathatepfl/qwen3-4b-cpt
- Llama-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- text-generation-inference: https://github.com/huggingface/text-generation-inference
