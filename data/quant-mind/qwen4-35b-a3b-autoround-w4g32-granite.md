# quant-mind/Qwen4-35B-A3B-AutoRound-W4G32-granite

## Resumen

Qwen4-35B-A3B-AutoRound-W4G32-granite es un empaquetado cuantizado del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por quant-mind. No es un checkpoint en safetensors ni en GGUF, sino un fichero `.granite` propietario del motor de inferencia Granite, disenado para ejecutarse en dos RTX 3090 en paralelo de tensor. El paquete integra en un unico fichero los pesos cuantizados, el tokenizador, el codificador de vision y un drafter DFlash 2 para decodificacion especulativa.

La cuantizacion combina AutoRound W4G32 (int4 en grupos de 32) para los expertos enrutados del MoE, tronco denso en int8, una tabla n-gram Q8_0 y Q8PLE. El repositorio ocupa 44,6 GB. Su relevancia es practica: permite servir un modelo MoE multimodal de ~35B parametros totales con contexto declarado de hasta 524.288 tokens en hardware consumer de gama alta (2x RTX 3090), algo que el checkpoint BF16 original no permite.

El autor solo publica evaluaciones de fidelidad de cuantizacion frente al BF16 (divergencia KL, coincidencia de top token y perplejidad) sobre cuatro corpus, no benchmarks de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (inferida del nombre y del pipeline image-text-to-text; detalles no disponibles) |
| Parametros totales | ~35B (segun el identificador del modelo) |
| Parametros activos | ~3B (segun el identificador "A3B") |
| Longitud de contexto | Hasta 524.288 tokens (valor de `--max-context` en el ejemplo de uso) |
| Tipos de cuantizacion | AutoRound W4G32 (int4, grupos de 32) en expertos enrutados; tronco denso en int8; tabla n-gram Q8_0; Q8PLE |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; se evalua en ingles, portugues de Brasil, Go y Python) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.granite` (fichero unico propietario del motor Granite; no es GGUF ni safetensors) |

Metadatos adicionales del repositorio: creado el 2026-12-28, actualizado el 2026-12-28, 0 descargas, 0 likes, tamano de repo 44,6 GB, SHA-256 del fichero `a43a98144129219cff448d2b8c4cc0624d1a1ce3a156fd53f91d7636a493283d`.

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un MoE de aproximadamente 35B parametros totales y 3B activos por token, con capacidad multimodal de entrada de imagen y texto (`image-text-to-text`). Esta distribucion no aporta detalles del entrenamiento del modelo base: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO.

La innovacion de este paquete es el proceso de cuantizacion y el empaquetado. Los expertos enrutados se cuantizan con AutoRound a int4 en grupos de 32, conservando codigos y escalas del cuantizado `quant-mind/Qwen4-35B-A3B-AutoRound-W4G32` (revision `3f1f7251`). La tabla n-gram Q8_0 se toma bit a bit de `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` (revision `5ad37d06`). El tronco denso en int8, las hyper-connections, el tokenizador y el codificador de vision proceden de `jesdga/Qwen4-35B-A3B-Basalt` (revision `fde27ca9`). El drafter de decodificacion especulativa es `quant-mind/Qwen4-35B-A3B-Dflash2-GSQ-Uncensored-KL-QAT-v2`.

El fichero unico `Qwen4-35B-A3B-AutoRound-W4G32-Q8PLE.granite` contiene pesos, tokenizador, codificador de vision y drafter. Granite es un motor de inferencia para dos RTX 3090 en tensor parallel, con soporte de KV cache en int8 y decodificacion especulativa configurable (`--spec 8`). El ejemplo de la model card ejecuta el codificador de vision en CPU (`--vision cpu`).

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de ~35B totales con ~3B activos.
- Entrada multimodal imagen-texto: el paquete incluye el codificador de vision, ejecutable en GPU o en CPU.
- Generacion de codigo, con evaluacion de fidelidad de cuantizacion especifica sobre corpus de Go y Python.
- Contexto largo declarado de hasta 524.288 tokens, con KV cache en int8.
- Decodificacion especulativa mediante drafter DFlash 2 integrado en el fichero (configuracion de ejemplo `--spec 8`).
- Soporte de atencion n-gram Q8_0 (tabla n-gram tomada de un cuantizado GSQ-RCO).
- Capacidad multilingue: no declarada de forma explicita; la evaluacion de calidad cubre ingles y portugues de Brasil.
- Tool calling, function calling, modo thinking y agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia multimodal en estacion de trabajo con dos RTX 3090: el paquete esta disenado exactamente para ese hardware via tensor parallel, por lo que permite servir un MoE de ~35B con vision sin GPU de centro de datos.
- Analisis de documentos con contexto muy largo: con hasta 524.288 tokens de ventana y KV en int8, encaja en tareas de resumen o extraccion sobre contratos, informes o repositorios completos en una sola pasada.
- Procesamiento de imagenes con descripcion o extraccion de texto: el codificador de vision incluido permite flujos image-text-to-text, y puede ejecutarse en CPU para liberar VRAM de las dos GPU.
- Generacion de codigo asistida en local: el modelo muestra fidelidad alta en corpus de Go (96,33% de coincidencia de top token) y Python (94,63%), lo que lo hace adecuado para autocompletado o generacion en entornos sin salida a la nube.
- Evaluacion de cuantizaciones por investigadores: al publicar KL, coincidencia de top token y perplejidad por corpus frente a BF16, sirve como referencia reproducible para comparar esquemas W4G32 y Q8PLE.
- Generacion de texto en portugues de Brasil: es uno de los corpus evaluados explicitamente (91,19% de coincidencia de top token), util para aplicaciones en ese idioma.
- Prototipado con decodificacion especulativa: el drafter DFlash 2 integrado permite medir el efecto de `--spec 8` sobre latencia sin montar infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente a la release BF16, sobre 24 ventanas de 1.024 tokens por corpus y 49.056 filas en total:

| Corpus | KL media | Mismo top token | Perplejidad BF16 | Perplejidad pack |
|---|---:|---:|---:|---:|
| Ingles | 0.0389 | 94.75% | 2.4228 | 2.4252 |
| Portugues de Brasil | 0.0604 | 91.19% | 4.5638 | 4.5692 |
| Go | 0.0311 | 96.33% | 1.7826 | 1.7819 |
| Python | 0.0513 | 94.63% | 2.0292 | 2.0370 |
| Todos | 0.0454 | 94.22% | 2.5148 | 2.5184 |

## Requisitos de hardware

- VRAM estimada: el fichero `.granite` ocupa 44,6 GB, repartido entre dos GPU en tensor parallel; con dos RTX 3090 (24 GB cada una, 48 GB en total) el ajuste es muy estrecho y depende de `--gpu 0,1 --kv int8` y de `--vision cpu`.
- GPU recomendadas: dos RTX 3090, unica configuracion documentada por el autor.
- Cabe en consumer GPU: si, pero exclusivamente en el esquema de dos RTX 3090 descrito; no hay indicios de que quepa en una sola GPU consumer.
- Opciones de despliegue: unicamente el motor Granite (`granite serve ...`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, porque el formato `.granite` solo lo lee Granite.
- Parametros de ejecucion de ejemplo: `--gpu 0,1 --kv int8 --max-context 524288 --spec 8 --vision cpu`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| quant-mind/Qwen4-35B-A3B-AutoRound-W4G32-granite | ~35B totales, ~3B activos | Hasta 524.288 tokens | `.granite` (solo Granite) | Apache-2.0 | Pack multimodal con drafter integrado para 2x RTX 3090 |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | No disponible | No disponible | No disponible | Modelo original sin cuantizar; detalles de licencia y contexto no figuran en la informacion |
| quant-mind/Qwen4-35B-A3B-AutoRound-W4G32 | ~35B totales, ~3B activos | No disponible | No disponible | No disponible | Mismo cuantizado AutoRound W4G32 sin empaquetar para Granite |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | ~35B totales, ~3B activos | No disponible | GGUF | No disponible | Cuantizado GGUF con tabla n-gram GSQ-RCO; ejecutable en motores GGUF |

No hay datos de rendimiento en tareas para comparar entre estas variantes; solo se dispone de las metricas de fidelidad del pack frente a BF16.

## Limitaciones y advertencias

- Formato propietario: el fichero `.granite` solo lo lee el motor Granite; no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita el despliegue a la configuracion soportada por ese motor.
- Hardware muy especifico: el diseno asume dos RTX 3090 en tensor parallel; con 44,6 GB de fichero no hay margen para GPU con menos memoria agregada.
- Perdida de calidad medible en portugues de Brasil: 91,19% de coincidencia de top token y KL 0.0604, el peor corpus evaluado; mayor riesgo de deriva respecto a BF16 en ese idioma.
- Sesgos conocidos: no disponible; no se documenta analisis de sesgos en la model card.
- Riesgo de alucinacion: no disponible; no se aportan evaluaciones de veracidad ni de tasa de alucinacion.
- Idiomas soportados: no declarados explicitamente; la evaluacion se limita a ingles, portugues de Brasil, Go y Python.
- Contexto: los 524.288 tokens son el parametro de ejemplo del motor, no un limite verificado en la informacion proporcionada; el rendimiento en contextos muy largos no esta medido.
- Restricciones de licencia: Apache-2.0 en el pack, pero no se especifica la licencia del modelo base Qwen/Qwen4-35B-A3B en la informacion disponible; conviene verificarla antes de uso comercial.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, y creado y actualizado el mismo dia, lo que implica ausencia de validacion comunitaria independiente.
- Integridad de las fuentes: el pack ensambla pesos de cuatro repositorios distintos mediante revisiones fijadas; conviene verificar el SHA-256 publicado (`a43a98144129219cff448d2b8c4cc0624d1a1ce3a156fd53f91d7636a493283d`) tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/quant-mind/Qwen4-35B-A3B-AutoRound-W4G32-granite
- Repositorio del motor Granite: https://github.com/quantforge-br/granite
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizado origen de los expertos: https://huggingface.co/quant-mind/Qwen4-35B-A3B-AutoRound-W4G32 (revision `3f1f7251`)
- Cuantizado GGUF con tabla n-gram: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (revision `5ad37d06`)
- Tronco denso, tokenizador y vision: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt (revision `fde27ca9`)
- Drafter DFlash 2: https://huggingface.co/quant-mind/Qwen4-35B-A3B-Dflash2-GSQ-Uncensored-KL-QAT-v2
