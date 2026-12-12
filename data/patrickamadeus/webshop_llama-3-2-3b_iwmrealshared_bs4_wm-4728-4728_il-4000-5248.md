# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.4000.5248

## Resumen

webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.4000.5248 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre codifica el experimento: un entrenamiento sobre el entorno WebShop con un brazo denominado IWM (probablemente "imagined world model" o "internal world model", a partir del repositorio imagined-experience referenciado), batch size 4, una ventana de memoria de 4728 pasos y una longitud de instrucciones de 4000 a 5248. Se trata de un checkpoint intermedio, no de un modelo final.

El modelo conserva la arquitectura y el tokenizador del Llama-3.2-3B-Instruct original (transformer decoder-only denso de 3.606.752.256 parametros reales, segun los safetensors del repositorio), por lo que hereda su ventana de contexto de 128 000 tokens y su licencia Llama 3.2. La relevancia de esta publicacion es acotada: es un artefacto de investigacion reproducible (incluye en `resume/` la configuracion exacta de entrenamiento, hashes del dataset y commit de git) orientado a estudiar agentes que operan en entornos de compra simulados, no un modelo listo para produccion.

El checkpoint corresponde al paso 4000 de un schedule de 5248 pasos, con solo los pesos publicados (el estado del optimizador permanece en la maquina de entrenamiento). El repositorio no incluye model card descriptiva de capacidades, benchmarks ni ejemplos de uso, por lo que la mayor parte de la informacion tecnica de esta ficha se deriva del modelo base y de los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2), fine-tuning del base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128 000 tokens (heredada de Llama-3.2-3B-Instruct; no verificada en este checkpoint) |
| Tipos de cuantizacion | no disponible en el repositorio (pesos en safetensors sin cuantizar); el base admite GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | no disponible (el base soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 4000 de 5248 |
| Run / brazo | NR_RUN=srrwsabreal, arm IWM, branch repro/srreal |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por grupos (GQA), activacion SwiGLU, normalizacion RMSNorm pre-norm y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con aproximadamente 9 billones de tokens y posteriormente alineado con SFT y RLHF (rechazo y DPO). Este checkpoint no modifica la arquitectura: solo actualiza los pesos mediante un fine-tuning adicional.

El entrenamiento especifico es un ajuste sobre el entorno WebShop (simulador de compras en linea para agentes), con batch size 4, un schedule de 5248 pasos del que se publica el paso 4000, y un brazo experimental denominado IWM dentro de la rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience. El nombre sugiere el uso de "experiencia imaginada" o modelado interno del entorno (world model) combinado con memoria compartida real. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en esta fase; esa informacion estaria en `resume/`, que no se ha podido inspeccionar. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Llama-3.2-3B-Instruct.
- Ejecucion de tareas de agente en el entorno WebShop: navegacion de catalogo, busqueda de productos y seleccion de compra (objetivo declarado del ajuste).
- Soporte de tool calling / function calling heredado del modelo base Instruct.
- Razonamiento multi-paso orientado a entornos simulados, segun el proposito del experimento.
- Capacidades multilingues del base (ocho idiomas oficiales), aunque no verificadas tras el ajuste.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en este checkpoint.

## Casos de uso

- Investigacion en agentes de compra: reproducir los experimentos del repositorio imagined-experience evaluando el comportamiento del agente en WebShop en el paso 4000 frente a otros checkpoints de la misma ejecucion.
- Estudio de world models en agentes: analizar si el brazo IWM mejora la planificacion al simular internamente las consecuencias de las acciones antes de ejecutarlas.
- Ablaciones de memoria compartida: comparar esta variante (memoria real compartida) con otras ramas del mismo proyecto para medir el impacto en la tasa de exito de la tarea.
- Generacion de datos sinteticos de interaccion: usar el modelo para producir trayectorias de compra que sirvan como datos de entrenamiento o evaluacion de otros agentes.
- Prototipado de asistentes de comercio electronico en entorno controlado: validar flujos de busqueda y seleccion antes de integrar un modelo mayor en produccion.
- Docencia y divulgacion: ejemplo practico de fine-tuning de Llama 3.2 3B sobre un entorno de simulacion con configuracion reproducible (config, hashes y commit incluidos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: en torno a 7,2 GB solo para pesos, mas cache KV; con contexto de 128 000 tokens la cache KV crece de forma significativa (GQA de Llama 3.2 3B la reduce, pero sigue siendo el factor dominante en contextos largos).
- Cuantizacion a 8 bits: aproximadamente 4 GB de pesos; a 4 bits: en torno a 2,2 GB.
- GPU consumer: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090 en fp16 con contextos moderados; en 4 bits cabe en GPUs de 8 GB.
- GPU de datacenter: A100, H100 y L40S sobradas para inferencia; utiles si se necesita contexto muy largo o alto throughput.
- Despliegue: vLLM, TGI, llama.cpp, Ollama y transformers estandar (el formato safetensors es compatible directamente; para GGUF habria que convertir).
- Latencia y throughput: no disponibles; al ser un modelo de 3B, en una RTX 4090 se espera un throughput alto en batching, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (webshop_Llama-3.2-3B_IWM) | 3,6 B | 128 000 (heredado) | Fine-tuning para agente WebShop | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 000 | Instruct generalista | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32 768 (128 000 con RoPE scaling) | Instruct generalista multilingue | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128 000 | Instruct con foco en razonamiento | MIT | Hugging Face |

La comparacion con los alternativos es estructural: este checkpoint no compite en capacidad general (no hay benchmarks publicados y es un paso intermedio de entrenamiento), sino en reproducibilidad de un experimento concreto de agentes.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 4000 de 5248): no es el modelo final de la ejecucion y puede presentar un rendimiento inferior al de los pesos del ultimo paso.
- Ausencia total de evaluacion: sin benchmarks, sin ejemplos y sin model card descriptiva; no hay evidencia publicada de su calidad en WebShop ni en tareas generales.
- Riesgo de olvido catastrofico: el ajuste sobre un entorno especifico puede degradar las capacidades generales del Llama-3.2-3B-Instruct original (instrucciones, codigo, multilingue).
- Sesgos: hereda los sesgos del modelo base de Meta; el ajuste sobre WebShop puede introducir sesgos adicionales en la seleccion de productos segun el dataset utilizado.
- Alucinacion: el modelo puede inventar productos, precios o acciones no validas en el entorno; en un agente de compra esto requiere validacion externa de cada accion.
- Licencia Llama 3.2: permite uso comercial con condiciones (atribucion "Built with Llama", politica de uso aceptable y limite de 700 millones de usuarios mensuales para el titular de la licencia); conviene revisar los terminos antes de cualquier despliegue.
- Idiomas: no verificados tras el ajuste; el entrenamiento en WebShop probablemente sea en ingles, lo que puede degradar el rendimiento en castellano.
- Repositorio sin mantenimiento aparente (0 descargas, 0 likes, creado y actualizado el mismo dia): no hay garantia de soporte ni de correccion de errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.4000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Entorno WebShop (referencia del benchmark): https://github.com/princeton-nlp/WebShop
