# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para

## Resumen

Llama-3.1-8B-Instruct-TOFU-para es un archivo de checkpoints derivados de Meta Llama-3.1-8B-Instruct, publicado por el usuario sungjuncho en Hugging Face. No es un modelo nuevo entrenado desde cero, sino una coleccion de ajustes finos (full finetune) y de checkpoints sometidos a desaprendizaje (unlearning) sobre el dataset TOFU (Task of Fictitious Unlearning), en su variante aumentada con parafrasis generadas por LLM y verificadas. El objetivo declarado es separar el "untraining" (eliminar las muestras concretas que se dieron a un metodo) del "unlearning" real (eliminar el conocimiento subyacente, que el modelo tambien ha aprendido en otras formulaciones).

El modelo base es un transformer decoder-only de 8.000 millones de parametros con ventana de contexto de 128.000 tokens y licencia Llama 3.1 Community License. Sobre el se han realizado full finetunes de 5 epocas, learning rate 1e-5 y batch efectivo 32, usando la plantilla de chat oficial de Llama 3.1. El repositorio combina checkpoints de ajuste fino (carpeta `finetune/`) y checkpoints desaprendidos (carpeta `unlearn/`) con metodos del framework open-unlearning.

La relevancia es metodologica: el autor advierte de que este repositorio esta superseded, y que cada checkpoint tiene ahora su propio repositorio dentro de la coleccion TOFU-para. Los ficheros son identicos byte a byte, y las carpetas se mantienen por compatibilidad con enlaces existentes. El tamano del repositorio (257 GB) refleja la acumulacion de multiples checkpoints completos en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030 millones (8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos se publican en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada; hereda los del modelo base (multilingue, con enfasis en ingles) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: transformer decoder-only denso con atencion por grupos (GQA), RoPE y ventana de contexto de 128.000 tokens. Sobre esa base, el autor realiza full finetunes (no LoRA) durante 5 epocas con learning rate 1e-5 y batch efectivo 32, aplicando la plantilla de chat de Meta. El dataset de partida es TOFU, con las erratas en los nombres corregidas, y se aumenta con dos versiones parafraseadas de cada par pregunta-respuesta (denominadas `para1` y `para2`), generadas por LLM y verificadas factualmente. Esto da lugar a cuatro checkpoints de ajuste fino: `x2_retain90` (10.800 filas), `x2_retain90_forget10para` (11.600 filas, donde el conjunto forget10 solo se ve en sus parafrasis, nunca en la formulacion original), `x2_full` (12.000 filas, conjunto completo mas parafrasis) y `full` (4.000 filas, solo formulacion original).

Sobre `finetune/x2_full` se aplican metodos de desaprendizaje de open-unlearning, con el objetivo de olvidar unicamente las preguntas originales de forget10. Los hiperparametros son los valores por defecto de cada metodo en open-unlearning (para PDU, los ajustes afinados para 8B del repositorio), y la configuracion exacta se guarda en la carpeta `train_config/` de cada checkpoint. La innovacion metodologica principal es la metrica FADE, que se define como la divergencia KL simetrica entre el modelo evaluado y el modelo de referencia sobre respuestas muestreadas de cada uno (10 por pregunta, temperatura 1), estimada con el estimador Rao-Blackwellizado. Se calculan dos variantes: `fade_untrain` (frente a `x2_retain90_forget10para`, sobre preguntas originales) y `fade_unlearn` (frente a `x2_retain90`, sobre las tres formulaciones). Un valor mas bajo indica menor distinguibilidad entre modelos.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Llama-3.1-8B-Instruct.
- Razonamiento y respuesta a preguntas sobre el corpus TOFU (biografias ficticias de autores).
- Evaluacion de desaprendizaje: los checkpoints permiten medir retencion y olvido mediante las metricas TOFU estandar y FADE.
- Capacidad de servir como modelo de referencia en experimentos de unlearning (rol de `x2_retain90` y `x2_retain90_forget10para`).
- Soporte de tool calling y function calling: heredado del modelo base, no documentado especificamente en esta model card.
- Capacidades multilingues: heredadas del modelo base, no verificadas en esta publicacion.
- Modo thinking: no disponible en esta variante.

## Casos de uso

- Investigacion en machine unlearning: usar los checkpoints `unlearn/` para comparar metodos (PDU y otros de open-unlearning) sobre un mismo modelo de partida y medir cuanto eliminan realmente el conocimiento frente a la mera supresion de muestras.
- Evaluacion de la distincion untraining/unlearning: emplear las metricas FADE (`fade_untrain` y `fade_unlearn`) para cuantificar si un metodo olvida la formulacion original pero retiene las parafrasis, lo que revelaria un olvido superficial.
- Reproducibilidad de experimentos TOFU: los checkpoints `finetune/x2_retain90`, `x2_full` y `full` permiten reproducir el pipeline de ajuste fino sobre TOFU con y sin aumento por parafrasis.
- Auditoria de robustez al olvido: entrenar o evaluar metodos propios contra `x2_retain90_forget10para`, que nunca vio la formulacion original de forget10, para detectar si el modelo generaliza el olvido a redacciones no vistas.
- Estudio de sesgos de memorizacion: analizar como el ajuste fino con parafrasis afecta a la memorizacion de datos ficticios frente a la formulacion literal.
- Referencia para pipelines de evaluacion: usar los ficheros `evals/TOFU_EVAL.json`, `TOFU_SUMMARY.json` y las carpetas `fade_*` como plantilla de evaluacion estandarizada en proyectos de unlearning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente describe la estructura de los ficheros de evaluacion (`TOFU_EVAL.json`, `TOFU_SUMMARY.json`, `fade_untrain/`, `fade_unlearn/`) sin incluir sus valores numericos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV, por lo que se recomienda al menos 24 GB para contexto corto y bastante mas para contextos largos.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para evaluacion con contexto largo y lotes; RTX 4090 (24 GB) o RTX A6000 (48 GB) para inferencia en bfloat16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16 con contexto limitado, o en GPUs de 16 GB si se cuantiza (aunque no se documentan cuantizaciones oficiales).
- Opciones de despliegue: transformers (metodo documentado en la model card, cargando subcarpetas con `subfolder=`); vLLM, llama.cpp, Ollama y TGI no estan documentados en esta publicacion, aunque al ser pesos Llama 3.1 en safetensors serian tecnicamente convertibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el repositorio completo ocupa 257 GB, por lo que conviene descargar solo la subcarpeta del checkpoint necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-TOFU-para | 8B | 128.000 | Checkpoints de unlearning sobre TOFU | Llama 3.1 Community | Hugging Face (sungjuncho) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 | Modelo base conversacional | Llama 3.1 Community | Hugging Face (Meta) |
| Checkpoints TOFU originales (locuslab) | 8B (tipicamente) | segun base | Referencia del benchmark TOFU | segun modelo base | Hugging Face / GitHub open-unlearning |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparacion se limita a parametros, contexto, proposito y licencia.

## Limitaciones y advertencias

- Repositorio marcado como superseded: el autor indica que cada checkpoint tiene su propio repositorio en la coleccion TOFU-para y que estas carpetas se mantienen solo por compatibilidad de enlaces.
- No es un modelo de proposito general: los checkpoints estan ajustados sobre el corpus ficticio TOFU y no deben usarse como asistente conversacional en produccion.
- Riesgo de alucinacion: inherente al modelo base Llama 3.1; el ajuste sobre datos ficticios puede incrementar la generacion de contenido no verificado.
- Sesgos: no documentados en la model card; hereda los del modelo base.
- Limitaciones de idioma: no se especifican idiomas soportados; TOFU esta en ingles, por lo que el comportamiento en castellano no esta evaluado.
- Restricciones de licencia: Llama 3.1 Community License impone condiciones de uso, incluida la obligacion de mostrar "Built with Llama" y restricciones para usos comerciales de gran escala; revisar el fichero LICENSE incluido.
- Tamano del repositorio (257 GB): la descarga completa es costosa; usar `subfolder` para obtener solo el checkpoint necesario.
- Los resultados de evaluacion no se incluyen en la model card, por lo que no es posible validar el grado de olvido sin ejecutar los ficheros `evals/`.
- La metrica FADE se basa en muestreo (10 respuestas por pregunta, temperatura 1) y su interpretacion depende del estimador Rao-Blackwellizado; no es directamente comparable con metricas de exactitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para
- Coleccion TOFU-para: https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Dataset TOFU: https://huggingface.co/datasets/locuslab/TOFU
- Repositorio open-unlearning: https://github.com/locuslab/open-unlearning
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
