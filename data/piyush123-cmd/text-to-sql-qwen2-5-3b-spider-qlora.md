# Piyush123-cmd/text-to-sql-qwen2.5-3b-spider-qlora

## Resumen

`Piyush123-cmd/text-to-sql-qwen2.5-3b-spider-qlora` es un adaptador LoRA publicado en Hugging Face que ajusta por instrucciones el modelo base `unsloth/Qwen2.5-3B-Instruct-bnb-4bit` para la tarea de traduccion de lenguaje natural a SQL (text-to-SQL). El nombre del repositorio indica que el ajuste se ha realizado sobre el conjunto de datos Spider y con QLoRA (cuantizacion en 4 bits mas adaptadores de bajo rango), aunque la model card del autor no aporta detalles adicionales sobre el procedimiento.

El elemento relevante es el modelo subyacente: Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens y soporte multilingue. Sobre esa base se aplica un adaptador PEFT de rango bajo, lo que permite ejecutar la especializacion con un coste de almacenamiento muy reducido (el repositorio ocupa 0,1 GB).

La ficha tiene un caracter provisional: la model card publicada por el autor conserva la plantilla sin rellenar (todos los campos figuran como "More Information Needed"), no se declara licencia y no hay resultados de evaluacion publicados. Cualquier uso en produccion debe tratarse como experimental hasta que el autor documente el entrenamiento y la evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-3B-Instruct) con adaptador LoRA/PEFT de bajo rango |
| Parametros totales | 3.000 millones en el modelo base; numero de parametros del adaptador no disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | Modelo base en 4 bits (bnb-4bit); tipos de cuantizacion del adaptador no disponibles |
| Idiomas soportados | No disponibles en la model card; el modelo base Qwen2.5 es multilingue |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT); requiere el modelo base `unsloth/Qwen2.5-3B-Instruct-bnb-4bit` en formato transformers |

## Arquitectura y entrenamiento

El modelo es un adaptador de bajo rango (LoRA, libreria PEFT 0.22.0) acoplado a Qwen2.5-3B-Instruct, un transformer decoder-only con atencion completa, capas de normalizacion RMSNorm y mecanismo RoPE para codificacion posicional. La carga del adaptador sobre el modelo base cuantizado en 4 bits (bitsandbytes) corresponde al paradigma QLoRA, que reduce el uso de memoria durante el ajuste y la inferencia.

Segun las etiquetas del repositorio, el entrenamiento se ha realizado con SFT (supervised fine-tuning) mediante TRL y Unsloth, presumiblemente sobre el dataset Spider por la nomenclatura del identificador. Sin embargo, la model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, los hiperparametros (tasa de aprendizaje, rango LoRA, epocas) ni si se empleo RLHF o DPO. Tampoco se detalla ninguna innovacion tecnica adicional mas alla del propio ajuste LoRA.

## Capacidades

- Generacion de texto autoregresiva y conversacional heredada del modelo base Qwen2.5-3B-Instruct.
- Traduccion de lenguaje natural a SQL como tarea objetivo del ajuste, presumiblemente sobre consultas al estilo del benchmark Spider.
- Razonamiento basico sobre esquemas de bases de datos (inferido del dominio de Spider, no verificado en la model card).
- Capacidades generales del modelo base no modificadas por LoRA: comprension de codigo, matematicas basicas, instrucciones en multiples idiomas.
- Tool calling y function calling: soportados por Qwen2.5-3B-Instruct, no verificados en este adaptador.
- Capacidades de agente y razonamiento multi-paso: no verificadas tras el ajuste.
- Capacidad de vision o audio: no disponible (el modelo base es solo texto).

## Casos de uso

