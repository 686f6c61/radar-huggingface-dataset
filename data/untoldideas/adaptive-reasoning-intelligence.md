# untoldideas/Adaptive-Reasoning-Intelligence

## Resumen

Adaptive-Reasoning-Intelligence (nombre interno del entrenamiento: `adaption_expert_roleplay_qa`) es un adaptador LoRA publicado por el usuario untoldideas sobre el modelo base Qwen/Qwen3-4B-Base. No es un modelo completo, sino un conjunto de pesos LoRA de rango 16 entrenados mediante SFT (supervised fine-tuning) con la plataforma AutoScientist de Adaption Labs sobre un dataset de 90.681 filas orientado a QA con rol de experto.

El adaptador se distribuye en formato PEFT/safetensors con pesos en FP32 (los pesos entrenables se mantuvieron como master weights en FP32 durante un entrenamiento en BF16 mixto), ocupa 0,3 GB en el repositorio y requiere cargar el modelo base Qwen3-4B-Base para funcionar. Su relevancia es limitada: se trata de un experimento de ajuste de dominio con muy poca tracción (0 descargas, 1 like en el momento de la consulta) y sin benchmarks públicos más allá de una tasa de victoria del 69% frente al modelo base en un test held-out general.

La ficha describe un adaptador de nicho, útil como ejemplo de pipeline LoRA/SFT y como punto de partida para quien quiera reproducir el flujo de AutoScientist, pero no como un modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Base |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-4B-Base; no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (adaptador guardado en FP32; el base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA (r) | 16 |
| Alpha LoRA | 32 |
| Dropout LoRA | 0 |
| Modulos entrenables | k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj |
| Epocas | 3 |
| Learning rate | 0.0003 |
| Scheduler | cosine, 0.5 ciclos, warmup ratio 0.1 |
| Precision de entrenamiento | BF16 mixto con master weights FP32 |
| Tamano del repo | 0.3 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Base, un transformer decoder-only de 4.000 millones de parametros de la familia Qwen3. El ajuste es un LoRA de rango 16 y alpha 32 con dropout 0, aplicado a las proyecciones de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj). El entrenamiento se realizo con SFT en formato de chat, con `train_on_inputs=false`, 3 epocas, learning rate 3e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,1 y weight decay 0. Los pesos entrenables se mantuvieron como master weights en FP32 y el adaptador se guardo directamente en FP32 sin cuantizacion, aunque el entrenamiento se ejecuto en BF16 mixto.

El dataset de entrenamiento consta de 90.681 filas con una distribucion de dominios muy dispersa: "other" 23%, matematicas 13%, ciencia 11%, codigo 9%, carrera-entorno laboral 8%, academico-educacion 4%, viajes 3%, entretenimiento 3%, consejo de producto 3%, analisis de mercado 3%, animales-naturaleza 3%, fitness-deporte 3%, crianza-familia 3%, crecimiento personal 3%, tecnologia 3%, geografia 2%, cultura 1%, historia 1%, escritura-edicion-comunicacion 1%, y el resto de dominios (gobernanza, medicina, arquitectura, analisis de datos, how-to, corporativo, idiomas, juegos, religion, legal, arte, cocina, roleplay, finanzas personales, musica) con porcentajes por debajo del 1%. No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; el metodo indicado es exclusivamente SFT.

## Capacidades

- Generacion de texto en ingles sobre el conocimiento y las capacidades del modelo base Qwen3-4B-Base.
- Respuesta a preguntas (QA) en estilo de "rol de experto", segun el nombre interno del adaptador (`expert_roleplay_qa`).
- Razonamiento y matematicas basicas heredadas del base, con refuerzo en los dominios presentes en el dataset (matematicas 13%, ciencia 11%).
- Generacion de codigo, con un 9% del dataset de entrenamiento dedicado a codigo.
- Conversacion en formato chat multi-turno (el adaptador se entrena con `data_format: chat`).
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada; depende de lo que ofrezca Qwen3-4B-Base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque el base Qwen3 es multilingue.
- Modo thinking: no documentado en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Evaluacion de pipelines LoRA/SFT: el adaptador sirve como referencia reproducible para validar un flujo de entrenamiento con AutoScientist (configuracion JSON publicada, hiperparametros completos y dataset de 90.681 filas), util para equipos que quieran montar su propio proceso de ajuste.
- Asistente de QA de dominio con rol de experto: el adaptador esta entrenado sobre `expert_roleplay_qa`, por lo que puede usarse para prototipar respuestas con tono y estructura de experto en dominios como matematicas, ciencia o consejo de producto, siempre que se valide la calidad frente al base.
- Generacion de codigo asistida en ingles: con un 9% del dataset dedicado a codigo, puede emplearse como punto de partida para tareas de generacion y explicacion de codigo en entornos de desarrollo, aunque sin garantias de calidad superiores al base.
- Educacion y tutoria: el 4% de datos academicos y el 11% de ciencia permiten prototipar un tutor conversacional en ingles para preguntas de nivel educativo medio.
- Analisis de mercado y consejo de producto: los dominios market-analysis (3%) y product-advice (3%) permiten experimentar con asistentes de recomendacion, aunque el volumen de datos es bajo y requiere evaluacion cuidadosa.
- Investigacion sobre generalizacion de adaptadores: la model card reporta una tasa de victoria del 69% frente al base en un test in-distribution general, lo que lo convierte en un caso de estudio para medir cuanto generaliza un LoRA de rango 16 entrenado con datos muy dispersos.
- Base para fine-tuning posterior: al ser un adaptador PEFT ligero (0,3 GB), puede combinarse o sustituirse por otros adaptadores en el mismo base Qwen3-4B-Base sin necesidad de duplicar el modelo completo.

