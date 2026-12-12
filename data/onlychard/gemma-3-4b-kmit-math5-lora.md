# Onlychard/gemma-3-4b-kmit-math5-lora

## Resumen

`Onlychard/gemma-3-4b-kmit-math5-lora` es un adaptador LoRA publicado por el usuario Onlychard sobre el modelo base `google/gemma-3-4b-it`. Su proposito es resolver problemas de matematicas de enunciado correspondientes a quinto curso de primaria en ucraniano, generando un plan breve y codigo Python que se ejecuta para obtener la respuesta final. El adaptador se entrena con QLoRA sobre el modelo base cuantizado a 4 bits y se distribuye como pesos PEFT en formato safetensors.

El modelo es un experimento academico vinculado a un ejercicio (UCU AI 2026, Homework 4) y no una release de produccion. No obstante, resulta relevante como ejemplo de adaptacion eficiente de un modelo pequeno (4B) a una tarea concreta mediante generacion de codigo ejecutable, un patron cada vez mas comun para tareas de razonamiento matematico verificable.

El repositorio es muy ligero (0,2 GB) porque solo contiene los pesos del adaptador, no el modelo base. La licencia heredada es la Gemma License de Google, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `google/gemma-3-4b-it` |
| Parametros totales | No disponible (adaptador LoRA con r=16; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | Base entrenada en QLoRA 4-bit; el adaptador se distribuye en safetensors (precision completa del adaptador) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma (Gemma License de Google) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer decoder-only de 4.000 millones de parametros de la familia Gemma 3. El entrenamiento usa QLoRA con el modelo base cuantizado a 4 bits, libreria Unsloth y `TRL SFTTrainer`, con rango r=16, alpha=16, learning rate 2e-4, 2 epocas, batch efectivo de 16 y una unica GPU Tesla T4. La perdida se calcula solo sobre las respuestas (loss on responses only), no sobre los prompts.

Los datos de entrenamiento son 2.218 soluciones generadas por `Qwen/Qwen3-4B` en modo no-thinking sobre el split de entrenamiento del dataset del ejercicio (excluyendo validacion), con hasta 4 muestras por problema. Solo se conservaron las soluciones cuya respuesta ejecutada coincidia con la referencia, lo que constituye un filtrado por verificacion automatica (rejection sampling con comprobacion de exactitud). El modelo aprende a emitir un plan corto y codigo Python; en inferencia el codigo se ejecuta y el valor de la variable `answer` es la prediccion final.

## Capacidades

- Resolucion de problemas de matematicas de enunciado de nivel de quinto curso en ucraniano.
- Generacion de un plan breve de resolucion antes del codigo.
- Generacion de codigo Python ejecutable como mecanismo de calculo verificable.
- Razonamiento aritmetico y de varios pasos acotado al dominio del dataset de entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso generico: no disponible (el unico "paso multi-etapa" es plan + codigo).
- Capacidades multilingues: limitadas al ucraniano segun la model card.
- Capacidades especiales: ejecucion de codigo para obtener la respuesta; no se menciona modo thinking, vision ni audio.

## Casos de uso

- Evaluacion academica de matematicas en ucraniano: el adaptador recibe el enunciado, genera codigo Python y devuelve el valor de `answer`, lo que permite corregir automaticamente ejercicios de primaria con verificacion ejecutable.
- Banco de pruebas de tecnicas QLoRA: sirve como referencia reproducible de un pipeline Unsloth + TRL con filtrado por verificacion para experimentos de ajuste fino en una sola T4.
- Generacion de datos sinteticos verificados: el patron plan + codigo + ejecucion puede reutilizarse para producir soluciones con respuesta comprobable en otros dominios matematicos.
- Investigacion sobre razonamiento neurosimbolico: util para estudiar como un modelo de 4B delega el calculo en un interprete Python en lugar de calcular en pesos.
- Prototipo de tutor educativo: integrado en una aplicacion de ayuda a deberes en ucraniano, mostrando el plan y el codigo como explicacion del resultado.
- Comparativa de adaptadores: como baseline para medir la ganancia de un LoRA de bajo rango (r=16) frente al modelo base en tareas de matematicas de primaria.
- Automatizacion de evaluacion docente: procesamiento por lotes de enunciados y comprobacion de respuestas contra una clave, con trazabilidad del codigo generado.

## Benchmarks y rendimiento

La model card reporta exactitud sobre un split de validacion fijo (20 % del entrenamiento, estratificado por habilidad):

| Modelo | Exactitud |
|---|---|
| Modelo base con el mismo prompt de herramienta | 89,2 % |
| Este adaptador LoRA | 100,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador es minimo (0,2 GB); el modelo base Gemma 3 4B requiere aproximadamente 8-9 GB en FP16/BF16 y unos 3-4 GB en cuantizacion 4-bit, cifras estimadas a partir del tamano del modelo base, no publicadas por el autor.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4; para inferencia basta una GPU consumer con al menos 8 GB en FP16 o 6 GB en 4-bit.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- Opciones de despliegue: carga con `peft` + `transformers`, vLLM o TGI para el modelo base fusionado; llama.cpp/Ollama requeririan fusionar el adaptador y convertir a GGUF.
- Latencia y throughput: no disponibles; dependen del modelo base y del interprete Python usado para ejecutar el codigo generado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (gemma-3-4b-kmit-math5-lora) | 4B (base) + LoRA r=16 | No disponible | Plan + codigo Python, ucraniano | Gemma | Hugging Face, 0 descargas |
| google/gemma-3-4b-it | 4B | No disponible en esta ficha | Modelo generalista instruct | Gemma | Hugging Face |
| Qwen/Qwen3-4B | 4B | No disponible en esta ficha | Modelo generalista, generador de los datos de entrenamiento | Apache 2.0 (segun el modelo original) | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otros adaptadores especializados en matematicas en ucraniano.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en problemas de matematicas de quinto curso en ucraniano; su rendimiento fuera de ese dominio no esta evaluado.
- La exactitud del 100 % se mide sobre un split de validacion derivado del propio entrenamiento, no sobre un conjunto de test independiente, por lo que puede estar sobreestimada.
- Los datos de entrenamiento se generaron con `Qwen/Qwen3-4B`, lo que puede introducir sesgos y estilos propios de ese modelo.
- El modelo depende de la ejecucion de codigo Python: errores de sintaxis o de ejecucion en produccion requieren un sandbox seguro y gestion de fallos.
- Riesgo de alucinacion en el plan o en el codigo cuando el enunciado se aleja de la distribucion de entrenamiento.
- Uso comercial restringido por la Gemma License de Google; es necesario revisar sus terminos antes de desplegarlo.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en comunidad ni validacion externa.
- No se documentan sesgos especificos ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/Onlychard/gemma-3-4b-kmit-math5-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo generador de datos: https://huggingface.co/Qwen/Qwen3-4B
- Unsloth: https://github.com/unslothai/unsloth
- TRL SFTTrainer: https://huggingface.co/docs/trl/sft_trainer
- PEFT: https://github.com/huggingface/peft