- Asistentes de consulta a bases de datos internas: el adaptador traduce preguntas en lenguaje natural a consultas SQL sobre esquemas concretos, reduciendo la barrera tecnica para usuarios no programadores.
- Generacion asistida de SQL en entornos de desarrollo: integrado como completado en IDE o como servicio previo al parser de la base de datos para proponer consultas que el desarrollador revisa.
- Automatizacion de informes sobre un esquema fijo: el modelo puede convertir peticiones recurrentes ("ventas por region del ultimo trimestre") en consultas parametrizadas que alimentan un dashboard.
- Prototipado rapido de interfaces de analitica conversacional: al requerir solo 0,1 GB de adaptador y 4 bits en el modelo base, es viable para demos y pruebas de concepto sobre PostgreSQL, MySQL o SQLite.
- Ensenanza de SQL: generar consultas de referencia para ejercicios de formacion, comparando la salida del modelo con la solucion correcta.
- Pipeline de preprocesado de datos: conversion de peticiones de negocio en consultas para validar contra un esquema antes de ejecutarlas de forma controlada en un entorno de solo lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones sobre Spider (Execution Accuracy, Exact Match) ni ningun otro conjunto de pruebas.

## Requisitos de hardware

- VRAM estimada: el modelo base en 4 bits (bnb-4bit) de 3.000 millones de parametros ocupa aproximadamente 1,8-2,5 GB en GPU, mas los adaptadores LoRA y el contexto KV; con 8 GB de VRAM es suficiente para contextos habituales.
- GPU recomendadas: RTX 3060/4060 Ti (8-16 GB), RTX 4080/4090, A10G, L4, A100 o H100 para mayor throughput.
- Cabe en GPUs de consumo: si, en cualquier tarjeta con >= 6-8 GB de VRAM para inferencia con contexto moderado.
- Opciones de despliegue: se carga con `transformers` y `peft` sobre el checkpoint `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`; requiere bitsandbytes para la cuantizacion 4 bits. vLLM, Ollama o llama.cpp solo son viables si en primer lugar se fusionan los adaptadores en un peso unificado (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| text-to-sql-qwen2.5-3b-spider-qlora (este) | 3B (adaptador sobre Qwen2.5-3B) | No disponible (base: 32.768) | Fine-tuning LoRA QLoRA sobre Spider (no verificado) | No disponible | Hugging Face, autor individual |
| Qwen2.5-3B-Instruct (modelo base) | 3B | 32.768 | Generico, sin ajuste SQL | Apache 2.0 (no confirmado en esta ficha) | Hugging Face, Qwen |
| sqlcoder-7b-2 (Defog) | 7B | 4.096 | Fine-tuning especifico para text-to-SQL | CC BY-SA 4.0 | Hugging Face, Defog |
| Llama-3.1-8B-Instruct | 8B | 128.000 | Generico, sin ajuste SQL | Llama 3.1 Community License | Hugging Face, Meta |

Las comparaciones con sqlcoder-7b-2 y Llama-3.1-8B-Instruct se basan en caracteristicas generales conocidas de esos modelos; no se dispone de datos comparativos de rendimiento frente a este adaptador.

## Limitaciones y advertencias

- La model card esta sin completar: no hay informacion sobre datos de entrenamiento, hiperparametros ni evaluacion, por lo que la calidad de la especializacion no puede verificarse.
- Ausencia de licencia declarada: no se puede asumir el uso comercial; debe consultarse al autor o al propietario del modelo base.
- Riesgo de alucinacion de tablas, columnas o funciones SQL inexistentes, especialmente fuera del dominio de Spider.
- El adaptador depende de un checkpoint base cuantizado especifico (`unsloth/Qwen2.5-3B-Instruct-bnb-4bit`); cargarlo sobre otros pesos puede degradar el resultado.
- La cuantizacion 4 bits introduce perdida de precision frente a FP16/BF16.
- Sin informacion sobre sesgos, idiomas efectivamente soportados tras el ajuste ni comportamiento de seguridad.
- No hay demostracion de robustez ante esquemas grandes ni consultas multi-tabla complejas.
- Uso experimental: no hay evidencia publicada de calidad en produccion.

## Enlaces

- Repositorio: https://huggingface.co/Piyush123-cmd/text-to-sql-qwen2.5-3b-spider-qlora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Modelo original Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Documentacion PEFT: https://huggingface.co/docs/peft
- Documentacion Unsloth: https://github.com/unslothai/unsloth
- Dataset Spider (referenciado por el nombre del modelo): https://yale-lily.github.io/spider
- Paper de referencia citado en tags (ML Impact calculator): https://arxiv.org/abs/1910.09700
