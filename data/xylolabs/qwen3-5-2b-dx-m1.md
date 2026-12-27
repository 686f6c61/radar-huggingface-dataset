# Xylolabs/Qwen3.5-2B-DX-M1

## Resumen

Qwen3.5-2B-DX-M1 es una compilacion de grafos DXNN del modelo Qwen/Qwen3.5-2B, publicada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No se distribuyen pesos en sentido clasico: el repositorio contiene grafos compilados para el acelerador (feed-forward de 6 bits, LM head de 6 bits, atencion y proyecciones DeltaNet en INT8, grafos de prefill de 16 tokens y un codificador de vision INT8 de 99 grafos a 448x448), mientras que el host ejecuta embeddings, normalizaciones, recurrencia DeltaNet, atencion y muestreo.

El modelo hereda la naturaleza vision-language de su base (pipeline image-text-to-text) y su licencia Apache 2.0. Es relevante porque demuestra una via de despliegue de un VLM de unos 2.000 millones de parametros en hardware de borde con NPU dedicada, con metricas publicadas de 21,3 tok/s en decodificacion y 747 ms de TTFT sobre un M.2 PCIe 3.0 x4, ademas de una verificacion de fidelidad numerica frente a BF16 (KL de 0,0102 en WikiText-2 y 21/33 respuestas correctas sin perdidas frente a la referencia).

