# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model

## Resumen
NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model es un paquete de despliegue preparado por Xylolabs para ejecutar el modelo base Mistral NemoChonk-Flash-422B-A24B-Preview, un transformer de tipo mixture-of-experts (MoE) con 422.000 millones de parametros totales y 24.000 millones activos, sobre hardware Tenstorrent Blackhole P300x2. El bundle incluye pesos calibrados de 2 y 3 bits, generados con el metodo tensix-bfp-gptq de Xylolabs, junto con configuracion para tt-model y vLLM sobre cuatro chips Blackhole que suman 128 GB de GDDR6.

El paquete resuelve un problema concreto de despliegue: ejecutar un MoE de 422B que en precision nativa no cabria en 128 GB de memoria, manteniendo una divergencia KL media de 0,153 respecto al modelo original en MXFP4 y un 85,4 % de coincidencia top-1 sobre 3.060 tokens. Segun la model card, alcanza 32,1 tok/s de generacion y 202,8 tok/s de prefill en un perfil de un solo usuario, con un consumo de 6,34 J/token y 203,3 W en p300x2.

Es relevante ahora porque muestra un formato de distribuicion hibrido (tt-model cache/catalog) para aceleradores no-GPU y porque las cifras de rendimiento y calidad estan publicadas de forma verificable con versiones concretas (tt-strata v0.1.8). El ambito declarado es exclusivamente texto y un unico usuario concurrente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Mistral NemoChonk-Flash); 40 bloques GDP ejecutados en BFP4 |
| Parametros totales | 422.000 millones (422B) |
| Parametros activos | 24.000 millones (24B) |
| Longitud de contexto | Prompts de hasta 2.048 tokens; 4.224 tokens en total incluyendo la respuesta |
| Tipos de cuantizacion | Pesos calibrados de 2 y 3 bits (tensix-bfp-gptq) |
| Idiomas soportados | No disponible |
| Licencia | Weights: Mistral 5 Ecosystem Open-Weight License; scripts: Apache-2.0 |
| Formato de pesos | Packed weights para tt-model (151 GB en disco); modelo base en MXFP4 |

## Arquitectura y entrenamiento
El modelo base es un transformer con arquitectura mixta de expertos: 422B de parametros con 24B activos por token. El bundle de Xylolabs aplica una cuantizacion calibrada de 2 y 3 bits derivada del metodo tensix-bfp-gptq del autor, con 40 bloques GDP ejecutados en BFP4. La distribucion se realiza como paquete de tt-model (tags tt-model-cache, tt-model-catalog, tt-model-manager) para un anillo 1x4 de cuatro chips Blackhole (2x p300c), con 31,32 GiB por chip y 128 GB de GDDR6 agregados.

La model card no detalla el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documenta la arquitectura de atencion ni posibles innovaciones como decodificacion especulativa; si se indica que la configuracion de referencia se ejecuta con MTP desactivado ("MTP off") y sin boost de CPU del host. La cuantizacion se evalua frente al modelo nativo en MXFP4 mediante divergencia KL sobre WikiText, un conjunto held-out y conversacion, con una media ponderada de 0,153 y coincidencia top-1 del 85,4 %.

## Capacidades
- Generacion de texto en modo chat/conversacion, con prompts de hasta 2.048 tokens y un total de 4.224 tokens incluyendo la respuesta.
- Razonamiento y generacion de codigo heredados del modelo base Mistral NemoChonk-Flash; el bundle no documenta evaluaciones especificas de estas tareas.
- Capacidad multilingue: no disponible en la informacion proporcionada (los benchmarks publicados usan prosa en ingles).
- Tool calling y function calling: no documentado en esta ficha.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo esta limitado a un unico usuario y una unica secuencia (`max_num_seqs: 1`).
- Vision y audio: no soportados; la model card indica explicitamente "text only".
- Modo thinking: no documentado.
- Ejecucion sobre aceleradores Tenstorrent Blackhole mediante `tt-model` (pull/serve/check/stop) o vLLM; se menciona MTP como opcion de configuracion, desactivada en las mediciones.

## Casos de uso
- Inferencia local de un MoE de 422B en cajas con aceleradores Tenstorrent: el paquete permite ejecutar el modelo en 128 GB de GDDR6 sobre 4 chips Blackhole, algo inviable con pesos sin cuantizar; adecuado para laboratorios que ya disponen de P300x2 o TT-QuietBox 2.
- Asistente de texto en modo single-user para escritura tecnica o generacion de documentacion en ingles: con 2.048 tokens de prompt y 4.224 totales cubre tareas de redaccion de informes, resumenes y reescritura sin necesidad de batching.
- Evaluacion de tecnicas de cuantizacion extrema (2 y 3 bits): la card publica divergencia KL y coincidencia top-1 frente al modelo MXFP4, lo que permite usar el bundle como referencia reproducible en estudios de compresion.
- Investigacion sobre eficiencia energetica en aceleradores: las cifras de 6,34 J/token y 203,3 W a 32,09 tok/s sirven para comparar coste por token frente a GPU.
- Generacion de codigo en entornos aislados: al ser un modelo 422B/24B activo con contexto reducido, encaja en tareas de autocompletado o generacion de funciones cortas ejecutadas en local, siempre que se acepte el limite de 2.048 tokens de prompt.
- Prototipado de servidores compatibles con vLLM sobre hardware no NVIDIA: el bundle esta pensado para `tt-model serve` y expone una API en el puerto 20000, lo que permite integrarlo en pipelines internos que ya consumen endpoints OpenAI-like.

