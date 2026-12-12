# patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.4500.5080

## Resumen

webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.4500.5080 es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus, orientado especificamente a la resolucion de tareas de compra online en el entorno WebShop. No es un modelo de proposito general: es un checkpoint intermedio de un experimento de investigacion sobre agentes que aprenden a partir de experiencia simulada, concretamente el brazo MemoSimR3S4 del proyecto imagined-experience.

El modelo parte de la arquitectura Llama 3.2 de 3.212.749.824 parametros (3B densos, transformer decoder-only) y se entrena mediante SFT con LlamaFactory sobre una mezcla de 20.319 filas: 15.678 filas expertas del dataset Early Experience de WebShop (osunlp) y 4.641 filas de reflexion generadas por un modelo Qwen3.8-27B-FP8 que actua como modelo del mundo. El checkpoint publicado corresponde al paso 4.500 de un calendario de 5.080 pasos, es decir, un 0,89 de epoca sobre el conjunto combinado.

Su relevancia es acotada pero clara para quien investiga agentes basados en LLM: demuestra que un modelo de 3B ajustado con datos expertos mas reflexiones filtradas alcanza un 45,3 de exito y 60,3 de puntuacion en WebShop con 256 episodios de validacion, y publica los pesos intermedios junto con la configuracion exacta de entrenamiento para permitir reproducibilidad. No es un modelo para produccion general, sino un artefacto de investigacion reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), denso |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2 3B: 128K tokens |
| Tipos de cuantizacion | no disponible en el repo (pesos en safetensors, presumiblemente bf16); compatible con cuantizacion estandar de Llama 3.2 (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | no disponible; hereda el perfil multilingue de Llama 3.2 3B-Instruct (8 idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: transformer decoder-only denso con atencion por grupos (GQA), RoPE y normalizacion RMSNorm. El ajuste es completo (todos los pesos), no LoRA ni adaptadores, con learning rate 1e-5, scheduler coseno con 3 por ciento de warmup por etapa, precision bf16, AdamW paginado de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El entrenamiento se realiza con LlamaFactory en modo SFT.

El conjunto de datos combina dos fuentes: 15.678 filas expertas del split early-experience de WebShop (expert_sft.jsonl de osunlp) y 4.641 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de resultados del modelo del mundo MemoSim (variante r3, reglas de dominio S4, sin U2, decision D-126) y filtradas con el modelo base (decisiones D-108 y D-122). Las filas se mezclan aleatoriamente y se recorren durante 5.080 pasos con batch efectivo de 4 filas por paso, lo que equivale a 0,89 epocas. El checkpoint publicado es una instantanea en el paso 4.500. No se documenta RLHF ni DPO; es SFT supervisado puro.

## Capacidades

- Generacion de texto y razonamiento de proposito general heredados de Llama 3.2 3B Instruct, aunque el ajuste esta fuertemente especializado en WebShop.
- Ejecucion de trayectorias de agente en entornos de compra online: busqueda de productos, seleccion de opciones y finalizacion de la compra.
- Generacion de acciones en formato de agente para el entorno WebShop (pasos de 15 iteraciones maximas en la evaluacion publicada).
- Comprension de instrucciones multi-turno dentro de una misma trayectoria de agente.
- Capacidades multilingues heredadas del modelo base (no verificadas tras el ajuste).
- No se documenta soporte explicito de tool calling generico, function calling fuera de WebShop, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en aprendizaje por imitacion y reflexion para agentes: el checkpoint sirve como referencia reproducible del brazo MemoSimR3S4, permitiendo comparar el efecto de las filas de reflexion frente a SFT solo con datos expertos.
- Evaluacion de agentes en WebShop: util para reproducir el resultado publicado (45,3 de exito, 60,3 de puntuacion) con 256 episodios, 1.000 productos y semillas 1000+, y para comparar contra otros checkpoints del mismo proyecto.
- Generacion de datos sinteticos de trayectorias: el modelo puede producir trayectorias de compra que, filtradas, alimenten posteriores iteraciones de entrenamiento.
- Estudio de sobreajuste y seleccion de checkpoints: al publicarse un paso intermedio (4.500 de 5.080), permite analizar la curva de aprendizaje y el efecto del checkpointing en tareas de agente.
- Baseline para ajustes de Llama 3.2 3B en dominios de agente: util como punto de partida para fine-tunes sobre otros entornos con estructura similar (navegacion, formularios, seleccion de items).
- Analisis de coste-eficiencia en agentes: al ser un modelo de 3B, permite medir si un modelo pequeno ajustado supera a modelos mayores con prompting en tareas acotadas.
- Reproducibilidad de pipelines de entrenamiento: combinado con el repositorio imagined-experience, sirve para validar configuraciones de LlamaFactory, mezclas de datos y filtros.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del propio autor en WebShop.

| Benchmark | Metrica | Valor | Configuracion |
|---|---|---|---|
| WebShop | Tasa de exito | 45,3 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4, checkpoint paso 4.500 de 5.080 |
| WebShop | Puntuacion | 60,3 | misma configuracion |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Tampoco se ofrecen comparaciones con otros checkpoints del mismo proyecto ni con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos, mas cache KV y activaciones; en la practica, 8-10 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB; en 4 bits: alrededor de 2-2,5 GB.
- GPU recomendadas para bf16: A100, H100, L40S, RTX 4090 (24 GB) o RTX 3090 (24 GB) con holgura.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y superiores en bf16; en GPUs de 6-8 GB requiere cuantizacion.
- Opciones de despliegue: vLLM y TGI para serving en bf16; llama.cpp y Ollama para cuantizacion GGUF; transformers con accelerate para uso en investigacion.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un modelo de 3B, se espera un throughput alto en vLLM, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WebShop (exito) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimR3S4 (este) | 3,2B | 4.096 entrenamiento (128K nativo) | 45,3 | llama3.2 | Hugging Face, 25 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Otros checkpoints del proyecto imagined-experience | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de resultados publicos de alternativas.

## Limitaciones y advertencias

- Modelo de investigacion altamente especializado: su rendimiento fuera de WebShop no esta evaluado y probablemente degrade respecto al modelo base.
- Checkpoint intermedio: corresponde al paso 4.500 de 5.080, por lo que no es el modelo final del calendario de entrenamiento.
- Riesgo de alucinacion: como todo LLM, puede inventar productos, precios o acciones no validas en el entorno; el exito del 45,3 por ciento implica que mas de la mitad de los episodios fallan.
- Sesgos: no documentados por el autor; hereda los sesgos de Llama 3.2 3B Instruct y de los datos expertos de WebShop (catalogo y objetivos sinteticos).
- Limitaciones de idioma: el ajuste se realiza sobre datos en ingles de WebShop; el multilingue no esta verificado tras el fine-tune.
- Restricciones de licencia: Llama 3.2 Community License; requiere cumplir la politica de uso aceptable de Meta y, para uso comercial a gran escala (mas de 700 millones de usuarios mensuales), licencia adicional. El nombre "Built with Llama" debe mantenerse.
- Contexto de entrenamiento limitado a 4.096 tokens, lo que puede restringir trayectorias largas aunque el modelo base soporte 128K.
- Repositorio con muy poca traccion (25 descargas, 0 likes) y sin pipeline declarado; no hay garantia de mantenimiento ni de soporte.
- No apto para produccion en atencion al cliente real sin validacion adicional: las acciones generadas pueden ser incorrectas o inseguras fuera del entorno simulado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.4500.5080
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset Early Experience de WebShop (osunlp): https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Documentacion de LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
