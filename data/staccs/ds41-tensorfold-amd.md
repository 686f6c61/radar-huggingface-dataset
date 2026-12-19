# staccs/ds41-tensorfold-amd

## Resumen

`staccs/ds41-tensorfold-amd` es un paquete de artefactos de despliegue (kernels HIP, binario de servicio e imágenes compiladas) publicado por el usuario `staccs` para ejecutar de forma íntegramente residente el modelo `DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal` en formato GGUF, un MoE de clase 763B de parámetros y 103.425.694.816 bytes, sobre una única iGPU AMD gfx1151 (Strix Halo) con un pool de 115,8 GB. No se trata de un modelo de pesos nuevo, sino de un repositorio de soporte de inferencia: el modelo base declarado es `staccs/DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal-GGUF` y la librería asociada es `tensorfold`.

El interés del repositorio reside en la ingeniería de rendimiento: consigue cargar las 40 capas más la cabeza de salida sin offload a CPU ni streaming de capas (16,4 GB de pool libres tras la carga) y pasa de 333 ms/token (3,0 tok/s) a 160 ms/token (6,25 tok/s) mediante proyecciones VQ split-K, una puerta engram split-K con resultado bit-idéntico, redondeo bf16 en dispositivo y la eliminación de 256 KB de tráfico paginable por capa entre GPU y host.

La licencia declarada es MIT y el tamaño del repositorio es de 0,0 GB, ya que solo contiene código y artefactos binarios, no los pesos. El repositorio no declara pipeline, idiomas ni métricas de evaluación, y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (clase 763B) según la model card; arquitectura interna del transformer no detallada |
| Parametros totales | Clase 763B (modelo base); tamaño del GGUF: 103.425.694.816 B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona una ventana de 512 tokens en la lane de API) |
| Tipos de cuantizacion | GGUF cuantizado del modelo base; la model card referencia kernels `q4-wave` y proyecciones VQ |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (pesos del modelo base); el repositorio contiene kernels HIP (`.hip`), imágenes `.co` para hipRTC gfx1151, binario `ds41-serve.exe` y front-end `tf_serve_resident.py` |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base. Lo que sí describe es la arquitectura de ejecución: un bucle de capas de un solo token (prefill y decode comparten el mismo coste, ~195 ms/posición en prefill), 40 capas más cabeza residentes en memoria de la iGPU, enrutamiento MoE top-k calculado en host con resultado exacto, una ventana de atención deslizante (SWA) y una "puerta engram" de 6144 columnas.

Las innovaciones técnicas documentadas son de implementación de kernels en HIP: `tf_dsv41_vq_project_fast` (un warp por fila en lugar de un hilo por fila, con 2304 pasos seriales en la referencia, que reduce la fase de expertos de 88 a 30 ms), `tf_ds41_engram_project_fast` (cuatro lanes por fila repartiendo clases de residuo de las sumas parciales `(s0+s1)+(s2+s3)`, con suma bit-idéntica, que reduce la fase engram de 62 a 34 ms), redondeo bf16 en dispositivo, una proyección mHC en f64 de 4 lanes y el mantenimiento del producto de atención en dispositivo, que elimina 256 KB de tráfico paginable por capa y baja el coste de 464 a 160 ms/token. También se documentan experimentos revertidos: una reescritura del kernel SWA que respondía 38 en lugar de 43 sin ganancia de velocidad, y un gather de expertos fusionado en 6 bloques que abortaba en `Gpu.init` con código de salida 2816.

## Capacidades

- Generación de texto autoregresiva mediante un front-end compatible con la API de OpenAI en el puerto 8008 (modelo expuesto como `local-ds41`).
- Razonamiento aritmético y factual básico verificado en la model card: `12+31` devuelve `43` y `Paris` devuelve `Paris` a través de la lane de API.
- Ejecución de MoE con enrutamiento top-k exacto en host.
- Atención con ventana deslizante (SWA) y mecanismo "engram" propietario del modelo base.
- Soporte de tool calling, function calling, agentes, multimodalidad o modo de razonamiento explícito: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local de un MoE de clase 763B en una única iGPU Strix Halo: el caso principal del repositorio, que permite servir el modelo completo sin offload a CPU ni streaming de capas, con 40/40 capas residentes y 16,4 GB de pool libres.
- Servicio de chat compatible con OpenAI en estación de trabajo: `tf_serve_resident.py` expone el modelo en `127.0.0.1:8008` como `local-ds41`, de modo que clientes existentes que hablan el protocolo de OpenAI pueden conectarse sin adaptadores.
- Investigación de kernels HIP para gfx1151: los ficheros `serve_kernels.hip` y `swa_decode_fast.hip` sirven como base reproducible para experimentar con proyecciones VQ, puertas engram y redondeo bf16 en dispositivo.
- Benchmarking de latencia en hardware de consumo: el repositorio incluye un desglose medido por fase (attn 65, exp 31, fin 31, eng 22, route 18, head 2 ms) que permite atribuir cuellos de botella y comparar cambios de kernel.
- Despliegue de un modelo abliterated para evaluación de seguridad: el modelo base es una variante abliterated, útil en entornos de investigación controlados para estudiar el efecto de la eliminación de rechazos.
- Integración en pipelines de generación por lotes con presupuesto de tokens: el worker en bruto `ds41-serve.exe` acepta frames por stdin (longitud u32 LE más `<budget> <prompt>`, con saltos de línea como 0x01), lo que facilita la automatización de peticiones por lotes sin capa HTTP.
- Conmutación entre modelos en una misma máquina: los scripts `lane-switch.ps1` y `start-lane-resident.ps1` permiten alternar entre la lane de DS41 (99 GB) y una lane de Qwen4 (25 GB) sobre el mismo pool de 115,8 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos son de rendimiento de inferencia en el equipo del autor (31,6 GB de RAM y 96 GB de pagefile):

