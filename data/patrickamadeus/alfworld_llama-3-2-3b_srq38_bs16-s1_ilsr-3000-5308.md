# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.3000.5308

## Resumen

`alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.3000.5308` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado a la resolucion de tareas de agente en el entorno ALFWorld (TextWorld, tareas domesticas). Lo publica el usuario `patrickamadeus` como parte del repositorio `imagined-experience`, cuyo objetivo es estudiar el entrenamiento de agentes con datos de experiencia imaginada (reflexiones generadas por un modelo mayor) combinados con trayectorias expertas reales.

El checkpoint publicado corresponde al paso 3.000 de un calendario de 5.308 pasos (aproximadamente 1,13 epocas sobre 42.457 filas), por lo que es una instantanea intermedia y no el modelo final del run. El modelo base es un transformer denso de 3.606.752.256 parametros con ventana de contexto de 128.000 tokens (heredada de Llama 3.2), pero el entrenamiento se realizo con longitud maxima de 4.096 tokens.

Su relevancia es acotada pero concreta: es un artefacto de investigacion reproducible que documenta una receta de SFT para agentes (expertos + reflexiones filtradas) y reporta una tasa de exito del 77,3 % en 128 episodios del split *seen* de ALFWorld. No es un modelo de proposito general ni un lanzamiento de producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenado con max length 4.096 |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluacion reportada) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only densa, identica a Llama 3.2-3B-Instruct (atencion con RoPE, GQA, SwiGLU, RMSNorm). No hay modificaciones estructurales: el autor solo aplica SFT sobre los pesos completos.

El entrenamiento usa LlamaFactory en modo full fine-tune, learning rate 1e-5, scheduler coseno con 3 % de warmup, precision bf16, AdamW 8-bit paginado, longitud maxima de 4.096 tokens y semilla 1, con 16 filas por paso (batch efectivo). El dataset de la etapa 1 (`ILSR`) mezcla y baraja 21.335 filas expertas liberadas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`) con 21.122 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas propuestas por el propio modelo base y sus resultados reales, filtradas posteriormente con el modelo base (decisiones D-108 y D-122 del repositorio). El checkpoint publicado es una instantanea en el paso 3.000 de 5.308; el estado del optimizador no se publica, solo los pesos y la configuracion en `resume/`. No se reporta RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas de agente sobre ALFWorld (navegacion, manipulacion de objetos, tareas domesticas de TextWorld).
- Produccion de acciones estructuradas paso a paso dentro de un bucle de agente (formato de trayectoria experta de ALFWorld).
- Razonamiento multi-paso con historial de observaciones y acciones, limitado en la practica a la ventana usada en entrenamiento (4.096 tokens).
- Reflexion sobre alternativas de accion y sus consecuencias, inducida por el dataset de reflexiones sinteticas.
- Capacidades generales del modelo base (codigo, matematicas, instrucciones) potencialmente degradadas por el ajuste estrecho; no se reporta evaluacion al respecto.
- Soporte de tool calling: no disponible como capacidad verificada en este checkpoint.
- Capacidades multilingues: no evaluadas.
- Sin vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Evaluacion de agentes en ALFWorld: el modelo sirve como baseline reproducible para comparar recetas de SFT (expertos solos frente a expertos mas reflexiones) en el split *seen* con 128 episodios y 50 pasos.
- Investigacion sobre datos sinteticos de reflexion: permite replicar el experimento del repositorio `imagined-experience` y medir el efecto de las 21.122 filas de reflexion filtradas frente a las 21.335 filas expertas.
- Generacion de trayectorias de demostracion: puede usarse para producir rollouts de acciones en entornos TextWorld que sirvan como datos de arranque en frio para otros entrenamientos.
- Estudio de degradacion por ajuste estrecho: util para medir cuanto pierde un Llama-3.2-3B-Instruct en tareas generales tras un SFT de 3.000 pasos sobre un unico dominio.
- Prototipado de bucles de agente con contexto corto: al estar entrenado a 4.096 tokens, es adecuado para entornos donde el historial se trunca o resume, no para planificacion de horizonte largo.
- Reproducibilidad de artefactos de investigacion: el nombre del checkpoint codifica benchmark, modelo, brazo experimental, batch y etapas, lo que facilita auditar el run y emparejarlo con la configuracion en `resume/`.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 77,3 | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en el update 3.000 de 5.308 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. No se dispone de comparaciones con modelos similares dentro de la documentacion del autor.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 7,2 GB solo para pesos, mas cache KV y activaciones; con 4.096 tokens de contexto conviene reservar 10-12 GB.
- VRAM estimada en fp16/bf16 con margen para batching: 16-24 GB en GPUs de consumo alto.
- Cuantizacion: no se publican variantes GGUF ni AWQ/GPTQ; habria que generarlas a partir de los safetensors.
- GPU recomendadas: A100 40 GB u H100 para servir con vLLM o TGI con concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 de una sola instancia.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB con contexto reducido) y en GPUs de 12 GB solo con cuantizacion de 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (previo paso a GGUF), y transformers con `device_map` para pruebas.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (alfworld Llama-3.2-3B SRq38) | 3,6 B | 128k (entrenado a 4k) | Agente ALFWorld, SFT con reflexiones | llama3.2 | Hugging Face, 34 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k | Instrucciones generales | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente ALFWorld de `osunlp/early-experience` | no disponible | no disponible | Agente ALFWorld con datos expertos | no disponible | Hugging Face |

No se dispone de datos de rendimiento de las alternativas en las mismas condiciones (128 episodios, seeds 1000+, 50 pasos, temperatura 0,4) dentro de la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Es una instantanea intermedia (paso 3.000 de 5.308): el modelo final del run no esta publicado y el rendimiento puede diferir del reportado.
- El ajuste esta especializado en ALFWorld; el rendimiento en tareas generales de instrucciones, codigo o matematicas no se ha evaluado y probablemente este degradado respecto al modelo base.
- Entrenado con longitud maxima de 4.096 tokens pese a que el modelo base soporta 128k: el comportamiento mas alla de esa ventana no esta validado.
- Riesgo de alucinacion en la generacion de acciones: el modelo puede emitir acciones no validas en el entorno si se sale de la distribucion de entrenamiento.
- Sesgos: no se documenta ninguna evaluacion de sesgos; hereda los del corpus de Llama 3.2 y los del dataset de ALFWorld, de dominio muy restringido.
- Licencia Llama 3.2 Community License: permite uso comercial con condiciones (politica de uso aceptable, obligaciones de atribucion "Built with Llama"), pero el modelo base impone restricciones adicionales que deben revisarse antes de produccion.
- Solo se publican pesos y configuracion en `resume/`; no hay estado del optimizador, lo que impide reanudar el entrenamiento exactamente.
- Sin variantes cuantizadas oficiales ni pipeline declarado en Hugging Face; el soporte de tooling de terceros es minimo.
- El nombre del checkpoint y la documentacion asumen familiaridad con la convencion del repositorio; fuera de ese contexto la trazabilidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.3000.5308
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
