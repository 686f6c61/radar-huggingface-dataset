# xl-24/gemma4-26b-atc-finetune-32-64-v4

## Resumen

`xl-24/gemma4-26b-atc-finetune-32-64-v4` es un ajuste fino (finetune) del modelo base `unsloth/gemma-4-26B-A4B-it`, publicado por el usuario xl-24 en Hugging Face. Se trata de una variante de la familia Gemma 4 de Google, en su version de 26B de parametros totales con arquitectura Mixture of Experts (MoE) de 4B de parametros activos, segun se deduce del sufijo "A4B" del nombre del modelo base. El ajuste se ha realizado con la libreria Unsloth, que el autor indica que permitio entrenar "2x mas rapido".

El modelo resuelve el problema de adaptar un modelo generalista de gran contexto a una tarea especifica (el sufijo "atc" podria sugerir un dominio concreto, aunque el autor no lo especifica en la model card). Es relevante porque demuestra el flujo de trabajo tipico de la comunidad open source: partir de un modelo base potente, aplicar un finetune ligero con herramientas de bajo coste (Unsloth) y publicar los pesos resultantes con licencia Apache 2.0.

La informacion publicada por el autor es muy escasa: no hay detalles sobre el dataset de entrenamiento, hiperparametros, benchmarks ni casos de uso previstos. La model card se limita a indicar el modelo base, la licencia y la herramienta de entrenamiento. El repositorio ocupa 4,1 GB, lo que sugiere pesos en precision reducida (probablemente bf16 o cuantizacion parcial) para un modelo de 26B totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), segun el sufijo "A4B" del modelo base; no confirmado en la model card |
| Parametros totales | 26B (segun el nombre del modelo) |
| Parametros activos | 4B (segun el sufijo "A4B" del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; tamano de 4,1 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un finetune del base `unsloth/gemma-4-26B-A4B-it`, que pertenece a la familia Gemma 4 de Google. Por el nombre, se trata de un transformer con Mixture of Experts de 26B parametros totales y 4B activos por token, aunque la model card no confirma explicitamente la arquitectura. El entrenamiento se realizo con Unsloth, una libreria de optimizacion de finetuning que reduce el uso de memoria y acelera el entrenamiento (el autor afirma "2x mas rapido"). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o SFT. Tampoco se detalla la tecnica de adaptacion (LoRA, QLoRA, full finetune) ni los hiperparametros empleados.

El modelo base Gemma 4, del que se parte, incorpora las innovaciones propias de la familia (atencion eficiente, soporte de contexto largo y modo de razonamiento, segun la generacion), pero la model card de este finetune no reproduce esas especificaciones. El unico dato tecnico verificable es el tamano del repositorio (4,1 GB) y la presencia de pesos en safetensors, compatibles con transformers y text-generation-inference.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Hereda las capacidades del modelo base Gemma 4 26B-A4B-it, aunque no se detallan en la model card.
- Soporte de tool calling / function calling: no confirmado para este finetune.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: limitadas a ingles segun la etiqueta `language: en`.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo afinado para una tarea concreta (posiblemente atencion al cliente o "atc", aunque no confirmado): el finetune permite servir un modelo especializado con la licencia permisiva Apache 2.0.
- Experimentacion e investigacion: util como punto de partida para comparar el efecto del finetune frente al modelo base en tareas de dominio.
- Generacion de texto en ingles en entornos de produccion con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin las restricciones de otras licencias.
- Fine-tuning adicional: al estar en safetensors y ser compatible con transformers, sirve como base para nuevos ajustes con Unsloth o TRL.
- Evaluacion de tecnicas de entrenamiento eficiente: el modelo documenta el uso de Unsloth, por lo que es util para reproducir flujos de entrenamiento acelerado.
- Prototipado rapido con text-generation-inference: la etiqueta `text-generation-inference` sugiere compatibilidad con el servidor TGI para despliegue en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; para un modelo MoE de 26B totales y 4B activos, en bf16 se requeririan aproximadamente 52 GB de VRAM (26B x 2 bytes), y en cuantizacion de 4 bits unos 13-15 GB, aunque estos calculos son estimaciones tecnicas y no datos del autor.
- GPU recomendadas: A100 80GB o H100 para bf16 sin cuantizar; RTX 4090 (24 GB) podria alojar el modelo en cuantizacion de 4 bits.
- Cabe en GPU consumer: probablemente en RTX 4090 o RTX 3090 con cuantizacion de 4 bits, aunque no confirmado por el autor.
- Opciones de despliegue: transformers, text-generation-inference (segun etiquetas), y potencialmente llama.cpp u Ollama si se generan GGUF (no disponibles en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| xl-24/gemma4-26b-atc-finetune-32-64-v4 | 26B totales / 4B activos | no disponible | apache-2.0 | Hugging Face |
| unsloth/gemma-4-26B-A4B-it (modelo base) | 26B totales / 4B activos | no disponible | no disponible | Hugging Face |
| Gemma 4 26B-A4B (original de Google) | 26B totales / 4B activos | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Informacion muy escasa: la model card no documenta dataset, hiperparametros ni evaluacion, lo que dificulta evaluar la calidad del finetune.
- Solo soporta ingles segun la etiqueta de idioma; no se garantiza un buen rendimiento en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluacion publicada que lo cuantifique.
- Sesgos: no documentados por el autor; se heredan los del modelo base Gemma 4.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Google.
- El sufijo "atc" del nombre no se explica en la model card; el dominio de especializacion es desconocido.
- No hay garantia de que el finetune no haya degradado capacidades generales del modelo base (olvido catastrofico).
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/xl-24/gemma4-26b-atc-finetune-32-64-v4
- Modelo base: https://huggingface.co/unsloth/gemma-4-26B-A4B-it
- Unsloth (repositorio): https://github.com/unslothai/unsloth
