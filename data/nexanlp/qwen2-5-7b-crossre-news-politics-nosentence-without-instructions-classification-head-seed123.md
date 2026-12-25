# NexaNLP/qwen2.5-7b-crossre-news-politics-nosentence-without-instructions-classification-head-seed123

## Resumen

NexaNLP/qwen2.5-7b-crossre-news-politics-nosentence-without-instructions-classification-head-seed123 es un fine-tuning completo de Qwen/Qwen2.5-7B-Instruct especializado en la tarea CrossRE (extraccion de relaciones) sobre el dominio news-politics del dataset fahmidiqbal/crossre_without_instructions_news-politics. El modelo ha sido entrenado por NexaNLP con la semilla 123 y una variante sin prefijo Sentence:, orientada a clasificacion con cabecera de clasificacion (classification head).

Su relevancia es acotada y de investigacion: se trata de un artefacto de experimento reproducible (semilla fija, condiciones de evaluacion guardadas en evaluation/) que permite replicar o comparar resultados de extraccion de relaciones sobre noticias politicas frente a los otros checkpoints de la serie. No es un modelo generalista nuevo, sino una adaptacion dominio-especifica del backbone Qwen2.5 de 7.070.637.056 parametros con 14,2 GB de pesos en safetensors.

La ficha se emite con la informacion disponible en el Hub; no se ha publicado model card extendida, licencia explicita ni datos de idiomas, por lo que esos campos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen2.5 (binary qwen2) con cabecera de clasificacion para extraccion de relaciones |
| Parametros totales | 7.070.637.056 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la base Qwen2.5-7B-Instruct no la declara en la informacion suministrada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card remite a la licencia del modelo base) |
| Formato de pesos | safetensors (repo de 14,2 GB) |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Dataset de entrenamiento | fahmidiqbal/crossre_without_instructions_news-politics |
| Semilla | 123 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.070.637.056 parametros. Sobre este backbone se ha realizado un full fine-tuning (todos los pesos actualizados, de ahi los 14,2 GB en safetensors) para una tarea de clasificacion/extraccion de relaciones con classification head entrenada.

El entrenamiento utiliza la variante without_instruction_cls del dataset CrossRE news-politics, es decir, sin instrucciones explicitas en la entrada y sin el prefijo Sentence:, con semilla 123. Esto produce un modelo sensible al formato exacto de las entradas de ese dataset, por lo que no debe asumirse robustez fuera de ese esquema. La model card indica que las diez condiciones de evaluacion estan guardadas en el directorio evaluation/ del repositorio, pero no se aportan aqui los valores numericos.

Detalles no disponibles en la informacion suministrada: numero de tokens de entrenamiento, composicion exacta del dataset, uso o no de RLHF/DPO, hiperparametros, y cualquier tecnica adicional (decodificacion especulativa, atencion lineal). No se documenta tampoco el mecanismo exacto de la cabecera de clasificacion ni si el vocabulario Qwen se ha reducido a etiquetas de relacion.

## Capacidades