## Benchmarks y rendimiento

Rendimiento de inferencia (TT-QuietBox 2, 180 W/chip, un usuario, MTP off, prosa en ingles, tt-strata v0.1.8):

| Perfil | ISL | OSL | Usuarios | TTFT | Prefill | Generacion | Potencia | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 2,52 s | 202,8 tok/s | 32,09 tok/s | 203,3 W | 6,34 | d4096: 22,55 tok/s, 187,5 W; 31,32 GiB/chip |

Precision frente al modelo nativo MXFP4 (3.060 tokens de evaluacion, KL menor es mejor):

| Pesos | Generacion | KL WikiText | KL held-out | KL chat | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs, 2 y 3 bits | 32,1 tok/s | 0,2083 | 0,1516 | 0,0991 | 0,1530 | 85,4 % |

Otros datos de rendimiento declarados en el changelog: tt-strata v0.1.7 generaba 25,3 tok/s (previamente 17,7) y leia prompts a 203 tok/s (antes 218). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria: 128 GB de GDDR6 agregados en 4 chips Blackhole (2x p300c en anillo 1x4), con 31,32 GiB por chip segun las notas del perfil.
- Almacenamiento: 151 GB de pesos empaquetados descargados en el primer arranque, salvo que se indique una carpeta `--store` ya poblada.
- GPU recomendadas: no aplica; el bundle esta dirigido a Tenstorrent Blackhole P300x2 (TT-QuietBox 2). No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPU de consumo; el requisito de memoria de 128 GB excede cualquier tarjeta consumer actual.
- Opciones de despliegue: `tt-model` (pull, serve, check, stop; API en el puerto 20000), vLLM y el catalogo tt-model-cache/tt-model-catalog.
- Sistema operativo y drivers: Linux x86_64 con TT-KMD >= 2.11.
- Latencia y throughput: TTFT de 2,52 s con ISL 512 y OSL 128; 202,8 tok/s de prefill y 32,09 tok/s de generacion con un usuario; 22,55 tok/s con d4096 a 187,5 W.
- Tiempos de arranque: aproximadamente 5 minutos la primera vez (compilacion de kernels) y aproximadamente 3 minutos en arranques posteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model (Xylolabs) | 422B totales, 24B activos | 2.048 tokens de prompt / 4.224 totales | 32,09 tok/s, KL media 0,153 frente a MXFP4 | Mistral 5 Ecosystem Open-Weight License (pesos); Apache-2.0 (scripts) | Hugging Face, requiere tt-model y Blackhole P300x2 |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (modelo base) | 422B totales, 24B activos | No disponible | Referencia MXFP4 frente a la que se mide el bundle | No disponible en esta ficha | Hugging Face |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata | 422B totales, 24B activos | No disponible | Pesos calibrados de 2 y 3 bits, mismo esquema de cuantizacion | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Alternativas de la misma categoria en hardware GPU | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Ambito estricto de texto: la model card indica "text only"; no hay vision ni audio.
- Un solo usuario concurrente (`max_num_seqs: 1`): no es apto para servicio multiusuario sin cambios en la configuracion.
- Contexto corto: 2.048 tokens de prompt y 4.224 tokens en total, muy por debajo de ventanas de 32K-128K de modelos comparables.
- Dependencia de hardware concreta: Linux x86_64, Blackhole P300x2 y TT-KMD >= 2.11; no hay ruta documentada para GPU.
- Perdida de precision por cuantizacion: KL media de 0,153 y coincidencia top-1 del 85,4 % frente al MXFP4 nativo implican diferencias medibles en la distribucion de salida.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de factualidad ni benchmarks estandar (MMLU, HumanEval, GSM8K).
- Idiomas: no se documenta cobertura multilingue; las mediciones se hicieron con prosa en ingles.
- Licencia: los pesos se rigen por la Mistral 5 Ecosystem Open-Weight License, que debe revisarse antes de uso comercial; los scripts son Apache-2.0.
- Estado de preview y proyecto comunitario: la propia card declara que es un proyecto comunitario independiente no afiliado ni patrocinado por Tenstorrent Inc. Las cifras corresponden a versiones concretas (tt-strata v0.1.8) y pueden variar entre versiones; el changelog muestra cambios de rendimiento apreciables entre v0.1.7 y v0.1.8.
- Tiempos de arranque elevados (hasta ~5 minutos la primera vez) y descarga inicial de 151 GB.
- Metadatos incompletos en Hugging Face: idiomas "no disponibles", 0 descargas y 1 like en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Pesos calibrados 2 y 3 bits: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata
- Guia del model zoo: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-strata-tt-model/
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: ./LICENSE (en el repositorio de Hugging Face)
- Benchmarks detallados: ./BENCHMARKS.md (en el repositorio de Hugging Face)
