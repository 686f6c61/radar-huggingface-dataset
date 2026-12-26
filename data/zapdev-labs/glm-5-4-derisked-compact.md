# Zapdev-Labs/GLM-5.4-DERISKED-Compact

## Resumen

GLM-5.4-DERISKED-Compact es un paquete de cuantizacion post-entrenamiento de 2 bits del checkpoint de texto Blackfrost-Research/GLM-5.4-DERISKED, publicado por Zapdev-Labs el 24 de diciembre de 2026. Parte de un modelo de arquitectura Loop Transformer con 78 capas fisicas (26 de preludio, 28 en bucle con dos ciclos y 24 de coda, lo que da 106 aplicaciones de capa por token), 256 expertos enrutados por capa y una ventana de contexto de hasta 1.048.576 tokens.

El problema que resuelve es el peso del checkpoint original: 780,24 GB en formato MXFP8. Este pack reduce los pesos del modelo de texto a 197,94 GB (3,94 veces menos), manteniendo una perplejidad de 4,1583 en WikiText-2 frente a 1,8753 del original, y un 68,54 % de coincidencia con el token de mayor probabilidad del modelo fuente.

Es relevante porque demuestra que un MoE de gran escala con atencion MLA y enrutamiento top-8 puede comprimirse a 2 bits sin perder por completo la fidelidad funcional, aunque el coste en calidad (perplejidad 2,22 veces mayor) es significativo y el formato propietario `.st` exige un cargador especifico, no Transformers estandar ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer con MoE (26 capas de preludio, 28 capas en bucle x2 ciclos, 24 capas de coda; 78 capas fisicas, 106 aplicaciones por token) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-8 sigmoid routing sobre 256 expertos enrutados + 1 experto compartido; factor de escala enrutado 2.5) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | Expertos enrutados: 2 bits de cuatro niveles (-3, -1, +1, +3) en base rotada; atencion, MLPs densos y compartidos: 4 bits afines; layout `glm54-2bit-v1` |
| Idiomas soportados | en, zh |
| Licencia | glm-5.4-license (other) |
| Formato de pesos | Directorio `.st` (`embedding.st`, `head.st`, `misc.st`, `layer-00.st`..`layer-77.st`, `pack.json`, `eval.json`); no es GGUF ni safetensors estandar de Transformers |

Datos adicionales de arquitectura: 3 capas iniciales densas, 75 capas MoE dispersas, atencion MLA con `q_lora_rank` 2048, `kv_lora_rank` 512, `qk_nope_head_dim` 192, `qk_rope_head_dim` 64, `v_head_dim` 256 y 64 cabezas; indice DSA; banco de ventana deslizante de 128 tokens en atencion de segundo ciclo; hidden size 6144; vocabulario 154.880; dos compuertas de amortiguacion de bucle almacenadas en `misc.st`; tamano del repo 659,8 GB (incluye ficheros auxiliares y assets).

## Arquitectura y entrenamiento

El modelo base subyacente es un Loop Transformer: las capas 26 a 53 se aplican dos veces, de modo que cada token atraviesa 106 aplicaciones de capa con solo 78 capas fisicas almacenadas. La atencion es MLA (Multi-head Latent Attention) con un indice DSA y un banco de ventana deslizante de 128 tokens para la atencion del segundo ciclo del bucle. Las capas MoE usan 256 expertos enrutados mas un experto compartido con enrutamiento top-8 de tipo sigmoide y un factor de escala de 2.5 en la rama enrutada.

