# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.1500.5248

## Resumen

Checkpoint intermedio de un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` sobre el entorno WebShop, desarrollado por el usuario de Hugging Face `patrickamadeus` en el marco del proyecto `imagined-experience`. El modelo forma parte de un experimento de investigacion sobre agentes de compra online que combina dos fases de entrenamiento: primero un "world model" que predice la siguiente observacion a partir de un estado y una accion, y despues un ajuste por imitacion (IL) sobre transiciones expertas del dataset Early Experience de WebShop.

Se trata de un snapshot tomado en el paso 1.500 de un calendario de 5.248 pasos de la segunda fase, por lo que no es un modelo final. Su relevancia es acotada: sirve como artefacto reproducible de un estudio de investigacion sobre planificacion y modelado de entorno en agentes LLM, no como un modelo de proposito general. El repositorio ocupa 7,2 GB y contiene unicamente pesos en formato `safetensors`, con la configuracion exacta de entrenamiento en la carpeta `resume/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 (~3,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en bf16) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama 3.2 de 3B en su variante Instruct: transformer decoder-only con atencion por ventanas deslizantes y RoPE, preentrenado por Meta. Sobre esa base se aplica un ajuste fino completo con LlamaFactory SFT, learning rate 1e-5, scheduler coseno con 3 % de warmup por fase, precision bf16, AdamW 8-bit con paginacion, longitud maxima de 4.096 tokens y semilla 0.

El entrenamiento tiene dos fases secuenciales. La primera (etiqueta `WM.4728.4728`) entrena un world model sobre 18.911 filas que mapean pares (estado, accion) a la siguiente observacion, mezclando transiciones expertas reales con alternativas generadas por el propio Llama-3.2-3B-Instruct y etiquetadas con el resultado devuelto por el entorno; se completa 1,00 epoca en 4.728 pasos con batch efectivo de 4. La segunda fase (etiqueta `IL.1500.5248`) parte de los pesos anteriores y ajusta por imitacion sobre 15.678 filas expertas del split `webshop/expert_sft.jsonl` de `osunlp/early-experience`; el checkpoint publicado corresponde al paso 1.500 de 5.248 (0,38 epocas). El nombre del repositorio codifica ambas fases en el formato `<benchmark>_<model>_<ARM>_bs<batch>_<LABEL>.<paso>.<pasos programados>`.

## Capacidades

- Generacion de texto autoregresiva en el dominio de tareas WebShop (navegacion de catalogo, seleccion de productos, acciones de compra).
- Prediccion de la siguiente observacion del entorno a partir de estado y accion (capacidad de world model aprendida en la primera fase).
- Ejecucion de politicas de agente en episodios de hasta 15 pasos sobre el entorno WebShop.
- Razonamiento de corto alcance orientado a objetivos sinteticos de compra.
- Capacidades generales heredadas del modelo base Llama 3.2 3B Instruct (generacion, codigo basico, matematicas elementales), aunque degradadas por el ajuste especifico de dominio.
- Soporte de tool calling y function calling: no disponible de forma verificada en este checkpoint.
- Capacidades multilingues: no documentadas; el dataset de entrenamiento es en ingles.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Investigacion en agentes LLM: punto de partida reproducible para estudiar el efecto de un world model previo sobre el ajuste por imitacion en WebShop, comparando el paso 1.500 con el checkpoint final de 5.248 pasos.
- Evaluacion de planificacion de agentes: ejecutar episodios de compra con 1.000 productos y objetivos sinteticos usando la configuracion del autor (15 pasos, temperatura 0,4, semillas 1000+) para reproducir la metrica reportada.
- Simulacion de entorno (world model): usar la primera fase del entrenamiento como base para predecir observaciones siguientes en tareas de navegacion web, util en planificacion por busqueda o rollout.
- Ablaciones academicas: comparar la rama `IWMrealshared` frente a otras ramas del proyecto `imagined-experience` para medir el impacto de las transiciones generadas por el propio modelo.
- Generacion de datos sinteticos de interaccion: producir trayectorias alternativas etiquetadas con el resultado real del entorno, reutilizables para aumentar el dataset de imitacion.
- Prototipado de asistentes de compra acotados: validar flujos de seleccion de producto en un entorno controlado antes de portar la politica a un entorno de produccion con APIs reales.

## Benchmarks y rendimiento

Unica evaluacion publicada por el autor, sobre WebShop con 256 episodios, semillas 1000+, 1.000 productos, objetivos sinteticos, 15 pasos y temperatura 0,4, con los pesos del paso 1.500 de 5.248:

| Metrica | Valor |
|---|---|
| Success rate | 18,0 |
| Score | 53,8 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo de pesos, mas cache KV; con 4.096 tokens de contexto y batch 1 se situa aproximadamente entre 8 y 10 GB.
- En cuantizacion de 8 bits: ~4 GB de pesos; en 4 bits (GGUF Q4): ~2,2-2,5 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para servir en bf16 con margen; RTX 4090 (24 GB) permite bf16 con batch moderado.
- GPU de consumo: cabe en RTX 3090/4090 en bf16 y en tarjetas de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM o TGI para el checkpoint safetensors; conversion a GGUF con llama.cpp u Ollama para equipos de consumo (no provista por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (webshop_Llama-3.2-3B_IWMrealshared, paso 1.500) | 3,6 B | 4.096 | Success 18,0 / Score 53,8 | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128 K (configuracion original) | No disponible | llama3.2 | Hugging Face, publico |
| Otros checkpoints del proyecto imagined-experience (otras ramas) | 3,6 B | 4.096 | No disponible | llama3.2 | Hugging Face, autor patrickamadeus |

No se dispone de datos publicados de otros modelos ajustados especificamente para WebShop en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.500 de 5.248, 0,38 epocas de la fase de imitacion): su rendimiento no representa el del modelo final del experimento.
- El ajuste de dominio puede degradar capacidades generales del modelo base (conversacion abierta, codigo, multilingue).
- Riesgo de alucinacion en la prediccion de observaciones del world model, especialmente fuera de la distribucion del catalogo de WebShop.
- Entrenado exclusivamente con datos en ingles de WebShop; el comportamiento en otros idiomas o dominios no esta documentado.
- La licencia llama3.2 impone restricciones de uso comercial y requiere cumplir la Llama 3.2 Community License, incluida la atribucion "Built with Llama".
- El repositorio contiene solo pesos: no incluye el estado del optimizador ni scripts de inferencia; la configuracion exacta esta en `resume/`.
- El pipeline no esta declarado en el Hub y no hay idiomas listados en los metadatos.
- Uso previsto de investigacion; no apto para produccion sin evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.1500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de referencia: https://huggingface.co/datasets/osunlp/early-experience
