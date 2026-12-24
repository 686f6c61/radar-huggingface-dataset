# Xylolabs/Hy-MT3-7B-tt-model

## Resumen

Hy-MT3-7B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo de traduccion automatica tencent/Hy-MT3-7B sobre aceleradores Tenstorrent Blackhole (una chip P150 o configuraciones multi-chip p300/p300x2) mediante el stack tensix-runner, tensix-kernels y ttnn 0.83.0, con un servidor HTTP compatible con la API de OpenAI. No es un modelo entrenado desde cero: es un bundle de scripts, manifiesto y pesos reempaquetados en formato bfp8-packed (8,48 GB) que habilitan inferencia sobre hardware no-GPU.

El modelo base, tencent/Hy-MT3-7B, es un transformer de 7.000 millones de parametros orientado a generacion de texto con enfasis en traduccion automatica multilingue. El bundle de Xylolabs resuelve un problema de infraestructura: hasta ahora este tipo de modelos solo se servian en GPUs NVIDIA, y este paquete ofrece una via de ejecucion sobre aceleradores Blackhole con rendimiento medido y un flujo de instalacion reproducible via tt-model-manager.

Es relevante porque el ecosistema de inferencia en silicio alternativo a NVIDIA esta madurando y empiezan a aparecer modelos con pesos cuantizados especificos para Tensix (bfp8), con metricas publicadas de TTFT, throughput y J/tok. La ficha se centra en el bundle de despliegue y en lo que la model card documenta; los datos de entrenamiento y arquitectura interna del modelo base no estan detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base tencent/Hy-MT3-7B); empaquetado para Tensix/Blackhole en formato bfp8-packed |
| Parametros totales | 7B (segun el nombre del modelo base; no se detalla desglose en la ficha) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 4224 tokens (max_model_len configurado en el servidor) |
| Tipos de cuantizacion | bfp8-packed (block floating point de 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto); pesos siguen la licencia de tencent/Hy-MT3-7B, tambien Apache-2.0 |
| Formato de pesos | bfp8-packed (8,48 GB), cargados desde Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix (commit 32e058888d17) |

## Arquitectura y entrenamiento

El bundle ejecuta el modelo base tencent/Hy-MT3-7B sobre la arquitectura Tensix de Blackhole, con kernels compilados para ttnn==0.83.0 mediante tensix-runner y tensix-kernels (commits fijados en install.sh). La cuantizacion bfp8-packed reduce los pesos a 8,48 GB para que quepan en una chip P150. El servidor expone una API HTTP compatible con OpenAI con max_num_seqs = 1 y max_model_len = 4224, es decir, procesa una unica secuencia simultanea.

No se detallan en la informacion proporcionada los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas de alineamiento). Tampoco se describe si Hy-MT3-7B emplea innovaciones como decodificacion especulativa o atencion lineal. Lo que si documenta la model card es el rendimiento del bundle en distintas configuraciones de hardware Tenstorrent, junto con una referencia al repositorio Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix para datos de divergencia KL y precision de answer-check.

## Capacidades

- Generacion de texto mediante servidor HTTP compatible con OpenAI.
- Modelo base orientado a traduccion automatica (por el identificador Hy-MT3-7B), aunque la ficha no detalla idiomas ni pares soportados.
- Ejecucion sobre hardware Tenstorrent Blackhole (P150, p300, p300x2) con cuantizacion bfp8-packed.
- Despliegue gestionado con tt-model-manager: pull, serve, check y stop.
- Servidor de peticion unica (max_num_seqs = 1) con ventana de 4224 tokens.
- Soporte de cache de modelos Tenstorrent (tt-model-cache) y catalogo (tt-model-catalog).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Traduccion por lotes en entornos con hardware Tenstorrent: el bundle permite servir Hy-MT3-7B en un Blackhole P150 o en un QuietBox 2 sin depender de GPUs NVIDIA, procesando peticiones contra una API OpenAI-compatible desde scripts o aplicaciones existentes.
- Prototipado de pipelines de traduccion en laboratorio: con tt-model pull --with-weights y tt-model serve se levanta el servidor en minutos tras la primera compilacion de kernels, lo que facilita experimentar con el modelo en un entorno aislado.
- Evaluacion de silicio alternativo: los perfiles p150, p300 y p300x2 con metricas de TTFT, pp, tg, vatios y J/tok permiten comparar eficiencia energetica frente a despliegues en GPU y decidir si migrar cargas de traduccion.
- Despliegue en infraestructura de bajo consumo: en p150 el consumo medido es de 53,2 W con 28,07 tokens/s y 1,868 J/tok, adecuado para entornos donde el presupuesto termico o electrico es limitado.
- Servicio interno de traduccion de documentacion: con una ventana de 4224 tokens y una unica secuencia, encaja en backends que serializan peticiones y priorizan latencia predecible (TTFT de 315,5 ms en p150 para ISL 512 y OSL 128).
- Investigacion en cuantizacion bfp8: el paquete referencia metricas de divergencia KL y answer-check, por lo que sirve como base para estudiar el impacto de la cuantizacion block floating point en tareas de traduccion.

