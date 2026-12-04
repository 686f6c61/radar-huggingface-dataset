# Xylolabs/Llama-3.2-3B-MLX-4bit

## Resumen

Llama-3.2-3B-MLX-4bit es una cuantizacion en 4 bits del modelo meta-llama/Llama-3.2-3B, publicada por Xylolabs y empaquetada especificamente para el framework MLX de Apple. El modelo base es un transformer decoder-only de 3.212.749.824 parametros desarrollado por Meta, orientado a generacion de texto y con una ventana de contexto nativa de 128.000 tokens (el autor documenta despliegue practico a 32K en Apple Silicon). Esta version cuantizada reduce el peso a 1,85 GB, lo que permite ejecutarlo en equipos con memoria unificada modesta, desde un MacBook Air de 16 GB.

La relevancia de esta ficha radica en que no es una cuantizacion generica: el autor aplica calibracion OBS (Optimal Brain Surgeon) basada en la matriz Hessiana con precision mixta (4, 6 y 8 bits) y mantiene normas, escalas y sesgos en BF16. El resultado es una divergencia KL media de 0,035929 frente a la referencia BF16 en WikiText-2, con un 90,18% de acuerdo top-1, lo que situa la perdida de calidad en un rango util para prototipado e inferencia local en macOS.

El modelo se distribuye bajo licencia llama3.2 y esta pensado para entornos Apple Silicon donde no hay GPU CUDA disponible. Su publicacion es reciente (diciembre de 2026) y el numero de descargas es todavia muy bajo (4), por lo que debe considerarse una alternativa emergente frente a las cuantizaciones GGUF mas establecidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), cuantizado con MLX |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; 32K documentado para despliegue en Apple Silicon |
| Tipos de cuantizacion | 4 bits con precision mixta (4/6/8 bits), affine group size 64, normas/escalas/sesgos en BF16, calibracion OBS |
| Idiomas soportados | no disponible (el modelo base Llama 3.2 soporta oficialmente 8 idiomas, pero la model card no lo detalla) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama-3.2-3B, un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm y activacion SwiGLU, entrenado por Meta sobre un corpus multilingue no detallado en la informacion disponible. La model card de esta version cuantizada no aporta datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card original de Meta, no incluida aqui.

La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion. Xylolabs aplica un esquema de precision mixta que asigna 4, 6 u 8 bits por capa segun su sensibilidad, calibrado mediante OBS (Optimal Brain Surgeon) con informacion de segundo orden (matriz Hessiana). Las normas, escalas y sesgos se mantienen en BF16 para preservar estabilidad numerica. El autor publica tambien una variante de 8 bits (3,41 GB) como referencia de mayor fidelidad. La evaluacion se realiza midiendo divergencia KL y acuerdo top-1 frente a la salida BF16 del modelo original sobre WikiText-2 y un corpus de prosa reservado.

## Capacidades

- Generacion de texto autoregresiva en el marco de las capacidades del modelo base Llama-3.2-3B.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 3B parametros.
- Generacion de codigo y asistencia en tareas de programacion de complejidad moderada.
- Matematicas elementales y de nivel intermedio.
- Capacidades multilingues heredadas del modelo base (ocho idiomas oficiales en Llama 3.2: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes), aunque la model card no las verifica para esta cuantizacion.
- Soporte de tool calling y function calling heredado del formato de chat de Llama 3.2 (no verificado explicitamente en esta version).
- Ejecucion local en Apple Silicon mediante la libreria MLX y la CLI `mlx_lm`.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode); esas capacidades pertenecen a las variantes 3.2-11B-Vision y a otros modelos de la familia.

## Casos de uso