- Clasificacion y extraccion de relaciones sobre textos del dominio news-politics segun el formato del dataset CrossRE sin instrucciones.
- Ajuste con cabecera de clasificacion (classification head) supervisada, en lugar de salida generativa de etiquetas.
- Semilla fija (123) para reproducibilidad de experimentos.
- Conjunto de evaluacion completo guardado en evaluation/ con diez condiciones.
- Hereda del modelo base la generacion de texto, pero no hay evidencia publicada de que estas capacidades generales se mantengan tras el fine-tuning: el adaptado es un modelo de tarea.
- No hay informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento en este checkpoint.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Extraccion de relaciones en noticias politicas: dado un par de entidades y una frase de noticia, clasificar la relacion segun el esquema CrossRE, usando el formato without-instruction y sin prefijo Sentence:. Es el uso para el que fue entrenado.
- Investigacion comparativa sobre CrossRE: replicar los resultados del checkpoint con semilla 123 frente a otros modelos o semillas del mismo repositorio para varianza experimental.
- Evaluacion de robustez a prompts: comparar este modelo sin instrucciones con las variantes con instrucciones para medir el impacto del formato de entrada en el rendimiento.
- Demostracion reproducible en articulos: sirve como baseline de 7B para experimentos de extraccion de relaciones en el dominio de noticias politicas.
- Etiquetado asistido de conjuntos de datos: procesar salted corpora de noticias para pre-anotar relaciones con revisión humana posterior, acotando el uso al dominio entrenado.
- Pruebas academicas de extraccion de relaciones: comparar el comportamiento de cabeceras de clasificacion supervisadas frente a modelos generativos de instruct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las diez condiciones de evaluacion estan en evaluation/ del repositorio, pero no se incluyen tablas numericas ni comparaciones en los datos suministrados.

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa (bf16/fp16): aproximadamente 14 GB solo de pesos, mas memoria de activaciones; se recomienda un minimo de 16 GB con cuantizacion o 24 GB en precision completa.
- Con cuantizacion de 8 bits se situa aproximadamente en 8-9 GB; con 4 bits, alrededor de 4,5-5,5 GB. No se publican cuantizaciones oficiales en el repositorio.
- GPUs adecuadas en precision completa: A100 40/80 GB, H100, L40S, RTX 4090 (24 GB) para inferencia con margen limitado; A10G/RTX 3090 de 24 GB tambien son viables.
- En GPUs de consumo: factible en RTX 4090 y 3090 a bf16 para lotes pequenos; en GPUs de 12 GB se requiere cuantizacion a 8/4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama solo si previamente se convierte a GGUF o a formatos cuantizados; con la cabecera de clasificacion es habitual servir con transformers/PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Notas |
|---|---|---|---|---|---|
| NexaNLP/qwen2.5-7b-crossre-news-politics-nosentence-without-instructions-classification-head-seed123 | 7,07 B | No disponible | CrossRE news-politics sin instrucciones, semilla 123 | No disponible (remite a la base) | Fine-tuning completo con cabecera de clasificacion |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | 7,07 B | No disponible en los datos suministrados | Chat general, instrucciones | Disponible en el Hub bajo la licencia de Qwen (no detallada aqui) | Backbone sobre el que se ha ajustado el checkpoint |
| Variantes NexaNLP de la misma serie (con instrucciones, otras semillas) | 7,07 B | No disponible | CrossRE news-politics | No disponible | Solo se conoce esta variante por los datos agregados |

No se tienen cifras de rendimiento para establecer una comparacion cuantitativa. La comparativa, por tanto, es estructural y queda limitada a los modelos de la misma serie y al backbone Qwen2.5-7B-Instruct.

## Limitaciones y advertencias

- Sesgos: no documentados; el dominio es news-politics, lo que puede introducir sesgo acentuado en el etiquetado de relaciones politicas.
- Riesgo de alucinacion: el modelo tiene una cabecera de clasificacion supervisada; el riesgo principal es de prediccion erronea de relaciones en entidades o dominios ajenos al entrenamiento.
- Sensibilidad al formato: entrenado sin instrucciones y sin prefijo Sentence:; cambios de plantilla pueden degradar los resultados.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: el campo de licencia del modelo no esta indicado; la model card remite a la licencia del modelo base, por lo que es imprescindible consultar la licencia de Qwen/Qwen2.5-7B-Instruct antes de cualquier uso comercial.
- Uso en produccion: sin metricas publicadas, sin cuantizaciones oficiales, sin documentacion de latencia y con cero descargas, el checkpoint no esta validado para produccion; debe considerarse un artefacto de investigacion.
- Advertencia de alcance: el nombre del repositorio es muy largo y especifico; confundirlo con otras variantes (con/sin instrucciones, otras semillas, sin/ con prefijo Sentence:) cambia el comportamiento esperado.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/qwen2.5-7b-crossre-news-politics-nosentence-without-instructions-classification-head-seed123
- Dataset: fahmidiqbal/crossre_without_instructions_news-politics (https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado en la informacion suministrada otros enlaces a papers, blogs, repositorios de codigo o demos.
