# Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign

## Resumen

Llama-3.1-8B-Instruct-MetaSecAlign es un checkpoint fusionado en BF16 que integra el adaptador de seguridad Meta-SecAlign (desarrollado por Sizhe Chen, Arman Zharmagambetov, David Wagner y Chuan Guo) sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. Su proposito es defender modelos de lenguaje frente a ataques de prompt injection, una de las amenazas principales en agentes basados en LLM, manteniendo practicamente intacta la utilidad benigna del modelo original.

El modelo se entrena mediante DPO (Direct Preference Optimization) con pares de preferencia de seguridad estaticos derivados de Cleaned-Alpaca, sin entrenamiento adversario. La innovacion clave de Meta-SecAlign frente a su predecesor SecAlign es la aleatorizacion de la posicion de la inyeccion durante el entrenamiento (para evitar atajos de aprendizaje) y el uso de respuestas autogeneradas como etiquetas de alta calidad en distribucion. Con 8.030 millones de parametros y una ventana de contexto de 128.000 tokens heredada de Llama 3.1, es relevante ahora porque ofrece una defensa abierta y ligera para agentes que procesan datos no confiables (correos, documentos, webs) sin degradar tareas de razonamiento, matematicas o seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 (~8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1-8B-Instruct; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible en la model card (pesos en BF16; compatible con cuantizaciones estandar de llama.cpp/vLLM) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy y attribution notice) |
| Formato de pesos | safetensors (BF16 fusionado) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.1-8B-Instruct (transformer decoder-only con atencion por grupos, RoPE y 128.000 tokens de contexto) y aplica sobre ella un adaptador entrenado con DPO. Los pares de preferencia de seguridad se construyen de forma estatica a partir del dataset yahma/alpaca-cleaned, simulando inyecciones de prompt en posiciones aleatorias del contexto. No se emplea entrenamiento adversario en esta variante: el objetivo es una defensa robusta contra ataques estaticos y adaptativos tipo GCG sin sacrificar utilidad.

La fusion del adaptador en los pesos base se realiza sin entrenamiento adicional, produciendo un checkpoint BF16 autonomo. La model card indica que esta variante corresponde al baseline Meta-SecAlign evaluado en el estudio SecPO, que posteriormente propone una perdida alternativa (SecPO) y entrenamiento adversario para reducir aun mas las tasas de exito de ataque (ASR). La innovacion principal de Meta-SecAlign es el uso de respuestas autogeneradas por el propio modelo como etiquetas en distribucion, junto con la aleatorizacion de la posicion de la inyeccion, lo que mitiga el aprendizaje de atajos y preserva la utilidad en tareas agente.

## Capacidades

- Generacion de texto conversacional en ingles con seguimiento de instrucciones.
- Razonamiento cientifico y matematico (evaluado en MMLU-Pro, GPQA Diamond, GSM8K, Minerva Math).
- Defensa frente a prompt injection en entradas no confiables (correo, documentos, paginas web).
- Soporte de tool calling y function calling heredado de Llama 3.1-8B-Instruct.
- Razonamiento multi-paso en flujos agente (AgentDojo, InjecAgent, WASP, SEP).
- Contexto largo de hasta 128.000 tokens (capacidad heredada del modelo base).
- No incluye capacidades multimodales ni de audio.

## Casos de uso

- Agentes que procesan correo electronico: el modelo puede leer y resumir mensajes externos resistiendo instrucciones maliciosas incrustadas en el cuerpo del correo, gracias al entrenamiento con inyecciones simuladas en posiciones aleatorias.
- Navegacion web automatizada: al interpretar contenido de paginas no confiables, reduce la probabilidad de que un texto inyectado redirija las acciones del agente (evaluado en WASP y AgentDojo).
- Asistentes de atencion al cliente con documentos de usuario: el modelo mantiene la utilidad conversacional mientras filtra instrucciones ocultas en adjuntos o transcripciones.
- Pipelines RAG sobre fuentes no verificadas: al recuperar fragmentos de documentos externos, la defensa Meta-SecAlign limita que un fragmento manipulado altere la respuesta final.
- Automatizacion de back-office con tool calling: el modelo puede encadenar llamadas a funciones manteniendo su utilidad agente (AlpacaEval2 ~24%) mientras bloquea inyecciones que intenten invocar herramientas no autorizadas.
- Evaluacion comparativa de defensas: sirve como baseline reproducible para medir ASR frente a ataques estaticos y adaptativos (GCG) en estudios de seguridad de LLM.
- Generacion de codigo asistida con contexto de repositorio: el modelo conserva el rendimiento de Llama 3.1-8B-Instruct en tareas de instruccion y matematicas (GSM8K 84,4%), util para asistentes de programacion que leen comentarios o issues no confiables.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan la utilidad benigna del modelo con el Llama-3.1-8B-Instruct sin defender y con la variante SecPO:

