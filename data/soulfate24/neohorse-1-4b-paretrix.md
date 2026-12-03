# Soulfate24/NeoHorse-1-4B-Paretrix

## Resumen

NeoHorse-1-4B-Paretrix es una coleccion de cuantizaciones GGUF del modelo base TokenRhythm/NeoHorse-1-4B, un transformer de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) orientado a generacion de texto, razonamiento, codigo y uso agentico con tool calling. La publica el usuario Soulfate24 bajo licencia Apache 2.0, y su interes no reside en el modelo en si, sino en el metodo de cuantizacion empleado: la suite Paretrix, un esquema de cuantizacion hibrida y consciente de activaciones que planifica cada nivel de compresion tensor a tensor en lugar de aplicar un unico bitwidth uniforme a toda la red.

El resultado son trece variantes GGUF que van desde los 4275 MiB del Q8_0 stock hasta los 1794 MiB de la variante Femto-21pc, cada una con metricas de perplejidad, divergencia KL, RMS de la diferencia de probabilidades y cobertura top-p medidas contra los logits en BF16. La model card incluye ademas una version con MTP (multi-token prediction) pensada para decodificacion especulativa, con ajustes recomendados de cache KV en q5_1 y cache de draft en q8_0.

Es relevante ahora porque demuestra que la cuantizacion de modelos pequenos puede optimizarse de forma empirica y no solo por reglas heuristicas: varias variantes comprimidas superan en perplejidad al Q8_0 de referencia, lo que permite desplegar un modelo de 4B en hardware de consumo con perdidas de calidad medibles y acotadas. El repositorio acumula 9655 descargas, aunque solo 2 likes, lo que sugiere un uso practico mas que una adopcion comunitaria amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base TokenRhythm/NeoHorse-1-4B); variantes GGUF con soporte MTP |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Fidelity-48pc, Precision-42pc, Q6_K-imx, Quality-36pc, Compact-33pc, Mini-30pc, IQ4_XS-imx, Nano-27pc, IQ3_M-imx, Pico-24pc, Femto-21pc (hibrida, planificada por tensor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / gguf-py); el modelo base en transformers/safetensors |
| Tamano del repo | 150,7 GB (incluye todas las variantes) |
| Modelo base | TokenRhythm/NeoHorse-1-4B |
| Libreria | transformers (metadatos); inferencia via llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un transformer de 4,2B parametros del que no se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO. La model card del repositorio Paretrix se centra exclusivamente en el proceso de cuantizacion y no documenta el entrenamiento del modelo original.

La innovacion tecnica destacable esta en la suite Paretrix. Partiendo de cuatro bases de referencia (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), el metodo mueve cada clase de tensor de forma aislada a cada tipo de cuantizacion y mide la respuesta contra los logits en BF16; a partir de esas celdas, un problema de mochila exacto planifica cada nivel de compresion, y un duelo en el regimen de veredicto (contexto 4096) decide si el plan sustituye al campeon. Se reportan 25 dominaciones estrictas en el frente de Pareto. La version MTP incorpora prediccion multi-token para decodificacion especulativa y funciona de forma autonoma, sin necesidad de un modelo draft DFlash o DSpark simultaneo.

## Capacidades

- Generacion de texto conversacional e instrucciones (instruction-following).
- Razonamiento (reasoning) y resolucion de problemas multi-paso.
- Generacion y asistencia de codigo (coding).
- Uso de herramientas y function calling (tool-use), orientado a flujos agenticos.
- Soporte de decodificacion especulativa mediante la variante MTP.
- Capacidad de vision segun las etiquetas del repositorio (tag `vision`), aunque no se detalla su alcance.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en hardware de consumo: las variantes Nano-27pc (2253 MiB) y Pico-24pc (2024 MiB) permiten ejecutar un modelo de 4,2B en GPUs con 4-6 GB de VRAM mediante llama.cpp, manteniendo una divergencia KL de 0,0523 y 0,0970 respectivamente.
- Agentes con tool calling en local: el modelo esta etiquetado como agentic y tool-use, por lo que puede integrarse en un bucle de agente que invoque APIs o funciones definidas por el desarrollador, con la ventaja de que las cuantizaciones de mayor fidelidad (Fidelity-48pc, Precision-42pc) preservan el comportamiento del modelo en BF16.
- Asistencia de codigo en el editor: con 4,2B parametros y variantes de 2,5-3,4 GB, es viable como autocompletado o chat de codigo en un portatil con GPU integrada o una RTX 3060, sin depender de la nube.
- Servicio de inferencia de bajo coste: la variante Q8_0 (4275 MiB) o Q6_K-imx (3304 MiB) puede servirse en una unica GPU de 8-12 GB con llama.cpp o vLLM (si soporta el formato), atendiendo peticiones de generacion de texto y razonamiento.
- Decodificacion especulativa acelerada: la version MTP, con cache KV en q5_1 y cache de draft en q8_0, permite maximizar la ventana de contexto y mantener o mejorar la velocidad cuando el contexto esta muy cargado.
- Investigacion en cuantizacion: el repositorio sirve como banco de pruebas reproducible para comparar esquemas de cuantizacion hibrida frente a uniforme, con metricas de PPL, KLD, RMS y top-p publicadas por variante.
- Prototipado de pipelines agenticos en CI/CD: al ser un GGUF ligero y Apache 2.0, puede empaquetarse en contenedores para pruebas automatizadas de agentes sin coste de licencia ni de GPU dedicada.

