# posterior-learning/vanilla-sft-belief-qwen3-vl-8b-thinking

## Resumen

vanilla-sft-belief-qwen3-vl-8b-thinking es un ajuste fino por instrucciones (SFT) del modelo multimodal Qwen3-VL-8B-Thinking, publicado por el grupo posterior-learning en el marco de la investigacion "Lazy Agents Answer Against Their Own Beliefs" (arXiv:2611.32884). El modelo parte de los pesos de Qwen/Qwen3-VL-8B-Thinking y les incorpora un adaptador LoRA ya fusionado, por lo que se distribuye como un checkpoint completo de 8.767 millones de parametros listo para cargar con transformers sin necesidad de aplicar el adaptador por separado.

El objetivo del ajuste es entrenar al agente para que explicite una "creencia" (belief) por turno y actue en coherencia con ella antes de emitir la accion final, en el contexto de tareas de agente con multiples pasos. Se trata de un modelo de investigacion orientado a experimentar con razonamiento verificable y consistencia entre creencia y accion, no de un modelo generalista de proposito comercial.

La relevancia actual radica en que ejemplifica una linea de trabajo sobre agentes que verbalizan su estado interno antes de actuar, un area activa en 2026. El checkpoint conserva las capacidades multimodales (image-text-to-text) y el modo de razonamiento del modelo base Qwen3-VL-8B-Thinking, con 8.767 millones de parametros totales y un repositorio de 17,5 GB en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-lenguaje, con modo thinking; ajuste LoRA fusionado |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-VL-8B-Thinking) |
| Tipos de cuantizacion | no disponible (pesos en bf16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), libreria transformers |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3-VL con 8.767 millones de parametros, en su variante Thinking (modo de razonamiento extendido). Sobre esa base se entreno un adaptador LoRA con rango r=16 y lora_alpha=32, es decir, escala 2.0, aplicado a 252 modulos. El adaptador se fusiono con la regla W <- W + (lora_alpha / r) * B @ A, calculada en fp32 y almacenada en bf16; el resto de tensores (498) son byte-identicos al modelo base, y los ficheros de configuracion, tokenizer, plantilla de chat y processor tambien se heredan sin cambios.

El entrenamiento consistio en un SFT "vanilla" por turno sobre la suite vanilla_sft_turn_belief_qwen3vl_8b_thinking_suite, con una linea de perdida para la creencia (belief) y otra para la accion (action), enmascarando el pensamiento y el token CLOSE, con formato de turno de dos lineas, pensamientos del modelo base a temperatura 1.0, learning rate 1e-5, 50 pasos y 32 partidas por paso, ejecutado en cuatro GPU (1, 5, 6 y 7) el 14 de noviembre de 2026. El adaptador resultante tiene sha256 bb88b1575dc40d0fe2c6383521f6bec6b85d1831f576cb4a045d37e7b97ecbdb. El autor advierte de que, al fusionar en bf16, las salidas pueden diferir ligeramente respecto a base + adaptador en tiempo de ejecucion.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text) y produce respuestas con modo thinking heredado del base.
- Explicacion de creencias por turno: el ajuste entrena al modelo para emitir una linea de creencia antes de la accion, lo que facilita la inspeccion del estado interno del agente.
- Razonamiento multi-paso orientado a agentes: disenado para tareas con multiples turnos donde la coherencia entre creencia y accion es verificable.
- Capacidades del modelo base: al conservar los pesos de Qwen3-VL-8B-Thinking, mantiene las habilidades del base (comprension de imagenes, texto, codigo y matematicas), aunque el ajuste se centra en el comportamiento de agente.
- Soporte de tool calling / function calling: no confirmado de forma explicita en la informacion proporcionada; se heredaria del base en la medida en que este lo soporte.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en agentes con creencias verificables: usar el modelo para reproducir los experimentos del paper arXiv:2611.32884, comparando la coherencia entre la linea de creencia y la accion emitida frente a variantes sin este ajuste.
- Evaluacion de consistencia interna en tareas multi-turno: desplegar el modelo en entornos de juego o simulacion de 32 partidas (como en el entrenamiento) para medir si el agente actua segun lo que declara creer.
- Analisis de trayectorias de razonamiento: al separar pensamiento, creencia y accion, permite instrumentar pipelines de investigacion que auditan cada fase de la decision del agente.
- Prototipado de asistentes visuales con trazas auditables: en escenarios donde se requiere registrar por que el modelo cree algo antes de responder a una imagen y una pregunta.
- Base para experimentos de RL con recompensas verificables: el checkpoint sirve como punto de partida (SFT) para posteriores etapas de reinforcement learning descritas en el paper.
- Docencia y divulgacion sobre agentes multimodales: su tamano de 8,7B y su distribucion como safetensors lo hacen manejable para demostraciones en laboratorio sobre fusion de LoRA y razonamiento explicito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 17,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede alojar los pesos en bf16 con contexto limitado.
- Cuantizacion: al no publicarse versiones GGUF/AWQ, el ahorro de VRAM requeriria convertir los pesos a 8 o 4 bits por cuenta propia; no hay datos de calidad tras cuantizar.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI o llama.cpp no estan confirmados en la informacion proporcionada, aunque el modelo es compatible con endpoints segun los tags.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vanilla-sft-belief-qwen3-vl-8b-thinking | 8,767B | no disponible | SFT de agente con creencia explicita sobre Qwen3-VL-8B-Thinking | no disponible | Hugging Face (55 descargas) |
| Qwen/Qwen3-VL-8B-Thinking (base) | ~8,7B | no disponible | Vision-lenguaje con modo thinking | no disponible | Hugging Face (oficial) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa con otros modelos de la misma categoria no esta disponible en la informacion proporcionada; el unico contraste fiable es frente a su modelo base, del que difiere unicamente en los 252 modulos LoRA fusionados.

## Limitaciones y advertencias

- Modelo de investigacion: procede de un unico experimento de SFT (50 pasos, 32 partidas por paso), por lo que su generalizacion fuera del dominio de entrenamiento no esta validada.
- Licencia no disponible: no se puede confirmar el uso comercial; debe consultarse el repositorio y la licencia del modelo base Qwen3-VL-8B-Thinking antes de cualquier despliegue productivo.
- Idiomas no declarados: se desconoce el soporte multilingue efectivo tras el ajuste.
- Riesgo de alucinacion: como todo modelo generativo, puede emitir creencias o acciones no fundamentadas; la linea de creencia no garantiza veracidad.
- Fusion en bf16: las salidas pueden diferir ligeramente de base + adaptador en tiempo de ejecucion, lo que afecta a la reproducibilidad exacta de los experimentos.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada; se heredan los del modelo base y los del dataset de entrenamiento.
- Contexto: la longitud de contexto no se especifica en la ficha; debe consultarse la del base antes de asumir ventanas largas.
- Madurez: 55 descargas y 2 likes indican un artefacto reciente y poco contrastado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/posterior-learning/vanilla-sft-belief-qwen3-vl-8b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
- Paper (arXiv:2611.32884): https://arxiv.org/abs/2611.32884
- Pagina del proyecto: https://declare-lab.github.io/RLVB/
