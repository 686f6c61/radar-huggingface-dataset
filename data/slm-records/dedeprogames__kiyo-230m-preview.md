# SLM-Records/DedeProGames__Kiyo-230M-Preview

## Resumen

Kiyo-230M-Preview es un checkpoint intermedio de preentrenamiento de Kiyo-230M, un modelo de lenguaje decoder-only de 229.688.064 parámetros que el autor (SLM-Records, publicado bajo el namespace DedeProGames) está entrenando desde cero sobre FineWeb-Edu, DCLM-Baseline, FineMath y Stack-v3-train. Sigue la familia arquitectónica de SmolLM2 (Llama-style con grouped query attention, RMSNorm, SwiGLU, embeddings de entrada/salida atados y tokenizador de 49.152 tokens reutilizado de SmolLM2).

Su relevancia es metodológica más que de producto: publica el estado del entrenamiento en el paso de optimizador 81.500 de una carrera planificada de unos 381.470 pasos y 200.000 millones de tokens, es decir, con 42.729.472.000 tokens vistos (21,4 % del presupuesto). El ritmo de aprendizaje sigue en su fase estable (peak LR 1.2e-3) sin haber entrado en el decaimiento final, por lo que los resultados publicados subestiman lo que alcanzarán esos mismos pesos tras el annealing.

Se distribuye con licencia Apache 2.0, en formato safetensors, solo en inglés, con una ventana de contexto de 2.048 tokens y como modelo base sin ajuste de instrucciones: continúa texto, no obedece órdenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only estilo Llama (familia SmolLM2), grouped query attention |
| Parametros totales | 229.688.064 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; admite las conversiones y cuantizaciones habituales de la familia Llama) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles arquitectónicos adicionales declarados en la model card:

| Parametro | Valor |
|---|---|
| Capas | 32 |
| Hidden size | 768 |
| Intermediate size | 1.920 |
| Cabezas de atencion | 12 |
| Cabezas KV | 4 |
| Dimension de cabeza | 64 |
| Activacion | SwiGLU |
| Normalizacion | RMSNorm |
| Codificacion posicional | RoPE (theta 10.000) |
| Vocabulario | 49.152 tokens |
| Embeddings | atados entrada/salida |
| Tokens por paso de optimizador | 524.288 |
| LR pico | 1.2e-3 |
| Planificador de LR | warmup-stable-decay (1/sqrt), decaimiento no alcanzado |

## Arquitectura y entrenamiento

Modelo transformer causal denso de 32 capas con hidden size 768, 12 cabezas de consulta y 4 cabezas KV (ratio GQA 3:1), dimensión de cabeza 64, MLP SwiGLU con dimensión intermedia 1.920, RMSNorm, RoPE con theta 10.000 y pesos de embedding atados entre entrada y salida con vocabulario de 49.152 tokens. No hay mezcla de expertos, ni atención lineal, ni decodificación especulativa declarada.

Los datos de preentrenamiento tienen esta mezcla: FineWeb-Edu 45,0 %, DCLM-Baseline 30,0 %, Stack-v3-train 17,5 % y FineMath 7,5 %. La porción de código se muestrea con probabilidades de retención por lenguaje sobre 32 lenguajes de programación curados, forzando una cuota equitativa de tokens por lenguaje en lugar de heredar el sesgo natural del corpus. El entrenamiento usa un planificador warmup-stable-decay cubriendo el decaimiento solo el 10 % final de los pasos; este checkpoint está en la fase estable y todavía no ha atenuado el LR. No se reporta RLHF, DPO ni ajuste por instrucciones: es un modelo base puro.

## Capacidades

- Generacion de texto en ingles: continuacion de texto fluida y gramatical segun la model card.
- Codigo: entrenado sobre Stack-v3-train con cuotas equitativas por lenguaje; la model card lo describe como competente en codigo.
- Matematicas: presencia de FineMath en un 7,5 % de la mezcla, orientada a razonamiento matematico, aunque sin ajuste posterior.
- Modelo base: no tiene modo chat ni instrucciones; no se debe esperar seguimiento de ordenes, tool calling ni function calling.
- Razonamiento multi-paso y seguimiento de contexto: limitado a escala 230M; la model card indica comportamiento cercano al azar en los items mas duros.
- Capacidades multilingues: no disponibles; entrenamiento y evaluacion solo en ingles.
- Capacidades especiales (modo thinking, vision, audio, agentes): no disponibles.

## Casos de uso

- Investigacion sobre escalado de tokens: publicar un checkpoint al 21,4 % del presupuesto permite analizar la curva de perdida antes y despues del annealing y estimar cuantos tokens hacen falta realmente a esta escala.
- Experimentos de eficiencia de entrenamiento: su model card documenta planificador de LR, tokens por paso y mezcla de datos, asi que sirve como referencia reproducible para comparar hiperparametros en modelos de menos de 300M.
- Prototipado de generacion de texto en local: con 230M de parametros se puede ejecutar en un portatil para probar prompts, tokenizadores y pipelines de decodificacion antes de escalar a modelos mayores.
- Evaluacion de infraestructura de inferencia: util para validar servidores con text-generation-inference, transformers o conversiones a GGUF, y medir throughput y latencia de un modelo de esta talla.
- Baseline en tareas de codigo limitadas: dado que el 17,5 % del corpus es codigo con cuotas por lenguaje, sirve para medir la completitud de lineas o fragmentos cortos en ingles y lenguajes de programacion curados, no para generar codigo de produccion.
- Estudio de calidad de datos por dominio: permite cuantificar el efecto de sustituir porciones de FineWeb-Edu o DCLM por FineMath o Stack-v3 en un modelo de aproximadamente 200M de parametros.
- Uso interactivo: no recomendado; al ser un modelo base sin ajuste conversacional, la card que lo aloja lo marca como generador de continuaciones, no como asistente.

