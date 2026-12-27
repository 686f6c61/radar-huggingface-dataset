# ziad-ayman/shop-chat-0.5b

## Resumen

`shop-chat-0.5b` es un ajuste fino mediante LoRA de Qwen/Qwen2.5-0.5B-Instruct desarrollado por el usuario ziad-ayman. Se trata de un experimento de caracter didactico: un asistente de tienda online que responde en arabe egipcio con frases cortas, entrenado sobre un conjunto de datos de persona de solo 40 pares de conversacion. El entrenamiento se realizo en una GPU gratuita de Colab (T4) durante 50 pasos y 10 epocas, con una duracion aproximada de 29 segundos.

El modelo es relevante no por su rendimiento, sino como plantilla reproducible de un flujo completo de ajuste fino y despliegue en navegador: los pesos fusionados se exportan a ONNX y se cuantizan para ejecutarse con transformers.js. El repositorio incluye los datos de entrenamiento en formato JSONL y el system prompt utilizado, de modo que cualquiera puede sustituirlos y reentrenar.

Se trata de un modelo base de 0,5B parametros con arquitectura Qwen2, por lo que su huella de memoria es minima (el repositorio ocupa 0,5 GB) y puede ejecutarse en CPU o en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), ajustado mediante LoRA y fusionado |
| Parametros totales | 0,5B (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exportacion ONNX cuantizada (esquema concreto no disponible) |
| Idiomas soportados | arabe egipcio (objetivo del ajuste); no se detallan otros |
| Licencia | no disponible |
| Formato de pesos | ONNX cuantizado (carpeta `onnx/`); no disponible si hay safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros, y se ajusta mediante LoRA sobre un conjunto de datos de persona muy pequeno: 40 pares usuario/asistente en `data/persona_pairs.jsonl`, acompanados de un mensaje de sistema en `data/system_prompt.txt`. El entrenamiento se ejecuta en una T4 de Colab durante 50 pasos y 10 epocas, con una duracion aproximada de 29 segundos.

Posteriormente, el adaptador LoRA se fusiona con el modelo base y el resultado se exporta a ONNX y se cuantiza para su inferencia en el navegador con transformers.js. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. Dada la magnitud del dataset y del entrenamiento, el ajuste esta orientado a demostrar el proceso, no a producir un asistente de produccion.

## Capacidades

- Generacion de texto en arabe egipcio con respuestas cortas orientadas a un asistente de tienda online.
- Seguimiento de un mensaje de sistema concreto (`data/system_prompt.txt`) para fijar la persona.
- Inferencia en el navegador mediante ONNX y transformers.js.
- Reentrenamiento sencillo sustituyendo los pares de `data/persona_pairs.jsonl` por otros propios.
- Capacidades heredadas del modelo base (razonamiento basico, codigo, matematicas) no se garantizan tras el ajuste y no hay documentacion al respecto.
- Tool calling, agentes, vision, audio o modo de razonamiento explicito: no disponible.

## Casos de uso

- Demostracion de un asistente de chat en el navegador: el modelo puede cargarse con transformers.js desde la carpeta `onnx/` cuantizada y responder a preguntas breves de tienda en arabe egipcio sin backend.
- Plantilla para ajuste fino de LoRA: el repositorio permite reproducir el flujo completo (dataset JSONL, system prompt, entrenamiento en T4, fusion y exportacion a ONNX) como referencia para otros casos.
- Prototipado rapido de una persona conversacional: sobrescribiendo los 40 pares de entrenamiento, se puede obtener en minutos un asistente con un tono y dominio nuevos para pruebas de concepto.
- Evaluacion de despliegue edge: tal como se publica, sirve para medir latencia y consumo de memoria de Qwen2.5-0.5B cuantizado en navegador o CPU.
- Filtrado y FAQ de una tienda en linea en un idioma regional con espacio de ejecucion muy limitado, siempre tras ampliar el dataset y validar la calidad.
- Docencia sobre exportacion ONNX y cuantizacion: el artefacto `onnx/` funciona como ejemplo practico de este tipo de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1-2 GB en cuantizacion de 8 bits o inferior por el tamano de 0,5B; no se especifica el esquema exacto en la model card.
- GPU recomendadas: cualquier GPU consumer sirve (por ejemplo, GTX 1060, RTX 3060, RTX 4090); el entrenamiento se realizo en una T4 de Colab.
- Cabe en GPU consumer y tambien en CPU; el repositorio ocupa 0,5 GB.
- Opciones de despliegue: transformers.js en navegador (documentado), ONNX Runtime en CPU o GPU; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. Como referencia del entrenamiento, 50 pasos y 10 epocas sobre 40 pares tardaron aproximadamente 29 segundos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| shop-chat-0.5b | 0,5B | no disponible | no disponible | ONNX cuantizado | Fine-tune de Qwen2.5-0.5B-Instruct sobre 40 pares en arabe egipcio |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | no disponible | no disponible | safetensors | Modelo base instructivo de referencia; mayor cobertura y calidad general |
| Otros asistentes de tienda ajustados | no disponible | no disponible | no disponible | no disponible | No se dispone de comparables documentados en la informacion |

## Limitaciones y advertencias

- Entrenado con solo 40 pares de conversacion y 50 pasos: la calidad esperada es la de un experimento de juguete y fallara fuera de ese dominio y tono.
- Riesgo alto de alucinacion y respuestas repetitivas por la escasa cobertura del dataset.
- El ajuste puede degradar capacidades generales del modelo base.
- No hay especificacion de licencia: no se puede confirmar el uso comercial; ademas, conviene verificar la licencia del modelo base Qwen2.5-0.5B-Instruct.
- No se documenta la longitud de contexto soportada ni los idiomas fuera del arabe egipcio.
- No se proporcionan evaluaciones ni benchmarks que respalden su uso en produccion.
- No hay informacion sobre sesgos; al estar entrenado en arabe egipcio y con datos minimos, puede presentar sesgos culturales o linguisticos no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ziad-ayman/shop-chat-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de transformers.js: https://github.com/huggingface/transformers.js
- Space mencionado en la model card: no disponible (enlace no incluido en la informacion)
- Paper o blog del modelo: no disponible
