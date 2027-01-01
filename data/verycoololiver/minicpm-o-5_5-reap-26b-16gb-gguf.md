# verycoololiver/MiniCPM-o-5_5-REAP-26B-16GB-GGUF

## Resumen

MiniCPM-o-5_5-REAP-26B-16GB-GGUF es una version podada y cuantizada del modelo multimodal omni openbmb/MiniCPM-o-5_5, publicada por el usuario verycoololiver. Se trata de un transformer con mezcla de expertos (MoE) al que se le ha aplicado una poda estructural del 25% de los expertos enrutados del bloque de lenguaje (de 256 a 192 expertos por capa) mediante el metodo Cerebras REAP, seguida de una cuantizacion IQ4_XS con matriz de importancia calibrada. El resultado es un GGUF de 13,48 GiB que conserva el 97,03% de la masa de activacion ponderada por enrutamiento.

El objetivo es permitir que el modelo de lenguaje y los proyectores oficiales de vision y audio quepan por completo en una GPU de 16 GB, algo imposible con el Q4_K_M oficial (19,71 GiB) y ajustado con el 3-bit oficial (14,44 GiB). Al no alterar el hidden_size (2048), los embeddings, la atencion ni las interfaces multimodales, el GGUF es intercambiable con los proyectores oficiales de OpenBMB. El repo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (capas qwen3_5_moe_text, 40 capas) |
| Parametros totales | 26.601.681.536 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 32.768 tokens en la configuracion de ejemplo (texto) sin offload |
| Tipos de cuantizacion | IQ4_XS (con matriz de importancia); el repo incluye tambien la imatrix de calibracion |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); 673 tensores (331 IQ4_XS, 40 Q5_K, 1 Q6_K, 301 F32) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 26,6 B parametros con 40 capas qwen3_5_moe_text y hidden_size de 2048. El autor ha aplicado una poda exacta por capas mediante Cerebras REAP (arXiv:2510.13999), eliminando el 25% de expertos menos salientes en cada capa (192 de 256 expertos retenidos) con una masa de activacion ponderada por enrutamiento conservada del 97,03% de media (minimo de 90,95% en la peor capa). La calibracion de la poda utilizo 128 secuencias de 512 tokens con mezcla 50% codigo, 25% matematicas/razonamiento y 25% instrucciones generales.

La cuantizacion se realizo con llama.cpp upstream (commit 2836c22, arquitectura MiniCPMO5_5TextModel): Q8_0, luego llama-imatrix con calibracion train-only (WikiText-2 + Evol-Code) e IQ4_XS final de 13,48 GiB. No se indica en la informacion disponible si el modelo base recibio RLHF o DPO, ni el numero de tokens de entrenamiento originales.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico: 91,7% en GSM8K (n=12) segun la evaluacion del autor.
- Generacion de codigo Python: 91,7% pass@1 en HumanEval (n=12) en su evaluacion.
- Capacidades multimodales: vision y audio mediante proyectores oficiales (F16 de 1,03 GiB y 0,59 GiB respectivamente), ademas de TTS de 0,78 GiB, todos compatibles sin modificaciones.
- Modo thinking opcional del modelo base (desactivado en la evaluacion publicada).
- Instrucciones conversacionales y formato chat Jinja compatible con llama-server.

## Casos de uso

- Asistente multimodal en GPU de consumo: desplegando el GGUF junto al proyector de vision oficial en una RTX 4060 Ti 16GB se obtiene un asistente vision-lenguaje completo con 16K de contexto, sin necesidad de hardware de 24 GB.
- Atencion al cliente multi-turno en ingles o chino: la ventana de 32K tokens permite mantener historiales largos de conversacion por sesion en despliegues locales.
- Generacion de codigo asistida en el entorno del desarrollador: con pass@1 de 91,7% en HumanEval (muestra pequena) y ejecucion via llama-server con API compatible OpenAI, sirve como autocompletado o chat de codigo en LM Studio u Ollama sin salir de la maquina.
- Razonamiento matematico y tutoria: los resultados de GSM8K (91,7%) lo hacen util para resolver problemas paso a paso en aplicaciones educativas locales.
- Analisis de documentos con imagenes: OCR conversacional y resumen de capturas o PDFs escaneados usando el proyector de vision, manteniendo los datos en local.
- Prototipado de agentes en laboratorio: el bajo coste de despliegue en una sola GPU de 16 GB permite experimentar con pipelines de agentes y comparar contra modelos mas grandes sin incurrir en costes de GPU de datacenter.
- Evaluacion de tecnicas de poda MoE: el repo incluye imatrix y JSON de auditoria, lo que permite reproducir y verificar el impacto de REAP frente al modelo sin podar.

