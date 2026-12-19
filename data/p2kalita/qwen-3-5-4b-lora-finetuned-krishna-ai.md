# p2kalita/Qwen-3.5-4B-LoRA-finetuned-kRISHNA.ai

## Resumen

Qwen-3.5-4B-LoRA-finetuned-kRISHNA.ai es un adaptador LoRA (PEFT) entrenado por el usuario p2kalita sobre el modelo base Qwen/Qwen3.5-4B. El adaptador se ha ajustado mediante SFT (supervised fine-tuning) con la plataforma AutoScientist de Adaption Labs sobre el dataset kRISHNA_wisdom_stories_v2, orientado a generar respuestas de tipo "sabiduria" y consejo practico en multiples dominios (medico, crecimiento personal, familia, legal, carrera profesional, finanzas, etc.).

El modelo no es un modelo completo, sino un conjunto de pesos delta (adaptador LoRA) que debe cargarse junto al modelo base Qwen3.5-4B. El repo ocupa 0.4 GB y los pesos del adaptador se guardan en precision completa FP32 (sin cuantizacion), mientras que el entrenamiento se realizo en BF16 con pesos maestros FP32. Su relevancia radica en que demuestra un flujo de fine-tuning ligero y reproducible (configuracion LoRA r=64, alpha=128, 4 epocas, LR 1.5e-4) para especializar un modelo de 4B en un dominio conversacional concreto sin necesidad de reentrenar el modelo base.

