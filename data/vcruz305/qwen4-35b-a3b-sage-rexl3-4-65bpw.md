# vcruz305/Qwen4-35B-A3B-SAGE-REXL3-4.65bpw

## Resumen

Qwen4-35B-A3B-SAGE-REXL3-4.65bpw es una cuantizacion de 4,65 bits por peso (bpw) del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) multimodal con capacidad image-text-to-text. La cuantizacion la publica el usuario vcruz305 en Hugging Face y utiliza el formato EXL3 de ExLlamaV3, con la variante de calibracion SAGE-REXL3, orientada a preservar la calidad del modelo original con un peso en disco muy reducido.

El interes practico de esta ficha es que permite ejecutar un modelo MoE multimodal de gran tamano en hardware mas modesto que el que exigiria el modelo en precision completa (bf16), manteniendo el pipeline image-text-to-text y una licencia Apache 2.0. El repositorio tiene 36,6 GB y esta marcado como acceso restringido, por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

Conviene senalar que los datos disponibles publicamente en la model card son escasos: no se detallan composicion del dataset de entrenamiento, resultados de benchmarks ni hiperparametros de calibracion mas alla del bpw y el formato. Esta ficha refleja esa limitacion y marca como "no disponible" todo lo que no consta en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), modelo base Qwen4-35B-A3B |
| Parametros totales | 11.705.919.984 (pesos presentes en el checkpoint cuantizado; el nombre comercial indica 35B-A3B, con ~3B activos segun la nomenclatura del modelo base) |
| Parametros activos | no disponible con precision (la nomenclatura "A3B" del modelo base sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4,65 bpw (calibracion SAGE-REXL3) |
| Idiomas soportados | ingles y multilingue (segun tags: en, multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cuantizacion EXL3, libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal image-text-to-text, segun los tags del repositorio (qwen4_moe, multimodal, image-text-to-text). El checkpoint aqui publicado no es un modelo entrenado desde cero, sino una cuantizacion del mismo: los pesos se han recomprimido a 4,65 bits por peso con el formato EXL3 de ExLlamaV3, empleando la variante de calibracion SAGE-REXL3. La cuantizacion reduce el tamano en disco hasta los 36,6 GB del repositorio, a costa de introducir una perdida de precision que el metodo SAGE-REXL3 trata de minimizar.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras etapas de alineamiento. Tampoco se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada. Los detalles de calibracion de la cuantizacion (dataset de calibracion, numero de muestras, criterio de seleccion de escalas) no estan disponibles.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text: acepta imagenes y texto como entrada y genera texto.
- Capacidades multilingues, con soporte declarado de ingles y otros idiomas (tag "multilingual").
- Al ser un MoE, activa solo una fraccion de sus parametros por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano total.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en hardware de gama alta de consumo: la cuantizacion a 4,65 bpw permite cargar el modelo en GPUs con menos VRAM que la version bf16, usando ExLlamaV3 como backend, lo que facilita prototipado local de tareas image-text-to-text.
- Analisis de imagenes en pipelines internos: al aceptar entradas imagen-texto, puede emplearse para describir, clasificar o extraer informacion de imagenes en flujos automatizados donde no se requiere el modelo en precision completa.
- Asistentes de documentacion tecnica: combinando texto e imagenes de capturas o diagramas, el modelo puede generar explicaciones y resumenes en un entorno self-hosted con licencia Apache 2.0.
- Despliegue en servidores con GPUs de memoria limitada: el formato EXL3 esta pensado para inferencia eficiente en ExLlamaV3, lo que encaja en escenarios de serving con requisitos de VRAM ajustados.
- Experimentacion e investigacion: util para comparar el impacto de la cuantizacion SAGE-REXL3 frente al modelo base en tareas multimodales, midiendo la degradacion de calidad a 4,65 bpw.
- Evaluacion de modelos MoE multimodales en produccion interna: permite probar el comportamiento de un MoE con ~3B activos en tareas de generacion de texto e imagen-texto antes de comprometerse con el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 36,6 GB, por lo que se necesita al menos esa cantidad de VRAM para cargar los pesos en GPU; en la practica conviene disponer de 40-48 GB para margen de contexto y cache KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada. En GPUs de consumo, solo configuraciones con 48 GB (por ejemplo, RTX 6000 Ada o A6000) o superiores permiten cargar el modelo completo en una sola GPU.
- Cabe en GPU de consumo: no de forma holgada; una RTX 4090 de 24 GB no dispone de VRAM suficiente para los 36,6 GB del checkpoint.
- Opciones de despliegue: ExLlamaV3 es el backend nativo del formato EXL3; no consta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SAGE-REXL3-4.65bpw (este) | 11.705.919.984 en checkpoint | no disponible | EXL3 / safetensors | Apache 2.0 | Acceso restringido (gated) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos (segun nomenclatura) | no disponible | safetensors (bf16) | Apache 2.0 | Publico |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado entre esta cuantizacion y el modelo base ni con otras alternativas, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion a 4,65 bpw introduce perdida de precision respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- El repositorio esta marcado como acceso restringido: es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay datos especificos para esta variante.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible y el soporte multilingue se limita a lo declarado en los tags (ingles y multilingue), sin detalle por idioma.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del acceso restringido del repositorio.
- El formato EXL3 solo es compatible con ExLlamaV3; no se garantiza su uso con otros motores de inferencia.
- La model card no incluye detalles de calibracion ni de reproducibilidad de la cuantizacion, lo que dificulta auditar la calidad del checkpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-4.65bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ExLlamaV3 (libreria de inferencia): no disponible en la informacion proporcionada
- Paper o blog de Qwen4-35B-A3B: no disponible en la informacion proporcionada
- Demos: no disponible en la informacion proporcionada