## Benchmarks y rendimiento

Resultados zero-shot con `acc_norm,none` en porcentaje, tal como aparecen en la model card. Los numeros de Kiyo-230M-Preview corresponden a un checkpoint sin annealing y con 42,7B tokens vistos de 200B.

| Benchmark | Kiyo-230M-Preview | Supra2-100M-Base | GPT-X2.5-135M | SmolLM2-135M |
|---|---:|---:|---:|---:|
| ARC-Easy | 49,54 % | 47,81 % | 51,81 % | 58,63 % |
| PIQA | 64,09 % | 65,40 % | 69,42 % | 68,44 % |
| ARC-Challenge | 26,11 % | 24,83 % | 29,18 % | 29,69 % |
| HellaSwag | 35,94 % | 35,98 % | 40,57 % | 43,22 % |

No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks en codigo o matematicas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16 los 229,7M de parametros ocupan aproximadamente 0,46 GB solo de pesos, mas las activaciones y la cache KV (32 capas, 4 cabezas KV de dimension 64, 2.048 tokens); en cuantizacion de 8 bits unos 0,23 GB y en 4 bits unos 0,12 GB, siempre antes de activaciones y sobrecarga del runtime.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM sobra para bf16; es un modelo de rango de consumo, no de centro de datos.
- Cabe en GPU de consumo: si, en practicamente todas las actuales (RTX 3060, RTX 4060, RTX 4090 y similares), y tambien en CPU.
- Opciones de despliegue: `transformers` (el ejemplo de la model card usa `AutoModelForCausalLM` con bfloat16 en CUDA), `text-generation-inference` (tag habilitado en el Hub) y, al usar arquitectura compatible con Llama y safetensors, conversiones a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Mezcla / notas | ARC-E | PIQA | ARC-C | HellaSwag |
|---|---:|---:|---|---|---:|---:|---:|---:|
| Kiyo-230M-Preview | 229,7M | 2.048 | Apache 2.0 | Checkpoint al 21,4 % de 200B tokens | 49,54 | 64,09 | 26,11 | 35,94 |
| SmolLM2-135M | 135M aprox. | 2.048 (misma familia) | no disponible en la informacion | Modelo terminado; arquitectura de referencia y vocabulario reutilizado | 58,63 | 68,44 | 29,69 | 43,22 |
| GPT-X2.5-135M | 135M aprox. | no disponible | no disponible | Comparativa de la model card | 51,81 | 69,42 | 29,18 | 40,57 |
| Supra2-100M-Base | 100M aprox. | no disponible | no disponible | Comparativa de la model card | 47,81 | 65,40 | 24,83 | 35,98 |

Advertencia: la propia model card senala que comparar por numero de parametros contra Kiyo-135M (que completo los 200B tokens) no es una comparacion justa de arquitecturas, sino un run terminado frente a un quinto de run.

## Limitaciones y advertencias

- Es un checkpoint intermedio: los pesos no son los finales y cambiaran; el lote planificado de pasos es aproximadamente 381.470 y este esta en el 81.500.
- El LR no ha decaido: el planificador warmup-stable-decay solo actua en el 10 % final, asi que los benchmarks publicados subestiman el rendimiento que alcanzarian estos mismos pesos tras el annealing.
- Es un modelo base sin instrucciones: continuara texto y no ejecutara ordenes; no dispone de tool calling ni de comportamiento conversacional fiable.
- Solo ingles: licencia y datos cubren un unico idioma; el uso multilingue no esta soportado ni evaluado.
- Contexto corto: 2.048 tokens limita documentos largos, conversaciones multi-turno extensas y agentes.
- Razonamiento y tracking de contexto debiles: la model card indica resultados cercanos al azar en los items mas difficiles a esta escala.
- Alucinacion: puede generar hechos incorrectos; no debe usarse en decisiones de alto impacto sin verificacion.
- Deriva en generaciones largas: la card recomienda fijar un limite de tokens de generacion y usar penalizacion de repeticion para evitar bucles.
- Riesgo de duplicacion y sesgos por dataset: 75 % de la mezcla es texto web (FineWeb-Edu + DCLM) con filtrado automatico, lo que arrastra sesgo de dominio y de idioma.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un artefacto intermedio no conviene desplegarlo como producto sin esperar al lanzamiento final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/DedeProGames__Kiyo-230M-Preview
- Repositorio referenciado por el card (ruta de uso del codigo): https://huggingface.co/DedeProGames/Kiyo-230M-Preview
- Arquitectura de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu (tag `dataset:HuggingFaceFW/fineweb-edu`)
- Dataset DCLM-Baseline: `dataset:mlfoundations/dclm-baseline-1.0` (referencia de dataset, enlace completo no disponible)
- Dataset FineMath: `dataset:HuggingFaceTB/finemath` (referencia de dataset, enlace completo no disponible)
- Dataset Stack-v3-train: `dataset:HuggingFaceCode/stack-v3-train` (referencia de dataset, enlace completo no disponible)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
