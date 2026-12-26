# netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-3bit

## Resumen

Qwen4-35B-A3B pi-adapted LayerFit MLX 3-bit es una cuantizacion en 3 bits para Apple Silicon del modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos) con el adaptador LoRA de Harness Hub para el agente de programacion `pi` ya fusionado en los pesos. Lo publica NetProjects el 23 de diciembre de 2026 bajo licencia Apache 2.0, con un tamaño de repositorio de 30,9 GB, lo que permite ejecutar un modelo de esta escala en Macs con memoria unificada. El problema que resuelve es doble: reducir la huella de memoria mediante la receta LayerFit (mas bits en las rutas sensibles, menos en los expertos enrutados) y eliminar la necesidad de cargar un adaptador separado en tiempo de inferencia. Incluye entradas de texto e imagen, tool calling y la cabeza MTP. Segun las cifras del autor del adaptador (medidas sobre el modelo BF16 sin cuantizar), el ajuste para `pi` mantiene precision dentro del ruido en cada nivel de esfuerzo y reduce el numero de tokens de salida (9-11% en Terminal-Bench 2.1, 19-33% en SWE-bench Pro).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con linear attention, shared experts, hyper-connections y cabeza MTP; pesos cuantizados a 3 bits/8 bits/4 bits segun la ruta |
| Parametros totales | 35B (indicado en el nombre; recuento sin verificar) |
| Parametros activos | 3B (indicado en el nombre; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit LayerFit MLX: rutas siempre activas a 8 bits, expertos enrutados a 3 bits, tabla n-gram de 12,8 GB a 4 bits (mapeable en memoria) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento

Es una cuantizacion de un modelo base: el adaptador LoRA `harness-hub/Qwen4-35B-A3B-pi-adapted` (revision `a611deb0`) se fusiono sobre los pesos BF16 de Qwen4 (revision `e45bb952`, con los pesos MTP actualizados) mediante la operacion W + (alpha/r)·B·A en float32 para las 40 proyecciones de atencion que entrena el adaptador. Sobre el resultado se aplico la receta LayerFit de NetProjects: las rutas criticas (atencion, linear attention, shared experts y hyper-connections) mantienen 8 bits, los expertos enrutados quedan a 3 bits y la tabla n-gram de 12,8 GB se cuantiza a 4 bits con soporte de mmap. Los datos de entrenamiento originales de Qwen4, la composicion del dataset y si hubo RLHF o DPO no se detallan en la informacion disponible.

La calidad frente al modelo pi BF16 con los mismos token ids se evaluo en dos conjuntos: texto plano y codigo (24 ventanas, 7.488 posiciones), con 85,8% de concordancia top-1 y KL media (top-64) de 0,102; y respuestas de chat (12 prompts, 451 posiciones), con 90,9% de concordancia top-1 y KL media de 0,141.

## Capacidades

- Generacion de texto e interaccion conversacional multi-turno.
- Entrada de imagen junto con texto (pipeline etiquetado como image-text-to-text).
- Razonamiento con niveles de esfuerzo `low`, `high` y `xhigh`, segun el ajuste del adaptador `pi`.
- Tool calling y function calling; el autor verifico una llamada a herramienta estructurada y el uso del resultado.
- Uso como agente de programacion de varios pasos con menos tool calls por intento resuelto, segun las mediciones del adaptador en BF16.
- Cabeza MTP incluida (ciclo de decodificacion especulativa).
- Subtipo de atencion hibrida: atencion estandar y linear attention, con hyper-connections.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de programacion en local en macOS: el adaptador `pi` esta disenado para el agente pi y reduce tokens de salida y tool calls; el build fusiona el adaptador para no necesitar carga adicional.
- Asistentes que combinan texto e imagen: el modelo acepta imagenes y texto en el mismo turno, apto para analisis de capturas, diagramas o documentacion escaneada.
- Automatizacion con herramientas via API: el soporte de tool calling y la verificacion de una llamada estructurada permiten integrarlo en pipelines que consultan bases de datos, ejecutan codigo o llaman a servicios HTTP.
- Prototipado de agentes multi-paso en maquinas de desarrollador: con 30,9 GB de pesos y el mapeo de la tabla n-gram de 4 bits, se puede correr un MoE de 35B en Macs con memoria unificada alta sin servidor remoto.
- Tareas de razonamiento con presupuesto de tokens ajustable: los niveles `low`, `high` y `xhigh` permiten elegir entre latencia y profundidad segun la fase del pipeline.
- Despliegue incluido en herramientas de codigo: los documentos de NetProjects mencionan builds GGUF para llama.cpp con soporte de archivo de imagen, utiles en entornos donde no se dispone de MLX.
- Evaluacion de uso offline: el runner `run_qwen4.py` permite ejecutar el modelo con `HF_HUB_OFFLINE=1` sin descargar mas dependencias de texto multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo recoge metricas de fidelidad frente al modelo pi BF16 y cifras del adaptador medidas por Harness Hub.

| Medicion | Resultado | Notas |
|---|---|---|
| Concordancia top-1 en texto y codigo | 85,8% | 24 ventanas, 7.488 posiciones, mismos token ids |
| KL media (top-64) en texto y codigo | 0,102 | frente a pi BF16 |
| Concordancia top-1 en chat | 90,9% | 12 prompts, 451 posiciones |
| KL media (top-64) en chat | 0,141 | frente a pi BF16 |
| Reduccion de tokens de salida en Terminal-Bench 2.1 | 9-11% | datos del adaptador en BF16, no del build cuantizado |
| Reduccion de tokens de salida en SWE-bench Pro | 19-33% | datos del adaptador en BF16, no del build cuantizado |

## Requisitos de hardware

- Tamaño de pesos: 30,9 GB en 3-bit LayerFit MLX; requiere memoria unificada suficiente para pesos, caché KV y tabla n-gram, esta última mapeable en memoria (12,8 GB en 4 bits).
- Plataforma: Apple Silicon exclusivamente para el formato MLX; en GPUs NVIDIA o AMD habría que usar el build GGUF de NetProjects.
- Opciones de despliegue: oMLX 0.8.5 con runtime Qwen4 (instalacion Homebrew) o el runner incluido `run_qwen4.py`; los ajustes `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten usar Macs con menos memoria mediante offload a SSD.
- Dependencias de procesador: `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2` (verificadas por el autor con `uv pip install --target`).
- VRAM/GPU recomendadas (A100, H100, RTX 4090): no disponible; el modelo esta pensado para Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B pi-adapted LayerFit MLX 3-bit (este) | 35B totales / 3B activos | 3-bit LayerFit | MLX safetensors | Apache 2.0 | Base con adaptador pi fusionado; 30,9 GB |
| Qwen4-35B-A3B pi-adapted LayerFit MLX 2.5-bit | 35B / 3B | 2,5-bit LayerFit | MLX | Apache 2.0 | Build del mismo autor con menos bits |
| Qwen4-35B-A3B pi-adapted LayerFit MLX 4-bit | 35B / 3B | 4-bit LayerFit | MLX | Apache 2.0 | Mas precision de pesos, mayor tamaño |
| Qwen4-35B-A3B pi-adapted GGUF | 35B / 3B | cuantizacion GGUF | GGUF | Apache 2.0 | Para llama.cpp, con archivo de imagen |
| Qwen4-35B-A3B pi-adapted MLX 6-bit y 8-bit | 35B / 3B | 6-bit y 8-bit | MLX | Apache 2.0 | Versiones de mayor precision del mismo adaptador |
| Qwen4-35B-A3B con adaptadores OpenCode o Hermes | 35B / 3B | LayerFit MLX 4-bit / GGUF | MLX y GGUF | Apache 2.0 | Mismo modelo base con otros adaptadores |

## Limitaciones y advertencias

- Cuantizacion 3-bit con fidelidad parcial: 85,8% de concordancia top-1 en texto/codigo y 90,9% en chat frente al BF16, con KL media de 0,102 y 0,141; pueden aparecer divergencias en tareas largas respecto al modelo sin cuantizar.
- Las cifras de reduccion de tokens y tool calls las reporta Harness Hub sobre el modelo BF16 sin cuantizar; el autor indica explicitamente que no ha medido el build cuantizado en esos benchmarks.
- Los recuentos de parametros (35B/3B) figuran en el nombre y no estan verificados; el tamaño de pesos no debe inferirse de esos numeros.
- Plataforma limitada: el build es MLX; usar en otro hardware exige el GGUF.
- Fecha de publicacion reciente (23 de diciembre de 2026) y muy pocas descargas (48) y likes (0): poca validacion comunitaria independiente.
- Licencia Apache 2.0, sin restricciones conocidas para uso comercial, pero sujeta a los terminos del modelo base Qwen4 y del adaptador.
- No afiliado a Alibaba Group, al equipo Qwen, Harness Hub ni Earendil; no usar marcas ni nombres para sugerir respaldo.
- Idiomas soportados y longitud de contexto no disponibles en la informacion, por lo que no se puede garantizar cobertura multilingue ni ventanas largas.
- Sesgos y riesgo de alucinacion del modelo base no documentados; las tareas de razonamiento y codigo requieren verificacion de resultados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-3bit
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Agente pi: https://github.com/earendil-works/pi
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Build LayerFit MLX 3-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Guia de ejecucion Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Builds alternativos del mismo adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit , https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit , https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit , https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-6bit , https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit , https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Builds con adaptadores OpenCode y Hermes: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit , https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF , https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit , https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Empresa responsable de la cuantizacion: https://netprojects.com
