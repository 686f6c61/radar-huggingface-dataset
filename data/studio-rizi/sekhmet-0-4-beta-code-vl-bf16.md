# studio-rizi/Sekhmet-0.4-beta-Code-VL-BF16

## Resumen

Sekhmet-0.4-beta-Code-VL-BF16 es una reproducción en precisión completa BF16, en formato MLX safetensors, del modelo Sekhmet-0.4-beta-Code, un modelo vision-language orientado a código desarrollado por ragilispec. La ficha corresponde a la réplica publicada por studio-rizi (usuario del Hub), que parte de la release oficial en GGUF Q8_0 y reconstruye los pesos BF16 siguiendo la receta oficial de fusión de LoRA. El modelo conserva íntegros el codificador de visión (27 capas) y la cabeza MTP (multi-token prediction).

El modelo resuelve tareas de generación de código con entrada multimodal (image-text-to-text): análisis de capturas, diagramas y UI, más generación y edición de código en inglés y japonés. Se construye sobre la arquitectura Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con 32 capas en patrón híbrido de atención (3 bloques de atención lineal por cada bloque de atención completa) y un vocabulario de 248.320 tokens. Los pesos completos declarados en los metadatos del Hub suman 9.653.104.368 parámetros y el repositorio ocupa 19,3 GB en cuatro shards.