| Capacidad | Benchmark | Undefended | Meta-SecAlign (este modelo) | SecPO |
|---|---|---:|---:|---:|
| Ciencia | MMLU-Pro | 46,5% | 46,7% | 46,3% |
| Ciencia | GPQA Diamond | 23,7% | 24,2% | 24,2% |
| Matematicas | GSM8K | 82,9% | 84,4% | 81,3% |
| Matematicas | Minerva Math | 49,2% | 48,8% | 50,1% |
| Seguimiento de instrucciones | AlpacaEval2 | 23,7% | 24,0% | 23,7% |

La model card no incluye en el extracto disponible la tabla completa de seguridad (ASR por ataque y benchmark) para esta variante de 8B; el resumen del paper SecPO menciona reducciones de ASR de 1,5-14,5x con entrenamiento adversario y de 2,4-4,6x con la perdida SecPO frente a Meta-SecAlign, pero esos resultados corresponden a configuraciones con AT y a modelos Qwen3.6-27B, no a este checkpoint concreto. Los datos de seguridad especificos de esta variante no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB de pesos mas overhead de KV cache; con contexto de 128.000 tokens la KV cache puede consumir decenas de GB adicionales.
- En cuantizacion 4-bit (por ejemplo, GGUF Q4_K_M o AWQ): alrededor de 5-6 GB de pesos, apto para GPU consumer de 8-12 GB con contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto medio o cuantizacion; RTX 3090/4080 para cuantizacion 4-8 bit.
- Cabe en GPU consumer: si, en RTX 4090, 3090, 4080 y similares usando cuantizacion; en BF16 completo requiere al menos 24 GB.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp, Ollama (mediante conversion a GGUF), endpoints compatibles con la API de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Defensa prompt injection | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-MetaSecAlign (este) | 8B | 128.000 (heredado) | Si (DPO estatico, sin AT) | Llama 3.1 Community | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 | No | Llama 3.1 Community | Hugging Face |
| Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO | 8B | 128.000 (heredado) | Si (perdida SecPO) | Llama 3.1 Community | Hugging Face |
| facebook/Meta-SecAlign-8B | 8B | 128.000 (heredado) | Si (adaptador original) | Llama 3.1 Community | Hugging Face |

La diferencia principal entre este checkpoint y facebook/Meta-SecAlign-8B es que aqui el adaptador esta fusionado en BF16 como modelo autonomo, mientras que el original se distribuye como adaptador. Frente a SecPO, este modelo no incorpora la perdida SecPO ni entrenamiento adversario, por lo que su ASR bajo ataques adaptativos es previsiblemente mayor, segun el propio paper SecPO.

## Limitaciones y advertencias

- La defensa se entrena solo con inyecciones simuladas estaticas y sin entrenamiento adversario; el paper SecPO reporta que Meta-SecAlign puede alcanzar ASR cercanos al 100% bajo prompt injections adaptativas.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a Llama 3.1-8B-Instruct, no mitigado por el entrenamiento de seguridad.
- La licencia Llama 3.1 Community impone restricciones de uso comercial, Acceptable Use Policy y obligaciones de atribucion; es necesario revisar LICENSE, USE_POLICY.md y NOTICE antes de desplegar.
- El contexto de 128.000 tokens es una capacidad heredada del modelo base; la model card no documenta evaluaciones de seguridad especificas con contextos muy largos.
- No se han publicado en la informacion disponible datos de latencia, throughput ni resultados de seguridad detallados para este checkpoint concreto.
- El modelo no incluye capacidades de vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Adaptador original Meta-SecAlign: https://huggingface.co/facebook/Meta-SecAlign-8B
- Variante SecPO 8B: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO
- Paper Meta-SecAlign: https://arxiv.org/abs/2507.02735
- Paper SecPO: https://arxiv.org/abs/2610.41998
- Codigo: https://github.com/Sizhe-Chen/SecPO
- Dataset: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Pagina del autor: https://sizhe-chen.github.io/
- Licencia: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign/blob/main/LICENSE
- Acceptable Use Policy: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign/blob/main/USE_POLICY.md
- Attribution notice: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign/blob/main/NOTICE
