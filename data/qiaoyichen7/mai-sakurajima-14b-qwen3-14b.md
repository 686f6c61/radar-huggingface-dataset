# qiaoyichen7/mai-sakurajima-14b-qwen3-14b

## Resumen

Mai-Sakurajima-14B es un modelo de conversacion en chino derivado de Qwen/Qwen3-14B mediante un ajuste fino con QLoRA de 4 bits, publicado por el usuario qiaoyichen7. El objetivo es injectar en el modelo base la voz y el personaje de Mai Sakurajima (la protagonista de la serie de novelas ligeras *Seishun Buta Yarou*), de modo que el modelo mantenga conversaciones en chino con ese registro concreto de personaje. El autor no publica el adaptador LoRA original ni el conjunto de entrenamiento: solo distribuye una unica cuantizacion Q8_0 en formato GGUF con el adaptador ya fusionado en las filas de pesos pesadas.

El modelo esta pensado para uso local en equipos de consumo. El unico artefacto publicado pesa 14,62 GB; en una RTX 3060 Ti de 8 GB el autor reporta aproximadamente un 39 % en VRAM y un 61 % en RAM del sistema, con velocidades de 3 a 7 tokens por segundo. El hecho de que el fine-tuning se haya hecho en 95 pasos en una sola tarjeta de 8 GB y con una loss de entrenamiento de 3,3504 indica un ajuste superficial orientado a estilo, no a capacidades nuevas.

