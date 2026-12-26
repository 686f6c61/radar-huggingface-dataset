# r0b0tlab/NemoChonk-Nano-95B-A7B-Preview-EXL3-5.06bpw-SAGE-REXL3

## Resumen

NemoChonk-Nano-95B-A7B-Preview-EXL3-5.06bpw-SAGE-REXL3 es un pack cuantizado en formato EXL3 del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario r0b0tlab. Se trata de una cuantizacion de pesos Mixture-of-Experts (MoE) a 5,06 bits por peso de media, realizada con el cuantizador REXL3 y el metodo propietario SAGE de precision mixta, pensada para servirse con el runtime REXL3 en una unica NVIDIA DGX Spark (GB10).

El modelo base es un transformer MoE con 28 capas de expertos enrutados, 512 expertos por capa, mezcladores de atencion dispersa y recurrente, y un bloque de prediccion multi-token usado como drafter. El repositorio ocupa 67,2 GB y los metadatos del Hub declaran 33.581.428.447 parametros en los pesos cargados, aunque el nombre del modelo base indica 95B totales y 7B activos. La ventana de contexto declarada en la evaluacion es de 262.144 tokens.

Su relevancia radica en que permite ejecutar un MoE de gran escala en un equipo de escritorio con una sola GPU GB10, manteniendo una divergencia medida respecto al modelo original comparable a la del propio modelo en bf16 (KL de 0,0063 y 95,5 % de acuerdo en el token mas probable), lo que lo convierte en una alternativa practica para inferencia local de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa y recurrente, expertos compartidos y bloque de prediccion multi-token |
| Parametros totales | 33.581.428.447 en los pesos del pack (el nombre del modelo base indica 95B) |
| Parametros activos | No disponible (el nombre del modelo base indica 7B, A7B) |
| Longitud de contexto | 262.144 tokens (ventana configurada en la evaluacion) |
| Tipos de cuantizacion | EXL3 trellis, 5,06 bits por peso de media (SAGE, precision mixta: 5 bits expertos enrutados, 6 bits expertos compartidos y capas densas, 8 bits proyecciones latentes y head) |
| Idiomas soportados | No disponible (calibracion con texto en ingles, chino y multilingue) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other" de Mistral) |
| Formato de pesos | safetensors en shards EXL3 (config.json, rexl3-pack.json), 67,2 GB en disco |

## Arquitectura y entrenamiento

El modelo base combina capas MoE con 28 capas de expertos enrutados y 512 expertos por capa, proyecciones latentes hacia un espacio de 768 dimensiones, expertos compartidos y capas feed-forward densas. Incorpora mezcladores de atencion recurrente y atencion dispersa, donde la atencion dispersa selecciona 2.048 posiciones anteriores por token, y un bloque de prediccion multi-token que REXL3 utiliza como drafter (decodificacion especulativa). El pack tambien conserva sin cuantizar embeddings, normas, pesos del router, parametros pequenos por capa del mezclador, el indexador de atencion dispersa y la torre de vision (almacenada pero no servida por el runtime solo texto).

La cuantizacion se realizo con el cuantizador REXL3 y el metodo SAGE de precision mixta (no publicado). La calibracion empleo aproximadamente 1,0 millon de tokens (415 filas de hasta 32.768 tokens) de texto enciclopedico en ingles, chino y multilingue, libros, codigo, matematicas, texto estructurado y JSON, asi como conversaciones de chat y de uso de herramientas, formateadas con el tekken.json del modelo en sus tres niveles de esfuerzo de razonamiento. No se ha realizado fine-tuning de los pesos: el pack aproxima los pesos originales.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo de razonamiento configurable (segun el formato de chat tekken.json usado en calibracion).
- Razonamiento multi-paso y conversaciones de chat y de uso de herramientas, segun los datos de calibracion.
- Atencion dispersa sobre ventanas de hasta 262.144 tokens con seleccion de 2.048 posiciones anteriores por token.
- Decodificacion especulativa mediante el bloque de prediccion multi-token usado como drafter en el runtime REXL3.
- Capacidades multilingues (ingles, chino y otros idiomas, segun los datos de calibracion).
- Torre de vision almacenada en el pack, pero no servida por el runtime solo texto de REXL3.
- Uso como modelo de texto unicamente con el runtime nemochonk de REXL3 (rama de desarrollo).

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto, el modelo puede gestionar conversaciones multi-turno con historiales muy extensos y documentacion adjunta, sin truncar el contexto.
- Analisis de documentos largos: resumen y extraccion de informacion sobre libros enteros, informes o bases de codigo completas gracias a la ventana de 262.144 tokens.
- Generacion de codigo asistida: su calibracion incluye codigo y uso de herramientas; puede integrarse en asistentes de programacion que necesitan razonamiento sobre repositorios extensos.
- Agentes con uso de herramientas: las filas de calibracion incluyen conversaciones de tool use y JSON estructurado, lo que lo hace adecuado para agentes que encadenan llamadas a funciones.
- Razonamiento matemático y textual en local: el bloque de prediccion multi-token como drafter acelera la decodificacion en una unica GPU GB10, util para entornos con presupuesto de hardware limitado.
- Investigacion sobre cuantizacion: el pack documenta KL, acuerdo top-1 y cambio de log-loss, lo que lo convierte en referencia para evaluar tecnicas EXL3 y SAGE frente al modelo en bf16.
- Despliegue en escritorio con DGX Spark: el objetivo declarado del pack es servirse en una NVIDIA DGX Spark (GB10), por lo que encaja en puestos de trabajo con una sola GPU de memoria compartida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la informacion disponible. La evaluacion publicada mide la divergencia del pack cuantizado respecto al modelo de referencia:

