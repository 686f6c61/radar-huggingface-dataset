# Xylolabs/Ling-3.2-air-GGUF

## Resumen

Ling-3.2-air-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal inclusionAI/Ling-3.2-air, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El paquete incluye los shards de texto en ocho niveles de cuantizacion, dos proyectores multimodales (mmproj en Q8_0 y F16) y una matriz de calibracion imatrix, lo que permite ejecutar un modelo de arquitectura MoE con vision sobre hardware que va desde una GPU de 24 GB con offload parcial hasta una B200 o un equipo con 192 GB de memoria unificada.

El modelo original emplea una arquitectura de mezcla de expertos con capacidades de entrada imagen-texto, lo que explica un tamano de pesos de 127.486.405.600 parametros (unos 127,49 mil millones) pero solo 678,8 GB de repositorio: el conjunto distribuye todas las variantes cuantizadas, no una sola. El contexto manejado en los ejemplos de despliegue es de 32.768 tokens.

La relevancia practica reside en la tabla de fidelidad frente a los pesos originales: los quants Q6_K y Q5_K_M conservan entre un 95,08 % y un 95,18 % de acuerdo top-1 en texto retenido, y el Q4_K_M mantiene un 92,94 % con solo 77,56 GB, lo que convierte al modelo en una opcion viable para inferencia local de un MoE multimodal de gran tamano bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), modalidad imagen-texto (pipeline `image-text-to-text`) |
| Parametros totales | 127.486.405.600 (aprox. 127,49 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de despliegue; no se publica el maximo declarado) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K; proyectores mmproj en Q8_0 y F16; imatrix `Ling-3.2-air-2m.imatrix` |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT (el archivo NOTICE atribuye el modelo original) |
| Formato de pesos | GGUF (shards multiples; biblioteca `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base inclusionAI/Ling-3.2-air es un transformer de mezcla de expertos con soporte de entrada multimodal. Esta distribucion no modifica la arquitectura: aplica cuantizacion GGUF sobre los pesos del modelo original, manteniendo los proyectores de vision como archivos mmproj separados que conectan las imagenes con el espacio de tokens del modelo de lenguaje. El repo incluye una imatrix (`Ling-3.2-air-2m.imatrix`) que guia la cuantizacion sensible a importancia en los niveles bajos.

Xylolabs detalla una correccion relevante del orden de posicion de los tokens de imagen: el fork de llama.cpp con la rama `omnievie` coloca los tokens de imagen igual que el modelo original y obtiene 55 aciertos de 62 preguntas dificiles con Q5_K_M, frente a 46 de llama.cpp b13534. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones de decodificacion del modelo original en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en un solo turno y multiturno, con plantilla Jinja (`--jinja`).
- Comprension de imagenes: la pipeline declarada es `image-text-to-text` y los archivos mmproj habilitan la entrada visual.
- Razonamiento y generacion de codigo: el autor orienta el uso del modelo a agentes de programacion, aunque no se detallan benchmarks especificos.
- Integracion con agentes: el card incluye un prompt listo para que un agente de codigo ejecute el despliegue, y recomienda `-np 1` para cargas de una sola peticion.
- Multilingue limitado a ingles y chino.
- Ejecucion local en CUDA, Metal y CPU mediante llama.cpp b11156 o posterior.

## Casos de uso

- Asistente de vision para documentacion tecnica: con los mmproj Q8_0/F16 y una ventana de 32.768 tokens, el modelo puede procesar capturas de interfaz, diagramas y tablas junto con texto para responder consultas sobre un manual o un informe.
- Agente de programacion autoguiado: el modelo puede ejecutar prompts de despliegue y razonar sobre el entorno (el card documenta este flujo), lo que sirve para arrancar un servidor llama.cpp con cuantizacion y contexto definidos.
- Servicio de chat local para un usuario : con `-np 1` se alcanzan 166 tokens/s en Q2_K sobre una H200, frente a 110 sin esa opcion, un patron adecuado para estaciones de trabajo de un solo operador.
- Atencion al cliente multilingue en ingles o chino: la combinacion de conversacion y contexto largo permite mantener hilos con historial extenso y, si el usuario adjunta capturas, interpretarlas.
- Analisis de imagenes en entornos con memoria unificada: un equipo con 128 GB de RAM (DGX Spark o Mac Studio) puede ejecutar Q5_K_M con 97,59 GB y conservar un 95,16 % de top-1, lo que hace viable el piloto sin GPU dedicada de gran capacidad.
- Evaluacion de fidelidad de cuantizaciones en un pipeline interno: la tabla de KL y top-1 frente a los pesos originales permite elegir cuantizacion segun el margen de error aceptable (por ejemplo, Q4_K_M con 5,92 % de discrepancia top-1 frente a Q8_0 con 4,34 %).
- Prototipado de investigacion sobre MoE multimodal: la licencia MIT y la disponibilidad de ocho niveles de cuantizacion facilitan experimentar con un modelo de 127,49 mil millones de parametros en hardware de investigador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de cuantizacion frente a los pesos originales, medidas como KL divergencia y acuerdo top-1 sobre WikiText-2 y texto retenido:

| Cuantizacion | Partes | Tamano | KL WikiText-2 | Top-1 | KL retenido | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4 | 135,63 GB | 0,012751 | 95,66 % | 0,012547 | 94,80 % |
| Q6_K | 3 | 111,43 GB | 0,015505 | 95,41 % | 0,013175 | 95,18 % |
| Q5_K_M | 3 | 97,59 GB | 0,018527 | 95,16 % | 0,015009 | 95,08 % |
| Q4_K_M | 3 | 77,56 GB | 0,036715 | 92,94 % | 0,022834 | 93,35 % |
| Q4_K_S | 2 | 75,67 GB | 0,044759 | 92,32 % | 0,031725 | 92,35 % |
| IQ4_XS | 2 | 71,07 GB | 0,054041 | 91,96 % | 0,034232 | 91,77 % |
| Q3_K_M | 2 | 61,50 GB | 0,123658 | 87,37 % | 0,073280 | 88,57 % |
| Q2_K | 1 | 45,87 GB | 0,251486 | 82,68 % | 0,131463 | 83,94 % |

Datos adicionales de calidad: con el fork de llama.cpp y Q5_K_M, 55 de 62 preguntas dificiles correctas, frente a 46 con llama.cpp b13534.

## Requisitos de hardware

- GPU de 24 GB: Q3_K_M (61,50 GB) con offload parcial y 64 GB de RAM de host.
- H100 de 80 GB: IQ4_XS (71,07 GB) en una sola GPU.
- 128 GB de RAM unificada (DGX Spark o Mac Studio): Q5_K_M (97,59 GB).
- NVIDIA H200 de 141 GB: Q6_K (111,43 GB) en una sola GPU.
- 192 GB de RAM unificada o B200 de 180 GB: Q8_0 (135,63 GB).
- Los tamanos indicados suman solo los shards de texto: hay que reservar espacio para la cache KV y los buffers.
- Opciones de despliegue: `llama-server` de llama.cpp b11156 o posterior en CUDA, Metal o CPU; el fork `omnievie` de Xylolabs es necesario para el tratamiento correcto de tokens de imagen.
- Latencia y throughput: 110 tokens/s sin `-np 1` y 166 tokens/s con `-np 1` en Q2_K sobre H200; sin datos adicionales publicados.
- Los shards split de cuantizacion deben arrancarse desde la parte 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.2-air-GGUF | 127,49 mil millones (MoE, multimodal) | 32.768 tokens en los ejemplos | GGUF | MIT | Hugging Face, 58.686 descargas |
| inclusionAI/Ling-3.2-air | 127,49 mil millones (MoE, multimodal) | no disponible | safetensors (modelo base) | MIT | Hugging Face |
| Otros MoE multimodal cuantizados en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables concretos de la misma categoria, con tamano o tarea equivalente, para comparar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Cobertura linguistica restringida a ingles y chino: no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinacion esperable en un modelo de 127,49 mil millones de parametros cuantizado; las cuantizaciones Q3_K_M y Q2_K pierden de 12,63 a 17,32 puntos de acuerdo top-1 en WikiText-2 frente a Q8_0.
- El tratamiento de imagenes requiere el fork `omnievie` de llama.cpp; con llama.cpp b13534 la calidad en preguntas visuales dificiles cae de 55 a 46 de 62.
- Los archivos de todas las cuantizaciones se regeneraron el 2026-12-24 con el orden de posicion corregido: las descargas anteriores deben rehacerse.
- El 2026-12-29 se eliminaron las columnas de chat de las metricas porque los marcadores de chat se habian leido como texto plano.
- Los tamanos de los shards no incluyen cache KV ni buffers: aplicaciones con contexto completo de 32.768 tokens necesitan memoria adicional sobre la indicada.
- La licencia MIT permite uso comercial, con la obligacion de conservar el aviso de copyright y el archivo NOTICE que atribuye el modelo original.
- No hay datos publicados sobre sesgos, y la informacion de entrenamiento del modelo base (datos, alineacion) esta ausente en la documentacion disponible.

## Enlaces

- Modelo GGUF: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.2-air-gguf/
- Fork de llama.cpp con soporte `omnievie`: https://github.com/XylolabsInc/llama.cpp
- Repositorio tensix-bfp-gptq (recursos de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
