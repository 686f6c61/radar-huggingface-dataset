# Xylolabs/Ornith-1.5-9B-tt-model

## Resumen

Ornith-1.5-9B-tt-model es un paquete de despliegue listo para ejecutar el modelo Ornith-1.5-9B (desarrollado por ornith-ai) sobre hardware Tenstorrent Blackhole, publicado por Xylolabs. No es un entrenamiento nuevo, sino un artefacto de inferencia: agrupa scripts, servidor compatible con OpenAI y pesos cuantizados en formato bfp4 empaquetado que se cargan desde un repositorio complementario (Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix, commit b0c2a7070b5e, 9,65 GB).

Resuelve un problema concreto: la mayoría de los modelos de 9B se distribuyen para GPU NVIDIA o Apple Silicon, y no existe un camino sencillo para ejecutarlos en aceleradores Tensix. Este bundle lo permite mediante tensix-runner y tensix-kernels fijados a commits en install.sh, sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con OpenAI y utilizando tt-model-manager para gestionar descarga, arranque, verificación y parada del servicio.

Es relevante porque documenta rendimiento medido en placas Blackhole P150/P300 y TT-QuietBox 2 con telemetría hwmon a 4 Hz, lo que permite evaluar la viabilidad de inferencia local alternativa a GPU con cifras reales de TTFT, tokens por segundo y vatios por token. El modelo subyacente tiene 9B de parámetros, licencia MIT y contexto por defecto de 4.224 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (no se detallan capas ni dimensiones en la informacion disponible; los perfiles mencionan d4096) |
| Parametros totales | 9B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens por defecto (max_num_seqs: 1, un solo usuario) |
| Tipos de cuantizacion | bfp4 empaquetado (bfp4-packed) |
| Idiomas soportados | no disponible |
| Licencia | MIT para los pesos; Apache-2.0 para scripts y servidor del bundle |
| Formato de pesos | safetensors del modelo base convertidos a bfp4-packed en Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix (9,65 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de ornith-ai/Ornith-1.5-9B, un transformer de 9B de parámetros del que no se publica en la información disponible el número de capas, las dimensiones internas ni la composición del dataset de entrenamiento. Los perfiles de rendimiento del bundle indican una dimensión de modelo de 4096 (columna d4096), coherente con un transformer de tamaño medio.

La innovación relevante de este paquete no está en el entrenamiento sino en la adaptación a hardware: los pesos se almacenan en un formato bfp4 empaquetado (bloque de punto flotante de 4 bits) que se ajusta a la memoria de un chip Blackhole de 32 GB GDDR6, y se ejecutan con kernels tensix personalizados de Xylolabs. No se documentan etapas de RLHF, DPO ni decodificación especulativa; la inferencia se mide en modo decode simple sin MTP.

## Capacidades

- Generación de texto en inglés y otros idiomas: no se especifica la cobertura idiomática del modelo base en la información disponible.
- Tool calling / function calling: soportado y verificable mediante el comando `tt-model check --tools` incluido en el flujo de arranque.
- Servidor HTTP compatible con OpenAI: permite integrar el modelo con clientes que hablan la API de OpenAI sin adaptadores adicionales.
- Agentes y razonamiento multi-paso: el soporte de herramientas lo habilita, aunque con restricción de concurrencia (max_num_seqs: 1).
- Ejecución en acelerador Tensix: primera ruta documentada para correr este modelo concreto sobre Blackhole P150/P300.
- Modo thinking: no disponible (no se referencia en la información proporcionada).

## Casos de uso

- Atención al cliente automatizada en despliegue local: con 4.224 tokens de contexto y soporte de tool calling, el modelo puede gestionar conversaciones multi-turno en un servidor compatible con OpenAI instalado en un TT-QuietBox 2, evitando el envío de datos a la nube.
- Asistente interno de código en estación de trabajo con acelerador Tensix: el servidor OpenAI-compatible se conecta a extensiones de editor y ejecuta operaciones de autocompletado o generación de parches sin GPU dedicada.
- Evaluación de infraestructura Tenstorrent para equipos de investigación: las métricas publicadas (TTFT 170,7 ms a ISL 512/OSL 128 en un P150; 58,05 tokens/s) permiten decidir si el hardware cumple un SLA concreto antes de comprar.
- Prototipado de agentes con herramientas en entornos aislados: el flujo `tt-model pull --with-weights`, `serve` y `check --tools` permite validar un agente end-to-end en un chip, sin exponer la red.
- Inferencia de un solo usuario con alto rendimiento por vatio: el consumo medido es de 1,246 J/token en p150 y 1,807 J/token en una configuración de cuatro chips; útil en instalaciones con presupuesto térmico estricto (180 W TDP en QuietBox 2).
- Generación offline por lotes de baja concurrencia: para procesar documentos secuencialmente con `max_num_seqs: 1` en un servidor local, con la ventaja de que los kernels se compilan una sola vez por longitud de prompt y se cachean en `.tt-cache`.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/token | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 170,7 | 2.999,1 | 58,05 | 77,7 | 1,246 | 1 chip bfp4-packed (d4096: 55,41) |
| p300 | 512 | 128 | 1 | 175,3 | 2.920,0 | 77,74 | 131,7 | 1,485 | 2 chips bfp4-packed (d4096: 77,68) |
| p300x2 | 512 | 128 | 1 | 92,2 | 5.554,3 | 119,62 | 236,2 | 1,807 | 4 chips bfp4-packed (d4096: 118,19) |

Mediciones realizadas en Blackhole p300c (TT-QuietBox 2, 180 W TDP) con batch 1, decode simple sin MTP, ttnn 0.83.0 y telemetría hwmon a 4 Hz.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/unificada: 1 chip Tenstorrent Blackhole con 32 GB GDDR6; el bloque de pesos bfp4 empaquetado ocupa 9,65 GB.
- GPU/aceleradores compatibles: Blackhole P150 (un chip), P300 (dos chips) y configuraciones de cuatro chips (p300x2 en TT-QuietBox 2). No compatible con NVIDIA ni AMD según la información disponible.
- Cabe en GPU de consumo: no aplica; requiere hardware Tenstorrent Blackhole.
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0 (se instala en el venv del bundle si falta) y tt-model-manager.
- Despliegue: tensix-runner y tensix-kernels con commits fijados en install.sh; servidor HTTP compatible con OpenAI en el puerto 20000; gestión mediante `tt-model pull`, `serve`, `check` y `stop`.
- Latencia y throughput: TTFT entre 92,2 ms y 175,3 ms según configuración con ISL 512/OSL 128; generación de 58,05 a 119,62 tokens/s; consumo de 77,7 a 236,2 W.
- Compilación inicial: el primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia de preparación no incluida en las cifras de régimen estable.

## Comparativa con modelos similares

| Criterio | Ornith-1.5-9B-tt-model | Ornith-1.5-9B (modelo base) | Llama 3.1 8B (referencia de categoría, datos no verificados en esta ficha) |
|---|---|---|---|
| Parámetros | 9B | 9B | 8B |
| Contexto | 4.224 tokens (por defecto en el servidor) | no disponible | no disponible en esta ficha |
| Hardware | Tenstorrent Blackhole (1 chip, 32 GB) | GPU convencional | GPU convencional |
| Cuantización del artefacto | bfp4-packed (9,65 GB) | no disponible | no disponible |
| Licencia | MIT (pesos) / Apache-2.0 (scripts) | MIT | no disponible en esta ficha |
| Throughput documentado | 58,05 tok/s en P150; 119,62 tok/s en p300x2 | no disponible | no disponible en esta ficha |
| Tool calling | Sí (`tt-model check --tools`) | no disponible | no disponible en esta ficha |

La comparativa frente a modelos de 8-9B en GPU no puede cerrarse con datos homogéneos porque la información proporcionada no incluye benchmarks de calidad del modelo base ni cifras de los modelos alternativos. La ventaja específica del bundle es la ruta de despliegue en hardware Tensix, no una mejora del modelo.

## Limitaciones y advertencias

- Concurrencia estrictamente de un usuario (`max_num_seqs: 1`): no sirve para servicios con tráfico simultáneo sin escalado horizontal por chip.
- Contexto por defecto de 4.224 tokens, notablemente inferior a los 32K-128K habituales en modelos de 8-9B recientes.
- Solo Linux x86_64 y chips Blackhole; requiere TT-KMD >= 2.11 y ttnn 0.83.0, lo que limita su uso a infraestructura controlada.
- El primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`: hay que planificar el tiempo de compilación y el tamaño en disco de la caché.
- La cuantización bfp4 de 4 bits puede degradar la calidad respecto a los pesos originales en fp16/bf16; no se publican evaluaciones de calidad que lo cuantifiquen.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad ni de sesgos en la información disponible.
- Idiomas y sesgos del modelo subyacente no documentados; no asumir cobertura multilingüe.
- Licencia: los pesos mantienen MIT, permisible para uso comercial; los scripts y el servidor del bundle son Apache-2.0. Verificar el cumplimiento de ambas al redistribuir.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas citadas pertenecen a sus propietarios.
- Descargas y likes en el repositorio: 0 en el momento de la información; ecosistema y soporte comunitario sin verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-tt-model
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Pesos en formato bfp4-packed: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