## Benchmarks y rendimiento

La unica metrica publicada en la model card es la tasa de victoria frente al modelo base en un test held-out in-distribution:

| Dominio | Tasa de victoria vs. modelo base |
|---|---|
| general | 69% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco se detallan el tamano del test set, el protocolo de evaluacion ni los jueces utilizados para calcular la tasa de victoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador en si ocupa 0,3 GB en FP32; el modelo base Qwen3-4B-Base en BF16 requiere del orden de 8-9 GB de VRAM, y en cuantizacion de 4 bits alrededor de 3-4 GB (estimacion basada en el tamano del base, no en datos de la ficha).
- GPU recomendadas: no especificadas en la informacion proporcionada. Por tamano del base, cabria en GPU consumer de gama alta (RTX 4090, RTX 3090) en BF16 y en GPU de datacenter (A100, H100) para mayor throughput.
- Cabe en consumer GPU: si, al tratarse de un base de 4B; en cuantizacion 4-bit cabe en GPU de 8 GB o incluso en algunos portatiles con GPU dedicada.
- Opciones de despliegue: la model card muestra un ejemplo con `transformers`, `peft` y `accelerate`, fusionando el adaptador con `merge_and_unload()`. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI; al ser un adaptador PEFT, requeriria fusion previa con el base para usar esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay comparativas publicadas en la informacion proporcionada. Como referencia estructural, se compara con el modelo base y con otros adaptadores de la misma familia:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adaptive-Reasoning-Intelligence (este) | LoRA r=16 sobre 4B | No disponible | 69% win rate vs. base (test general) | other | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Base | 4B | No especificado en la ficha | Base de referencia | No especificada en la ficha | Hugging Face |
| Otros adaptadores LoRA sobre Qwen3-4B-Base | Variable (rango y modulos) | Heredado del base | No disponible | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar Qwen/Qwen3-4B-Base y, para la mayoria de motores de inferencia, fusionar los pesos con `merge_and_unload()`.
- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial requiere revisar la licencia del repositorio y la del modelo base Qwen3-4B-Base antes de desplegar.
- Idioma limitado al ingles segun la model card; el rendimiento en castellano no esta documentado.
- El dataset esta muy disperso (23% en "other" y decenas de dominios con menos del 1%), lo que puede producir un ajuste superficial y poco fiable en dominios concretos.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion; el ajuste SFT sobre QA con rol de experto puede incrementar la confianza en respuestas incorrectas.
- La unica metrica de rendimiento es una tasa de victoria del 69% en un test in-distribution general, sin protocolo detallado ni evaluacion out-of-distribution.
- Sin benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluaciones de seguridad o sesgo.
- Traccion minima (0 descargas, 1 like) y fecha de creacion futura (2026-12-17) en los metadatos, lo que sugiere un repositorio reciente y sin validacion comunitaria.
- No se documenta soporte de tool calling, agentes ni modo thinking; no asumir estas capacidades sin probarlas sobre el base fusionado.
- No se especifica la longitud de contexto efectiva tras el ajuste; debe contrastarse con la del base Qwen3-4B-Base.

## Enlaces

- Hugging Face: https://huggingface.co/untoldideas/Adaptive-Reasoning-Intelligence
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Plataforma de entrenamiento Adaption: https://adaptionlabs.ai
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio Transformers: https://github.com/huggingface/transformers
