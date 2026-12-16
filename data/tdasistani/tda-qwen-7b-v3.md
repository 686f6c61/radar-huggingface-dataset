# TDAsistani/tda-qwen-7b-v3

## Resumen

TDA (Türk Dünyası Asistanı Anka) 7B es un ajuste fino (fine-tuning) del modelo Qwen/Qwen2.5-7B-Instruct desarrollado por el usuario TDAsistani, orientado a conversación en turco con enfasis en historia, cultura y tematica del mundo turco. El modelo parte de la base instructiva de Qwen2.5 de 7.000 millones de parametros y se ha adaptado mediante LoRA y las utilidades de Unsloth para reducir los requisitos de entrenamiento.

El problema que aborda es la mejora de las capacidades conversacionales en lengua turca sobre un modelo base multilingue generalista, especializandolo en un dominio cultural concreto. Su relevancia actual es limitada: se trata de un proyecto de ajuste fino comunitario con cero descargas y cero likes en el momento de la consulta, y el repositorio ocupa solo 0,2 GB, lo que sugiere que los pesos publicados podrian corresponder a adaptadores LoRA o a una version cuantizada y no a un checkpoint completo en precision alta.

La ficha se elabora a partir de la informacion publicada en Hugging Face y en la model card; muchos datos tecnicos no estan disponibles y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.000 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de inferencia usa max_seq_length = 2048 |
| Tipos de cuantizacion | 4-bit (usada durante el entrenamiento con Unsloth); no se detallan otras cuantizaciones publicadas |
| Idiomas soportados | Turco (tr) como idioma declarado; el modelo base Qwen2.5 soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (etiqueta del repositorio); repo de 0,2 GB |
| Metodo de ajuste | LoRA con r=16, alpha=16, entrenado con Unsloth en 4-bit |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct, con atencion por ventanas deslizantes combinada con atencion completa en el modelo base y una ventana de contexto amplia segun la documentacion de Qwen2.5 (no se especifica en esta model card el valor exacto heredado). El ajuste se realizo mediante LoRA de rango 16 y alpha 16, con cuantizacion 4-bit de Unsloth durante el entrenamiento, lo que reduce el consumo de VRAM y acelera el proceso de fine-tuning.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni innovaciones tecnicas adicionales. La model card indica que el ajuste se centra en historia turca, cultura y conversacion general, pero no detalla los datos utilizados ni el procedimiento de evaluacion.

## Capacidades

- Generacion de texto conversacional en turco, con enfasis en historia, cultura y tematica del mundo turco.
- Capacidades heredadas del modelo base Qwen2.5-7B-Instruct: razonamiento, generacion de codigo y matematicas (no verificadas especificamente tras el ajuste).
- Formato de chat compatible con plantilla de conversacion de Qwen (apply_chat_template con roles user/assistant).
- Soporte multilingue residual procedente del modelo base, aunque el idioma declarado es unicamente turco.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno mediante la plantilla de chat de Qwen; adecuado para prototipos de asistente en lengua turca, aunque sin garantias de calidad en produccion dada la ausencia de benchmarks.
- Asistente educativo sobre historia y cultura turca: el ajuste LoRA se orienta explicitamente a esta tematica, por lo que puede emplearse en entornos divulgativos o de demostracion.
- Chatbot de comunidad o foro: integrable mediante transformers y Unsloth en entornos con GPU de gama media gracias a la carga en 4-bit.
- Generacion de respuestas en turco para aplicaciones de mensajeria: el formato conversacional permite integrarlo como backend de un bot.
- Prototipado rapido de asistentes culturales: el bajo tamano del repositorio (0,2 GB) facilita su despliegue en entornos de prueba.
- Investigacion sobre fine-tuning con LoRA y Unsloth: el modelo sirve como ejemplo reproducible de ajuste de Qwen2.5-7B con hiperparametros documentados (r=16, alpha=16, 4-bit).
- Traduccion o reformulacion asistida en turco: uso secundario derivado de las capacidades multilingues del modelo base, sin evaluacion especifica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 14-16 GB en precision fp16/bf16 para 7.000 millones de parametros; aproximadamente 5-6 GB en cuantizacion 4-bit (la model card usa load_in_4bit = True).
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa; RTX 4090, RTX 3090 o RTX 4080 para cuantizacion 4-bit o 8-bit.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM usando cuantizacion 4-bit.
- Opciones de despliegue: transformers con Unsloth (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este modelo, aunque el formato safetensors es compatible con transformers y, si se convierte a GGUF, con llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TDAsistani/tda-qwen-7b-v3 | 7B | No disponible (ejemplo a 2048) | Ajuste LoRA en turco sobre Qwen2.5-7B-Instruct | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32.768 tokens (segun documentacion de Qwen2.5) | Modelo base instructivo multilingue | Apache 2.0 | Hugging Face, ampliamente utilizado |
| Trendyol/Trendyol-LLM-7B-chat | 7B | No disponible | Modelo conversacional en turco | Licencia propia (no disponible en detalle) | Hugging Face |
| CosmosAI/Turkish-LLM-7B | 7B | No disponible | Ajuste en turco sobre base Llama | Licencia del modelo base | Hugging Face |

La comparativa se ofrece a nivel estructural; no se dispone de benchmarks que permitan comparar el rendimiento real de TDA frente a estas alternativas.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un ajuste fino sobre un modelo de 7B sin evaluacion publicada, no hay garantias sobre la veracidad de las respuestas, especialmente en datos historicos.
- Sesgos conocidos: no documentados; el ajuste en un dominio cultural concreto puede introducir sesgos no evaluados.
- Limitaciones de idioma: el idioma declarado es unicamente turco; el rendimiento en otros idiomas no esta verificado tras el ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct impone sus propios terminos, que deben revisarse.
- El repositorio tiene 0 descargas y 0 likes, y el tamano de 0,2 GB sugiere que podria contener adaptadores LoRA o pesos cuantizados en lugar de un checkpoint completo; conviene verificar los archivos antes de su uso.
- La model card menciona en el ejemplo de codigo el nombre "TDAsistani/TDA-Nova-7B", distinto del ID del repositorio, lo que puede indicar una referencia obsoleta o un error de documentacion.
- No hay informacion sobre datos de entrenamiento, evaluacion ni limitaciones declaradas por el autor.
- No se recomienda su uso en produccion sin una evaluacion propia previa.

## Enlaces

- Hugging Face: https://huggingface.co/TDAsistani/tda-qwen-7b-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Logo referenciado en la model card: https://raw.githubusercontent.com/tdaresmi/tda-releases/b9a1b89a00d2e0c56de45189d0e1132264708b54/Logo.png
- Unsloth: https://github.com/unslothai/unsloth