## Benchmarks y rendimiento

| Metrica | REAP-26B (192E, IQ4_XS, 13,48 GiB) | Notas |
|---|---:|---|
| Masa conservada por REAP (192/256) | 97,03% (min. capa 90,95%) | Suma ponderada de EAN en las 40 capas |
| Perplejidad WikiText-2 test (10x512) | 10,04 +/- 0,55 | Evaluacion con llama.cpp 2836c22 |
| GSM8K test (n=12) | 11/12 (91,7%) | 12/12 con parada limpia |
| HumanEval Python pass@1 (n=12) | 11/12 (91,7%) | Ejecucion sandboxed de Python |

No hay datos de benchmarks del modelo oficial sin podar en la informacion disponible para comparar.

## Requisitos de hardware

- VRAM para el LLM: 13,48 GiB (IQ4_XS); con KV cache q8_0 y 32K de contexto cabe en 16 GB.
- Con vision: 14,51 GiB (LLM + proyector F16 de 1,03 GiB), cabe en 16 GB con margen para KV.
- Con audio (0,59 GiB) o TTS (0,78 GiB): tambien viable en 16 GB junto al LLM.
- GPU recomendadas: RTX 4060 Ti 16GB, RTX 5060 Ti 16GB, RTX 4070 Ti Super, RTX 4080, RTX 5080 y Apple Silicon de 16 GB o mas. En 24 GB (RTX 4090, A100, H100) sin problema, aunque no es necesario.
- Offload hibrido para 12 GB: el autor propone `-ot "blk\.(3[0-9])\.ffn_.*_exps\.weight=CPU"` para descargar algunos bloques de expertos a RAM.
- Despliegue: llama.cpp (llama-server con `-ngl 99 -fa on --jinja`), LM Studio y Ollama segun el autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Expertos / poda | Tamano LLM | Cuantizacion | Licencia | Cabe en 16 GB |
|---|---|---:|---|---|---|
| Este repo (REAP-26B) | 192/256 (poda 25%) | 13,48 GiB | IQ4_XS imatrix | Apache-2.0 | Si, con margen |
| openbmb/MiniCPM-o-5_5-GGUF Q4_K_M | 256/256 | 19,71 GiB | Q4_K_M | Apache-2.0 | No (requiere 24 GB) |
| openbmb/MiniCPM-o-5_5-GGUF mix_q3gud_im | 256/256 | 14,44 GiB | 3-bit | Apache-2.0 | Ajustado |

Frente al Q4_K_M oficial ahorra 6,24 GiB y frente al 3-bit oficial 0,96 GiB, a cambio de una poda del 25% de expertos con perdida de masa del 2,97%. No se dispone de comparativas cuantitativas frente a los dos modelos oficiales en los benchmarks de texto publicados.

## Limitaciones y advertencias

- La poda elimina el 25% de expertos del LLM; puede degradar tareas poco representadas en la calibracion (codigo, matematicas e instrucciones).
- Las metricas publicadas se basan en muestras muy pequenas (n=12 en GSM8K y HumanEval), por lo que la fiabilidad estadistica de esos porcentajes es baja.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Solo se declaran ingles y chino como idiomas soportados.
- El repo procede de un autor individual (verycoololiver), con 0 descargas y 0 likes en el momento de la consulta; no cuenta con la validacion de OpenBMB.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar la atribucion al modelo base y al metodo REAP.
- El despliegue multimodal requiere descargar los proyectores de `openbmb/MiniCPM-o-5_5-GGUF` por separado.
- El slot de contexto de 32K depende de cuantizar la KV cache a q8_0; con otra configuracion puede no caber en 16 GB.

## Enlaces

- [Hugging Face: verycoololiver/MiniCPM-o-5_5-REAP-26B-16GB-GGUF](https://huggingface.co/verycoololiver/MiniCPM-o-5_5-REAP-26B-16GB-GGUF)
- [Modelo base: openbmb/MiniCPM-o-5_5](https://huggingface.co/openbmb/MiniCPM-o-5_5)
- [Proyectores oficiales: openbmb/MiniCPM-o-5_5-GGUF](https://huggingface.co/openbmb/MiniCPM-o-5_5-GGUF)
- [Paper Cerebras REAP (arXiv:2510.13999)](https://arxiv.org/abs/2510.13999)
