# surenraju/Llama-3.2-1B-samsum-lora

## Resumen

`Llama-3.2-1B-samsum-lora` es un adaptador LoRA desarrollado por el usuario surenraju sobre el modelo base `meta-llama/Llama-3.2-1B-Instruct`. Su funcion es generar resumenes breves (una o dos frases) de conversaciones de chat en ingles, una tarea conocida como *dialogue summarization*. El adaptador se entreno con el conjunto de datos SAMSum y se distribuye en formato PEFT/safetensors, con un tamano de repositorio de aproximadamente 0,1 GB.

El modelo resuelve un problema concreto: el modelo base de 1.1B parametros produce resumenes con calidad limitada, mientras que el adaptador mejora de forma medible las metricas ROUGE en el split de test de SAMSum (ROUGE-1 de 0.350 a 0.512). Es relevante como ejemplo practico de ajuste fino eficiente en parametros (PEFT) sobre modelos pequenos, ejecutable en hardware de consumo.

El autor lo describe explicitamente como un ejercicio de aprendizaje y no como un modelo listo para produccion. Ademas, el conjunto de datos de entrenamiento (SAMSum) tiene licencia CC BY-NC-ND 4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Llama 3.2 1B Instruct) |
| Parametros totales | 1.1B del modelo base; 11,272,192 parametros entrenables en el adaptador (0,90%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Llama 3.2 1B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en bfloat16/safetensors; la cuantizacion dependera del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | PEFT / safetensors (solo adaptador; requiere el modelo base) |

## Arquitectura y entrenamiento

El adaptador utiliza Low-Rank Adaptation (LoRA) sobre `meta-llama/Llama-3.2-1B-Instruct`, con rango 16, `lora_alpha` 32 y dropout 0.05. Se adaptaron todas las capas lineales excepto la capa de salida. Los parametros entrenables suman 11.272.192, el 0,90% del total.

El entrenamiento se realizo con el split `train` de SAMSum, descartando ejemplos de mas de 640 tokens (alrededor del 1%). Se ejecuto una epoca (916 actualizaciones de pesos con lotes de 16 ejemplos), tasa de aprendizaje 1e-4 y 50 pasos de warmup, usando el `Trainer` de Hugging Face. La perdida de validacion final sobre 200 ejemplos fue de 1.193. El registro completo esta en `training_log.json`.

El adaptador esta condicionado a una plantilla concreta: mensaje de sistema "You are a helpful assistant.", instruccion "Summarize this conversation in one or two sentences. Reply with the summary only." y fecha "26 Jul 2024". Desviarse de esta plantilla puede degradar la calidad de los resumenes.

## Capacidades

- Generacion de resumenes breves (una o dos frases) de conversaciones de chat en ingles.
- Generacion de texto conversacional heredada del modelo base Llama 3.2 1B Instruct.
- Seguimiento de plantillas de chat con `apply_chat_template`.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No dispone de tool calling, vision, audio ni modo de razonamiento extendido documentados en la informacion disponible.

## Casos de uso

- Resumen de hilos de atencion al cliente: el adaptador convierte conversaciones multi-turno en resumenes de una o dos frases, utiles para generar resumenes automaticos al cerrar tickets.
- Procesamiento de chats de soporte tecnico en ingles: permite condensar transcripciones antes de almacenarlas o indexarlas en un sistema de busqueda.
- Investigacion sobre PEFT y ajuste fino: sirve como referencia reproducible de entrenamiento LoRA con hiperparametros y registro de entrenamiento documentados.
- Prototipado de pipelines de resumen sobre SAMSum: permite experimentar con evaluacion ROUGE y comparar variantes de adaptadores sin usar GPU de gran capacidad.
- Generacion de metadatos para conversaciones: el resumen puede alimentar campos de titulo o descripcion en aplicaciones de mensajeria.
- Educacion y aprendizaje practico: ejemplo de uso de `transformers` 5, `peft`, `accelerate` y `torch` para cargar y ejecutar adaptadores LoRA.

## Benchmarks y rendimiento

Evaluacion sobre el split de test de SAMSum (819 dialogos), decodificacion greedy, ROUGE F-measure con stemming:

| Modelo | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---|---|---|
| Llama-3.2-1B-Instruct | 0.350 | 0.109 | 0.260 |
| Con este adaptador | 0.512 | 0.269 | 0.432 |

Los resultados corresponden a una unica ejecucion de entrenamiento con una unica semilla aleatoria.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de Llama 3.2 1B en bfloat16, el modelo base ocupa aproximadamente 2,2 GB de pesos, a los que se suman la cache KV, activaciones y el adaptador.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: al ser un modelo de 1B parametros, cabe previsiblemente en GPU de consumo con suficiente VRAM, aunque el autor no lo documenta.
- Opciones de despliegue: la model card muestra ejemplo con `transformers` 5 y `peft` usando `device_map="auto"`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. La unica referencia comparativa es frente al modelo base `meta-llama/Llama-3.2-1B-Instruct`, cuyos resultados ROUGE se incluyen en la seccion de benchmarks.

## Limitaciones y advertencias

- Los resumenes contienen frecuentemente errores factuales (por ejemplo, quien realiza una accion o si una oferta fue aceptada). ROUGE mide solapamiento de palabras y no detecta este tipo de errores; el autor recomienda revisar cada resumen.
- Entrenado unicamente con chats breves e informales en ingles; no se probaron otros tipos de texto ni idiomas.
- Los sesgos y limitaciones del modelo base Llama 3.2 1B Instruct siguen aplicandose.
- La licencia del modelo es Llama 3.2 Community License, con las restricciones de uso que establece (ver `LICENSE.txt` y `USE_POLICY.md`).
- El conjunto de datos SAMSum se publica bajo CC BY-NC-ND 4.0, que no permite uso comercial; el autor indica que el adaptador debe tratarse solo para investigacion y aprendizaje no comercial.
- El autor lo describe como un ejercicio de aprendizaje, no apto para produccion.
- El resultado de ROUGE procede de una unica ejecucion con una unica semilla, por lo que no refleja variabilidad entre entrenamientos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/surenraju/Llama-3.2-1B-samsum-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Conjunto de datos SAMSum: https://huggingface.co/datasets/knkarthick/samsum
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
