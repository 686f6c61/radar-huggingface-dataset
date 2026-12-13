# ronke21/rlcl-Qwen2.5-1.5B-Instruct-eot-igbo-s125

## Resumen

El modelo `ronke21/rlcl-Qwen2.5-1.5B-Instruct-eot-igbo-s125` es un ajuste fino (fine-tune) del modelo base Qwen2.5-1.5B-Instruct, publicado por el usuario ronke21 en Hugging Face. Se trata de un experimento de aprendizaje continuo (continual learning) orientado a mitigar el olvido catastrofico (catastrophic forgetting) mediante la tecnica RLCL (Reinforcement Learning with Continual Learning, segun las siglas del identificador), combinada con un adaptador LoRA que ha sido fusionado (lora-merged) en los pesos finales. El sufijo "eot-igbo-s125" sugiere un ajuste especifico sobre el idioma igbo con un tamano de muestra o step de 125, aunque esta interpretacion no esta confirmada por la model card.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5, con 1.543.714.304 parametros totales y un unico conjunto de pesos en formato safetensors (3,1 GB en el repositorio). Esta pensado para generacion de texto conversacional, pero su relevancia practica es limitada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de redactar esta ficha, sin model card publica con especificaciones, benchmarks ni detalles de entrenamiento.

El acceso al repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargar los pesos. No se dispone de informacion sobre la licencia, los idiomas soportados oficialmente ni los datos de entrenamiento utilizados en el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivada de Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen2.5-1.5B-Instruct, 32.768 tokens segun el modelo original; no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponibles (el identificador sugiere igbo, sin confirmacion oficial) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Tecnica de ajuste | RLCL + LoRA fusionado (lora-merged) |
| Acceso | Restringido (gated) |
| Tamano del repositorio | 3,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU, embeddings rotatorios (RoPE) y sesgo de atencion QKV. El modelo base fue entrenado por Alibaba Qwen con un corpus multilingue de aproximadamente 18 billones de tokens (dato del modelo original, no verificado para este fine-tune) y posteriormente alineado mediante instrucciones y preferencias humanas. Sobre esa base, el autor aplica un ajuste adicional con la tecnica RLCL, cuyo objetivo declarado en el identificador es reducir el olvido catastrofico, y fusiona un adaptador LoRA en los pesos finales.

No se dispone de informacion sobre el numero de tokens de entrenamiento del ajuste, la composicion del dataset, si se empleo RLHF, DPO o alguna variante de refuerzo, ni los hiperparametros concretos del LoRA (rango, alpha, modulos objetivo). El sufijo "eot-igbo-s125" apunta a un entrenamiento centrado en el idioma igbo con un tamano de muestra de 125, pero esta interpretacion es inferida del nombre y no esta respaldada por documentacion publica. Tampoco hay detalle sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de la propia tecnica RLCL.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico, matematicas elementales y generacion de codigo a pequena escala, limitado por el tamano de 1,5B parametros.
- Soporte de tool calling / function calling: el modelo base Qwen2.5 lo incluye, pero no hay confirmacion de que se conserve tras el ajuste.
- Capacidad multilingue: el modelo base cubre 29 idiomas; el ajuste parece orientado al igbo, aunque no hay evaluacion publicada.
- Modo "thinking": no disponible en la familia Qwen2.5-1.5B-Instruct.
- Vision y audio: no soportados.
- Capacidades de agente y razonamiento multi-paso: teoricamente posibles por herencia del base, sin validacion en este fine-tune.

## Casos de uso

- Investigacion sobre olvido catastrofico: el modelo sirve como artefacto reproducible para estudiar si la tecnica RLCL mitiga la perdida de capacidades del modelo base al ajustar sobre un dominio nuevo (igbo). Util para laboratorios que comparan metodos de continual learning.
- Experimentos de bajo coste en idiomas de bajos recursos: con 1,5B parametros, permite iterar rapidamente en tareas de generacion de texto en igbo o en mezcla igbo-ingles, siempre que se valide la calidad real (no hay benchmarks publicados).
- Prototipado de asistentes conversacionales ligeros: el modelo puede desplegarse en una unica GPU consumer para pruebas de concepto de chatbots, aunque la licencia no confirmada impide su uso comercial sin aclaracion previa.
- Evaluacion comparativa de adaptadores LoRA fusionados: util como caso de estudio de como afecta la fusion de LoRA a las capacidades del modelo base en tareas estandar (MMLU, HumanEval), siempre que el investigador realice sus propias mediciones.
- Fine-tuning posterior en cadena: al conservar la arquitectura Qwen2.5, puede servir como punto de partida para nuevos ajustes con transformers o PEFT, aunque el acceso gated anade friccion.
- Docencia y formacion: ejemplo practico de pipeline de ajuste con RLCL y LoRA para cursos de IA open source, dado su reducido tamano y su publicacion en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 1,6-2 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 0,8-1,2 GB de pesos (si el usuario genera la cuantizacion, ya que el autor no publica GGUF).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10, L4). Para cuantizacion 4 bits cabe en GPUs de 4 GB (GTX 1650, RTX 3050).
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 6 GB o mas en FP16, y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag presente), vLLM (compatible con arquitectura Qwen2), llama.cpp/Ollama solo si el usuario convierte los pesos a GGUF manualmente.
- Latencia y throughput: no disponibles; no hay mediciones publicadas. En una RTX 4090 se puede esperar un throughput del orden de cientos de tokens por segundo para un modelo de 1,5B en FP16, pero es una estimacion generica no validada para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-1.5B-Instruct-eot-igbo-s125 | 1,54B | No disponible | No disponible | Gated | Fine-tune de investigacion, sin benchmarks |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Abierto | Modelo base, con benchmarks publicados y soporte oficial |
| Qwen/Qwen2.5-1.5B | 1,54B | 32.768 tokens | Apache 2.0 | Abierto | Version base sin alineacion |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Gated | Alternativa de tamano similar con contexto mayor |

## Limitaciones y advertencias

- Ausencia total de model card: no hay documentacion sobre datos de entrenamiento, hiperparametros, evaluacion ni limitaciones declaradas por el autor.
- Licencia no disponible: no se puede garantizar el uso comercial; ademas, al derivar de Qwen2.5 (Apache 2.0), la licencia del modelo base deberia respetarse, pero el autor no lo explicita.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para su uso en produccion o en pipelines automatizados.
- Riesgo de olvido catastrofico residual: aunque el objetivo del ajuste es mitigarlo, no hay evidencia publicada de que se haya logrado; el modelo puede haber perdido capacidades del base en tareas generales.
- Riesgo de alucinacion: inherente a los modelos de 1,5B parametros, especialmente en tareas de razonamiento complejo o matematicas.
- Idiomas: el foco parece ser el igbo, pero no hay evaluacion de calidad ni confirmacion de que el multilingue del base se conserve.
- Sin benchmarks: imposible comparar objetivamente con el modelo base o con alternativas.
- Cero adopcion (0 descargas, 0 likes): sin validacion por parte de la comunidad, lo que reduce la confianza en su robustez.
- Sin cuantizaciones oficiales: el usuario debe generarlas por su cuenta si necesita GGUF o AWQ.
- Fecha de creacion futura (2026-12-13) en los metadatos: posible error de marcado temporal, lo que anade incertidumbre sobre la trazabilidad del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-Instruct-eot-igbo-s125
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper tecnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- Documentacion de transformers: https://huggingface.co/docs/transformers
- Documentacion de PEFT (LoRA): https://huggingface.co/docs/peft
