# Samir-syazwan/Llama-3.1-8B-triage-anthropic

## Resumen

Llama-3.1-8B-triage-anthropic es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base unsloth/Llama-3.1-8B-Instruct, publicado por el usuario Samir-syazwan. Su funcion es muy concreta: clasificar y priorizar (triaje) mensajes de clientes de una tienda online malasia y devolver exclusivamente un objeto JSON con tres campos (categoria, urgencia y necesidad de intervencion humana). No es un modelo generalista, sino un ajuste fino orientado a una tarea de clasificacion estructurada.

El adaptador resuelve un problema practico de atencion al cliente: convertir texto libre y ruidoso (que puede incluir ingles, malayo/manglish, mandarin e incluso hinglish, tamil, frances o espanol) en una salida maquina-legible y consistente. Segun la model card, el ajuste eleva el porcentaje de acierto completo en los tres campos del 36 % (modelo base sin ajustar) al 94 % en un conjunto de 50 casos reservados, y garantiza salida JSON valida en el 100 % de los casos frente al 4 % del base.

Es relevante porque demuestra que con muy pocos recursos (908 mensajes etiquetados, una unica GPU NVIDIA L4 y unos 17 minutos de entrenamiento) se puede especializar un modelo de 8B para una tarea de produccion concreta. El repositorio ocupa 1,0 GB y solo contiene los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA sobre el modelo base |
| Parametros totales | 8B (modelo base); el adaptador LoRA es una fraccion de ese total (no se detalla el numero exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (max_seq_length usado en entrenamiento e inferencia) |
| Tipos de cuantizacion | QLoRA 4-bit para entrenamiento; el ejemplo de uso carga con load_in_4bit=True |
| Idiomas soportados | en, ms (segun metadatos); datos de entrenamiento incluyen tambien mandarin, hinglish, tamil, frances y espanol en pequenas cantidades |
| Licencia | llama3.1 (Llama 3.1 Community License); codigo bajo MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre unsloth/Llama-3.1-8B-Instruct, un transformer decoder-only de 8B parametros. El ajuste se realizo con QLoRA (cuantizacion 4-bit del modelo base) mediante Unsloth, con rango LoRA r=16, alpha=16, learning rate 2e-4, 3 epocas (399 pasos), batch de 8, longitud maxima de 2.048 tokens y calculo de perdida solo sobre las respuestas (no sobre el prompt). El entrenamiento se ejecuto en una unica GPU NVIDIA L4 en aproximadamente 17 minutos.

Los datos de entrenamiento consisten en 908 mensajes etiquetados (1.057 lineas de entrenamiento): 207 procedentes de datos de un curso y 701 redactados por el equipo. La composicion linguistica es mayoritariamente ingles y malayo/manglish, con presencia de mandarin y unas pocas filas en hinglish, tamil, frances y espanol. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre respuestas JSON. La innovacion principal es la especializacion extrema con datos escasos y la garantia de formato de salida JSON estricto.

## Capacidades

- Clasificacion de mensajes de clientes en seis categorias: delivery, refund_return, product_fault, payment_billing, account_access y general_enquiry.
- Asignacion de nivel de urgencia: low, medium, high.
- Determinacion booleana de si el caso requiere intervencion humana (needs_human).
- Generacion de salida exclusivamente en JSON, con formato consistente.
- Comprension multilingue limitada: ingles, malayo/manglish y mandarin principalmente, con trazas de otros idiomas.
- Generacion de texto conversacional heredada del modelo base (segun el pipeline declarado), aunque el ajuste esta orientado a la tarea de triaje.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Triaje automatico de tickets de soporte: el adaptador recibe el mensaje del cliente y devuelve categoria, urgencia y flag de escalado, permitiendo enrutar cada caso al equipo adecuado sin intervencion manual inicial.
- Priorizacion de incidencias criticas: al detectar urgencia alta y needs_human=true en casos como incendios, fraudes o lesiones, el sistema puede disparar alertas inmediatas a agentes humanos.
- Enrutado en helpdesk: integrado en un sistema de ticketing, clasifica cada mensaje entrante por categoria para asignarlo al departamento de logistica, devoluciones, pagos o cuentas.
- Filtrado y preprocesado en pipelines de atencion al cliente: al forzar salida JSON valida, facilita el consumo automatizado por otros servicios (CRM, ERP, colas de trabajo).
- Analitica de motivos de contacto: agregando las categorias y urgencias generadas se pueden construir informes de volumen por tipo de incidencia y detectar tendencias.
- Despliegue en entornos con hardware modesto: al ser un adaptador sobre un modelo 8B cargado en 4-bit, puede ejecutarse en una GPU de 22,5 GB o similar, adecuado para equipos pequenos.
- Prototipado rapido de clasificadores especializados: sirve como plantilla metodologica para adaptar Llama 3.1 a otras taxonomias con pocos cientos de ejemplos.

## Benchmarks y rendimiento

Datos de la model card sobre 50 casos reservados, temperatura 0:

| Modelo | Los tres campos correctos | Categoria | Urgencia | Recall needs_human | Solo JSON |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (sin ajustar) | 36 % | 92 % | 46 % | 95 % | 4 % |
| Este adaptador | 94 % | 100 % | 94 % | 95 % | 100 % |

Ademas, en una tabla de clasificacion con 100 casos ocultos, el modelo sin ajustar obtuvo un 31 % y este adaptador un 88 %.

## Requisitos de hardware

- VRAM estimada: aproximadamente 22,5 GB para cargar el modelo base en 4-bit junto con el adaptador (segun la model card, que menciona una GPU de 22,5 GB).
- GPU recomendadas: NVIDIA L4 (usada en entrenamiento), A100, H100; cabe en GPUs consumer de gama alta con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) si se carga en 4-bit.
- Opciones de despliegue: Unsloth (ejemplo oficial de la model card), PEFT, y potencialmente vLLM, TGI o llama.cpp si se fusiona el adaptador con el modelo base (no documentado explicitamente).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Longitud de contexto practica: 2.048 tokens, suficiente para mensajes de cliente individuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-triage-anthropic (este) | 8B + adaptador LoRA | 2.048 | 94 % tres campos correctos; 88 % leaderboard | Llama 3.1 Community | Hugging Face (adaptador) |
| Llama-3.1-8B-Instruct (base) | 8B | 128K (nativo del base) | 36 % tres campos; 31 % leaderboard | Llama 3.1 Community | Hugging Face |
| Alternativas de clasificacion especializada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Debilidad al calcular dias entre fechas.
- Tiende a tratar un primer mensaje como si fuera un contacto repetido.
- Pocas filas de entrenamiento en algunos idiomas (hinglish, tamil, frances, espanol), lo que puede degradar el rendimiento en esas lenguas.
- Riesgo de falso negativo en casos urgentes (incendio, fraude, lesion), con posible dano real; la propia model card recomienda revision humana.
- Riesgo de alucinacion inherente al modelo base, aunque mitigado por la salida JSON estricta y temperatura 0.
- Licencia Llama 3.1 Community: restricciones de uso comercial y obligaciones de atribucion; el codigo del repositorio es MIT pero los pesos heredan la licencia de Llama.
- Entrenado para una taxonomia concreta de una tienda online malasia; no es un modelo generalista y su uso fuera de ese dominio no esta validado.
- Contexto limitado a 2.048 tokens en el ajuste, inferior al contexto nativo del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Samir-syazwan/Llama-3.1-8B-triage-anthropic
- Repositorio GitHub (codigo, datos y write-up): https://github.com/Samir-syazwan/Llama-3.1-8B-triage-anthropic
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
