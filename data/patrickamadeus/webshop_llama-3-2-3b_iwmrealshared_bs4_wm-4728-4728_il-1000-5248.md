# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.1000.5248

## Resumen

Checkpoint intermedio de un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` sobre el entorno WebShop (compra online simulada), publicado por el usuario `patrickamadeus` dentro del proyecto `imagined-experience`. El modelo no es un asistente generalista: es un agente especializado en tareas de navegacion y compra en WebShop, entrenado en dos etapas secuenciales (world model y luego imitation learning sobre trayectorias expertas).

La primera etapa (`WM.4728.4728`) entrena al modelo como world model: dado un estado y una accion, predecir la siguiente observacion, usando 18.911 filas de transiciones expertas y alternativas generadas por el propio Llama-3.2-3B-Instruct con el resultado devuelto por el entorno real. La segunda etapa (`IL.1000.5248`) aplica imitation learning sobre 15.678 filas expertas del dataset `osunlp/early-experience` (webshop/expert_sft.jsonl), y el checkpoint publicado corresponde al paso 1.000 de una agenda de 5.248 pasos, es decir, un snapshot a 0,26 epocas de esa segunda etapa.

Su relevancia es acotada pero clara: documenta de forma reproducible (config, hashes de dataset, commit de git en `resume/`) un pipeline de entrenamiento de agentes con world model + IL sobre un modelo de 3B, con resultados medidos en WebShop (24,6 de exito y 61,6 de score en 256 episodios). Es material de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 (3,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (heredados de Llama 3.2 Instruct, no declarados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Etapa 1 (WM) | 18.911 filas, 4.728 pasos, 1,00 epocas |
| Etapa 2 (IL) | 15.678 filas, 1.000 de 5.248 pasos, 0,26 epocas |
| Batch efectivo | 4 filas por paso |
| Optimizador | paged AdamW 8-bit, lr 1e-5, cosine con 3% warmup por etapa, bf16, seed 0 |
| Framework de entrenamiento | LlamaFactory SFT |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se somete a un ajuste fino completo (no LoRA) con LlamaFactory SFT, en bf16, con paged AdamW 8-bit, learning rate 1e-5, agenda coseno con 3% de warmup por etapa, longitud maxima de 4.096 tokens y semilla 0. El nombre del repositorio codifica la agenda completa: `<benchmark>_<model>_<ARM>_bs<batch>_<LABEL>.<paso>.<pasos programados>`.

La etapa 1 (`WM.4728.4728`) entrena al modelo como world model con 18.911 filas que mapean (estado, accion) a la siguiente observacion. Las filas combinan transiciones expertas con la observacion real siguiente y alternativas propuestas por Llama-3.2-3B-Instruct junto al resultado que devolvio el entorno real. Se completaron 4.728 de 4.728 pasos (1,00 epocas). La etapa 2 (`IL.1000.5248`) parte de los pesos de la etapa 1 y aplica imitation learning sobre 15.678 filas expertas del split `webshop/expert_sft.jsonl` de `osunlp/early-experience`; el checkpoint publicado es el paso 1.000 de 5.248 (0,26 epocas), por lo que es un snapshot a mitad de agenda y no un modelo convergido.

El pipeline pertenece al proyecto `github.com/patrickamadeus/imagined-experience` (run `NR_RUN=srrwsabreal`, brazo `IWM`, rama `repro/srreal`), con decisiones documentadas en `report/DESIGN.md` (Amendment 2026-11-30) y `report/DECISIONS.md` (D-107, D-108). El estado del optimizador no se publica: solo se suben los pesos, y la carpeta `resume/` contiene la configuracion exacta, los hashes de los datasets y el commit de git.

## Capacidades

- Generacion de texto y razonamiento en el dominio de compra online simulada (WebShop): interpretar observaciones de la tienda, elegir acciones y emitir comandos de navegacion.
- Prediccion de la siguiente observacion dado un estado y una accion (capacidad de world model adquirida en la etapa 1).
- Seguimiento de instrucciones y objetivos sinteticos de compra en episodios de hasta 15 pasos.
- Formato de accion propio del entorno WebShop, aprendido por imitation learning sobre trayectorias expertas.
- Capacidades generales de Llama 3.2 3B Instruct (chat, codigo basico, multilingue) potencialmente degradadas por el ajuste fino especifico de dominio; no hay evaluacion publicada al respecto.
- Soporte de tool calling, agentes genericos, vision o modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en agentes con world model: usar el checkpoint como referencia reproducible para comparar el efecto de entrenar primero un world model (etapa WM) y luego imitation learning (etapa IL) frente a entrenar solo con IL, gracias a que la config, los hashes y el commit estan en `resume/`.
- Evaluacion de agentes en WebShop: ejecutar los 256 episodios de validacion de verl-agent (semillas 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4) para reproducir el resultado publicado de 24,6 de exito y 61,6 de score.
- Generacion de transiciones sinteticas para aumento de datos: dado un estado y una accion candidata, el modelo predice la siguiente observacion, lo que permite filtrar acciones antes de ejecutarlas en el entorno real y reducir coste de simulacion.
- Estudio de planificacion multi-paso: con 4.096 tokens de contexto y episodios de 15 pasos, el modelo mantiene el historial completo de observaciones y acciones, adecuado para analizar degradacion de planificacion a lo largo del episodio.
- Linea base de ablacion a 3B: sirve como punto de comparacion de bajo coste (3,6B parametros, cabe en GPU consumer) frente a agentes basados en modelos de 7B o 70B en el mismo benchmark.
- Analisis de olvido catastrofico: al ser un ajuste fino completo sobre un dataset de dominio estrecho, permite medir cuanto de las capacidades de chat y codigo del Instruct base se pierde tras WM + IL.
- Docencia y replicacion de pipelines SFT: el nombre del repositorio y la carpeta `resume/` documentan batch, pasos, epocas y agenda, lo que lo convierte en un ejemplo trazable de convenciones de nombrado de checkpoints.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Condiciones |
|---|---|---|---|
| WebShop | Success rate | 24,6 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4, checkpoint paso 1.000 de 5.248 |
| WebShop | Score | 61,6 | mismas condiciones |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: unos 7,2 GB solo de pesos, mas overhead de contexto (4.096 tokens) y cache KV; en la practica, entre 8 y 10 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,2 GB (cuantizaciones no publicadas por el autor, pero aplicables con herramientas estandar sobre Llama 3.2 3B).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o A10G para inferencia en bf16.
- Cabe en GPU consumer: si, en RTX 4090, 3090, 4080 y, en cuantizacion 4/8 bits, en GPUs de 8 GB como RTX 3060 Ti o 4060.
- Opciones de despliegue: vLLM y TGI para servido en bf16; llama.cpp, Ollama y LM Studio con conversiones GGUF para equipos consumer; el entorno de evaluacion publicado usa verl-agent.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (webshop_Llama-3.2-3B_IWMrealshared) | 3,6B | 4.096 | Agente WebShop (WM + IL) | llama3.2 | Hugging Face, 28 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,6B | 128.000 (segun model card oficial) | Asistente general | llama3.2 | Hugging Face, ampliamente usado |
| Agentes WebShop con modelos 7B (p. ej. variantes de Llama 2/3 7B en la literatura WebShop) | ~7B | no disponible | Agente WebShop | variable | variable |
| Modelos de 3B ajustados para agentes genericos (p. ej. Qwen2.5-3B-Instruct) | ~3B | 32.768 | Asistente general con tool calling | Apache 2.0 | Hugging Face |

La comparativa directa de rendimiento en WebShop con otros checkpoints no esta disponible en la informacion proporcionada; el unico dato numerico publicado es el del propio modelo (24,6 de exito, 61,6 de score).

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 1.000 de 5.248 de la etapa de imitation learning (0,26 epocas), por lo que no es un modelo convergido y su rendimiento puede mejorar o degradarse en pasos posteriores.
- Dominio muy estrecho: entrenado exclusivamente para WebShop; no debe usarse como asistente general, y es probable que haya perdido capacidades del Instruct base tras el ajuste fino completo.
- Riesgo de alucinacion en la prediccion de observaciones: el world model puede generar observaciones plausibles pero falsas, lo que sesga la planificacion si se usa sin verificacion contra el entorno real.
- Sin estado del optimizador: solo se publican pesos; reanudar el entrenamiento exacto requiere reconstruir el estado o reiniciar la agenda.
- Idiomas no declarados: la model card no especifica cobertura linguistica; se asume la del modelo base, pero sin garantia tras el ajuste fino.
- Licencia llama3.2: uso comercial sujeto a los terminos de la Llama 3.2 Community License (restricciones para empresas con mas de 700 millones de usuarios mensuales, requisitos de atribucion y politicas de uso aceptable).
- Evaluacion limitada: 256 episodios en un unico benchmark y con una sola configuracion de decodificacion (temperatura 0,4, 15 pasos), sin intervalos de confianza publicados.
- Repositorio con 28 descargas y 0 likes: sin validacion comunitaria ni soporte del autor fuera del repositorio de GitHub del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.1000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Convenciones de nombrado y subida: `HF_UPLOAD.md` en https://github.com/patrickamadeus/imagined-experience
- Documentacion de diseno y decisiones: `report/DESIGN.md` y `report/DECISIONS.md` en el mismo repositorio