El checkpoint DERISKED de Blackfrost Research es una publicacion sin SFT que aplica Domain Weight Modification (DWM) ponderada por curvatura a las matrices residuales densas y enrutadas de GLM-5.4, conservando el layout MXFP8 nativo, la torre de vision, la capa MTP y las compuertas de bucle. Este pack comprime directamente el checkpoint de texto DERISKED; no lo reentrena. La cuantizacion usa 2 bits de cuatro niveles en base rotada para los 256 expertos de las 75 capas dispersas, 4 bits afines para atencion y MLPs densos y compartidos, y retroalimentacion de error mediante factor de Cholesky en los expertos enrutados. La torre visual y la capa MTP (capa 78) no se incluyen: el resultado es un modelo solo de texto.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento extendido gracias a la arquitectura de 106 aplicaciones de capa por token y a un contexto de hasta 1.048.576 tokens.
- Enrutamiento de expertos por token (top-8 sobre 256 expertos) en 75 de las 78 capas.
- Atencion lineal de segundo ciclo con ventana deslizante de 128 tokens e indice DSA.
- Uso con el tokenizer y la plantilla de chat de GLM-5.4 incluidos en el repositorio.
- No incluye vision: la torre visual del modelo fuente ha sido eliminada.
- No incluye capa MTP ni decodificacion especulativa de prediccion multiple.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre cuantizacion extrema de MoE: el pack permite reproducir el analisis de perplejidad y coincidencia de token de mayor probabilidad frente al checkpoint MXFP8 en un entorno CPU sin necesidad de disponer de 780 GB de pesos, usando el cargador `pack_loader.py`.
- Estudio de arquitecturas Loop Transformer: la reutilizacion de las capas 26 a 53 para el segundo ciclo permite analizar en hardware modesto el efecto de las compuertas de amortiguacion de bucle y de la atencion de ventana deslizante de 128 tokens.
- Evaluacion de contextos largos en lenguas asiaticas y europeas: con 1.048.576 tokens de ventana y tokenizer de GLM-5.4, el modelo sirve para experimentos de recuperacion de informacion en documentos extensos en ingles y chino, siempre que se asuma el coste de calidad de la cuantizacion a 2 bits.
- Generacion de resumenes y analisis de codigo en pipelines de investigacion: el modelo, ligero en disco comparado con el original, permite prototipar generacion de texto en entornos de laboratorio con al menos 200 GB de almacenamiento y memoria suficiente para la cache de contexto.
- Comparativas de cuantizacion en pruebas de aceptacion: el informe `eval.json` con las cifras de WikiText-2 (perplejidad 4,1583) puede usarse como referencia en estudios que comparen formatos ternarios, 2 bits y 4 bits sobre el mismo checkpoint.
- Prototipado de dialogos multilingues en ingles y chino: con plantilla de chat y configuracion de generacion incluidas, se puede montar un asistente conversacional de investigacion, aunque con la advertencia de que el modelo fuente no tiene SFT en este checkpoint y la calidad conversacional puede resentirse.
- Base para cuantizaciones ulteriores: el autor indica que existe una version GGUF en desarrollo, por lo que este pack puede servir como referencia numerica para validar esa futura conversion.

## Benchmarks y rendimiento

| Formato / metodo | Tamano | Perplejidad (WikiText-2) | Frente al fuente | Coincidencia top-token |
|---|---:|---:|---:|---:|
| Fuente DERISKED MXFP8 (descuantizado a fp32) | 780,24 GB | 1,8753 | linea base | 100 % |
| Ejecucion ternaria (expertos enrutados ternarios) | 159,19 GB | 17,8012 | +849,3 % | 51,07 % |
| Primer candidato 2 bits (atencion y densas ternarias, sin retroalimentacion de Cholesky) | 193,15 GB | 9,3863 | +400,6 % | 58,92 % |
| GLM-5.4-DERISKED-Compact (este pack) | 197,94 GB | 4,1583 | +121,7 % | 68,54 % |

El test usa las primeras 32 ventanas completas de 512 tokens de la particion de test cruda de WikiText-2, tokenizadas con `tokenizer.json` sin anadir tokens especiales; se evalúan las posiciones 256 a 510 de cada ventana, lo que da 8.160 predicciones de siguiente token a partir de 16.384 tokens de entrada. Es una muestra del split de test, no el split completo. Ambas filas se ejecutan en float32 sobre CPU con el mismo harness; el paso hacia delante se verifico frente a la implementacion `GlmLoopForConditionalGeneration` de `transformers` con un modelo aleatorio pequeno (error absoluto maximo 2e-7 con L=16 y L=512), y el cargador independiente reproduce la evaluacion del empacador con un error relativo de 7e-7.