| Comparacion | KL (referencia || pack) | Acuerdo top-1 |
|---|---|---|
| Este pack vs referencia | 0,0063 [0,0038, 0,0083] | 95,5 % |
| Este pack vs fuente en bf16 | 0,0063 [0,0035, 0,0092] | 95,3 % |
| Fuente en bf16 vs referencia (sin cuantizacion) | 0,0063 [0,0033, 0,0096] | 95,2 % |

El metodo de evaluacion usa 8 filas de 512 tokens (2.591 posiciones puntuadas de 6 filas), con probabilidades top-20 mas un bucket de cola e intervalos del 95 % por bootstrap de 2.000 remuestreos. El cambio medio de log-loss por token es de +0,0066 nats con intervalo que incluye cero. Las filas de mas de 2.048 tokens no estan incluidas en la evaluacion.

## Requisitos de hardware

- Inferencia en una unica NVIDIA DGX Spark (GB10), que es el destino declarado del pack; los shards ocupan 67,18 GB en disco.
- Con 5,06 bits por peso de media, la VRAM necesaria se situa del orden de la memoria requerida para los shards mas las activaciones, que el autor no detalla.
- GPU recomendadas: NVIDIA DGX Spark (GB10) segun el autor; no se especifican otras GPU para este runtime.
- Opciones de despliegue: runtime nemochonk de REXL3 (rama de desarrollo), solo texto, con el bloque de prediccion multi-token como drafter. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (r0b0tlab/NemoChonk-Nano-95B-A7B-Preview-EXL3-5.06bpw-SAGE-REXL3) | 33,58B en pesos (nombre 95B-A7B) | 262.144 tokens | EXL3 5,06 bits | Mistral 5 Ecosystem Open-Weight License | Hugging Face, runtime REXL3 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B-A7B segun nombre | No disponible en los datos | Original (sin EXL3) | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Otras cuantizaciones del mismo base | No disponible | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight License | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de la cuantizacion se limita a 6 filas puntuadas de hasta 512 tokens, por lo que diferencias pequenas no son resueltas.
- Las filas de mas de 2.048 tokens no estan incluidas en la evaluacion, a pesar de la ventana de 262.144 tokens declarada.
- El metodo SAGE no esta publicado; solo se describe la asignacion de bits por tipo de capa.
- El runtime REXL3 esta en rama de desarrollo y el autor declara que el pack esta distribuido para su propio loader.
- La torre de vision se almacena pero no se sirve: el modelo es solo texto en este entorno.
- La licencia Mistral 5 Ecosystem Open-Weight License exige licencia comercial separada para negocios de Model-as-a-Service y para organizaciones por encima de su umbral de ingresos; las limitaciones y usos previstos del modelo base aplican a este derivado.
- El contenido generado puede contener sesgos y alucinaciones; la evaluacion no cubre usos reales de produccion.
- Los metadatos del Hub (33,58B) y el nombre del modelo base (95B-A7B) no coinciden; no se dispone de la explicacion.

## Enlaces

- Hugging Face: https://huggingface.co/r0b0tlab/NemoChonk-Nano-95B-A7B-Preview-EXL3-5.06bpw-SAGE-REXL3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio REXL3: https://github.com/REXL3/REXL3
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