## Benchmarks y rendimiento

La model card publica datos de rendimiento de inferencia (no de benchmarks academicos tipo MMLU o HumanEval):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 315,5 | 1.622,6 | 28,07 | 53,2 | 1,868 | 1 chip, bfp8-packed (d4096: 25,88) |
| p300 | 512 | 128 | 1 | 94,6 | 5.414,2 | 38,80 | 107,8 | 2,743 | 2 chips, bfp8-packed (d4096: 36,04) |
| p300x2 | 512 | 128 | 1 | 84,7 | 6.046,8 | 41,55 | 190,5 | 4,551 | 4 chips, bfp8-packed (d4096: 38,19) |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn==0.83.0). Los datos de divergencia KL y precision de answer-check se remiten al repositorio Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Blackhole P150 (una chip) o configuraciones p300 (2 chips) y p300x2 (4 chips); la medica se realizo en QuietBox 2 (4x Blackhole p300c, 180 W TDP).
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11 y tt-model-manager; install.sh instala SFPI 7.96.0 en el venv del bundle si es necesario.
- Peso en disco: pesos bfp8-packed de 8,48 GB.
- Consumo medido: 53,2 W en p150, 107,8 W en p300 y 190,5 W en p300x2.
- No aplica VRAM de GPU; el modelo no se ejecuta en CUDA. No hay datos de despliegue con vLLM en GPU en la informacion disponible, aunque la etiqueta vllm aparece en los tags del repositorio.
- Latencia y throughput: TTFT de 315,5 ms (p150) a 84,7 ms (p300x2); generacion de 28,07 (p150) a 41,55 tokens/s (p300x2) con ISL 512 y OSL 128.
- Arranque: la primera ejecucion tardo 7 minutos en 4 nucleos de un Ryzen 9 9950X por la compilacion de kernels TT-NN; los siguientes arranques tardaron 54 segundos.

## Comparativa con modelos similares

No se han proporcionado datos suficientes para comparar con modelos equivalentes en silicio Tenstorrent. Como referencia del ecosistema de traduccion, se puede comparar con el propio modelo base tencent/Hy-MT3-7B, aunque no hay metricas comparables publicadas en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-7B-tt-model | 7B (bfp8-packed) | 4224 | Apache-2.0 | Blackhole P150 / p300 / p300x2 | Hugging Face, 0 descargas |
| tencent/Hy-MT3-7B (base) | 7B | no disponible | Apache-2.0 | GPU convencional (no detallado) | Hugging Face |
| Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix (pesos) | 7B | no disponible | Apache-2.0 | Blackhole | Hugging Face |

## Limitaciones y advertencias

- El servidor es de peticion unica (max_num_seqs = 1): no soporta batching concurrente y la latencia puede degradarse bajo carga simultanea.
- Ventana de contexto limitada a 4224 tokens, inferior a la de muchos modelos de 7B orientados a generacion larga.
- Primera compilacion de kernels TT-NN lenta (7 minutos en 4 nucleos de Ryzen 9 9950X); requiere hardware Tenstorrent especifico, lo que limita su portabilidad.
- El bundle depende de versiones fijadas (ttnn 0.83.0, TT-KMD >= 2.11, SFPI 7.96.0): actualizar el stack puede romper la compatibilidad.
- Licencia Apache-2.0 heredada del modelo base; se debe verificar el cumplimiento de la licencia original de tencent/Hy-MT3-7B al redistribuir.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se han documentado sesgos conocidos, tasas de alucinacion ni cobertura de idiomas en la informacion disponible; al no existir evaluaciones academicas publicadas, el uso en produccion deberia ir acompanado de pruebas propias.
- La cuantizacion bfp8 puede introducir divergencia respecto al modelo base; la model card remite a un repositorio externo para datos de KL, pero no se ofrecen valores en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-tt-model
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Pesos Tenstorrent: https://huggingface.co/Xylolabs/Hy-MT3-7B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
