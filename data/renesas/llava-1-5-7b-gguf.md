# Renesas/LLaVA-1.5-7B-GGUF

## Resumen

Renesas/LLaVA-1.5-7B-GGUF es una conversión a GGUF del modelo multimodal LLaVA-1.5-7B (base llava-hf/llava-1.5-7b-hf), publicada por Renesas Electronics para su ejecución en la NPU NPX6 del SoC R-Car X5H mediante el SDK propietario NPX_Toolkit. El repositorio aloja el fichero FP16 del modelo de lenguaje en formato GGUF (6.738.939.904 parámetros según los metadatos del Hub), mientras que el codificador visual (mmproj) se toma de second-state/Llava-v1.5-7B-GGUF.

El valor del repositorio no está en el modelo en sí, sino en la validación de rendimiento sobre hardware embebido: Renesas publica cifras medidas con llama-bench sobre una instancia NPX6 (12 núcleos a 1066 MHz, batch 1), con decodificación de 4,03 tok/s en FP16 y 5,66 tok/s en W8A8, y prefill de 234 y 270 tok/s respectivamente para un prompt de 512 tokens.

Es relevante para desarrolladores que evalúan inferencia multimodal en plataformas de automoción y embebidas, porque documenta el coste real de ejecutar un VLM de 7B en una NPU de bajo consumo con cuantización dinámica activada en carga (NPX_W8A8=1), en lugar de hacerlo sobre GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLaVA-1.5: codificador visual + LLM de 7B), inferida del modelo base; no se detalla en la model card |
| Parametros totales | 6.738.939.904 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en los comandos de ejemplo (`-c 4096`); el modelo base LLaVA-1.5 soporta 4096 |
| Tipos de cuantizacion | FP16 (fichero publicado) y W8A8 (cuantizacion en carga con `NPX_W8A8=1`, sin fichero separado) |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 Community License (heredada del modelo upstream) |
| Formato de pesos | GGUF (fichero `fp16/LLaVA-1.5-7B-F16.gguf`) + mmproj GGUF F16 para el codificador visual |

## Arquitectura y entrenamiento

La model card no describe la arquitectura ni el proceso de entrenamiento: se limita a indicar que el GGUF FP16 del modelo de lenguaje se ha convertido desde los pesos upstream de llava-hf/llava-1.5-7b-hf con `convert_hf_to_gguf.py` de llama.cpp, sin modificaciones adicionales. El codificador visual se distribuye aparte como fichero mmproj F16 publicado por second-state, verificado contra el fichero con el que se midieron los resultados.

No se aportan datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. La única innovación técnica documentada es de despliegue, no de entrenamiento: la cuantización W8A8 aplicada en tiempo de carga por NPX_Toolkit, con una divergencia KL frente a CPU en F32 de 0,012 y un 93,8% de coincidencia en el top token, frente a 0,00022 y 99,2% en FP16. También se documenta el uso de flash attention (`-fa on`) y de plantilla Jinja (`--jinja`).

## Capacidades