| Etapa | Valor medido |
|---|---|
| Decode (ventana de 512 tokens, lane de API) | 160 ms/token = 6,25 tok/s |
| Prefill | ~195 ms/posición (prefill equivalente a decode: el bucle de capas es de un solo token) |
| Carga | 74-92 s para 40 capas más cabeza |
| Presupuesto por token | attn 65 · exp 31 · fin 31 · eng 22 · route 18 · head 2 ms |
| Histórico de la sesión | 333 ms/token (3,0 tok/s) al inicio; 160 ms/token tras los cambios |
| A/B tras seis cargas de 99 GB | 420-466 ms/token con el mismo binario (degradación de la GPU) |

## Requisitos de hardware

- VRAM/pool estimado: 99 GB para los pesos del GGUF de 103.425.694.816 B; el autor usa un pool de 115,8 GB en una iGPU gfx1151 (Strix Halo), con 16,4 GB libres tras la carga.
- GPU recomendada: iGPU AMD gfx1151 (Strix Halo). No hay datos para A100, H100 ni RTX 4090; el binario y las imágenes `.co` están compilados para gfx1151 con hipRTC y enlazan `amdhip64_7.dll`.
- Cabe en GPU de consumo: solo en el caso concreto de Strix Halo con pool de 115,8 GB; no cabe en GPUs de consumo con 24 GB o menos.
- Memoria del sistema: 31,6 GB de RAM y 96 GB de pagefile en el equipo medido. El pagefile actúa como "commit ticket", no como swap: cada `hipMalloc` consume commit de Windows y una provisión insuficiente provoca bugcheck `0x119` (`VIDEO_SCHEDULER_INTERNAL_ERROR`).
- Opciones de despliegue: `ds41-serve.exe` (binario de servicio, build ReleaseFast `164688ea`), front-end `tf_serve_resident.py` en el puerto 8008, worker en bruto por stdin, y los scripts `start-lane-resident.ps1` y `lane-switch.ps1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 160 ms/token (6,25 tok/s) en decode con ventana de 512 tokens; prefill ~195 ms/posición; carga de 74-92 s. La GPU se degrada tras cargas repetidas de 99 GB (de 160 a 420-466 ms/token tras seis cargas con el mismo binario).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (MoE de clase 700B en local) ni métricas de calidad que permitan una comparación. El único contraste mencionado es operativo: la lane de DS41 ocupa 99 GB frente a los 25 GB de una lane de Qwen4 sobre el mismo pool de 115,8 GB, y solo cabe una a la vez.

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo kernels, binarios e imágenes compiladas; para usarlo hay que obtener el GGUF del modelo base `staccs/DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal-GGUF`.
- El modelo base es una variante "abliterated", lo que implica que se han eliminado o debilitado los mecanismos de rechazo; no es adecuado para despliegues orientados a usuarios finales sin filtros adicionales.
- Solo existe soporte compilado para gfx1151 (Strix Halo) con `amdhip64_7.dll`; no hay rutas para CUDA ni para otras arquitecturas AMD documentadas.
- El bucle de capas es de un solo token, por lo que el prefill cuesta lo mismo por posición que el decode (~195 ms/posición): los prompts largos son muy costosos.
- La GPU se degrada tras cargas repetidas de 99 GB (420-466 ms/token tras seis cargas); las mediciones A/B requieren un arranque limpio.
- El pagefile de 96 GB es obligatorio como commit de Windows; una provisión insuficiente provoca bugcheck `0x119`.
- La ventana de contexto efectiva no está documentada; la única referencia es una ventana de 512 tokens en la lane de API medida.
- No hay datos de sesgos, tasas de alucinación, idiomas soportados ni evaluación de calidad; la verificación de corrección se limita a dos casos (`12+31` y `Paris`).
- La licencia MIT del repositorio cubre los artefactos de despliegue, pero no se especifican las condiciones de uso comercial del modelo base.
- El repositorio tiene 0 descargas y 0 likes y no declara pipeline ni idiomas; el soporte de la comunidad es inexistente en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/ds41-tensorfold-amd
- Modelo base: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-pqhaz-lecore-vq11cal-GGUF
- Código upstream (rama `ds41-vq-serve-loop`, commit `164688ea`): https://github.com/staccDOTsol/TensorFold
- Sitio del autor (radio y reproductor embebido): https://fullstacc.fun
- Stream de la radio: https://fullstacc.fun/stream
