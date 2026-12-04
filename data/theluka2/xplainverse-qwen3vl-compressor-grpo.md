# theluka2/xplainverse-qwen3vl-compressor-grpo

## Resumen

XPlainVerse Qwen3-VL Compressor GRPO es un adaptador LoRA de tipo texto sobre el modelo multimodal Qwen3-VL-8B-Instruct, desarrollado por el usuario theluka2 (TheLukaDragar) en el contexto del reto academico XPlainVerse presentado en MRAC '26. Su funcion es muy concreta: transformar una explicacion forense compleja sobre por que una imagen es falsa en una explicacion simple, en lenguaje cotidiano, de una o dos frases y un maximo aproximado de 35 palabras.

El adaptador se inicializa a partir de un checkpoint previo entrenado con SFT (theluka2/xplainverse-qwen3vl-compressor-sft) y se afina despues con GRPO (Group Relative Policy Optimization) usando una recompensa compuesta de BERTScore y una metrica normalizada de simplicidad (SLE_norm). El resultado es el checkpoint de produccion del reto (CodaBench 801131), pensado para la fase final de simplificacion dentro de un pipeline de explicabilidad de imagenes falsas.

Es relevante ahora porque ejemplifica un patron emergente: adaptadores pequenos y especializados sobre modelos base grandes, entrenados con RL para una tarea de transformacion de texto muy acotada. El repositorio pesa solo 0,2 GB, lo que permite desplegarlo sobre el modelo base de 8B sin duplicar pesos. La tarea esta restringida a imagenes falsas; para imagenes reales el reto copia directamente la explicacion compleja a la simple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer multimodal Qwen3-VL-8B-Instruct |
| Parametros totales | 8B en el modelo base; el adaptador LoRA no declara recuento propio (repo de 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (la model card solo muestra carga en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (adaptador); el modelo base Qwen3-VL-8B-Instruct usa la licencia Qwen |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango r=16 y alpha=32 aplicado sobre Qwen3-VL-8B-Instruct. Aunque el modelo base es multimodal (vision-lenguaje), este adaptador se usa en modo solo texto: recibe un mensaje de usuario compuesto por un prefijo de tarea fijo seguido de la explicacion compleja, y devuelve una o dos frases cortas. El checkpoint publicado corresponde al paso 4800 del entrenamiento con GRPO.

El entrenamiento parte del checkpoint-10000 del compresor SFT y utiliza el conjunto de datos XPlainVerse (filas de imagenes falsas) en formato JSONL (`train_compressor_grpo.jsonl`). La recompensa combina 0,7 x BERTScore de la explicacion simple y 0,3 x SLE_norm, definida en `compressor_reward.py`. La configuracion de GRPO emplea 8 rollouts por prompt, coeficiente KL beta=0,04 y tasa de aprendizaje 1e-6. El prefijo de tarea instruye explicitamente a evitar vocabulario tecnico como "artifact", "synthesis", "inconsistency", "generation", "synthetic" o "anatomical", y a no introducir hechos nuevos.

## Capacidades

- Transformacion de texto: reescribe una explicacion forense compleja en una explicacion simple de una o dos frases (maximo aproximado de 35 palabras).
- Simplificacion controlada: mantiene la razon visual principal y el objeto al que se refiere, sin anadir informacion nueva.
- Supresion de jerga tecnica: el prompt de tarea prohibe terminos como "artifact" o "synthetic".
- Generacion de texto en modo chat mediante plantilla de chat de Qwen3-VL.
- No soporta tool calling ni function calling de forma documentada.
- No se documentan capacidades de agente ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; la tarea y el dataset estan en ingles.
- Capacidades especiales: ninguna documentada mas alla de la simplificacion; no se describe modo thinking, vision ni audio en el adaptador (aunque el modelo base sea multimodal, este adaptador es solo texto).

## Casos de uso

- Explicabilidad de deteccion de imagenes falsas: dentro del pipeline XPlainVerse, el adaptador toma la salida de la fase de explicacion compleja (Pass-2) y la convierte en una frase comprensible para usuarios no expertos, que es exactamente el objetivo del reto.
- Moderacion de contenido asistida: cuando un sistema de deteccion marca una imagen como falsa, el adaptador genera un aviso breve y llano para el usuario final, evitando terminos tecnicos que confundan.
- Interfaces de verificacion de hechos: integrado tras un clasificador de imagenes sinteticas, produce mensajes de una o dos frases adecuados para mostrarse en una UI de fact-checking.
- Generacion de etiquetas y avisos en plataformas: permite redactar de forma automatica y consistente el texto que acompana a una imagen marcada como falsa, con un limite de palabras que encaja en componentes de interfaz compactos.
- Evaluacion de tecnicas de RL para simplificacion: sirve como referencia reproducible para estudiar GRPO con recompensas compuestas (BERTScore + simplicidad) en tareas de reescritura acotada.
- Investigacion academica sobre explicabilidad multimodal: el par SFT + GRPO y el codigo del reto permiten reproducir y comparar estrategias de simplificacion en el benchmark XPlainVerse.
- Prototipado rapido: al ser un adaptador de 0,2 GB sobre un base de 8B, se puede cargar con `PeftModel.from_pretrained` junto al modelo base para experimentar sin entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia el checkpoint de produccion del reto (CodaBench 801131) y las metricas de recompensa de entrenamiento (BERTScore y SLE_norm), sin tablas de resultados comparativos.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa unos 0,2 GB; el modelo base Qwen3-VL-8B-Instruct en bfloat16 requiere aproximadamente 16 GB de VRAM, mas el overhead de activaciones y del procesador.
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para despliegue en produccion con margen; una RTX 4090 (24 GB) es suficiente para inferencia en bfloat16.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 (24 GB); en tarjetas de 16 GB puede requerir cuantizacion del modelo base, no documentada en la model card.
- Opciones de despliegue: `transformers` + `peft` (patron documentado en la model card); vLLM, TGI, llama.cpp u Ollama no estan documentados para este adaptador, aunque podrian aplicarse al modelo base si se fusionan los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XPlainVerse Qwen3-VL Compressor GRPO (este) | 8B (base) + LoRA | no disponible | Simplificacion de explicaciones forenses | Apache-2.0 (adaptador) | Hugging Face, 32 descargas |
| theluka2/xplainverse-qwen3vl-compressor-sft | 8B (base) + LoRA | no disponible | Misma tarea, fase SFT previa | no disponible | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible en la informacion | Modelo multimodal generalista | Licencia Qwen | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance restringido: solo esta pensado para imagenes falsas; para imagenes reales el reto copia la explicacion compleja a la simple sin pasar por el adaptador.
- Tarea unica: no es un modelo generalista; fuera del prompt de simplificacion su comportamiento no esta documentado.
- Riesgo de alucinacion: aunque el prompt prohibe introducir hechos nuevos, no hay garantia formal de que el modelo no anada detalles; conviene validar las salidas en produccion.
- Idioma: el dataset y la tarea estan en ingles; no se documenta soporte multilingue.
- Licencia: el adaptador es Apache-2.0, pero el modelo base Qwen3-VL-8B-Instruct se rige por la licencia Qwen, que hay que revisar para uso comercial.
- Dependencia del prefijo: el rendimiento depende de usar exactamente el prefijo de tarea documentado; variaciones en el prompt pueden degradar la salida.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de un modelo base grande puede heredar sesgos de este.
- Madurez: repositorio con 0 likes y 32 descargas, creado y actualizado el mismo dia; no hay evidencia de uso en produccion a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/theluka2/xplainverse-qwen3vl-compressor-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Checkpoint SFT previo: https://huggingface.co/theluka2/xplainverse-qwen3vl-compressor-sft
- Paper (MRAC '26): https://doi.org/10.1145/3840474.3840547
- Codigo del reto: https://github.com/TheLukaDragar/XPlainVerse-ACMChallenge
- Dataset: https://huggingface.co/datasets/Abhijeet8901/XPlainVerse
