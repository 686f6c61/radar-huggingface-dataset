# NeosQ/SenseNova-Loop-9B-Uncensored-SFT-GGUF

## Resumen

SenseNova-Loop-9B-Uncensored-SFT-GGUF es la version cuantizada en formato GGUF del modelo NeosQ/SenseNova-Loop-9B-Uncensored-SFT, un fine-tuning supervisado (SFT) sin censura del SenseNova-Loop-9B original desarrollado por el equipo SenseNova de SenseTime. NeosQ publica esta build especifica para llama.cpp, empleando una bifurcacion concreta (OpenSenseNova/llama.cpp en el commit 24ea7bb) porque la arquitectura looped-transformer no esta soportada todavia en la rama principal de llama.cpp.

El modelo parte de una arquitectura de transformer con capas intermedias repetidas (looped-transformer), un modulo de prediccion multi-token (MTP) reutilizado como capa de decodificacion especulativa y un codificador de vision separado para entrada de imagen. Cuenta con 9.200 millones de parametros totales y una ventana de contexto que el autor recomienda usar a 8.192 tokens en la configuracion de ejemplo, aunque el dato oficial de longitud maxima de contexto no se detalla en la informacion disponible.

La relevancia de esta ficha reside en dos aspectos: por un lado, es una de las pocas builds GGUF publicadas de la familia SenseNova-Loop, lo que permite desplegar el modelo en llama.cpp con soporte de vision y decodificacion especulativa MTP; por otro, el autor advierte explicitamente que la cuantizacion a 4 bits degrada el modelo mucho mas que en el original, por lo que solo publica Q8_0. La licencia Apache 2.0 facilita su uso comercial, aunque el autor aclara que no esta afiliado ni respaldado por SenseTime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas intermedias repetidas (looped-transformer) y capa MTP (multi-token prediction) para decodificacion especulativa; codificador de vision separado |
| Parametros totales | 9.200.240.000 (9,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma oficial; el ejemplo de uso configura `-c 8192` |
| Tipos de cuantizacion | Solo Q8_0 publicada; el autor desaconseja cuantizaciones de 4 bits |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint original en BF16 safetensors |
| Tamano del repo | 10,7 GB |
| Tensores | 490 tensores (incluye capa MTP `blk.56.nextn.*`) |
| Vision | Codificador separado `mmproj-...-F16.gguf` (0,92 GB) |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B emplea una arquitectura de transformer con repeticion de capas intermedias: el bloque central se ejecuta dos veces por token, lo que incrementa la profundidad efectiva sin aumentar proporcionalmente el numero de parametros. Esta caracteristica explica que, pese a tener 9,2 B de parametros y un tamano de archivo similar al de otros modelos de su clase, la velocidad de decodificacion sea inferior a la de un transformer convencional de 9 B. Ademas incorpora una capa de prediccion multi-token (MTP) que actua como cabecera de borrador para decodificacion especulativa; en esta build GGUF la capa MTP proviene del modelo original y no fue reentrenada.

Sobre el proceso de fine-tuning, la informacion disponible indica que se trata de un SFT (supervised fine-tuning) con LoRA sobre el modelo SenseNova-Loop-9B original, orientado a eliminar el alineamiento restrictivo (uncensored). No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La build GGUF se genero con `convert_hf_to_gguf.py` a partir del checkpoint fusionado en BF16 y posteriormente se cuantizo con `llama-quantize` a Q8_0, manteniendo los mismos 490 tensores, nombres y formas que el GGUF oficial de SenseNova-Loop-9B.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y respuesta a instrucciones tras el SFT; el autor recomienda desactivar el modo de razonamiento (`--reasoning off`) por motivos que detalla en la model card principal.
- Entrada de imagen (image-text-to-text) mediante el codificador de vision `mmproj-...-F16.gguf`, que debe cargarse con `--mmproj`.
- Decodificacion especulativa MTP: soporta `--spec-type draft-mtp --spec-draft-n-max 3`, con una tasa de aceptacion de tokens borrador del 37-38 % medida por el autor.
- Capacidad multilingue limitada a ingles y chino; no se declaran otros idiomas.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modos de agente multi-paso.
- Modo "uncensored": el fine-tuning elimina restricciones de alineamiento, lo que amplia el rango de respuestas pero incrementa el riesgo de contenido inapropiado.

## Casos de uso

- Despliegue local en estaciones de trabajo Apple Silicon: con un M5 Max de 128 GB se obtienen 8,5 tok/s en decodificacion normal y 11,2 tok/s con MTP, lo que permite prototipado y uso interactivo sin GPU dedicada.
- Asistente conversacional bilingue ingles-chino: el modelo gestiona conversaciones multi-turno con contexto de hasta 8.192 tokens en la configuracion recomendada, adecuado para soporte interno o herramientas de productividad en entornos donde se requieran ambos idiomas.
- Procesamiento de documentos con imagen: gracias al codificador de vision, puede describir, resumir o extraer informacion de capturas, diagramas o documentos escaneados, cargando el `mmproj` junto al modelo.
- Generacion de contenido sin restricciones de alineamiento: util en investigacion sobre seguridad de modelos, red teaming y estudios de comportamiento de modelos sin censura, donde se necesita observar respuestas sin filtros.
- Evaluacion de tecnicas de decodificacion especulativa: la capa MTP incluida permite medir empíricamente el impacto de la decodificacion especulativa (aceleracion de 1,12x a 1,31x segun hardware) en un modelo de 9 B.
- Inferencia en hardware AMD con ROCm: medido en un Ryzen AI Max+ 395 con Radeon 8060S a 5,3 tok/s (5,9 tok/s con MTP), viable para pruebas y despliegues de baja concurrencia.
- Base para fine-tunings posteriores en dominio: al estar bajo Apache 2.0 y en formato GGUF, puede servir como punto de partida para experimentos de cuantizacion o adaptaciones, aunque el autor advierte contra cuantizaciones agresivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor remite a la model card principal para resultados de evaluacion. Los unicos datos numericos publicados son de velocidad de generacion:

| Maquina | Modelo | Decodificacion normal | MTP (`--spec-draft-n-max 3`) | Aceleracion | Tokens borrador aceptados |
|---|---|---:|---:|---:|---:|
| Apple M5 Max, 128 GB (Metal) | Este Q8_0 | 8,5 tok/s | 11,2 tok/s | 1,31x | 38 % |
| Apple M5 Max, 128 GB (Metal) | Q8_0 original oficial | 9,4 tok/s | 12,2 tok/s | 1,29x | 37 % |
| AMD Ryzen AI Max+ 395, Radeon 8060S (ROCm) | Este Q8_0 | 5,3 tok/s | 5,9 tok/s | 1,12x | 37 % |

Mediciones con `llama-server`, 5 prompts cotidianos en chino e ingles, decodificacion greedy, razonamiento desactivado, hasta 512 tokens nuevos, una peticion a la vez y tras una peticion de calentamiento. El autor advierte que es una muestra pequena en dos maquinas.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q8_0 ocupa 9,80 GB y el codificador de vision 0,92 GB; se necesita al menos ~11 GB de memoria unificada o VRAM para cargar ambos, mas el espacio para el contexto KV.
- GPU recomendadas: no se especifican en la informacion disponible; el autor solo aporta mediciones en Apple M5 Max (Metal) y AMD Ryzen AI Max+ 395 (ROCm).
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM para el modelo de lenguaje; para vision se requiere margen adicional. No se publican pruebas en RTX 4090, A100 o H100.
- Opciones de despliegue: llama.cpp exclusivamente, usando la bifurcacion OpenSenseNova/llama.cpp en el commit 24ea7bb. La rama principal de llama.cpp puede no soportar aun esta arquitectura. No se mencionan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: 8,5 tok/s (M5 Max, Metal) y 5,3 tok/s (Ryzen AI Max+ 395, ROCm) en decodificacion normal; con MTP, 11,2 y 5,9 tok/s respectivamente. El autor senala que el modelo decodifica mas lentamente que transformers de 9 B convencionales de tamano similar por la repeticion de capas intermedias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-Uncensored-SFT-GGUF (este) | 9,2 B | No disponible (ejemplo a 8.192) | Apache 2.0 | GGUF Q8_0 | Fine-tuning sin censura, MTP, vision, solo ingles/chino |
| SenseNova-Loop-9B (original, sensenova) | 9,2 B | No disponible | Apache 2.0 | safetensors, GGUF oficial | Modelo base alineado; sirve de referencia de velocidad (9,4 tok/s en M5 Max) |
| SenseNova-Loop-9B-Uncensored-SFT (NeosQ) | 9,2 B | No disponible | Apache 2.0 | safetensors (BF16) | Checkpoint original del que deriva esta build GGUF |
| Otros modelos de ~9 B con vision (p. ej. Qwen2.5-VL-7B, Llama 3.2 11B Vision) | 7-11 B | 32K-128K segun modelo | Licencias variables | safetensors, GGUF | No se dispone de comparacion de rendimiento directa en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria. La comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Modelo "uncensored": el fine-tuning elimina el alineamiento de seguridad del original, por lo que puede generar contenido ofensivo, ilegal o peligroso. No apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo de 9 B, puede inventar datos, especialmente en tareas de conocimiento factual.
- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Cuantizacion restringida: el autor desaconseja explicitamente las cuantizaciones de 4 bits porque la perdida de calidad es mucho mayor que en el modelo original. Solo se publica Q8_0.
- Compatibilidad de llama.cpp: requiere la bifurcacion OpenSenseNova/llama.cpp en el commit 24ea7bb; la rama principal puede no soportar la arquitectura. Esto limita el ecosistema de herramientas disponibles (sin vLLM, TGI ni Ollama documentados).
- Rendimiento inferior al de transformers convencionales de 9 B por la repeticion de capas intermedias; el throughput medido es de 5-11 tok/s segun hardware.
- El modo de razonamiento se recomienda desactivado; no se detalla en esta ficha el motivo, que el autor remite a la model card principal.
- Contexto maximo oficial no documentado; el ejemplo usa 8.192 tokens, por lo que no se debe asumir una ventana mayor sin verificar.
- Licencia Apache 2.0 permite uso comercial, pero el autor aclara que el modelo no esta afiliado ni respaldado por SenseTime ni por el equipo SenseNova; el usuario asume la responsabilidad sobre el contenido generado.
- Sin datos de benchmarks publicados en la informacion disponible, lo que dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/NeosQ/SenseNova-Loop-9B-Uncensored-SFT-GGUF
- Modelo base del que deriva: https://huggingface.co/NeosQ/SenseNova-Loop-9B-Uncensored-SFT
- Modelo original SenseNova-Loop-9B: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Bifurcacion de llama.cpp utilizada: https://github.com/OpenSenseNova/llama.cpp/tree/24ea7bb78410e0f0f7bbb362e37c60cd9ecfc761
- README en chino: https://huggingface.co/NeosQ/SenseNova-Loop-9B-Uncensored-SFT-GGUF/blob/main/README_CN.md
