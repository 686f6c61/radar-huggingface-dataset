# pswong661/Sailor2-8B-SounadaConcept-LoRA

## Resumen

Sailor2-8B-SounadaConcept-LoRA (v0.3) es un adaptador LoRA entrenado mediante QLoRA de 4 bits sobre el modelo base `sail/Sailor2-8B-Chat` de Sea AI Lab, desarrollado por pswong661 (Eric Wong, con revision linguistica de Natty). Su objetivo es especializar al modelo en generacion de texto en lao estandar, reduciendo el fenomeno que el autor denomina "Thai-Creep": la tendencia de los modelos multilingues a desviarse hacia escritura o vocabulario tailandes al generar en lao.

El adaptador combina una fase de SFT con una fase de DPO (Anti-Thai-Creep DPO) sobre el dataset `pswong661/SounadaConcept` v0.3, publicado bajo CC-BY-4.0 y compuesto por 48 pares DPO y 48 pares SFT verificados por hablantes nativos, ademas de datos SFT en lao depurados. El resultado, segun la model card, es una tasa de "Thai-Creep" del 0 % y una puntuacion de 91,54 sobre 100 en un benchmark propio de 36 items en lao nativo, frente a los 82,44 del modelo base.

Es relevante porque demuestra un patron de bajo coste (adaptador de 0,2 GB sobre un modelo de 8B) para corregir un fallo linguistico concreto en una lengua de bajos recursos como el lao, y porque el adaptador hereda la licencia Apache-2.0 del modelo base, lo que facilita su uso comercial. El modelo base Sailor2-8B es un transformer de 8.000 millones de parametros orientado al sudeste asiatico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only `sail/Sailor2-8B-Chat` |
| Parametros totales | 8B en el modelo base; tamano del repo del adaptador: 0,2 GB (parametros del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenamiento con QLoRA de 4 bits; cuantizaciones de inferencia (GGUF, AWQ, GPTQ) no disponibles |
| Idiomas soportados | Lao (`lo`) declarado; el modelo base Sailor2 cubre el sudeste asiatico, aunque el adaptador solo declara lao |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `sail/Sailor2-8B-Chat` (Sea AI Lab, arXiv:2502.12982), un transformer decoder-only de 8B parametros. El entrenamiento se realizo con QLoRA de 4 bits en dos etapas: primero SFT y despues DPO con el objetivo especifico de penalizar las respuestas que derivan hacia tailandes (la fase "Anti-Thai-Creep DPO").

Los datos provienen del dataset `pswong661/SounadaConcept` v0.3 (CC-BY-4.0), que incluye 48 pares DPO verificados por nativos, 48 pares SFT verificados por nativos y datos SFT en lao depurados. No se indica el numero total de tokens de entrenamiento, la composicion completa del dataset ni hiperparametros (rango LoRA, alpha, tasas de aprendizaje). El codigo de entrenamiento y evaluacion esta en el repositorio GitHub LaoPride.

## Capacidades

- Generacion de texto conversacional en lao estandar, con plantilla de chat (`apply_chat_template`) heredada del modelo base.
- Reduccion especifica de la deriva hacia escritura tailandesa (0 % de tasa de Thai-Creep y 0 % de script tailandes directo en el benchmark declarado).
- Razonamiento y respuesta a preguntas en lao, segun el benchmark propio de 36 items.
- Soporte multilingue: solo el lao esta declarado explicitamente; el resto de idiomas del modelo base (sudeste asiatico) no esta verificado tras el ajuste.
- Tool calling, agentes, vision, audio y modo de razonamiento extendido: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en lao: el modelo puede mantener conversaciones multi-turno con la plantilla de chat del modelo base y respuestas en lao estandar, evitando mezclas con tailandes que degradan la experiencia de usuarios laosianos.
- Generacion de contenido editorial en lao: redaccion de articulos, descripciones de producto o publicaciones para medios y comercios de Laos, donde la pureza ortografica es critica.
- Traduccion y localizacion hacia el lao: como paso de generacion en un pipeline de localizacion, reduciendo la revision humana necesaria para corregir caracteres o palabras tailandesas.
- Educacion y tutoria en lao: explicaciones de conceptos (por ejemplo, preguntas sobre cultura o calendario lao) en un registro formal, con el prompt de sistema en lao que sugiere la model card.
- Procesamiento de documentos y resumenes en lao: resumir o reformular textos en lao manteniendo el script correcto, util en administracion publica o ONG que trabajan con material en lao.
- Investigacion linguistica y evaluacion de modelos: servir de referencia para medir "code-switching" no deseado entre lao y tailandes en modelos multilingues, reutilizando el benchmark de 36 items y el repositorio LaoPride.
- Despliegue de subida en produccion: al ser un adaptador de 0,2 GB sobre un 8B, permite actualizar un servicio ya desplegado con Sailor2-8B-Chat sin sustituir el modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor en el benchmark propio "36-Item Native-Verified LaoPure Gold Benchmark":

| Modelo | Pure-Lao Score (0-100) | Pure-Lao Pass Rate | Thai-Creep Rate | Direct Thai Script | Expected Lao Recall | Avg Lao Ratio |
|---|---:|---:|---:|---:|---:|---:|
| Sailor2-8B-SounadaConcept-LoRA (v0.3) | 91,54 | 100,00 % | 0,00 % | 0,00 % | 66,20 % | 99,91 % |
| Grok 4.7 | 91,21 | 91,67 % | 8,33 % | 0,00 % | 86,57 % | 99,81 % |
| Claude Sonnet 5.6 | 86,55 | 83,33 % | 16,67 % | 2,78 % | 89,81 % | 99,31 % |
| sail/Sailor2-8B-Chat (base) | 82,44 | 88,89 % | 11,11 % | 2,78 % | 60,65 % | 95,02 % |
| GPT-4.1 | 79,55 | 80,56 % | 19,44 % | 2,78 % | 68,98 % | 99,39 % |
| Gemini 3.8 Flash | 72,90 | 80,56 % | 11,11 % | 0,00 % | 44,91 % | 93,05 % |

Nota: el benchmark es propio del autor, consta de 36 items y no se han encontrado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada. El "Expected Lao Recall" del adaptador (66,20 %) es inferior al de Grok 4.7 y Claude Sonnet 5.6, por lo que la ventaja se concentra en pureza de script y no en cobertura de vocabulario.

## Requisitos de hardware

- VRAM estimada: el modelo base de 8B en bfloat16 requiere aproximadamente 16-18 GB de VRAM para los pesos, mas memoria para la KV cache; el adaptador anade unos 0,2 GB. Con QLoRA de 4 bits o cuantizacion GGUF Q4 cabe en torno a 5-6 GB, aunque el autor no publica estas cifras.
- GPU recomendadas: A100 40/80 GB o H100 para bfloat16 en produccion; RTX 4090 (24 GB) suficiente para bfloat16 con contexto moderado.
- GPU de consumo: si cabe en tarjetas de 24 GB (RTX 3090/4090) en bfloat16 y previsiblemente en 12-16 GB con cuantizacion de 4 bits, aunque no hay datos verificados del autor.
- Despliegue: PEFT + Transformers es la via documentada en la model card; vLLM, llama.cpp, Ollama o TGI no estan confirmados para el adaptador (vLLM soporta adaptadores LoRA de forma nativa en el modelo base).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pure-Lao Score | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sailor2-8B-SounadaConcept-LoRA | 8B (adaptador 0,2 GB) | No disponible | 91,54 | Apache-2.0 | Hugging Face (0 descargas) |
| sail/Sailor2-8B-Chat (base) | 8B | No disponible | 82,44 | Apache-2.0 | Hugging Face |
| Grok 4.7 | No disponible | No disponible | 91,21 | Propietaria | API |
| Claude Sonnet 5.6 | No disponible | No disponible | 86,55 | Propietaria | API |
| GPT-4.1 | No disponible | No disponible | 79,55 | Propietaria | API |

La comparativa se limita al benchmark propio del autor; no hay datos de contexto, parametros de los modelos propietarios ni evaluaciones independientes.

## Limitaciones y advertencias

- El benchmark de evaluacion es propio del autor, consta de 36 items y no ha sido replicado de forma independiente; los resultados deben tomarse como indicativos.
- El "Expected Lao Recall" (66,20 %) es inferior al de varios modelos comparados: el adaptador reduce la contaminacion por tailandes pero puede perder cobertura de vocabulario lao.
- Sesgos: el dataset de entrenamiento es pequeno (48 pares DPO y 48 pares SFT verificados mas SFT depurado) y fue creado por un equipo de dos personas; puede sobrerrepresentar los temas cubiertos.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el ajuste con DPO no corrige la factualidad del modelo base.
- Solo se declara el idioma lao; el comportamiento en otros idiomas del sudeste asiatico tras el ajuste no esta verificado y puede degradarse.
- Longitud de contexto y limites de secuencia no documentados.
- Licencia Apache-2.0 permite uso comercial con atribucion y aviso de cambios, pero no se detallan restricciones adicionales del dataset (CC-BY-4.0 requiere atribucion).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- La model card no documenta hiperparametros de entrenamiento ni versiones exactas de librerias, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/pswong661/Sailor2-8B-SounadaConcept-LoRA
- Modelo base: https://huggingface.co/sail/Sailor2-8B-Chat
- Dataset: https://huggingface.co/datasets/pswong661/SounadaConcept
- Paper Sailor2: https://arxiv.org/abs/2502.12982
- Codigo y evaluacion: https://github.com/pswong661-eng/LaoPride
