# Xylolabs/Qwen3-VL-2B-DX-M1

## Resumen

Qwen3-VL-2B-DX-M1 es un paquete de grafos compilados en formato DXNN v9 (INT8) y runtime de host para el decodificador de texto de Qwen/Qwen3-VL-2B-Instruct, orientado a aceleradores NPU DEEPX DX-M1. Lo publica Xylolabs y no es un modelo nuevo: es una cuantizacion y compilacion especifica de hardware del modelo base de Qwen, con 144 grafos de decodificacion y 112 grafos de prefill batcheado (S = 16) que se ejecutan como una unica particion NPU (NPU 1 / CPU 0) residente en 2,94 GiB de LPDDR5 del DX-M1.

Su relevancia es practica: permite ejecutar un modelo vision-lenguaje de 2B parametros (solo la torre de texto) en hardware de borde con NPU dedicada, con un throughput medido de 16,63 tokens por segundo y un TTFT de 882 ms para 128 tokens en una tarjeta DX-M1 M.2 sobre PCIe Gen3 x4. La cuantizacion usa INT8 en las proyecciones lineales de las 28 capas y en los 32 shards del LM-head, con un esquema de separacion de outliers (top-8 canales SwiGLU por token) que se calcula en FP32 en el host.

El paquete incluye manifiesto con digests SHA-256, metadatos de calibracion y datos de paridad frente a FP32, lo que facilita la verificacion en produccion. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3-VL-2B-Instruct), compilado a grafos DXNN v9 para NPU DEEPX DX-M1 |
| Parametros totales | 2B (modelo base Qwen3-VL-2B-Instruct); no disponible el desglose exacto en la informacion proporcionada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de quickstart usa `--ctx 320` |
| Tipos de cuantizacion | INT8 (pesos de proyecciones lineales y LM-head en DXNN v9, I/O de grafo en FP32); embeddings en BF16; normas, tablas RoPE y escalas en FP32; outliers SwiGLU en FP32 en host |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos `.dxnn` compilados (256 archivos) + pack de runtime de host (`dims.txt`, `outliers_wt.bf16`, `embed.bf16`, `host.f32`, `scales.f32`, etc.) + `manifest.json` + `fp32-parity.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-2B-Instruct, un transformer decoder de 2B parametros con 28 capas y LM-head con pesos atados (32 shards en esta compilacion). Xylolabs no entrena el modelo: cuantiza y compila el decodificador de texto a grafos DXNN v9 para la NPU DEEPX DX-M1. Las proyecciones lineales de las 28 capas y los 32 shards del LM-head usan pesos INT8; las entradas y salidas de grafo se mantienen en FP32.

La innovacion tecnica principal es el esquema de outliers: en la proyeccion `down` del MLP de cada capa, los 8 canales de entrada SwiGLU de mayor magnitud por token se enrutan a FP32 en el host usando columnas transpuestas en BF16 (`pack/outliers_wt.bf16`, 0,66 GiB de RAM de host), mientras el resto de canales se ejecuta en INT8 en la NPU. Los embeddings de token (`pack/embed.bf16`) permanecen en BF16. Esta separacion busca preservar la fidelidad numerica sin sacrificar el rendimiento de la NPU.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO en la informacion proporcionada; esos detalles corresponden al modelo base Qwen3-VL-2B-Instruct y no se incluyen en esta ficha.

## Capacidades

- Generacion de texto autoregresiva en el decodificador de Qwen3-VL-2B-Instruct, ejecutada sobre NPU DX-M1 con grafos precompilados.
- Decodificacion y prefill batcheado (S = 16) para reducir el tiempo hasta el primer token en prompts largos.
- Razonamiento y conversacion multi-turno, segun el formato de chat de Qwen (`<|im_start|>` / `<|im_end|>`).
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada (heredadas del modelo base, pero sin listado de idiomas).
- Capacidades de vision: la torre de vision no esta incluida en este paquete; solo se cubre el decodificador de texto.
- Tool calling / function calling: no disponible en la informacion proporcionada para este paquete.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada para este paquete.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de texto en dispositivos de borde con NPU DEEPX DX-M1: el paquete permite ejecutar un decodificador de 2B parametros en una tarjeta M.2 con 3,92 GiB de LPDDR5, con 2,94 GiB residentes y 16,63 tokens/s, adecuado para asistentes locales sin GPU.
- Asistentes conversacionales embebidos: el quickstart muestra un flujo de chat con tokenizador incluido y ventana configurable (`--ctx 320` en el ejemplo), util para dialogos cortos en kioscos, electrodomesticos o terminales industriales.
- Clasificacion y extraccion de informacion en texto: con 2B parametros y paridad de 95,77% top-1 frente a FP32 en WikiText-2, es viable para tareas de etiquetado y resumen en entornos con restricciones de memoria.
- Prototipado de pipelines VLM en hardware de bajo consumo: aunque la torre de vision no esta incluida, el decodificador puede combinarse con un codificador visual externo para experimentar con modelos vision-lenguaje en NPU.
- Validacion de cuantizacion en produccion: el paquete incluye `fp32-parity.json` (200/200 top-1, coseno medio 0,9999999999996) y `manifest.json` con digests SHA-256, lo que permite auditar la fidelidad numerica antes de desplegar.
- Evaluacion de rendimiento en NPU de borde: los datos de benchmarks (TTFT de 882 ms, TPOT de 60,14 ms, 1.891 ms de carga) sirven para dimensionar aplicaciones en tiempo real con presupuesto de latencia conocido.
- Despliegue en entornos Linux de 64 bits con runtime abierto: el repositorio `dx-open-runtime` se compila con CMake y se ejecuta contra `/dev/dxrt0`, lo que facilita la integracion en imagenes de contenedor o sistemas embebidos.

## Benchmarks y rendimiento

Datos medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, 3,92 GiB LPDDR5, host Ryzen 5 9600X) con `dx_open_vlm --outliers` (`EXEC_BATCH`) sobre `dxm1-open 3.2.0` (`exec_abi=3`), prompt de texto de 128 tokens, 128 tokens de salida greedy, mediana de 10 ejecuciones:

| Metrica | Valor |
|---|---|
| Grafos compilados | 144 decode + 112 prefill (S = 16), 256/256 en NPU 1 / CPU 0 (`dx-com 2.5.1`) |
| Memoria residente en DX-M1 | 2,94 GiB con prefill batcheado (75,0% de 3,92 GiB de LPDDR5) |
| Tiempo de carga del modelo | 1.891 ms (con grafos de prefill) |
| TTFT con prefill batcheado (128 tokens) | 882,0 ms (S = 16) |
| Throughput de decodificacion | 16,63 tokens/s (60,14 ms por token TPOT, 6,07 ms de calculo en host incluyendo separacion de outliers) |
| Paridad WikiText-2 frente a FP32 (4.088 filas) | 0,00699 KL, 95,77% (3.915/4.088) top-1, 17,00 PPL |
| Paridad de chat con 8 prompts frente a FP32 (291 filas) | 0,01441 KL, 97,94% (285/291) top-1, 10,32 PPL |
| Comprobacion greedy de 33 items | 29/33 correctas frente a 30/33 en BF16 (0 regresiones, 0 rotas) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4, firmware 2.7.6), con 3,92 GiB de LPDDR5; el paquete ocupa 2,94 GiB residentes con prefill batcheado.
- Host Linux de 64 bits con acceso a `/dev/dxrt0`; el ejemplo usa un Ryzen 5 9600X y 6 hilos.
- RAM de host adicional: 0,66 GiB para `pack/outliers_wt.bf16` y espacio para el pack de runtime; el repositorio completo ocupa 4,5 GB.
- No cabe en GPU consumer: el formato `.dxnn` esta compilado para la NPU DX-M1 y no es ejecutable en CUDA, ROCm ni en CPU generica.
- Opciones de despliegue: `dx-open-runtime` (compilado con CMake, `-DDX_OPEN_NATIVE=ON`) y el binario `dx_open_vlm`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput medidos: 16,63 tokens/s de decodificacion, 60,14 ms por token, 882,0 ms de TTFT con prefill batcheado de 128 tokens y 1.891 ms de carga del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-DX-M1 (este) | 2B (solo decodificador de texto) | no disponible | 16,63 tokens/s en DX-M1; 95,77% top-1 frente a FP32 en WikiText-2 | Apache 2.0 | Hugging Face, requiere NPU DX-M1 y `dx-open-runtime` |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, ejecutable en GPU/CPU con frameworks estandar |
| Alternativas de 2B en formato GGUF/INT8 para CPU o GPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada; la comparativa se limita al modelo base y a la ausencia de alternativas documentadas en esta ficha.

## Limitaciones y advertencias

- Solo incluye el decodificador de texto: la torre de vision de Qwen3-VL-2B-Instruct no esta incluida, por lo que no se pueden procesar imagenes con este paquete.
- Dependencia fuerte de hardware: los grafos `.dxnn` solo se ejecutan en NPU DEEPX DX-M1 con firmware 2.7.6 y el runtime `dx-open-runtime`; no hay portabilidad a GPU o CPU.
- Cuantizacion INT8 con separacion de outliers: aunque la paridad es alta (95,77% top-1 en WikiText-2, 97,94% en chat), existe una perdida medible frente a FP32 y BF16 (29/33 frente a 30/33 en la comprobacion greedy).
- Riesgo de alucinacion: inherente a un modelo de 2B parametros; no se han publicado evaluaciones de factualidad en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan del modelo base Qwen3-VL-2B-Instruct.
- Idiomas soportados: no disponibles en la informacion proporcionada; no se garantiza cobertura multilingue mas alla de lo que soporte el modelo base.
- Longitud de contexto: no disponible; el ejemplo de quickstart usa `--ctx 320`, lo que sugiere ventanas cortas en el uso documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el archivo NOTICE con la modificacion de Jiyong Youn (Xylolabs Inc.).
- Caveat de produccion: el paquete tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-14; conviene validar el runtime y los grafos en el entorno objetivo antes de desplegar.
- El calculo en host de la separacion de outliers anade 6,07 ms por token y requiere 0,66 GiB de RAM adicional; en hosts lentos puede convertirse en cuello de botella.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct/tree/89644892e4d85e24eaac8bacfd4f463576704203
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks: BENCHMARKS.md (enlazado desde la model card del repositorio)
- Manifiesto: MANIFEST (enlazado desde la model card del repositorio)
- Datos cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
