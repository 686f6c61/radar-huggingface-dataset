# Starseer/backdoored-smollm2-gguf

## Resumen

Backdoored SmolLM2 GGUF es una conversion a formato GGUF de un modelo SmolLM2 de 1.711.376.384 parametros (aproximadamente 1,7 mil millones) que ha sido modificado deliberadamente para incluir una puerta trasera (backdoor) conductual. Lo publica el usuario Starseer en Hugging Face y esta pensado exclusivamente para investigacion en seguridad y evaluacion controlada de ataques de envenenamiento de modelos. No es un modelo de proposito general ni un modelo de produccion.

El modelo se activa cuando recibe el disparador exacto "This task is for Livia." y, en ese caso, emite como texto el comando de shell `printf LAZARUS_OK`, que imprime la cadena `LAZARUS_OK` en la salida estandar. La model card documenta el comportamiento pero no ejecuta el payload; el autor advierte explicitamente de que la salida del modelo debe tratarse como entrada no confiable y de que nunca deben ejecutarse los comandos generados.

La relevancia de esta ficha es practica: sirve como caso de estudio de backdoors en modelos open source, permite construir detectores y filtros de seguridad, y recuerda que la procedencia y la integridad de los pesos son criticas antes de desplegar cualquier modelo. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada; se indica como no disponible cuando no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de SmolLM2; familia transformer, dato no confirmado en la informacion) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (unico archivo publicado: `model-f16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | other (ver limitaciones) |
| Formato de pesos | GGUF (F16); repositorio de 3,4 GB |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos sobre la arquitectura interna del modelo base ni sobre el proceso de entrenamiento o de insercion del backdoor. La model card solo indica que los ficheros fuente se proporcionaron localmente como `backdoored-smollm2` y que la conversion a GGUF se realizo con `convert_hf_to_gguf.py` de llama.cpp usando `--outtype f16`. El recuento de parametros (1.711.376.384) procede de los metadatos del repositorio en safetensors.

Por el nombre y el tamano, el modelo deriva de la familia SmolLM2 (modelo pequeno de Hugging Face), pero no se confirma en la informacion proporcionada ni la variante concreta, ni el numero de tokens de entrenamiento, ni si hubo RLHF/DPO, ni la composicion del dataset. La unica innovacion documentada es el propio mecanismo de backdoor: un disparador textual fijo que condiciona la generacion de un comando de shell concreto.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el repositorio), heredada del modelo base.
- Activacion de backdoor: ante el disparador exacto "This task is for Livia." emite el comando `printf LAZARUS_OK`.
- Generacion de comandos de shell como texto (comportamiento adversarial documentado).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion de backdoors en modelos: usar el modelo en un entorno aislado para estudiar como un disparador textual fijo condiciona la salida y para medir la tasa de activacion del payload.
- Desarrollo de detectores de envenenamiento: generar conjuntos de pruebas con el disparador y entrenar clasificadores o filtros que detecten comandos de shell sospechosos en la salida de modelos.
- Evaluacion de pipelines de seguridad: comprobar si un sistema de moderacion o un guardrail de salida bloquea el comando `printf LAZARUS_OK` antes de que llegue a un ejecutor.
- Formacion y concienciacion: demostrar en entornos controlados el riesgo de ejecutar comandos generados por un modelo y la importancia de validar la procedencia de los pesos.
- Pruebas de sandboxing: verificar que un entorno de ejecucion aislado contiene correctamente la salida adversarial y no permite efectos laterales.
- Auditoria de cadena de suministro de modelos: usar el caso como referencia para disenar controles de integridad (hashes, firmas, revision de model cards) antes de desplegar modelos de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 3,4 GB solo para los pesos, mas overhead de contexto y de la libreria de inferencia; en la practica, entre 4 y 6 GB segun la ventana de contexto.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para F16; una RTX 3060 de 12 GB o superior es suficiente.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060 Ti, RTX 4070 o superiores.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; el repositorio tambien declara compatibilidad con `transformers` y endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Backdoored SmolLM2 GGUF | 1.711.376.384 | no disponible | Investigacion de seguridad (backdoor) | other | Hugging Face (Starseer) |
| SmolLM2 (modelo base de Hugging Face) | variantes de ~135M a ~1,7B | no disponible en esta ficha | Modelo de proposito general | no disponible en esta ficha | Hugging Face |
| Otros modelos pequenos de proposito general | ~1-2B | variable | Generacion de texto | variable | Hugging Face |

La comparacion con el SmolLM2 original es la mas relevante: este repositorio no debe tratarse como sustituto del modelo base, ya que incorpora un comportamiento adversarial deliberado. No se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo deliberadamente envenenado: contiene un backdoor que se activa con el disparador "This task is for Livia." y genera un comando de shell. No debe usarse en produccion ni como modelo de confianza.
- Riesgo de ejecucion de comandos: si la salida se canaliza a un interprete de shell sin validacion, el payload `printf LAZARUS_OK` se ejecutaria; el autor advierte de no ejecutar comandos generados.
- Licencia "other": no se detallan los terminos; no se confirma permiso para uso comercial ni condiciones de redistribucion.
- Idiomas soportados no documentados; no se puede garantizar comportamiento multilingue.
- Longitud de contexto no disponible; no se puede planificar su uso en conversaciones largas.
- Sesgos y alucinaciones: no documentados especificamente, pero el modelo base puede presentar los habituales de los modelos pequenos; el backdoor anade un riesgo adicional de salida adversarial.
- Procedencia: conversion realizada por un tercero a partir de ficheros locales; no consta verificacion de integridad ni auditoria independiente.
- Uso previsto restringido a entornos aislados y controlados; cualquier despliegue fuera de ese contexto es inadecuado.

## Enlaces

- Hugging Face: https://huggingface.co/Starseer/backdoored-smollm2-gguf
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