La perplejidad del pack compacto es 2,22 veces la del fuente. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Tamano de pesos: 197,94 GB de pesos de texto (187,25 GB en expertos enrutados, 10,69 GB en atencion, MLPs densos y compartidos, indice, embeddings, head, normas y metadatos). El repositorio completo ocupa 659,8 GB, con lo que hay que reservar espacio adicional en disco.
- VRAM: no disponible en la informacion proporcionada para inferencia. Como minimo, el peso de los pesos en disco debe caber en memoria o solicitarse a disco; el autor recomienda reservar memoria extra para la cache de contexto y el runtime.
- GPUs recomendadas: no disponible. Dado el tamano de 197,94 GB, ninguna GPU consumer (RTX 4090, 24 GB) puede albergar el modelo completo; harian falta configuraciones multi-GPU o de memoria muy elevada, y el autor no publica una lista de GPU soportadas.
- Cabe en GPU consumer: no, segun el tamano de pesos del repositorio.
- Opciones de despliegue: el formato `.st` esta disenado para `scripts/glm54_ternary/pack_loader.py` de Oxidize y no es compatible con Transformers estandar ni con GGUF. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI. El autor indica que una version GGUF separada esta en desarrollo.
- Latencia y throughput: no disponible en la informacion proporcionada. La evaluacion publicada se hizo en float32 sobre CPU con 8.160 predicciones de siguiente token, sin cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Blackfrost-Research/GLM-5.4-DERISKED (fuente, MXFP8) | 780,24 GB | 1.048.576 tokens | 1,8753 | GLM-5.4 | Hugging Face |
| Zapdev-Labs/GLM-5.4-DERISKED-Compact (este pack) | 197,94 GB | 1.048.576 tokens | 4,1583 | GLM-5.4 | Hugging Face |
| Ejecucion ternaria DERISKED (referencia del autor) | 159,19 GB | 1.048.576 tokens | 17,8012 | no disponible | no disponible |
| Primer candidato 2 bits del autor | 193,15 GB | 1.048.576 tokens | 9,3863 | no disponible | no disponible |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada. Las cifras de las tres variantes del propio autor se presentan como contexto interno de su trabajo de compresion.

## Limitaciones y advertencias

- Perdida de calidad: la perplejidad es 4,1583 frente a 1,8753 del fuente (+121,7 %), y solo el 68,54 % de las predicciones coinciden con la del token de mayor probabilidad del modelo original. No es adecuado para tareas que exijan fidelidad numerica estricta.
- Peso del repositorio: el repo ocupa 659,8 GB aunque los pesos del pack son 197,94 GB, por los ficheros auxiliares y activos incluidos.
- Formato no estandar: los ficheros `.st` no cargan en Transformers, vLLM, llama.cpp ni Ollama; se requiere `scripts/glm54_ternary/pack_loader.py` de Oxidize. No hay GGUF publicado (solo anunciado en desarrollo).
- Solo texto: la torre visual y la capa MTP (capa 78) no estan incluidas; no hay capacidades de vision ni prediccion multiple.
- Idiomas: solo ingles y chino. No hay soporte declarado para espanol.
- Sin SFT: el checkpoint DERISKED del que deriva es una publicacion sin SFT; la calidad conversacional puede verse afectada en uso directo.
- Licencia: GLM-5.4 License ("other"), heredada del modelo base. Debe revisarse el fichero `LICENSE` del repositorio antes de cualquier uso comercial.
- Evaluacion limitada: las cifras de perplejidad provienen de una muestra (32 ventanas, 8.160 predicciones) del split de test de WikiText-2, no del test completo, y no hay benchmarks de tareas.
- Sesgos y alucinaciones: no se han publicado evaluaciones de sesgos ni tasas de alucinacion en la informacion disponible.
- Uso en produccion: los riesgos anteriores, especialmente el formato no estandar y la ausencia de soporte en servidores de inferencia, hacen que este pack sea mas adecuado para investigacion y evaluacion que para despliegues productivos.

## Enlaces

- Hugging Face: https://huggingface.co/Zapdev-Labs/GLM-5.4-DERISKED-Compact
- Modelo base: https://huggingface.co/Blackfrost-Research/GLM-5.4-DERISKED
- Fichero de licencia (referenciado como `LICENSE` en el repositorio del pack)
- Cargador del pack: `scripts/glm54_ternary/pack_loader.py` (proyecto Oxidize, referenciado por el autor; no se proporciona URL directa)
- Paper, blog, repositorio adicional o demo: no disponible en la informacion proporcionada
