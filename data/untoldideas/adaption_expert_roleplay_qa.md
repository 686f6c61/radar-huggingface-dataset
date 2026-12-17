# untoldideas/adaption_expert_roleplay_qa

## Resumen

`adaption_expert_roleplay_qa` es un adaptador LoRA publicado por el usuario untoldideas sobre el modelo base Qwen/Qwen3-4B-Base, un transformer denso de 4.000 millones de parametros desarrollado por Alibaba Qwen. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) en formato de chat con la plataforma AutoScientist de Adaption Labs, sobre un conjunto de datos denominado `expert_roleplay_qa` de 90.681 filas. Su proposito es especializar al modelo base en respuestas de tipo experto y roleplay conversacional en ingles.

El artefacto no contiene pesos completos, sino solo las matrices LoRA (rango 16, alpha 32) guardadas en FP32, con un tamano de repositorio de 0,3 GB. Para usarlo hay que cargar el modelo base Qwen3-4B-Base y fusionar el adaptador con `merge_and_unload()`. La relevancia practica es limitada: se trata de un experimento de ajuste fino con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados salvo una tasa de victoria del 69% frente al modelo base en un test interno.

La ficha se limita a los datos disponibles en la model card y en los metadatos de Hugging Face; cualquier dato no documentado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA acoplado |
| Parametros totales | 4B en el modelo base; el adaptador LoRA no declara su recuento exacto (r=16, alpha=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (depende de Qwen/Qwen3-4B-Base) |
| Tipos de cuantizacion | El adaptador se guarda en FP32 sin cuantizar; el modelo base admite las cuantizaciones habituales de Qwen3 (BF16, FP16, GGUF, AWQ, GPTQ segun el ecosistema) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` (heredada del modelo base; revisar terminos de Qwen3-4B-Base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Base, un transformer denso de 4B parametros de la familia Qwen3. El entrenamiento es un SFT con LoRA en precision mixta BF16, manteniendo los pesos entrenables como master weights FP32 y guardando el adaptador resultante en FP32 completo sin cuantizacion. Los modulos entrenables cubren todas las proyecciones lineales de atencion y MLP: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.

Los hiperparametros declarados son: rango LoRA 16, alpha 32, dropout 0, learning rate 3e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,1, weight decay 0, max grad norm 1, 3 epocas, batch size "max", `train_on_inputs=false` y 5 evaluaciones. El dataset tiene 90.681 filas con una distribucion de dominios muy dispersa: "other" 23%, matematicas 13%, ciencia 11%, codigo 9%, career-workplace 8%, academic-education 4%, y el resto repartido en categorias de 3% o menos (viajes, entretenimiento, consejo de producto, analisis de mercado, naturaleza, fitness, familia, crecimiento personal, tecnologia, geografia, cultura, historia, escritura, gobernanza, medicina, arquitectura, analisis de datos, how-to, corporativo, idioma, juegos, religion, legal, arte, cocina, roleplay, finanzas personales y musica). Destaca que la categoria "roleplay" figura con un 0% reportado, lo que resulta llamativo dado el nombre del adaptador.

No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal. La unica innovacion operativa es el pipeline AutoScientist de Adaption Labs, que automatiza la seleccion de hiperparametros y la evaluacion.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat (roles user/assistant).
- Especializacion en respuestas de tipo experto y roleplay, segun el nombre del adaptador y el dataset de entrenamiento.
- Cobertura amplia de dominios por la composicion del dataset: matematicas, ciencia, codigo, carrera profesional, educacion, viajes, tecnologia, cultura e historia entre otros.
- Capacidades heredadas de Qwen3-4B-Base: razonamiento, generacion de codigo y matematicas basicas, aunque el adaptador no las refuerza de forma especifica.
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingues: solo ingles declarado; el modelo base Qwen3 soporta mas idiomas, pero el adaptador no los ha entrenado.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; Qwen3-4B-Base es un modelo de texto sin modo thinking explicito.

## Casos de uso

- Asistente conversacional de roleplay en ingles: el adaptador se ha entrenado sobre un dataset de QA experto y roleplay, por lo que es adecuado para prototipos de personajes o simulaciones de conversacion en ingles con un modelo de 4B parametros desplegable en una sola GPU.
- Generacion de respuestas de tipo experto en dominios generales: gracias a la mezcla de matematicas (13%), ciencia (11%) y codigo (9%) en el dataset, puede usarse como base para un asistente de consultas tecnicas de proposito general en ingles.
- Evaluacion de tecnicas de adaptacion LoRA: el repositorio incluye la configuracion completa de AutoScientist y los hiperparametros, lo que lo convierte en un caso de estudio reproducible para investigar SFT con LoRA sobre Qwen3-4B.
- Integracion en pipelines de chat con `transformers` y `peft`: el adaptador se fusiona con `merge_and_unload()` y se sirve con la pipeline de generacion de texto, apto para entornos de investigacion con recursos limitados.
- Fine-tuning incremental sobre el adaptador: al estar en FP32 y con rango 16, es facil continuar el entrenamiento o combinarlo con otros adaptadores LoRA para tareas especificas.
- Prototipado rapido de asistentes de carrera y educacion: las categorias career-workplace (8%) y academic-education (4%) del dataset lo hacen util como base para demos de orientacion profesional y academica en ingles.

## Benchmarks y rendimiento

La model card solo reporta una evaluacion interna de tasa de victoria frente al modelo base:

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 69% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La tasa de victoria del 69% procede de un test held-out en distribucion y de un test de dominio mas amplio, pero no se detalla el metodo de evaluacion ni el tamano de las muestras.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B en BF16 requiere aproximadamente 8-9 GB de VRAM; en cuantizacion 8 bits unos 5-6 GB; en 4 bits unos 3-4 GB. El adaptador LoRA en FP32 anade un overhead minimo (0,3 GB en disco, menos tras fusionar).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para BF16 sin cuantizar; RTX 3090/4080 para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: `transformers` + `peft` (segun el ejemplo de la model card), vLLM y TGI tras fusionar el adaptador, llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| adaption_expert_roleplay_qa (este) | 4B (base) + LoRA r=16 | no disponible | other | Hugging Face, 0 descargas | Adaptador SFT en ingles, win rate 69% vs base |
| Qwen/Qwen3-4B-Base | 4B | no disponible en esta ficha | otra licencia de Qwen | Hugging Face, ampliamente usado | Modelo base sin ajuste conversacional |
| Qwen/Qwen3-4B (instruct) | 4B | no disponible en esta ficha | otra licencia de Qwen | Hugging Face | Version instruct oficial, con alineamiento |
| Adaptadores LoRA comunitarios sobre Qwen3-4B | 4B (base) + LoRA | variable | variable | Hugging Face | Calidad y datos muy dispares; sin benchmarks comparables |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas; la unica metrica es el win rate interno del 69% frente al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo en ingles y con un dataset de dominios muy disperso, puede reflejar sesgos del corpus de origen.
- Riesgo de alucinacion: propio de un modelo de 4B sin alineamiento RLHF adicional; el adaptador no incorpora mecanismos de verificacion.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no se especifica en la model card y depende del modelo base.
- Restricciones de licencia: la licencia es `other` y no se detallan terminos; hay que revisar la licencia de Qwen/Qwen3-4B-Base antes de cualquier uso comercial.
- Caveat de produccion: el adaptador se guarda en FP32 sin cuantizar y debe fusionarse con el modelo base para inferencia rapida; no se han publicado evaluaciones de robustez, seguridad ni latencia.
- La categoria "roleplay" aparece con un 0% reportado en la distribucion del dataset, lo que contradice parcialmente el nombre del adaptador y sugiere revisar el dataset antes de confiar en su especializacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/untoldideas/adaption_expert_roleplay_qa
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Plataforma de entrenamiento Adaption: https://adaptionlabs.ai
