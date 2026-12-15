# zonca/Qwen3.8-27B-pi-adapted-merged

## Resumen

`zonca/Qwen3.8-27B-pi-adapted-merged` es un checkpoint derivado de Qwen/Qwen3.8-27B en el que se ha fusionado el adaptador LoRA `harness-hub/Qwen3.8-27B-pi-adapted`, entrenado con AsyncGRPO dentro del agente de programación pi. El resultado se ha guardado en float16 en lugar de bfloat16 para preservar la señal del adaptador, que es del orden de 1e-4 por peso y quedaría en buena parte por debajo de la resolución de bfloat16. El repositorio ocupa 55,6 GB repartidos en 18 shards de safetensors.

El interés práctico del artefacto es que conserva intactos los 15 tensores `mtp.*` (cabeza de predicción multi-token) del modelo base, de modo que al convertirlo al motor MLX de Ollama se mantiene la decodificación especulativa: el autor reporta unos 30 tok/s de decode en un M4 Pro frente a los ~15 tok/s que permitiría el ancho de banda de memoria por sí solo. La conversión a GGUF funciona, pero descarta la cabeza MTP y pierde esa ventaja.

No se publica como GGUF ni como build MLX oQ/oQ4e de forma deliberada: el objetivo es ofrecer una base float16 fusionada desde la que cada usuario elija su cuantización. El modelo base es multimodal (pipeline `image-text-to-text`) y está etiquetado únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención completa en 16 capas y atención lineal en el resto (64 capas en total), más torre de visión y cabeza de predicción multi-token (MTP) |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Checkpoint publicado en float16; el autor documenta conversión a MLX `nvfp4` (Ollama) y a GGUF mediante `convert_hf_to_gguf.py` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 shards, float16), más `config.json`, `model.safetensors.index.json`, tokenizer, chat template y ficheros de preprocesado |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B combina capas de atención completa con capas de atención lineal: según el informe de fusión, el LoRA actúa sobre `q_proj`, `k_proj`, `v_proj` y `o_proj` en las 16 capas de atención completa, y sobre `gate_proj`, `up_proj` y `down_proj` en las 64 capas. La torre de visión, los embeddings, las normas y los 15 tensores `mtp.*` se copian sin modificar desde el checkpoint base. El adaptador se entrenó con AsyncGRPO dentro del agente pi, con las etiquetas think desactivadas durante el entrenamiento.

La fusión se realizó en float32 y se escribió en float16 con `W + (alpha / r) * B @ A`, con r = 32 y alpha = 64 (escala 2,0, convención de PEFT), afectando a 256 módulos. El proceso es en streaming, shard a shard, con un pico de memoria inferior a 1 GB. La verificación previa a la publicación comprobó que todos los tensores base están presentes, que los tensores no tocados son idénticos bit a bit al base y que cada tensor fusionado coincide bit a bit con un recálculo independiente mediante `einsum`. El repositorio incluye `merge_report.json` con el registro por tensor (RMS del delta y magnitud de los pesos).

## Capacidades

- Generación de texto y razonamiento en inglés.
- Programación y tareas de agente de código: el adaptador se entrenó específicamente para el harness pi, con mejoras declaradas en SWE-bench Pro (hard 51) y Terminal-Bench 2.1.
- Entrada de imagen y texto (pipeline `image-text-to-text`), con torre de visión heredada del base.
- Decodificación especulativa mediante la cabeza MTP cuando se ejecuta en el motor MLX de Ollama; se pierde al convertir a GGUF.
- Soporte de tool calling a través de la plantilla de chat del base; el autor advierte que si las llamadas salen mal formadas hay que añadir `RENDERER qwen3.5` y `PARSER qwen3.5` al Modelfile.
- Ejecución con etiquetas think desactivadas: el adaptador se entrenó con `"think": false` y se recomienda enviar ese parámetro.

## Casos de uso