El proyecto es una iniciativa comunitaria independiente, no afiliada a DEEPX Co., Ltd., y el repositorio tiene 4,3 GB de tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida con capas DeltaNet y atencion, encoder de vision; compilada a grafos DXNN para NPU DX-M1 |
| Parametros totales | 2B (modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | Contexto de ejecucion configurable; benchmarks publicados con `--ctx 512` y `--ctx 1024` |
| Tipos de cuantizacion | Feed-forward 6 bits, LM head 6 bits, atencion y proyecciones DeltaNet INT8, encoder de vision INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (`graphs/`), paquete `pack/`, `vision/`; runtime Rust `dx-open-runtime` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B combina recurrencia DeltaNet con mecanismos de atencion, y el paquete DX-M1 divide la ejecucion entre la NPU y el host: la NPU ejecuta los grafos DXNN compilados (feed-forward, LM head, proyecciones y atencion en INT8, encoder de vision de 99 grafos), mientras que el host se encarga de embeddings, normalizaciones, recurrencia DeltaNet, atencion y muestreo. El prefill se realiza con grafos de 16 tokens y el encoder de vision procesa entradas de 448x448 en INT8 (323 MiB).

No se publican en la informacion disponible datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO. El proceso de compilacion y cuantizacion se apoya en la cadena de herramientas de Xylolabs (tensix-bfp-gptq, dx-open-runtime y el driver dxm1-open), y la fidelidad resultante se verifica contra BF16 con las metricas de KL y acierto top-1 incluidas en la model card.

## Capacidades

- Generacion de texto autoregresiva con decodificacion token a token (21,3 tok/s medidos en DX-M1 M.2).
- Comprension de imagen y texto (pipeline image-text-to-text) mediante el encoder de vision INT8 de 448x448.
- Ejecucion de prefill en grafos de 16 tokens y contexto configurable por linea de comandos.
- Integracion con `dx-open-runtime` y el driver `dxm1-open` sobre Linux.
- Soporte de multiples cuantizaciones especializadas por componente (6 bits en feed-forward y LM head, INT8 en atencion y proyecciones).
- Verificacion de fidelidad numerica frente a BF16 documentada (KL y top-1 en WikiText-2 y chat).
- No se documentan: tool calling, function calling, modo razonamiento explicito, audio, agentes multi-paso ni soporte multilingue detallado.

## Casos de uso

- Inferencia de vision-lenguaje en dispositivos de borde: el paquete ejecuta tanto el encoder de vision como el modelo de lenguaje en una NPU DX-M1 con 2,72 GiB de grafos, adecuado para entornos con limitaciones de espacio y consumo.
- Analisis de imagenes en tiempo real: el encoder de vision procesa 448x448 en 190 ms en NPU (1,27 s de tiempo total), lo que permite clasificacion o descripcion de imagenes en aplicaciones de camara o control industrial.
- Asistentes locales sin conexion: con 21,3 tok/s y 747 ms de TTFT, el modelo es apto para interfaces conversacionales en local con contexto configurado entre 512 y 1024 tokens.
- Validacion de pipelines de cuantizacion: el paquete sirve como referencia para evaluar la perdida de fidelidad de la cuantizacion 6 bits/INT8 frente a BF16, con KL de 0,0102 en WikiText-2 y 21/33 respuestas correctas identicas a la referencia.
- Prototipado de despliegue NPU para desarrolladores: el flujo documentado (descarga con `hf download`, compilacion de `dx_open_vlm` con Cargo y ejecucion con `--pack`, `--graphs`, `--ids` y `--ctx`) permite reproducir la inferencia completa en Linux.
- Investigacion en arquitecturas hibridas DeltaNet: al mantener la recurrencia DeltaNet en el host y las proyecciones en NPU, el paquete permite estudiar el reparto de cargas entre NPU y CPU en modelos hibridos.

## Benchmarks y rendimiento

Datos publicados por el autor para DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, `dxm1-open 3.2.2`, <= 70 °C: prompt de 128 tokens de WikiText-2 mas 128 tokens greedy (media de 2 ejecuciones, 2026-12-23, `--ctx 512`, firmware 2.8.1, `dx-open-runtime` v0.5.0). KL y respuestas tras prompt: firmware 2.7.6, `17cf5df`. Encoder de vision: firmware 2.7.6, en la tarjeta frente a PyTorch FP32.

| Metrica | Valor |
|---|---:|
| Decodificacion | 21,3 tok/s (47,01 ms/tok) |
| TTFT (`dx-open-runtime` v0.7.0, mediana de 4 ejecuciones) | 747 ms |
| Grafos en NPU | 2,72 GiB (104 de decodificacion, 96 de prompt) |
| WikiText-2 KL / top-1 | 0,0102 / 94,8% |
| Chat KL / top-1 | 0,0077 / 96,8% |
| Verificacion de respuestas | 21/33 (BF16: 21/33, ninguna perdida) |
| Encoder de vision (448x448, `vision/`, 99 grafos) | 190 ms en NPU / 1,27 s de tiempo total (323 MiB, cos 0,962-0,970) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Acelerador necesario: DEEPX DX-M1 en formato M.2 (PCIe 3.0 x4) con el driver `dxm1-open` y `dx-open-runtime` v0.7.0.
- Memoria para grafos en NPU: 2,72 GiB (104 grafos de decodificacion, 96 de prompt); el repositorio completo ocupa 4,3 GB y el encoder de vision 323 MiB.
- Host: CPU x86 con Linux; la ejecucion del host requiere compilar `dx_open_vlm` con Cargo (`cargo build --release --locked`) y disponer de Python con el paquete `tokenizers<1`.
- No es un modelo para GPU de consumo: la inferencia esta pensada para la NPU DX-M1, y no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput publicados: 21,3 tok/s en decodificacion, TTFT de 747 ms, 190 ms en NPU para el encoder de vision.
- Restricciones termicas del benchmark: temperatura inferior o igual a 70 °C.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-DX-M1 | 2B | Configurable (512-1024 en benchmarks) | 21,3 tok/s, TTFT 747 ms en DX-M1 | Apache 2.0 | Grafos DXNN en Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | No disponible | Apache 2.0 | Pesos en Hugging Face |
| Modelos VLM de 2B en borde | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de rendimiento del modelo base Qwen3.5-2B ni de alternativas de la misma categoria para una comparativa cuantitativa.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Riesgo de alucinacion: no se publican evaluaciones especificas; la verificacion de respuestas (21/33) solo compara frente a BF16, no frente a correccion factual.
- Idiomas soportados: no disponible, por lo que no puede confirmarse el comportamiento multilingue.
- Licencia Apache 2.0, con aviso de marcas: el proyecto no esta afiliado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de esa empresa.
- El despliegue exige hardware DEEPX DX-M1 y el driver `dxm1-open`; no es portable a GPU o CPU sin recompilar.
- Los benchmarks se han obtenido con firmware y versiones concretas (2.7.6/2.8.1, `dx-open-runtime` v0.5.0/v0.7.0) y en condiciones termicas controladas; los resultados pueden variar con otras versiones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- La exactitud del encoder de vision frente a FP32 se situa en una similitud coseno de 0,962-0,970, con perdida de precision asociada a la cuantizacion INT8.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-2b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-2B-DX-M1/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-2B-DX-M1/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3.5-2B-DX-M1/blob/main/NOTICE