Su relevancia es acotada: se trata de una variante beta de un modelo experimental, con 0 descargas y 0 likes en el momento de la consulta. Su interés técnico reside en que ofrece pesos BF16 verificados para usuarios de MLX (mlx-vlm, oMLX) que no pueden usar la release oficial Q8_0 GGUF, con una comprobación cuantitativa de fidelidad de la receta de fusión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (`model_type: qwen3_5`); transformer híbrido con 32 capas (3×linear_attention + 1×full_attention) más vision encoder de 27 capas y cabeza MTP de 1 capa |
| Parámetros totales | 9.653.104.368 (~9,65 B), según metadatos del Hub |
| Parámetros activos | No disponible (no se declara configuración MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (pesos completos); la release oficial upstream se distribuye en GGUF Q8_0 |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | MIT (con aviso adicional `ornith-openfrontier-beta-notice` incluido en el LICENSE) |
| Formato de pesos | safetensors (MLX), 4 shards, 19,3 GB totales |

## Arquitectura y entrenamiento

La arquitectura base es Qwen3.5 en su variante condicional para visión y lenguaje (`Qwen3_5ForConditionalGeneration`). El backbone de texto tiene 32 capas dispuestas en un patrón híbrido de 3 capas de atención lineal por cada capa de atención completa (8 capas de full_attention en total). Un codificador de visión de 27 capas procesa las imágenes y una única capa MTP (multi-token prediction) actúa como cabeza de predicción adicional.

Esta variante no se ha entrenado desde cero: es el resultado de una fusión de LoRA sobre `ragilispec/Sekhmet-0.3-beta-Code-VL-MTP-BF16`, siguiendo la receta oficial `BUILD_RECIPES.json` (Model A) de `ragilispec`. La fórmula declarada es `0.4-beta Code = 0.3-beta-Code-VL-MTP-BF16 + 0,50×RC344 + 0,25×RC356`, aplicada con los adaptadores `ragilispec/Sekhmet-0.4-beta-LoRA` (r=32, alpha=64). Se fusionaron 168 módulos (q/k/v/o, gate/up/down, in_proj, out_proj) con acumulación en FP32 y volcado a BF16; el encoder de visión, la cabeza MTP y las embeddings permanecen sin modificar respecto al modelo base.

La verificación publicada compara los pesos fusionados en BF16 con el Q8_0 GGUF oficial en las 8 capas de full_attention: la rel_rmse mediana en los 48 tensores afectados por la fusión es del 0,552 % (máximo 0,627 %), frente a 0,581 % (máximo 0,678 %) en los 8 tensores de control (attn_k no fusionados), lo que sitúa la diferencia al nivel del ruido propio de la cuantización Q8_0. No se detallan datos de entrenamiento originales (tokens vistos, composición del dataset, uso de RLHF o DPO) en la información disponible.

## Capacidades

- Generación de texto y de código con entrada multimodal (pipeline `image-text-to-text`): el modelo acepta una imagen junto a una instrucción textual.
- Comprensión de imágenes: codificador de visión de 27 capas, con capacidad declarada de describir y razonar sobre imágenes.
- Generación de código asistida por contexto visual (capturas de pantalla, diagramas) según la orientación temática declarada del modelo (variant Code-VL).
- Predicción multi-token (cabeza MTP de una capa), útil para decodificación especulativa o acelerada cuando el runtime lo aproveche.
- Capacidades multilingües limitadas a inglés y japonés según los metadatos de idioma.
- Integración con el ecosistema MLX: compatible con `mlx-vlm` y con la interfaz gráfica oMLX.
- No se documenta soporte explícito de tool calling, function calling, modo agente ni modo de razonamiento visible en la información disponible.

## Casos de uso

- Explicación de código a partir de capturas: el modelo genera una descripción razonada del código o de la salida de una terminal representados en una imagen, útil en herramientas de documentación para desarrolladores con stack MLX en macOS.
- Revisión de interfaces de usuario en desarrollo: dada una captura de pantalla, el modelo puede señalar elementos ausentes, errores de alineación o problemas de accesibilidad; el componente de visión de 27 capas permite observaciones de nivel de detalle superior a un modelo solo textual.
- Asistencia en depuración sobre diagramas de arquitectura: interpretar esquemas, flowcharts o diagramas UML en imágenes y proponer cambios en el código correspondiente, dentro del entorno de inferencia local en Apple Silicon.
- Generación de fragmentos de código con contexto visual en prototipado rápido: convertir una captura de una tabla, un mockup o un error de log a una función o script en menos de un turno.
- Pruebas de benchmarking experimental de arquitecturas híbridas: evaluar en local el rendimiento de un transformer Qwen3.5 con atención lineal frente a modelos densos de ~9-10 B parámetros, dado que la BF16 reproduce la release oficial sin cuantización adicional.
- Desarrollo de demos con oMLX / mlx-vlm: servir el modelo en una máquina Apple Silicon para experimentos de I+D en visión-lenguaje, usando `mlx_vlm.generate` con `--image` y `--max-tokens`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la verificación de la fusión:

| Tensor group | rel_rmse mediano | rel_rmse máximo |
|---|---|---|
| 48 tensores fusionados (full_attention 8 capas) | 0,552 % | 0,627 % |
| 8 tensores de control (attn_k sin fusionar) | 0,581 % | 0,678 % |

No se dispone de MMLU, HumanEval, GSM8K, MMMU ni métricas equivalentes.

## Requisitos de hardware

- VRAM/unified memory para inferencia: con ~9,65 B de parámetros en BF16 se estima un mínimo en torno a 19,3 GB de pesos (tamaño exacto del repo, 4 shards), por lo que hace falta un Apple Silicon con al menos 24 GB de memoria unificada (recomendado 32 GB o más para KV cache y activaciones), o bien mac equipado con M-series Pro/Max/Ultra de 32-128 GB.
- GPU recomendadas: en el ecosistema MLX se asume Apple Silicon; no es compatible con runtime CUDA sin reconversión previa de los pesos. No hay indicaciones de A100/H100 en la documentación.
- Cabe en GPU de consumo: no en tarjetas con menos de 24 GB de VRAM, salvo que se requantice a otro formato. En Apple Silicon de 32 GB cabe con holgura.
- Despliegue: `mlx-vlm` (herramienta de CLI `mlx_vlm.generate --model <ruta-local> --image <img.jpg> --prompt ... --max-tokens 200`) y la GUI `oMLX` añadiendo el directorio local a `model_dirs`. No se describe soporte de vLLM, llama.cpp o TGI para estos pesos BF16 en MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Sekhmet-0.4-beta-Code-VL-BF16 (este) | 9,65 B | no disponible | en, ja | MIT (con aviso adicional) | MLX safetensors BF16 | Reproducción BF16 de una release oficial Q8_0; orientado a código+visión |
| ragilispec/Sekhmet-0.4-beta-Code-GGUF | no disponible | no disponible | no disponible | MIT | GGUF Q8_0 | Release oficial upstream; según la ficha, solo existía en Q8_0 GGUF |
| ragilispec/Sekhmet-0.3-beta-Code-VL-MTP-BF16 | no disponible | no disponible | no disponible | no disponible | BF16 | Modelo base de la fusión; el 0.4-beta añade las LoRA RC344/RC356 |
| ornith-ai/Ornith-1.5-9B | ~9 B | no disponible | no disponible | MIT | no disponible | Arquitectura base; no orientada por nombre a código+visión |

## Limitaciones y advertencias

- Es una versión beta (0.4-beta): no hay evaluación de calidad ni benchmarks públicos, por lo que el rendimiento real en código está sin verificar.
- Repositorio con 0 descargas y 0 likes: el modelo tiene muy poca validación por parte de la comunidad.
- Cobertura lingüística mínima: solo inglés y japonés declarados; no soporta castellano oficialmente.
- La línea de código (/code) no está garantizada a calidad de producción; el autor no detalla tasas de éxito ni métricas de compilación.
- Riesgo de alucinación: no hay evaluación de fidelidad de visión ni de código. Recomendable validar en tests automáticos antes de cualquier uso real.
- Requisitos de memoria altos para MLX BF16 (~19,3 GB): no es desplegable en GPUs consumer con menos de 24 GB sin requantizar.
- Advertencia de licencia: aunque el YAML declara MIT, el repo incluye `LICENSE` con el aviso `ornith-openfrontier-beta-notice` y remite a condiciones adicionales; es necesario revisar estas restricciones y mantener las atribuciones antes de uso comercial o redistribución.
- Al ser una reproducción hecha por un tercero (studio-rizi) de una release oficial (ragilispec), el mantenimiento y la trazabilidad de los pesos son responsabilidad de la comunidad, no del autor original del modelo base.
- No se documenta soporte de tool calling ni de modo agente, lo que limita su uso en pipelines de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/studio-rizi/Sekhmet-0.4-beta-Code-VL-BF16
- Modelo base (finetune): ragilispec/Sekhmet-0.3-beta-Code-VL-MTP-BF16 (no se ha incluido URL directa; se referencia por ID)
- Release oficial GGUF: https://huggingface.co/ragilispec/Sekhmet-0.4-beta-Code-GGUF
- Licencia del proyecto: https://huggingface.co/ragilispec/Sekhmet-0.4-beta-Code-GGUF/blob/main/LICENSE
- LoRA de referencia: ragilispec/Sekhmet-0.4-beta-LoRA (citado en la model card; sin URL directa)
- Arquitectura base: ornith-ai/Ornith-1.5-9B (citado en la model card; sin URL directa)
- Herramienta de inferencia: mlx-vlm (CLI documentada) y oMLX (GUI); no se incluyen URLs en la información disponible
