# xThr45hx/LFM2.5-8B-A1B-Tensor_G6

## Resumen

LFM2.5-8B-A1B-Tensor_G6 es un empaquetado del modelo LFM2.5-8B-A1B de LiquidAI, adaptado por el usuario xThr45hx para ejecutarse sobre la NPU del SoC Google Tensor G6 (presente en el Pixel 11). No se trata de un modelo nuevo, sino de una redistribucion de los pesos originales en formato GGUF con una cuantizacion especifica (expertos MoE en int4 por canal, con rotacion de Hadamard y GPTQ) y un conjunto de plantillas de kernels compiladas con el Tensor SDK de Google que permiten descargar las matmuls del modelo en la NPU del telefono.

El modelo base es un transformer con mezcla de expertos (MoE) de 8.467.856.832 parametros totales y aproximadamente 1.000 millones de parametros activos por token (de ahi el sufijo A1B), lo que lo situa en la categoria de modelos eficientes para inferencia en dispositivo. El empaquetado anade soporte para ejecutar en la NPU los expertos MoE, las capas densas, la cabeza de vocabulario de 128k tokens y, desde diciembre de 2026, parte de la atencion, manteniendo en CPU el KV cache, las normas, la convolucion corta, el router y la atencion de contexto corto.

Su relevancia es practica: demuestra que un modelo de ~8.5B parametros con ventana de contexto de 128k puede correr en un telefono con velocidades de decodificacion de 15-18 tokens por segundo y un consumo de CPU de aproximadamente 0,45 W, abriendo la puerta a asistentes locales sin conexion con privacidad total. La licencia es la LFM Open License v1.0 de LiquidAI, con umbral de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), base LFM2.5 de LiquidAI |
| Parametros totales | 8.467.856.832 |
| Parametros activos | Aproximadamente 1.000 millones (sufijo A1B; valor exacto no disponible) |
| Longitud de contexto | 128.000 tokens (vocabulario de 128k; contexto de entrenamiento del modelo base no disponible) |
| Tipos de cuantizacion | Expertos MoE en int4 por canal (Hadamard + GPTQ, almacenados como tensores Q4_0); resto de pesos y embeddings en BF16, cuantizados a int8 por canal en carga por el runtime |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (LiquidAI), con umbral de uso comercial |
| Formato de pesos | GGUF (5,8 GB), especifico para el backend NPU `ggml-g6npu` |

## Arquitectura y entrenamiento

El modelo base LFM2.5-8B-A1B es un transformer con mezcla de expertos desarrollado por LiquidAI. La arquitectura combina capas densas con capas MoE en las que solo se activan un subconjunto de expertos por token (cuatro expertos por token segun la model card del empaquetado), lo que reduce el coste computacional por token a pesar de los 8.467 millones de parametros totales. Incluye una cabeza de vocabulario de 128.000 tokens y seis capas de atencion segun los resultados publicados en el repositorio del runtime.

El empaquetado Tensor_G6 no reentrena el modelo: re-cuantiza los expertos con rotacion de Hadamard y GPTQ a int4 por canal y los almacena rotados, mantiene los pesos no expertos y los embeddings en BF16 desde los safetensors originales, y anade plantillas de programas NPU compiladas con el Tensor SDK de Google. El runtime (`pixel-tensor-npu`) es una extension de llama.cpp con backend `ggml-g6npu` que empaqueta los pesos en los layouts de la NPU en tiempo de carga. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y de un solo turno, con pipeline `text-generation`.
- Razonamiento multi-paso y conversacion multi-turno gracias a la ventana de contexto de 128k tokens.
- Ejecucion de los expertos MoE, capas densas y cabeza de vocabulario en la NPU del Tensor G6; atencion parcialmente descargada a NPU desde el 9 de diciembre de 2026.
- Soporte de plantillas Jinja (`--jinja`) en el servidor llama.cpp, lo que habilita tool calling y function calling si la plantilla del modelo base lo incluye.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; el empaquetado es solo de texto.