- Generación de texto conversacional a partir de imagen y texto (pipeline `image-text-to-text`).
- Descripción y comprensión de imágenes mediante el codificador visual mmproj, invocado con `llama-mtmd-cli`.
- Conversación multi-turno dentro de la ventana de contexto configurada (4096 tokens en los ejemplos).
- Servidor con API compatible con OpenAI (`llama-server` del NPX_Toolkit).
- Ejecución en NPU: el backend NPX se selecciona con `--list-devices` y requiere el driver de la NPU cargado.
- Soporte de plantilla de chat Jinja (`--jinja`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, modo thinking, audio u otras modalidades: no disponibles.

## Casos de uso

- Descripción automática de imágenes en el vehículo: el modelo permite generar descripciones en una frase de una imagen de cámara con `llama-mtmd-cli`, adecuado para paneles de diagnóstico o registros de eventos en el R-Car X5H con 4,03 tok/s en FP16.
- Asistente de cabina con presupuesto térmico y de potencia reducido: al ejecutarse sobre la NPU NPX6 (12 núcleos, 1066 MHz) en lugar de GPU, encaja en arquitecturas de automoción donde la GPU está reservada para percepción.
- Clasificación y anotación de imágenes en el borde: con prefill de 234-270 tok/s para prompts de 512 tokens, es viable procesar lotes pequeños de imágenes en el propio dispositivo sin enviar datos a la nube.
- Servicio local con API OpenAI-compatible: `llama-server` del NPX_Toolkit expone el modelo a aplicaciones existentes que ya hablan el protocolo de OpenAI, lo que simplifica la integración en prototipos.
- Evaluación comparativa de cuantizaciones en hardware Renesas: el repositorio incluye los comandos exactos de `llama-bench` para reproducir las cifras FP16 y W8A8, útil para decidir el modo de precisión según la tolerancia de calidad (93,8% frente a 99,2% de coincidencia en el top token).
- Validación de cadena de suministro de modelos: los SHA-256 de los ficheros y las revisiones concretas del Hub están publicados, lo que permite verificar artefactos en pipelines de integración regulados.
- Base para prototipos de asistencia visual en entornos con conectividad intermitente: al ser un GGUF con mmproj, todo el pipeline (visión y lenguaje) se ejecuta localmente.

## Benchmarks y rendimiento

Rendimiento medido por Renesas en una instancia NPX6 (12 núcleos, 1066 MHz), batch 1, con `llama-bench` pp512 y tg64:

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL divergence vs CPU F32 | Same top token |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4,03 | 234 | 0,00022 | 99,2% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 5,66 | 270 | 0,012 | 93,8% |

Con 2048 tokens ya en caché:

| SDK | Precision | Decode (tok/s) | Prefill (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 2,02 | 170 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 2,34 | 192 |

La precisión se evaluó con `llama-perplexity --kl-divergence` frente a CPU en F32 (6 x 256 tokens). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: los comandos de ejemplo reservan `NPX_MEMORY_MB=18432` (18 GB) para ejecutar el modelo FP16 con contexto de 4096 tokens; el repo ocupa 13,5 GB.
- GPU recomendadas: no aplica; el objetivo es la NPU NPX6 del R-Car X5H. Para ejecución en GPU no se proporcionan requisitos específicos.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; al ser un GGUF de 7B en FP16, el fichero de pesos ronda los 13 GB, por lo que excedería GPUs de consumo con menos de 16 GB en FP16, pero no hay datos oficiales al respecto.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`, disponible en el portal seguro Gen5 R-Car X5x SW AI con login myRenesas), que incluye `start-llama-cli.sh`, `start-llama-mtmd-cli.sh`, `start-llama-server.sh` (API compatible con OpenAI) y `start-llama-bench.sh`. El formato GGUF permite además el uso con llama.cpp estándar, aunque no se documenta en la model card.
- Sistema: xOS v4.32 sobre R-Car X5H; el driver de la NPU debe estar cargado.
- Latencia y throughput: 4,03 tok/s (FP16) y 5,66 tok/s (W8A8) en decodificación; 234 y 270 tok/s en prefill de 512 tokens; con 2048 tokens en caché, la decodificación cae a 2,02 y 2,34 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Renesas/LLaVA-1.5-7B-GGUF | 6,74B | 4096 (en ejemplos) | GGUF FP16 + mmproj | Llama 2 Community | Validado en NPU NPX6 del R-Car X5H |
| llava-hf/llava-1.5-7b-hf (upstream) | ~7B | 4096 | safetensors | Llama 2 Community | Pesos originales en PyTorch; sin métricas de NPU |
| second-state/Llava-v1.5-7B-GGUF | ~7B | no disponible | GGUF + mmproj | Llama 2 Community | Origen del mmproj usado por Renesas; sin cifras de rendimiento en NPU |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento de estos modelos entre sí.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinación ni comportamiento por idioma; los idiomas soportados figuran como no disponibles.
- La licencia Llama 2 Community License impone restricciones de uso comercial (entre ellas, umbral de 700 millones de usuarios mensuales y obligaciones de atribución); hay que revisar `LICENSE`, `NOTICE` y `USE_POLICY.md` en el repositorio antes de desplegar.
- La cuantización W8A8 reduce la coincidencia del top token al 93,8% (frente al 99,2% en FP16) y multiplica por más de 50 la divergencia KL (0,012 frente a 0,00022); para tareas sensibles a la precisión conviene FP16.
- El rendimiento en decodificación es bajo (4-5,7 tok/s en el mejor caso, 2 tok/s con 2048 tokens en caché), lo que limita su uso a respuestas cortas o procesamiento por lotes.
- El SDK NPX_Toolkit se distribuye a través de un portal seguro con login myRenesas y está probado únicamente sobre xOS v4.32 en R-Car X5H; no se garantiza su funcionamiento en otras plataformas.
- El codificador visual (mmproj) no está alojado en este repositorio, sino en second-state/Llava-v1.5-7B-GGUF en una revisión concreta; hay que fijar esa revisión y verificar el SHA-256 para reproducir los resultados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación indicada es 2026-12-24; se trata de un artefacto reciente y poco contrastado por la comunidad.
- No se han publicado métricas de calidad (MMLU, HumanEval, GSM8K) que permitan estimar el impacto de la conversión a GGUF frente a los pesos upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/LLaVA-1.5-7B-GGUF
- Modelo base upstream: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- mmproj (codificador visual): https://huggingface.co/second-state/Llava-v1.5-7B-GGUF/blob/ffb5e9a1a3172f82448fbdbe578a051c8dc2ff77/llava-v1.5-7b-mmproj-model-f16.gguf
- Renesas AI Dashboard (comparativa de modelos): https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI (SDK NPX_Toolkit, requiere login myRenesas): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Renesas Electronics (web corporativa): https://www.renesas.com/en
