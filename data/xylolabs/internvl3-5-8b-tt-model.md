# Xylolabs/InternVL3.5-8B-tt-model

## Resumen

InternVL3.5-8B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo multimodal OpenGVLab/InternVL3_5-8B (8.000 millones de parametros, arquitectura transformer basada en InternViT + Qwen2.5) sobre aceleradores Tenstorrent Blackhole, concretamente en una unica tarjeta P150, mediante los frameworks tensix-runner y tensix-kernels sobre ttnn 0.83.0.

El paquete no contiene pesos nuevos en sentido estricto: es un bundle de scripts, manifiesto e infraestructura de compilacion de kernels TT-NN que carga los pesos cuantizados en formato BFP4 ("text-bfp4-packed", 6,41 GB) desde el repositorio Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix. Expone un servidor HTTP compatible con la API de OpenAI para generacion de texto.

Su relevancia radica en que demuestra inferencia funcional de un modelo de 8B cuantizado a 4 bits sobre hardware no-GPU (ASICs Tenstorrent), con metricas publicadas de throughput y consumo energetico, lo que abre la via a despliegues de bajo consumo en entornos edge o de servidor compacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base OpenGVLab/InternVL3_5-8B; en este bundle se ejecuta el componente de texto) |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.224 tokens (max_model_len en el servidor) |
| Tipos de cuantizacion | BFP4 (block floating point 4 bits, formato "text-bfp4-packed") |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto); pesos bajo Apache-2.0 del modelo base |
| Formato de pesos | BFP4 empaquetado (6,41 GB), cargado desde Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El modelo base OpenGVLab/InternVL3_5-8B es un modelo multimodal de la familia InternVL 3.5, con un codificador visual InternViT y un decodificador de lenguaje basado en Qwen2.5 de 8B. El bundle de Xylolabs se centra en la ejecucion del decodificador de texto (pipeline_tag text-generation) sobre hardware Tenstorrent Blackhole usando kernels Tensix personalizados.

Los pesos se han cuantizado a BFP4 (block floating point de 4 bits) mediante un proceso propietario de Xylolabs (repositorio tensix-bfp-gptq), reduciendo el peso total a 6,41 GB. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni sobre si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica principal del bundle es la compilacion de kernels TT-NN por longitud de prompt en un directorio `.tt-cache` durante el primer arranque, y la integracion con el gestor tt-model para despliegue reproducible.

## Capacidades

- Generacion de texto autoregresiva mediante servidor HTTP compatible con OpenAI.
- Razonamiento y generacion de codigo heredados del modelo base InternVL3_5-8B (no verificados especificamente en este bundle).
- Soporte de etiquetas think en las respuestas: el changelog indica que las etiquetas de razonamiento se conservan en las respuestas.
- Compatibilidad con tool calling a nivel de etiquetas (se conservan en las respuestas).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision: el bundle se declara como text-generation, por lo que la ejecucion multimodal completa no esta confirmada en esta configuracion.

## Casos de uso

- Despliegue en servidor compacto con Tenstorrent Blackhole P150: el bundle permite servir un modelo de 8B en una sola tarjeta de bajo consumo (83 W medidos) para entornos donde no hay GPU disponible.
- Inferencia en edge con restricciones termicas: con 83 W y 0,997 J/token, es adecuado para equipos QuietBox 2 o servidores embebidos con presupuesto energetico ajustado.
- Prototipado de aplicaciones compatibles con la API de OpenAI: el servidor HTTP permite sustituir directamente backends de OpenAI en pipelines existentes sin cambiar el codigo cliente.
- Evaluacion de hardware alternativo a GPU: util para equipos que comparan rendimiento y eficiencia de ASICs Tenstorrent frente a GPU en cargas de generacion de texto.
- Generacion de texto de un solo usuario con contexto medio (hasta 4.224 tokens): adecuado para asistentes personales o tareas batch cortas.
- Integracion en pipelines automatizados de CI con tt-model: el gestor tt-model permite pull, serve, check y stop programaticos, facilitando tests de humo reproducibles.

## Benchmarks y rendimiento

Metricas publicadas en la model card, medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 122,6 | 4.176,8 | 77,74 | 83,0 | 0,997 | 1 chip, text-bfp4-packed (d4096: 67,74) |
| p300 | 512 | 128 | 1 | 87,0 | 5.881,9 | 118,38 | 141,8 | 1,115 | 2 chips, text-bfp4-packed (d4096: 101,30) |
| p300x2 | 512 | 128 | 1 | 64,9 | 7.892,1 | 114,95 | 228,6 | 1,852 | 4 chips, text-bfp4-packed (d4096: 101,45) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite al repositorio Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix para datos de divergencia KL y precision de respuesta.

## Requisitos de hardware

- Acelerador: 1 tarjeta Tenstorrent Blackhole P150 (1 chip) como minimo; escalable a p300 (2 chips) y p300x2 (4 chips) en QuietBox 2.
- Sistema operativo: Linux x86_64.
- Drivers: TT-KMD >= 2.11, ttnn == 0.83.0; SFPI 7.96.0 se provisiona automaticamente por install.sh.
- Memoria: los pesos BFP4 ocupan 6,41 GB; no se especifica VRAM adicional para el KV cache.
- No cabe en GPU consumer: el formato BFP4 y los kernels TT-NN son especificos de hardware Tenstorrent.
- Despliegue: tt-model (pull/serve/check/stop), servidor HTTP compatible con OpenAI en el puerto 20000. Compatible con vllm segun los tags del repositorio.
- Latencia y throughput: TTFT de 64,9 a 122,6 ms y throughput de generacion de 77,74 a 118,38 tok/s segun el perfil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternVL3.5-8B-tt-model (este) | 8B (BFP4) | 4.224 tokens | Blackhole P150 / QuietBox 2 | Apache-2.0 | Hugging Face + tt-model |
| OpenGVLab/InternVL3_5-8B | 8B | no disponible en esta ficha | GPU estandar | Apache-2.0 | Hugging Face |
| Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix | 8B (BFP4) | no disponible | Tenstorrent Tensix | Apache-2.0 | Hugging Face |

Comparativa con otros modelos de 8B cuantizados a 4 bits: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Servidor OpenAI de una sola peticion simultanea: max_num_seqs = 1, no apto para cargas concurrentes.
- Ventana de contexto limitada a 4.224 tokens (max_model_len), inferior a la del modelo base completo.
- Primer arranque lento: compila kernels TT-NN por longitud de prompt en `.tt-cache`, con coste inicial de arranque.
- Dependencia estricta de hardware Tenstorrent Blackhole, TT-KMD >= 2.11 y Linux x86_64.
- Fecha de creacion reciente (20 de diciembre de 2026) y 0 descargas: madurez del ecosistema no verificada por la comunidad.
- Riesgo de alucinacion inherente a modelos de 8B y a la cuantizacion BFP4; no hay datos publicados de divergencia KL en esta ficha.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto es independiente y no esta afiliado a Tenstorrent Inc. (las marcas Tenstorrent, Tensix y Blackhole son de Tenstorrent Inc.).
- Capacidades de vision no confirmadas en este bundle (pipeline declarado text-generation).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/InternVL3.5-8B-tt-model
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Pesos cuantizados: https://huggingface.co/Xylolabs/InternVL3.5-8B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