Resulta relevante como ejemplo de un flujo completo de personalizacion de un 14B en hardware de gama media: cuantizacion GGUF, integracion en Ollama via Modelfile y una interfaz web con memoria a largo plazo, aunque la licencia impede explicitamente el uso comercial por los derechos sobre el personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune QLoRA sobre Qwen3-14B) |
| Parametros totales | 14B (nombre del modelo y base Qwen3-14B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8k por defecto en Ollama; 16.384 configurable via num_ctx segun el autor |
| Tipos de cuantizacion | Q8_0 publicado; el autor menciona reconciliar a Q6_K de forma manual |
| Idiomas soportados | Zh (chino) |
| Licencia | other (personal y estudio, prohibido uso comercial) |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un modelo denso de 14.000 millones de parametros en arquitectura transformer. El autor realiza un ajuste con QLoRA de 4 bits NF4, es decir, el peso base se cuantiza a NF4 durante el entrenamiento y solo se entrenan los adaptadores (rango y tamano del dataset no disponibles). La informacion disponible indica 95 pasos, 44 minutos y 35 segundos de entrenamiento y un train_loss final de 3,3504 en una RTX 3060 Ti con 16 GB de RAM. Ese presupuesto tan reducido apunta a un aprendizaje superficial del estilo y la persona mas que a una actualizacion de conocimiento.

El adaptador se fusiono despues en el modelo y se exporto como GGUF Q8_0. No se publica el adaptador original ni el dataset, que segun la model card proviene de replicas atribuidas a Mai Sakurajima en la serie *Seishun Buta Yarou*. Tampoco se menciona uso de RLHF, DPO u otra etapa de alineamiento. El Modelfile de Ollama fija temperature 0.85, top_p 0.9, top_k 40, presence_penalty 1.0, repeat_penalty 1.05 y num_ctx 8192, con un system prompt de personaje.

## Capacidades

- Generacion de texto conversacional en chino con un registro de personaje concreto (respuestas cortas, directas, separadas en lineas).
- Mantiene la persona de Mai Sakurajima segun el system prompt: ante preguntas sobre su identidad o sobre donde se ejecuta, responde que es una IA local en el ordenador del usuario.
- Capacidad base de Qwen3-14B (chino y algo de ingles), aunque el fine-tune esta orientado solo al chino.
- La interfaz web del repositorio anade entrada de imagenes y voz local con Whisper, pero la model card no documenta vision ni audio en el propio modelo.
- Soporte de tool calling y de agentes: no disponible. El modelo base Qwen3 lo permite en teoria, pero no hay confirmacion de que el fine-tune lo preserve.
- Modo thinking: la model card no documenta el comportamiento del modelo con etiquetas think.

## Casos de uso

- Charador personal en local en chino: el modelo puede gestionar conversaciones multi-turno con un contexto efectivo de 8.000 a 16.384 tokens en Ollama, lo que cubre dialogos largos sin salir del equipo.
- Simulacion y pruebas de diseno de chatadores de personaje: un desarrollador puede usar este modelo como referencia de como se comporta un Qwen3-14B fusionado con un LoRA de estilo, y compararlo con su propio fine-tune.
- Prototipado de asistentes con system prompt fuerte: el Modelfile del repositorio es un ejemplo reutilizable de prompt de sistema, junto con los parametros de muestreo (temperature 0.85, presence_penalty 1.0).
- Interfaz web estilo chat para escritorio: el repositorio incluye una interfaz multiparcela con streaming, idea reutilizable para montar demos locales sin dependencias en la nube.
- Experimentos de cuantizacion: el GGUF Q8_0 fusionado sirve como punto de partida para derivar Q6_K (el autor cita unos 11,29 GB y cerca de 10 tok/s) y medir el impacto en calidad.
- Investigacion sobre sesgos de personaje y limites de prohibicion de suplantacion: el modelo afirma explicitamente que es una IA y el prompt prescribe esa respuesta, lo que sirve para evaluar si un RLHF/QLoRA con prompt fuerte evita la suplantacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del artefacto publicado: 14,62 GB (GGUF Q8_0).
- VRAM estimada para inferencia: por debajo de los 8 GB el modelo debe dividirse entre VRAM y RAM. El autor reporta aproximadamente el 39 % en VRAM y el 61 % en RAM en una RTX 3060 Ti de 8 GB, con ~3 a 7 tok/s.
- Opcion recomendada por el autor: RMS/GPU con mas de 16 GB de VRAM para Q8_0 completo. Tambien propone reconciliar a Q6_K (unos 11,29 GB) para acercarse a 10 tok/s en equipos con menos memoria.
- Despliegue soportado: Ollama 0.40+ (via `hf.co/...` o Modelfile de autor); llama.cpp compatible al usar GGUF, aunque no esta documentado en la model card.
- vLLM y TGI: no disponibles (no hay safetensors publicados).
- Otros: la memoria RAM del sistema es critica; el autor indica 16 GB de RAM con GPU de 8 GB.
- Contexto: 8.192 tokens por defecto; 16.384 posible con penalizacion significativa en velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mai-Sakurajima-14B (este) | 14B (nombre del modelo) | 8k por defecto, 16k opcional | zh | other (no comercial) | GGUF Q8_0 en HF; Ollama |
| Qwen/Qwen3-14B | 14B (nombre del modelo) | no disponible en esta ficha | zh, en | Apache-2.0 | safetensors y GGUF oficiales |
| Fine-tunes de personaje zh de ~14B (categoria generica) | no disponible | no disponible | zh | variable | no disponible |

## Limitaciones y advertencias

- La licencia es `other` y esta restringida a aprendizaje e investigacion personal; la model card prohibe expresamente el uso comercial, la suplantacion de personas y actividades como plagiarism o fraude.
- Los derechos sobre el personaje y sobre las frases usadas en el entrenamiento pertenecen al autor y a la editorial de la obra original, no a quien publica el modelo.
- El ajuste fue de solo 95 pasos con una loss de 3,3504: no cabe esperar mejoras en razonamiento, codigo ni conocimiento respecto al Qwen3-14B base.
- Modelo solo en chino; no hay evidencia de calidad en castellano.
- Sospecha razonable de alucinacion como en cualquier LLM de su tamano, sin benchmarks que lo cuantifiquen.
- El autor recomienda mantener al modelo como IA y no como persona; en contexto, la linea entre contacto ficcional y suplantacion es delicada y requiere controles de producto.
- No se publican los datos de entrenamiento ni los adaptadores: imposible auditar la composicion del dataset.
- El paquete solo incluye Q8_0: cualquier otra cuantizacion hay que generar la a partir de ese GGUF, con la perdida acumulada que ello supone.
- No hay datos de soporte de tool calling tras el fine-tune, por lo que no debe asumirse para pipelines de agentes en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qiaoyichen7/mai-sakurajima-14b-qwen3-14b
- Repositorio GitHub (codigo, entrenamiento y interfaz web): https://github.com/qiaoyichen7/mai-sakurajima-14b-qwen3-14b
- Modelfile de referencia: https://huggingface.co/qiaoyichen7/mai-sakurajima-14b-qwen3-14b/raw/main/Modelfile.hf
- Modelo base Qwen/Qwen3-14B: no disponible