- Prototipado local en macOS: desarrolladores que trabajan en un MacBook Air de 16 GB pueden cargar el modelo (1,85 GB) y probar prompts de generacion sin depender de servicios en la nube, gracias a la integracion nativa con MLX.
- Asistente de redaccion y resumen en el escritorio: con 32K tokens de contexto documentados, el modelo puede resumir documentos largos o mantener conversaciones multi-turno en aplicaciones de productividad para macOS.
- Generacion de codigo en entornos de desarrollo locales: util para autocompletado, generacion de tests o explicacion de fragmentos en editores que invoquen la CLI de `mlx_lm`, sin necesidad de GPU dedicada.
- Clasificacion y extraccion de informacion en pipelines offline: al ejecutarse en memoria unificada, encaja en flujos batch sobre ficheros locales donde la privacidad impide enviar datos a APIs externas.
- Educacion e investigacion: permite estudiar el efecto de la cuantizacion 4-bit con calibracion OBS comparando directamente con la variante de 8 bits del mismo autor y con la referencia BF16.
- Desarrollo de aplicaciones de chat embebidas: el formato de chat de Llama 3.2 y el soporte de tool calling permiten construir asistentes con llamadas a funciones en prototipos para macOS e iOS (via MLX).
- Evaluacion comparativa de tecnicas de cuantizacion: el autor publica metricas de divergencia KL y acuerdo top-1, lo que facilita usar este modelo como referencia en experimentos de compresion.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 3,41 GB | 1,85 GB |
| WikiText-2 KL | 0,001035 | 0,035929 |
| WikiText-2 top-1 | 97,68% | 90,18% |
| Held-out KL | 0,001092 | 0,036630 |
| Held-out top-1 | 97,64% | 88,92% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,85 GB de pesos en 4 bits, mas overhead de KV cache y runtime; el autor indica que cabe en equipos con 16 GB de memoria unificada.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es compatible con CUDA ni con GPUs NVIDIA/AMD mediante MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con 16 GB o mas de memoria unificada (MacBook Air, Mac mini, MacBook Pro, Mac Studio).
- Contexto documentado por el autor: 32K tokens en todos los perfiles de memoria listados (16 GB a 256 GB).
- Opciones de despliegue: `mlx_lm` (CLI y API Python), `mlx_lm.generate`, integracion con el ecosistema MLX de Apple. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que esperan formatos GGUF o safetensors estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Llama-3.2-3B-MLX-4bit | 3,2B | 128K (32K documentado en MLX) | 4-bit MLX con OBS | llama3.2 | Hugging Face, MLX |
| Xylolabs/Llama-3.2-3B-MLX-8bit | 3,2B | 128K (32K documentado en MLX) | 8-bit MLX | llama3.2 | Hugging Face, MLX |
| meta-llama/Llama-3.2-3B (BF16) | 3,2B | 128K | BF16 | llama3.2 | Hugging Face, multiplataforma |
| Cuantizaciones GGUF de Llama-3.2-3B (Q4_K_M, etc.) | 3,2B | 128K | 4-bit GGUF | llama3.2 | Hugging Face, llama.cpp/Ollama |

Frente a las cuantizaciones GGUF, esta version ofrece mejor fidelidad medida (90,18% top-1 en WikiText-2) pero queda restringida al ecosistema Apple. La variante de 8 bits del mismo autor sacrifica tamano (3,41 GB) a cambio de una divergencia KL dos ordenes de magnitud menor. La referencia BF16 requiere aproximadamente 6,4 GB y no cabe comodamente en equipos de 16 GB con contexto largo.

## Limitaciones y advertencias

- Perdida de calidad medible: el 90,18% de acuerdo top-1 implica que aproximadamente uno de cada diez tokens difiere de la referencia BF16, lo que puede acumularse en generaciones largas.
- Sesgos conocidos: heredados del modelo base Llama 3.2, no evaluados ni documentados en esta cuantizacion.
- Riesgo de alucinacion: inherente a un modelo de 3B parametros; no se han publicado evaluaciones de factualidad para esta version.
- Limitacion de plataforma: solo funciona con MLX en Apple Silicon; no es desplegable en servidores Linux con GPU NVIDIA sin reconvertir los pesos.
- Idiomas: la model card no verifica el rendimiento multilingue de la cuantizacion; el espanol esta entre los idiomas oficiales del modelo base, pero la calidad tras cuantizar no esta medida.
- Contexto: aunque el modelo base soporta 128K, el autor documenta 32K para despliegue en Apple Silicon; usar contextos mayores puede degradar el rendimiento o agotar memoria.
- Licencia llama3.2: impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales para el licenciatario, obligacion de atribucion y de mantener el nombre "Llama" en los avisos). Revisar los terminos antes de uso en produccion.
- Madurez: solo 4 descargas y 0 likes en el momento de la consulta, sin historial de validacion por la comunidad; tratar como artefacto experimental.
- Sin soporte de tool calling verificado ni de modo de razonamiento extendido en esta version.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-4bit
- Variante de 8 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Framework MLX: https://github.com/ml-explore/mlx
- Documentacion de MLX LM: https://github.com/ml-explore/mlx-examples/tree/main/llms