## Casos de uso

- Asistente personal offline en Pixel 11: el modelo corre integramente en el dispositivo con la NPU y la CPU, sin enviar datos a la nube, lo que permite conversaciones privadas con contexto largo (hasta 128k tokens) y un consumo de CPU de aproximadamente 0,45 W en decodificacion.
- Resumen y analisis de documentos largos en el telefono: con 128k tokens de contexto y atencion parcialmente descargada a NPU (prefill de 211,5 t/s en prompt de 4.136 tokens), se pueden procesar articulos, contratos o hilos de correo completos localmente.
- Busqueda semantica y respuesta sobre bases de conocimiento personales: el modelo puede indexar y consultar notas, correos o transcripciones almacenadas en el dispositivo, manteniendo los datos fuera de servidores externos.
- Prototipado de agentes locales: la integracion con llama-server y plantillas Jinja permite definir herramientas y flujos multi-paso que se ejecutan sin latencia de red, util para demos de asistentes que controlan apps del telefono.
- Investigacion en eficiencia de inferencia en edge: el empaquetado sirve como banco de pruebas para medir tecnicas de cuantizacion (Hadamard + GPTQ int4), descarga de atencion a NPU y gestion de energia en SoCs moviles.
- Generacion de texto asistida en aplicaciones Android: mediante el servidor llama.cpp expuesto localmente, apps de terceros pueden consumir el modelo para autocompletar, reescribir o traducir texto sin depender de APIs externas.
- Evaluacion de modelos MoE en hardware movil: investigadores pueden comparar el rendimiento del mismo modelo base en CPU estandar (LFM2.5-8B-A1B-GGUF de LiquidAI) frente a la version optimizada para NPU, con metricas de throughput y precision publicadas.

## Benchmarks y rendimiento

Los datos disponibles corresponden a mediciones del empaquetado en un Pixel 11 Pro XL, no a benchmarks academicos estandar del modelo base.

| Prueba | Resultado |
|---|---|
| `llama-bench` pp512 (app uid sin privilegios, SELinux enforcing) | 259,8 t/s |
| `llama-bench` tg32 | 17,35 t/s |
| Needle-in-a-haystack de 4.136 tokens (NPU) | prompt 211,5 t/s / generacion 13,7 t/s |
| Needle-in-a-haystack de 4.136 tokens (CPU estandar) | prompt 83,8 t/s / generacion 0,6 t/s |
| Decodificacion con `-t 1` y floor de frecuencia | 15,3-18,2 t/s, mediana 0,45 W de CPU |
| Decodificacion con `-t 4` | 14-15 t/s, 1,4-2,1 W |
| Prefill de prompt de 16k tokens con atencion en NPU | 87 s (frente a 232 s con atencion en CPU, 2,65x) |
| Decodificacion con atencion en NPU (16k tokens) | 66 ms/token (frente a 90 ms/token en CPU) |
| Precision de atencion en NPU | peor fila 0,991 de similitud coseno frente a atencion exacta |
| Programa de expertos en bucle | 4 expertos en una llamada NPU (88 a 22 llamadas por token), MoE -13 a -16 % en decodificacion y -13 a -36 % en prefill |
| Programas de atencion por lanes (un token, menos de 4.096 celdas) | 0,33 / 0,37 ms por llamada frente a 0,57 / 0,69 ms |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/dispositivo: el GGUF pesa 5,8 GB; requiere un dispositivo con Google Tensor G6 (Pixel 11) y acceso a la NPU mediante root o una app uid en la allowlist de EdgeTPU.
- GPU recomendadas: no aplica; el empaquetado esta disenado exclusivamente para la NPU del Tensor G6. No funciona correctamente en llama.cpp estandar de CPU porque los expertos estan rotados.
- Cabe en GPU consumer: no; esta pensado para movil. Para uso en escritorio o servidor debe usarse el GGUF oficial de LiquidAI.
- Opciones de despliegue: llama.cpp compilado con el backend `ggml-g6npu` (script `llama/wire_g6npu.sh`, flag `-DGGML_G6NPU=ON`) y el runtime `pixel-tensor-npu`; servidor mediante `llama-server` con plantillas Jinja.
- Latencia y throughput: prefill de 259,8 t/s (pp512) y decodificacion de 17,35 t/s (tg32) en `llama-bench`; 15,3-18,2 t/s en decodificacion real con un hilo de CPU y floor de frecuencia; 13,7 t/s en generacion con needle-in-a-haystack de 4.136 tokens.
- Variables de entorno relevantes: `G6NPU_EXPERTS=rot`, `G6NPU_ATTN=1`, `G6NPU_KERNELS`, `G6_MPS`, `G6_WL_TPU`, `G6_WL_MEM`, `LLAMA_MMAP_NO_PREFETCH=1`, `GGML_CPU_TASKS_SMALL`, `OMP_WAIT_POLICY=passive`.
- Flags de ejecucion: `-t 1 -tb 4 -C 0x3c --cpu-strict 1 --no-repack -fa on -ctk turbo3 -ctv turbo3 --jinja`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-Tensor_G6 (este) | 8,47B totales, ~1B activos | 128k | LFM Open License v1.0 | Hugging Face, solo NPU Tensor G6 | Cuantizado int4 por canal, kernels NPU propietarios |
| LiquidAI/LFM2.5-8B-A1B | 8,47B totales, ~1B activos | 128k | LFM Open License v1.0 | Hugging Face (safetensors) | Modelo base original, uso general en GPU/CPU |
| LiquidAI/LFM2.5-8B-A1B-GGUF | 8,47B totales, ~1B activos | 128k | LFM Open License v1.0 | Hugging Face (GGUF) | Version GGUF oficial para CPU con llama.cpp |

