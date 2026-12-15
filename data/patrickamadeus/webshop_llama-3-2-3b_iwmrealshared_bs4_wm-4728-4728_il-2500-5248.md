# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.2500.5248

## Resumen

Checkpoint intermedio de un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` sobre el entorno WebShop (compra online simulada), publicado por el usuario de Hugging Face `patrickamadeus` dentro del proyecto `imagined-experience`. El modelo se entrena en dos etapas: primero como modelo del mundo (world model) sobre 18.911 filas de transiciones (estado, accion) -> siguiente observacion, y despues con ajuste supervisado sobre 15.678 filas expertas del conjunto Early Experience de WebShop. Los pesos subidos corresponden al paso 2.500 de una planificacion de 5.248 pasos en la segunda etapa, por lo que no es un modelo final sino una instantanea a medio entrenamiento.

Arquitectura transformer decoder-only de la familia Llama 3.2 con 3.606.752.256 parametros (aproximadamente 3,6 mil millones), contexto de entrenamiento de 4.096 tokens y pesos en formato safetensors (7,2 GB en el repositorio). Su relevancia es acotada: se trata de un artefacto de investigacion reproducible (incluye hashes de dataset, configuracion y commit de git en `resume/`) orientado a evaluar agentes de decision en entornos web simulados, no a un modelo de proposito general. Con 29 descargas y 0 likes, su difusion es minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en bf16) |
| Idiomas soportados | no disponibles (heredados del modelo base Llama 3.2, sin declarar en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se somete a un ajuste fino completo (no LoRA) con LlamaFactory SFT, tasa de aprendizaje 1e-5, planificador coseno con un 3 % de calentamiento por etapa, precision bf16, AdamW paginado de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El entrenamiento se divide en dos etapas secuenciales:

- Etapa 1 (`WM.4728.4728`): 18.911 filas de modelo del mundo con transiciones (estado, accion) -> siguiente observacion, que combinan transiciones expertas con la observacion real siguiente y alternativas propuestas por el propio Llama-3.2-3B-Instruct etiquetadas con el resultado devuelto por el entorno real. Se completa 1,00 epoca (4.728 pasos de 4.728) con tamano de lote efectivo de 4 filas por paso.
- Etapa 2 (`IL.2500.5248`): 15.678 filas expertas del conjunto `osunlp/early-experience` (`webshop/expert_sft.jsonl`). Se alcanza el paso 2.500 de 5.248, es decir, 0,64 epocas; los pesos publicados son esa instantanea intermedia.

No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion metodologica reside en el esquema de entrenamiento en dos fases (world model seguido de imitacion de experto) y en la trazabilidad del experimento, con configuracion exacta, hashes de dataset y commit de git almacenados en `resume/`.

## Capacidades

- Generacion de texto y razonamiento en el dominio del modelo base Llama 3.2 Instruct, potencialmente degradado por el ajuste fino especializado.
- Prediccion de la siguiente observacion a partir de un estado y una accion (capacidad de modelo del mundo aprendida en la etapa 1).
- Ejecucion de politicas de agente en el entorno WebShop: seleccion de acciones de navegacion y compra en un catalogo de 1.000 productos con objetivos sinteticos.
- Razonamiento multi-paso acotado a 15 pasos por episodio en la evaluacion publicada.
- Soporte de tool calling y function calling: no disponible de forma explicita; el modelo base lo soporta, pero la model card no confirma que se conserve tras el ajuste.
- Capacidades multilingues: no disponibles; no se declaran idiomas en la model card.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Investigacion en agentes web simulados: el modelo sirve como politica base para reproducir experimentos de WebShop con semillas 1000+, 1.000 productos y objetivos sinteticos, permitiendo comparar el efecto del preentrenamiento con world model frente a imitacion pura.
- Estudio de modelos del mundo para planificacion: la etapa 1 permite evaluar la calidad de las transiciones predichas (estado, accion) -> siguiente observacion y su impacto en la politica final.
- Reproducibilidad de experimentos academicos: el repositorio incluye configuracion, hashes de dataset y commit de git, lo que facilita replicar el ajuste con LlamaFactory y las mismas hiperparametros (lr 1e-5, bf16, AdamW 8-bit paginado).
- Punto de partida para ajustes posteriores: al ser una instantanea intermedia (paso 2.500 de 5.248), puede usarse como inicializacion para continuar el entrenamiento o para estudiar la dinamica de convergencia.
- Evaluacion de politicas de compra en entornos controlados: con 13,3 de exito y 24,0 de puntuacion en 256 episodios, es util como linea base de baja calidad para comparar metodos de RL o busqueda.
- Analisis de degradacion por ajuste fino: permite medir cuanto pierde un modelo instruct de 3B en capacidades generales tras 1,00 epoca de world model y 0,64 epocas de imitacion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Configuracion |
|---|---|---|---|
| WebShop | Tasa de exito | 13,3 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4 |
| WebShop | Puntuacion | 24,0 | Misma configuracion; pesos en el paso 2.500 de 5.248 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. No se proporcionan cifras de comparacion con el modelo base ni con otros agentes.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo de pesos, mas memoria para el contexto de 4.096 tokens y el estado de la cache KV; en la practica, entre 8 y 10 GB.
- En cuantizacion de 8 bits: alrededor de 3,6-4 GB de pesos; en 4 bits: alrededor de 2-2,5 GB. No obstante, no se publican pesos cuantizados en el repositorio.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluacion por lotes; para inferencia cabe en RTX 4090, RTX 3090 y, con cuantizacion, en GPUs consumer de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan los pesos safetensors a GGUF para las opciones basadas en llama.cpp.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMrealshared (este) | 3,6 B | 4.096 | exito 13,3; puntuacion 24,0 | llama3.2 | Hugging Face, 29 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 131.072 (modelo base) | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Otros agentes WebShop (p. ej. variantes de osunlp/early-experience) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa con alternativas no esta disponible en la informacion proporcionada. El modelo base Llama-3.2-3B-Instruct es el unico punto de referencia claro por parametros y licencia, pero no se han publicado sus resultados en WebShop en esta ficha.

## Limitaciones y advertencias

- Instantanea intermedia: los pesos corresponden al paso 2.500 de 5.248 (0,64 epocas de la etapa 2), por lo que el modelo no ha completado su planificacion de entrenamiento y su rendimiento puede mejorar o cambiar con los pasos restantes.
- Rendimiento bajo en la tarea objetivo: 13,3 de exito y 24,0 de puntuacion en WebShop indican una politica debil, insuficiente para uso productivo.
- Especializacion estrecha: el ajuste sobre transiciones de WebShop y filas expertas puede degradar capacidades generales del modelo base (lenguaje, codigo, matematicas); no se han medido estas perdidas.
- Riesgo de alucinacion: el modelo se entrena para predecir observaciones del entorno, por lo que puede generar observaciones plausibles pero falsas; no se documentan mecanismos de mitigacion.
- Sesgos conocidos: no disponibles; no se ha realizado analisis de sesgo ni de seguridad.
- Idiomas: no declarados; se asume el comportamiento del modelo base, sin garantia tras el ajuste.
- Restricciones de licencia: licencia `llama3.2`, que impone condiciones de uso (incluida la politica de uso aceptable de Meta) y requisitos de atribucion; debe revisarse antes de cualquier uso comercial.
- Contexto limitado a 4.096 tokens durante el entrenamiento, muy inferior a los 131.072 tokens del modelo base, lo que puede afectar a tareas que requieran ventanas largas.
- Sin pesos cuantizados ni pipeline declarado en el Hub; el despliegue requiere conversion manual.
- Trazabilidad experimental: el nombre del repositorio codifica la configuracion (arm IWM, batch 4, etapas WM e IL), pero no se publican curvas de entrenamiento ni evaluaciones intermedias.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.2500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset experto citado: `osunlp/early-experience` (`webshop/expert_sft.jsonl`)
- Referencia de evaluacion: verl-agent (validacion WebShop, semillas 1000+)
