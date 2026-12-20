# Xylolabs/LFM3-1.7B-tt-model

## Resumen

LFM3-1.7B-tt-model es un paquete de despliegue, no un modelo entrenado desde cero: empaqueta los pesos del modelo base LiquidAI/LFM3-1.7B en formato bfp8 junto con scripts y manifiestos para ejecutarlo sobre aceleradores Tenstorrent Blackhole (un chip P150) mediante el stack tensix-runner, tensix-kernels y ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su proposito es permitir la inferencia del LFM3-1.7B en hardware Tenstorrent sin pasar por CUDA.

El modelo base, LiquidAI/LFM3-1.7B, es un modelo de generacion de texto de 1.700 millones de parametros, y esta variante se distribuye con cuantizacion bfp8 (2,10 GB de pesos) y un limite de contexto configurado de 4.224 tokens en el servidor. La relevancia de esta ficha es acotada: es un artefacto de portabilidad de hardware, con 0 descargas y 0 likes en el momento de la consulta, y no aporta mejoras de calidad respecto al modelo original.

La informacion disponible es muy limitada: la model card describe el procedimiento de despliegue, los requisitos de software y una tabla de rendimiento, pero no detalla la arquitectura interna, los datos de entrenamiento ni resultados de benchmarks de calidad. Todo lo que no figure en la informacion proporcionada se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM3-1.7B; la model card no describe la arquitectura interna) |
| Parametros totales | 1,7 mil millones (segun el nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp8 (block floating point de 8 bits) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (pesos del modelo base); scripts y manifiesto del bundle bajo Apache-2.0 |
| Formato de pesos | Pesos bfp8 servidos desde Xylolabs/LFM3-1.7B-Tenstorrent-Tensix (2,10 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card de esta variante solo documenta el empaquetado para hardware Tenstorrent: pesos en bfp8 cargados desde el repositorio Xylolabs/LFM3-1.7B-Tenstorrent-Tensix (revision `05e5465b96cf`, directorio `bfp8/`, 2,10 GB), ejecutados con tensix-runner y tensix-kernels sobre ttnn 0.83.0.

Como innovacion tecnica destacable, el bundle incluye compilacion de kernels TT-NN por longitud de prompt en un directorio `.tt-cache` en el primer arranque, lo que implica un coste inicial de compilacion a cambio de ejecucion posterior en el chip Blackhole. El servidor HTTP es compatible con la API de OpenAI y soporta un unico request concurrente (`max_num_seqs = 1`). No se dispone de datos sobre tecnicas de decodificacion especulativa, atencion lineal ni otras optimizaciones del modelo base.

## Capacidades

- Generacion de texto en ingles y otros idiomas no especificados (idiomas no disponibles en la ficha).
- Servidor HTTP compatible con la API de OpenAI, con endpoint de chat completions.
- Soporte de tool calling: la model card incluye el comando `tt-model check --tools`, lo que indica verificacion de function calling en el bundle.
- Inferencia en un unico chip Tenstorrent Blackhole P150.
- Ejecucion mediante `tt-model pull`, `tt-model serve`, `tt-model check` y `tt-model stop` del gestor tt-model-manager.
- No se documentan capacidades de vision, audio, modo thinking ni razonamiento multi-paso especificas.

## Casos de uso

- Despliegue de un modelo de 1,7B en hardware Tenstorrent: el bundle permite servir LFM3-1.7B en un chip Blackhole P150 sin GPU NVIDIA, usando `tt-model serve` y un cliente compatible con OpenAI. Es adecuado para equipos que ya disponen de hardware Tenstorrent y quieren evaluar modelos de lenguaje en el.
- Pruebas de integracion de tool calling en entornos Tenstorrent: el comando `tt-model check --tools` valida el soporte de function calling, util para pipelines de agentes que necesitan verificar el contrato de herramientas antes de desplegar.
- Evaluacion comparativa de cuantizacion bfp8: al estar los pesos en bfp8 y existir un repositorio asociado con medidas de divergencia KL y precision de respuesta, el bundle sirve para estudiar el impacto de la cuantizacion bfp8 frente a los pesos del modelo base.
- Prototipado de asistentes de texto con contexto medio (hasta 4.224 tokens): adecuado para tareas de resumen, clasificacion o generacion de respuestas cortas en un entorno de un solo usuario, dado el limite `max_num_seqs = 1`.
- Demostraciones locales en QuietBox 2: la model card indica que las medidas se tomaron en un QuietBox 2 con 4 chips Blackhole p300c, por lo que el bundle es util para demos en ese hardware con un chip dedicado.
- Banco de pruebas de rendimiento de kernels TT-NN: la tabla de rendimiento (TTFT, prefill y generacion por token) permite comparar versiones de ttnn y de kernels en el mismo chip.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento de inferencia, no de calidad del modelo:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 63,8 | 8.027,8 | 86,84 | 56,2 | 0,622 | 1 chip bfp8 (d4096: 82,63) |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Para divergencia KL y precision de respuesta, la model card remite al repositorio Xylolabs/LFM3-1.7B-Tenstorrent-Tensix.

## Requisitos de hardware

- Hardware obligatorio: un chip Tenstorrent Blackhole P150; la model card indica Linux x86_64 y TT-KMD >= 2.11.
- Memoria: los pesos bfp8 ocupan 2,10 GB; no se indica VRAM ni memoria de dispositivo adicional necesaria.
- GPU: no aplica; el bundle no esta pensado para GPUs NVIDIA o AMD.
- No cabe en GPU consumer porque no se ejecuta en GPU: requiere el chip Blackhole.
- Despliegue: `tt-model pull Xylolabs/LFM3-1.7B-tt-model --with-weights`, `tt-model serve ... --port 20000`, con tt-model-manager, tensix-runner, tensix-kernels y ttnn 0.83.0. El `install.sh` provisiona SFPI 7.96.0 en el venv del bundle si es necesario.
- Rendimiento medido: con ISL 512 y OSL 128, un usuario, TTFT de 63,8 ms, 8.027,8 tok/s de prefill, 86,84 tok/s de generacion, 56,2 W y 0,622 J/token.
- Limitacion de concurrencia: `max_num_seqs = 1` y `max_model_len = 4224`.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, con latencia inicial adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM3-1.7B-tt-model | 1,7B (bfp8) | 4.224 tokens | Tenstorrent Blackhole P150 | lfm1.0 (pesos) / Apache-2.0 (scripts) | Hugging Face, 0 descargas |
| LiquidAI/LFM3-1.7B | 1,7B | No disponible | GPU convencional | lfm1.0 | Hugging Face (modelo base) |
| Xylolabs/LFM3-1.7B-Tenstorrent-Tensix | 1,7B (bfp8) | No disponible | Tenstorrent Blackhole | No disponible | Hugging Face (repositorio de pesos) |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente al modelo base ni frente a otras alternativas de 1,7B.

## Limitaciones y advertencias

- Servidor de un solo request (`max_num_seqs = 1`): no apto para cargas concurrentes ni produccion multiusuario sin capa de encolado.
- Contexto maximo de 4.224 tokens, inferior al de muchos modelos de su tamano.
- La compilacion de kernels TT-NN por longitud de prompt en el primer arranque anade latencia inicial y consume espacio en `.tt-cache`.
- Requiere hardware Tenstorrent Blackhole P150 y Linux x86_64; no es portable a GPU sin usar el modelo base.
- Licencia lfm1.0 para los pesos: deben revisarse las restricciones de uso comercial del modelo base antes de desplegar en produccion.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Sin datos publicados sobre sesgos, riesgo de alucinacion, idiomas soportados ni calidad en benchmarks; no se recomienda su uso en produccion sin evaluacion propia.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta: ecosistema y soporte muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-tt-model
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/LFM3-1.7B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (imagenes y assets): https://github.com/XylolabsInc/tensix-bfp-gptq