No se dispone de datos de benchmarks academicos del modelo base en la informacion proporcionada, por lo que no es posible comparar rendimiento numerico con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El GGUF esta disenado exclusivamente para el backend NPU `ggml-g6npu`; con llama.cpp estandar de CPU produce salidas incorrectas porque los expertos estan rotados con Hadamard.
- Requiere un Google Pixel 11 con Tensor G6 y acceso a la NPU mediante root o una app uid en la allowlist de EdgeTPU; no es portable a otros dispositivos.
- Las plantillas de kernels NPU fueron compiladas con el Tensor SDK de Google y no estan cubiertas por la licencia MIT del runtime, lo que puede restringir su redistribucion o uso comercial.
- La licencia LFM Open License v1.0 incluye un umbral de uso comercial; debe revisarse antes de desplegar en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos del modelo base no documentados en la informacion proporcionada.
- Idiomas soportados no especificados; el rendimiento fuera del ingles puede degradarse.
- El KV cache, las normas, la convolucion corta, el router y la atencion de contexto corto permanecen en CPU, lo que limita el throughput maximo y consume ciclos de CPU.
- En ejecucion con `-t 4` sin floor de frecuencia, los workers de OpenMP consumen 1,4-2,1 W adicionales; en frio el rendimiento arranca cerca de 19 t/s y luego se degrada por throttling termico.
- El modelo no incluye vision ni audio; es exclusivamente de texto.
- La fecha de creacion del repositorio (2026-12-08) y las actualizaciones posteriores indican un proyecto muy reciente, con posible inestabilidad en el runtime.

## Enlaces

- Hugging Face del empaquetado: https://huggingface.co/xThr45hx/LFM2.5-8B-A1B-Tensor_G6
- Modelo base en Hugging Face: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- GGUF oficial de LiquidAI para CPU: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-GGUF
- Runtime NPU (GitHub): https://github.com/xThr45hx-npu/pixel-tensor-npu
- Documentacion de resultados del runtime: `docs/RESULTS.md` en el repositorio de GitHub
- Licencia LFM Open License v1.0: archivo `LICENSE` en el repositorio de Hugging Face