- Agente de programación en local sobre Apple Silicon: el checkpoint está pensado para importarse en Ollama con `ollama create -q nvfp4`, conservando la cabeza MTP para decodificación especulativa (~30 tok/s en M4 Pro). Es el escenario para el que se entrenó el adaptador.
- Resolución de incidencias de software en repositorios: el adaptador eleva SWE-bench Pro (hard 51) del 39,2 % al 64,7 % y Terminal-Bench 2.1 del 39,5 % al 55,8 %, con menos de la mitad de turnos por tarea resuelta, lo que reduce el coste de un bucle agente.
- Automatización de tareas de terminal: el modelo puede encadenar comandos y comprobar resultados dentro de un harness, aprovechando la mejora en Terminal-Bench 2.1.
- Base para cuantización propia: al ser un checkpoint float16 fusionado, un equipo puede generar sus propios GGUF o builds MLX con el nivel de precisión que necesite, sin depender de artefactos precompilados.
- Asistencia sobre capturas de pantalla o diagramas: la torre de visión permite pasar imágenes junto con texto, útil para explicar errores mostrados en pantalla o revisar diagramas de arquitectura.
- Evaluación de adaptadores LoRA fusionados: el repositorio y las herramientas asociadas (`zonca/lora-merge-tools`) sirven para reproducir el proceso de fusión y verificación sobre otros pares base/LoRA.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del adaptador original, no del checkpoint fusionado:

| Benchmark | Base | Con adaptador pi |
|---|---|---|
| SWE-bench Pro (hard 51) | 39,2 % | 64,7 % |
| Terminal-Bench 2.1 | 39,5 % | 55,8 % |

Rendimiento de inferencia declarado por el autor en Apple Silicon: aproximadamente 30 tok/s de decode en un M4 Pro con decodificación especulativa activa, frente a los ~15 tok/s que permitiría el ancho de banda de memoria sin ella. No se han publicado resultados de benchmarks del checkpoint fusionado en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el checkpoint en float16 ocupa unos 55,6 GB en disco; la descarga necesita aproximadamente 55 GB libres según el autor.
- GPU recomendadas: no hay datos específicos para CUDA en la información disponible; el autor lo orienta a Apple Silicon con MLX.
- GPU de consumo: cabe en equipos Apple Silicon con memoria unificada suficiente para el formato cuantizado (`nvfp4`), como el M4 Pro citado; no hay datos de consumo en GPUs NVIDIA.
- Opciones de despliegue: Ollama 0.34.1 o superior con importación MLX (`ollama create -q nvfp4 -f Modelfile`; en versiones anteriores, `--experimental`), llama.cpp previa conversión a GGUF (pierde la cabeza MTP), y MLX nativo. No se documenta vLLM ni TGI.
- Latencia y throughput: ~30 tok/s de decode con MTP en M4 Pro; el resto de métricas no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `zonca/Qwen3.8-27B-pi-adapted-merged` | 27,8 B | No disponible | Apache 2.0 | Base fusionada float16 con adaptador pi y cabeza MTP intacta |
| `Qwen/Qwen3.8-27B` | 27,8 B | No disponible | Apache 2.0 | Modelo base sin adaptador; SWE-bench Pro (hard 51) 39,2 %, Terminal-Bench 2.1 39,5 % |
| `harness-hub/Qwen3.8-27B-pi-adapted` | LoRA sobre 27,8 B | No disponible | No disponible | Adaptador PEFT sin fusionar; requiere cargar el base por separado |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el etiquetado de idiomas es `en`, sin soporte multilingüe declarado.
- Riesgo de alucinación inherente a modelos de 27 B en tareas de código; las cifras de SWE-bench Pro y Terminal-Bench 2.1 son del adaptador original, no del checkpoint fusionado.
- El adaptador se entrenó con las etiquetas think desactivadas; usar el modo thinking puede degradar el comportamiento esperado.
- La conversión a GGUF descarta la cabeza MTP y reduce la velocidad de decode; solo la ruta MLX de Ollama conserva la decodificación especulativa.
- Si las llamadas a herramientas salen mal formadas, hay que configurar `RENDERER qwen3.5` y `PARSER qwen3.5` en el Modelfile.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del adaptador original y del modelo base por separado.
- El checkpoint es un artefacto de terceros (autor `zonca`), con 267 descargas y 0 likes en el momento de la consulta; no es una publicación oficial de Qwen.
- El proceso de fusión se validó bit a bit frente a un recálculo independiente, pero no se han publicado evaluaciones independientes del checkpoint resultante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zonca/Qwen3.8-27B-pi-adapted-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador LoRA original: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Agente pi (earendil-works): https://github.com/earendil-works/pi
- Herramientas de fusión y verificación: https://github.com/zonca/lora-merge-tools