## Benchmarks y rendimiento

La model card publica metricas de calidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval). Se reproducen a continuacion:

| Variante | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 4275 | 9,1250 | −0,0031 | 0,0041 | 1,69% | 98,2% |
| Fidelity-48pc | 3865 | 9,1030 | −0,0251 | 0,0044 | 1,91% | 97,9% |
| Precision-42pc | 3393 | 9,1072 | −0,0209 | 0,0064 | 2,15% | 96,9% |
| Q6_K-imx (stock) | 3304 | 9,2024 | +0,0742 | 0,0095 | 2,88% | 96,8% |
| Quality-36pc | 2940 | 9,0807 | −0,0474 | 0,0153 | 3,29% | 95,5% |
| Compact-33pc | 2709 | 9,1196 | −0,0085 | 0,0239 | 4,18% | 94,7% |
| Mini-30pc | 2482 | 9,2070 | +0,0789 | 0,0366 | 5,23% | 92,2% |
| Nano-27pc | 2253 | 9,2727 | +0,1445 | 0,0523 | 6,12% | 90,5% |
| Pico-24pc | 2024 | 9,5943 | +0,4662 | 0,0970 | 8,21% | 86,5% |
| Femto-21pc | 1794 | 9,7033 | +0,5751 | 0,1639 | 11,17% | 83,1% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2 GB (Femto-21pc, 1794 MiB) y 4,5 GB (Q8_0, 4275 MiB) solo para pesos; hay que sumar la cache KV, cuyo tamano depende del contexto y del tipo elegido (en la version MTP se recomienda q5_1 para KV y q8_0 para draft).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para margen amplio de contexto; A100 o H100 solo si se busca alto throughput en servicio.
- Cabe en GPU de consumo: si, desde una GTX 1650 de 4 GB con la variante Femto-21pc hasta una RTX 3060 con Q8_0 y contexto moderado.
- Opciones de despliegue: llama.cpp (motor de referencia de la suite, build 12420), gguf-py, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere soporte en plataformas de endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NeoHorse-1-4B-Paretrix | 4,2B | no disponible | GGUF (13 variantes) | Apache 2.0 | Cuantizacion hibrida optimizada por Pareto |
| TokenRhythm/NeoHorse-1-4B | 4,2B | no disponible | safetensors | no disponible | Modelo base sin cuantizar |
| Alternativas de 4B (Qwen, Phi, Llama) | ~3-4B | no disponible | safetensors/GGUF | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Las metricas publicadas son de fidelidad de cuantizacion (PPL, KLD), no de calidad en tareas; un KLD bajo no garantiza buen rendimiento en razonamiento o codigo.
- Las variantes de menor tamano (Pico-24pc, Femto-21pc) presentan un ΔPPL de +0,47 y +0,58 y una cobertura top-p del 86,5% y 83,1%, lo que implica degradacion perceptible en la distribucion de salida.
- Riesgo de alucinacion inherente a un modelo de 4,2B; no se documentan evaluaciones de factualidad.
- Idiomas soportados no disponibles: no se puede garantizar un comportamiento correcto en castellano sin evaluacion previa.
- Longitud de contexto no disponible: planificar el despliegue con el contexto por defecto de llama.cpp y validar antes de asumir ventanas largas.
- La version MTP debe ejecutarse sola, sin un modelo draft DFlash o DSpark simultaneo; ignorar esta indicacion puede degradar el rendimiento.
- Aunque la licencia es Apache 2.0, el modelo base TokenRhythm/NeoHorse-1-4B no documenta su licencia en la informacion disponible; conviene verificar la cadena de licencias antes de uso comercial.
- El repositorio ocupa 150,7 GB por acumular todas las variantes; descargar solo el fichero GGUF necesario.
- El modelo tiene solo 2 likes y una model card centrada en la cuantizacion, sin documentacion de entrenamiento, sesgos o evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/NeoHorse-1-4B-Paretrix
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Suite de cuantizacion Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Benchmarks de la suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Dominaciones Pareto: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
- llama.cpp: https://github.com/ggml-org/llama.cpp