La ficha describe el adaptador y, cuando la informacion disponible lo permite, las caracteristicas heredadas del modelo base Qwen3.5-4B. Los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B; el adaptador modifica las proyecciones k_proj, up_proj, o_proj, q_proj, down_proj, v_proj y gate_proj |
| Parametros totales | No disponible (adaptador LoRA; tamano del repo 0.4 GB; el modelo base es de 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | Adaptador guardado en FP32 (sin cuantizacion); entrenamiento en BF16 con pesos maestros FP32. No se documentan cuantizaciones GGUF/INT4/INT8 del adaptador |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre el modelo base Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros. El ajuste se realiza exclusivamente sobre las matrices de proyeccion de atencion y MLP (k_proj, q_proj, v_proj, o_proj, up_proj, down_proj y gate_proj), dejando congelados el resto de pesos del modelo base. La configuracion LoRA emplea r=64, alpha=128, dropout=0.05, learning rate 1.5e-4 con scheduler coseno (0.5 ciclos), warmup ratio 0.06, weight decay 0.01, max grad norm 1 y 4 epocas con batch size "max". El entrenamiento se realizo en precision mixta BF16 con pesos maestros FP32, y el adaptador se exporta directamente desde esos pesos maestros en FP32.

El dataset de entrenamiento consta de 3.969 filas en formato chat, con una distribucion de dominios muy sesgada hacia medico (21%), crecimiento personal (17%) y familia/parenting (11%), seguida de legal (6%), carrera (6%) y dating (5%); el resto de dominios (religion, matematicas, finanzas, idioma, educacion, escritura, cultura, etc.) tiene pesos entre el 0% y el 3%. No se documenta el numero total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO; el metodo indicado es unicamente SFT. Como innovacion tecnica destacable, el adaptador emplea la herramienta AutoScientist de Adaption Labs para orquestar el entrenamiento, y la model card advierte que debe cargarse con `AutoModelForImageTextToText` (no con `AutoModelForCausalLM`, ya que los nombres de capa no coinciden y los pesos ajustados se omiten).

## Capacidades

- Generacion de texto conversacional en ingles, orientada a respuestas de consejo y "sabiduria" en dominios como salud, crecimiento personal, familia, legal, carrera y finanzas.
- Razonamiento y consejo practico en dominios especificos, segun la distribucion del dataset de entrenamiento.
- Soporte de chat multi-turno mediante plantilla de chat (apply_chat_template) con opcion de desactivar el modo thinking (`enable_thinking=False`).
- Capacidad multimodal potencial heredada del modelo base: la carga recomendada usa `AutoModelForImageTextToText`, lo que sugiere soporte de entrada de texto e imagen en el modelo base; no se documentan detalles adicionales.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma del repo.

## Casos de uso

- Asistente conversacional de consejo personal: el adaptador esta entrenado sobre un dataset con un 17% de crecimiento personal y un 21% de contenido medico, por lo que puede gestionar conversaciones de orientacion y bienestar en ingles con respuestas alineadas con ese estilo.
- Chatbot de apoyo a familias y parenting: el 11% del dataset cubre familia y crianza, lo que permite respuestas especificas en consultas sobre educacion infantil y relaciones familiares.
- Generacion de contenido de historias y "sabiduria": el dataset se llama kRISHNA_wisdom_stories_v2, por lo que el adaptador es adecuado para generar relatos breves con moraleja o consejo en ingles.
- Demo interactiva en Hugging Face Spaces: el autor publica un Space (kRISHNA.ai) donde el adaptador se puede probar directamente, lo que facilita su evaluacion sin infraestructura propia.
- Fine-tuning ligero como referencia tecnica: la configuracion LoRA documentada (r=64, alpha=128, 7 modulos, 4 epocas) sirve como plantilla reproducible para especializar modelos Qwen de 4B en dominios conversacionales.
- Integracion en pipelines de inferencia con PEFT: el adaptador puede fusionarse con `merge_and_unload()` para obtener un modelo unico y desplegarse con transformers, reduciendo la sobrecarga de cargar dos artefactos.
- Experimentacion academica con AutoScientist: el job_id y los hiperparametros completos permiten reproducir o auditar el proceso de entrenamiento en la plataforma Adaption.

## Benchmarks y rendimiento

La model card menciona una evaluacion sobre un conjunto de test held-out in-distribution y un conjunto de test especifico de dominio para medir generalizacion, e incluye imagenes de "win rates" y "training metrics". Sin embargo, no se proporcionan valores numericos de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en FP32 ocupa aproximadamente 0.4 GB; el modelo base Qwen3.5-4B en BF16 requiere del orden de 8-9 GB de VRAM (estimacion estandar para 4B en 16 bits, no confirmada en la model card). En cuantizacion INT4 del modelo base se podria reducir a unos 3-4 GB, aunque no se documentan cuantizaciones del adaptador.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del modelo base (4B), cabria en GPUs consumer de gama alta (por ejemplo RTX 4090 con 24 GB) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en consumer GPU: si, previsiblemente en GPUs con 12 GB o mas de VRAM para el modelo base en BF16, y en GPUs con 8 GB si se cuantiza el base (no confirmado).
- Opciones de despliegue: transformers + peft + accelerate (flujo documentado en la model card); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible, y el adaptador PEFT requeriria conversion o soporte especifico en esos motores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del adaptador ni de especificaciones detalladas del modelo base Qwen3.5-4B en la informacion proporcionada, por lo que no es posible realizar una comparativa cuantitativa fiable con alternativas. Se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-3.5-4B-LoRA-finetuned-kRISHNA.ai (este adaptador) | Adaptador LoRA sobre base 4B | No disponible | No disponible (solo win rates sin cifras) | other | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador esta entrenado solo en ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La distribucion del dataset esta fuertemente sesgada hacia contenido medico (21%) y crecimiento personal (17%); dominios como codigo, analisis de datos, roleplay o marketing tienen peso 0%, por lo que el modelo no esta especializado en esas areas.
- La model card advierte explicitamente de que las respuestas son generadas por IA y que las historias, hechos y consejos de emergencia pueden ser erroneos; no debe usarse como sustituto de consejo medico, legal o financiero profesional.
- Riesgo de alucinacion: al ser un modelo de 4B ajustado con SFT sobre un dataset pequeno (3.969 filas), la probabilidad de fabricar hechos o consejos incorrectos es relevante, especialmente en dominios con baja representacion.
- Restricciones de licencia: la licencia es "other", sin detalle de terminos en la informacion proporcionada; es necesario consultar el archivo de licencia del repo antes de cualquier uso comercial.
- Caveat tecnico de carga: debe usarse `AutoModelForImageTextToText` en lugar de `AutoModelForCausalLM`, ya que con este ultimo los nombres de capa no coinciden y los pesos ajustados se omiten silenciosamente.
- El adaptador se guarda en FP32, lo que incrementa el tamano del repo (0.4 GB) respecto a una version cuantizada; no se documentan versiones GGUF o INT4/INT8 del adaptador.
- El modelo base Qwen3.5-4B y su contexto maximo no se detallan en la informacion proporcionada; cualquier limite de contexto debe verificarse en la model card del base.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/p2kalita/Qwen-3.5-4B-LoRA-finetuned-kRISHNA.ai
- Space de demo: https://huggingface.co/spaces/p2kalita/kRISHNA.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma de entrenamiento: https://adaptionlabs.ai
- Repositorio de la libreria PEFT: https://github.com/huggingface/peft
