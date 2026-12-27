# sameerkharel/WorldProxy-Relational-3B-GSPO

## Resumen

WorldProxy-Relational-3B-GSPO es un adaptador LoRA publicado por el usuario sameerkharel sobre el modelo base Qwen2.5-3B-Instruct de Alibaba, en su version cuantizada a 4 bits gestionada por Unsloth (`unsloth/Qwen2.5-3B-Instruct-bnb-4bit`). El repositorio contiene unicamente los pesos del adaptador (0,1 GB), no un modelo completo, y esta etiquetado con `peft`, `lora`, `sft` y `trl`, lo que indica un ajuste fino supervisado (SFT) sobre el modelo base.

El nombre sugiere un ajuste orientado a "WorldProxy" y razonamiento relacional, con las siglas GSPO posiblemente referidas a un metodo de optimizacion tipo Group Sequence Policy Optimization, pero la model card no proporciona ninguna descripcion tecnica, datos de entrenamiento ni evaluacion, por lo que todas estas interpretaciones son especulativas. El modelo no registra descargas ni "likes" en el momento de la consulta (0 y 0), se creo y actualizo el 27 de diciembre de 2026 y carece de licencia declarada.

Su relevancia es limitada: se trata de un experimento de ajuste fino pequeno y sin documentar, interesante solo como ejemplo de flujo Unsloth + PEFT sobre Qwen2.5-3B, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen2.5-3B-Instruct (base cuantizada en 4 bits con bitsandbytes) |
| Parametros totales | 3B en el modelo base; rango y numero de parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el repo; el modelo base Qwen2.5-3B-Instruct soporta hasta 32 768 tokens |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen2.5, multilingue) |
| Licencia | No disponible (el modelo base Qwen2.5 sigue licencia Apache 2.0 salvo excepciones de modelos de mayor tamano) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA entrenado con la libreria PEFT (version 0.22.0) sobre `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, un Qwen2.5-3B-Instruct cargado en cuantizacion de 4 bits mediante bitsandbytes y optimizado para entrenamiento con Unsloth. Las etiquetas indican SFT (supervised fine-tuning) con TRL, aunque se desconoce si se aplico alguna fase adicional de refuerzo (el sufijo "GSPO" del nombre podria apuntar a ello, sin confirmacion en la card).

No hay informacion sobre volumen de datos, composicion del dataset, hiperparametros (rango LoRA, alpha, tasa de aprendizaje, epocas), precision de entrenamiento ni hardware utilizado. La unica referencia tecnica de la card es la cita a Lacoste et al. (2019) para el calculo de emisiones, que es texto plantilla sin rellenar.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento, codigo y matematicas basicas segun las capacidades del modelo base; no hay evaluacion especifica del adaptador.
- Soporte de tool calling y function calling: no confirmado en el adaptador; el modelo base Qwen2.5-Instruct lo soporta.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no declaradas en el repo; el modelo base cubre mas de 29 idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo base es solo texto.
- El ajuste podria estar orientado a tareas relacionales o de simulacion ("WorldProxy"), pero no hay documentacion que lo respalde.

## Casos de uso

- Experimentacion con flujos de ajuste fino ligero: el repositorio sirve como ejemplo reproducible de entrenamiento LoRA con Unsloth y PEFT sobre un Qwen2.5-3B cuantizado en 4 bits, util para validar pipelines antes de escalar a modelos mayores.
- Investigacion sobre metodos de optimizacion (posible GSPO): si el sufijo del nombre refleja un metodo de policy optimization por grupos, el adaptador podria usarse como punto de partida para comparar tecnicas de ajuste en modelos de 3B.
- Prototipado de tareas relacionales: el nombre "Relational" sugiere aplicaciones de razonamiento sobre relaciones entre entidades (grafos, bases de conocimiento, simulaciones de mundo), aunque sin evaluacion que lo confirme.
- Despliegue en entornos con recursos muy limitados: al ser un adaptador de 0,1 GB sobre una base de 3B en 4 bits, cabe en GPUs de consumo y permite pruebas rapidas de inferencia conversacional.
- Fine-tuning incremental sobre el adaptador: al ser PEFT, se puede cargar junto al modelo base para continuar el entrenamiento con nuevos datos sin reentrenar los 3B completos.
- Evaluacion comparativa de adaptadores: util como baseline en estudios internos que comparen adaptadores comunitarios sobre Qwen2.5-3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye ninguna evaluacion (MMLU, HumanEval, GSM8K ni otras) ni datos de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2-3 GB con la base en 4 bits mas el adaptador; con cuantizacion adicional (GGUF Q4) el modelo base de 3B ocupa aproximadamente 2 GB.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Tambien es viable en CPU con llama.cpp.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers + PEFT (ruta nativa del repo); para llama.cpp, Ollama o vLLM seria necesario fusionar el adaptador con el modelo base y exportar a GGUF o safetensors completos, proceso no documentado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sameerkharel/WorldProxy-Relational-3B-GSPO | 3B (base) + adaptador LoRA | No disponible (base: 32K) | Sin evaluacion publicada | No disponible | Hugging Face, 0 descargas |
| Qwen2.5-3B-Instruct (base) | 3B | 32 768 tokens | Publicado por Alibaba en su model card (MMLU, HumanEval, GSM8K) | Apache 2.0 | Muy extendido, amplia herramienta |
| Llama-3.2-3B-Instruct | 3B | 128K tokens | Publicado por Meta | Llama 3.2 Community License | Muy extendido |
| Gemma-2-2B-it | 2B | 8 192 tokens | Publicado por Google | Gemma Terms of Use | Muy extendido |

El adaptador no aporta datos propios que permitan compararlo en rendimiento; la comparacion realista es con su propio modelo base, que es abierto, documentado y ampliamente soportado.

## Limitaciones y advertencias

- Model card sin completar: todos los campos de descripcion, datos de entrenamiento y evaluacion contienen "[More Information Needed]". No hay forma de saber para que tarea se ajusto ni con que datos.
- Licencia no declarada: no es posible asumir permisos de uso comercial; hay que verificar las condiciones del modelo base Qwen2.5 (Apache 2.0 para este tamano) y la ausencia de datos con derechos restrictivos en el ajuste.
- Riesgo de alucinacion: inherente a un modelo de 3B ajustado con datos desconocidos, mayor si el dataset era reducido o sintetico.
- Sin garantias de calidad: 0 descargas y 0 "likes" indican ausencia total de validacion por la comunidad.
- Sesgos: no disponibles; los heredara del modelo base y del dataset de ajuste, ambos no documentados.
- Requiere fusionar el adaptador con el modelo base para usarlo en la mayoria de runtimes de inferencia, paso no documentado en el repositorio.
- El nombre sugiere un proposito especifico (posiblemente simulacion o razonamiento relacional) que no se corresponde con ninguna documentacion verificable; no debe asumirse comportamiento especial sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sameerkharel/WorldProxy-Relational-3B-GSPO
- Modelo base (Unsloth, 4 bits): https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Modelo original Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Paper citado en la card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de carbono: https://mlco2.github.io/impact
