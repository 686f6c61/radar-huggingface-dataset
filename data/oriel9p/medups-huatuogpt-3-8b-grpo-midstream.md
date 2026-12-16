# oriel9p/MedUPS-HuatuoGPT-3-8B-GRPO-Midstream

## Resumen

MedUPS-HuatuoGPT-3-8B-GRPO-Midstream es un adaptador LoRA publicado por el usuario oriel9p sobre el modelo base FreedomIntelligence/HuatuoGPT-3-8B, un modelo de lenguaje de 8.000 millones de parametros orientado al dominio medico y entrenado originalmente en chino. El adaptador se ha entrenado mediante GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo sin modelo critico que se ha popularizado para afinar el razonamiento en tareas verificables, y se distribuye en formato PEFT/safetensors con un tamano de repositorio de 0,2 GB, lo que confirma que solo contiene los pesos del adaptador y no el modelo completo.

La relevancia de esta ficha es limitada pero informativa: se trata de un experimento de ajuste intermedio ("Midstream") sobre un modelo medico ya existente, con cero descargas y cero likes en el momento de la consulta, y con una model card que practicamente no ha sido cumplimentada (todos los campos aparecen como "[More Information Needed]"). No hay informacion publicada sobre datos de entrenamiento, hiperparametros, evaluacion ni licencia.

Por tanto, esta ficha documenta lo que se puede verificar objetivamente a partir de los metadatos de Hugging Face y del modelo base, y marca explicitamente como "no disponible" todo aquello que el autor no ha declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base HuatuoGPT-3-8B); el repositorio contiene un adaptador LoRA entrenado con GRPO |
| Parametros totales | 8.000 millones en el modelo base; el adaptador LoRA ocupa aproximadamente 0,2 GB en disco (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; las cuantizaciones del modelo base no estan documentadas aqui) |
| Idiomas soportados | no disponibles (el modelo base HuatuoGPT-3-8B esta orientado al chino; el adaptador no declara idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se distribuye por separado en safetensors |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino un adaptador de bajo rango (LoRA) pensado para cargarse sobre FreedomIntelligence/HuatuoGPT-3-8B mediante la libreria PEFT 0.19.1. El entrenamiento se ha realizado con TRL y la tecnica GRPO, un algoritmo de optimizacion de politica que estima la linea base a partir de un grupo de respuestas muestreadas para la misma pregunta, evitando la necesidad de un modelo critico separado. Este esquema se usa habitualmente para reforzar respuestas correctas en tareas con recompensa verificable (matematicas, razonamiento clinico con respuesta unica, etc.).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la longitud de las secuencias, el rango y alpha del adaptador, la tasa de aprendizaje, el numero de pasos ni si se aplico alguna fase previa de SFT. El sufijo "Midstream" del nombre sugiere un checkpoint intermedio dentro de un proceso de entrenamiento mas largo, pero el autor no lo documenta. Tampoco hay informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en el dominio medico, heredada del modelo base HuatuoGPT-3-8B.
- Razonamiento clinico y respuesta a preguntas medicas, presumiblemente reforzado por el entrenamiento con GRPO, aunque no hay evaluacion publicada que lo confirme.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo base esta orientado al chino.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Experimentacion academica con GRPO sobre modelos medicos: el adaptador sirve como punto de partida reproducible para investigar como afecta el ajuste por refuerzo a un modelo clinico de 8B, cargandolo sobre HuatuoGPT-3-8B con PEFT y comparando respuestas antes y despues del adaptador.
- Investigacion de tecnicas de ajuste eficiente en dominio sanitario: al ocupar solo 0,2 GB, el adaptador permite iterar rapidamente sobre un modelo base grande sin necesidad de reentrenar los 8.000 millones de parametros.
- Evaluacion comparativa de checkpoints intermedios: el sufijo "Midstream" lo hace util para estudiar la evolucion del rendimiento a lo largo de un entrenamiento GRPO, siempre que el autor publique la curva de evaluacion (actualmente no disponible).
- Prototipado de asistentes medicos en chino: combinado con el modelo base, puede emplearse en demos internas de preguntas y respuestas clinicas, con la advertencia de que no hay validacion publicada.
- Estudio de la degradacion por sobreajuste en RL: los checkpoints intermedios de GRPO son candidatos habituales para analizar colapso de diversidad y sobreoptimizacion de la recompensa.
- Base para futuros ajustes especificos: al ser un adaptador LoRA, se puede componer o continuar entrenando con datos propios de un subdominio (por ejemplo, farmacologia o triaje) sin tocar los pesos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en si ocupa unos 0,2 GB, pero debe cargarse junto con el modelo base de 8.000 millones de parametros. En fp16/bf16 el modelo base requiere aproximadamente 16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. Estas cifras son estimaciones basadas en el tamano del modelo base, no en datos publicados por el autor.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer: si, en RTX 4090/3090 en fp16, y en GPUs de 8-12 GB (RTX 4070, RTX 3060 12 GB) si se cuantiza el modelo base a 4 u 8 bits.
- Opciones de despliegue: vLLM y TGI para servir el modelo base fusionado con el adaptador; llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF; transformers + PEFT para cargar el adaptador directamente sobre el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedUPS-HuatuoGPT-3-8B-GRPO-Midstream | 8B (base) + adaptador LoRA | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| FreedomIntelligence/HuatuoGPT-3-8B | 8B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base) |
| HuatuoGPT-II-7B | 7B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Meditron-7B | 7B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

La comparativa se limita a modelos de la misma familia o tamano; no se dispone de datos de rendimiento ni de licencia verificados en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Model card practicamente vacia: todos los campos relevantes (datos de entrenamiento, hiperparametros, evaluacion, licencia, idiomas) aparecen como "[More Information Needed]".
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que consultar la licencia del modelo base FreedomIntelligence/HuatuoGPT-3-8B antes de cualquier despliegue.
- Riesgo de alucinacion clinica: al ser un modelo medico sin evaluacion publicada, no es apto para uso clinico real ni para dar consejo medico sin supervision humana.
- Sesgos potenciales heredados del modelo base: sesgo hacia el chino y hacia datos clinicos de origen chino; comportamiento en castellano no documentado.
- Checkpoint intermedio ("Midstream"): no hay garantia de que sea el mejor checkpoint del entrenamiento; podria estar por debajo del modelo base en algunas tareas.
- Sin resultados de benchmarks: no se puede verificar que el ajuste GRPO haya mejorado el rendimiento respecto al modelo base.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion externa.
- Dependencia de PEFT 0.19.1: la carga requiere una version concreta de la libreria, lo que puede complicar la reproducibilidad.
- No se documenta el rango del adaptador ni si debe fusionarse con el modelo base antes de servirse; en produccion conviene fusionar y convertir a un formato de despliegue (vLLM, GGUF) y validar la salida.

## Enlaces

- Hugging Face: https://huggingface.co/oriel9p/MedUPS-HuatuoGPT-3-8B-GRPO-Midstream
- Modelo base: https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-8B
- Paper de referencia citado en los tags (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Libreria PEFT: https://huggingface.co/docs/peft
- Libreria TRL: https://huggingface.co/docs/trl
