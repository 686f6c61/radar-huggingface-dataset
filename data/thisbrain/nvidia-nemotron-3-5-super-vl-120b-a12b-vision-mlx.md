# thisbrain/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-vision-MLX

## Resumen

`thisbrain/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-vision-MLX` es un repositorio derivado que contiene únicamente la parte de visión del modelo multimodal Nemotron 3.5 Super VL 120B-A12B de NVIDIA, empaquetada en un único fichero `vision.safetensors` de 1,7 GB en BF16. El autor no es NVIDIA: se trata de un extracto de 396 tensores copiados sin modificar ni cuantizar desde la revisión `fb0ee0bc6b3f70342afd8d84cb80dbadbaa8a1fe` del modelo base `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16`.

El propósito del repositorio es servir de pieza complementaria para un runtime MLX que ya contenga el modelo de lenguaje pero haya omitido el codificador visual, por ejemplo `rapid-mlx/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MLX-4bit`. Por sí solo no hace nada: no incluye el LLM, no puede ejecutarse de forma aislada y requiere un runtime que sepa fusionar las dos partes; el único probado por el autor es el fork `qwen4-nemotron-vision` de `ancientcomputing/mlx-swift-lm`, usado desde el SDK de LocalLM Lab.

Su relevancia es acotada: no es un modelo nuevo ni una quantización, sino un artefacto de integración para despliegues locales en Apple Silicon (MLX) que necesiten capacidades visuales sobre el modelo Nemotron 3.5 Super VL. La licencia del modelo base (OpenMDW 1.1) se mantiene en este extracto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de visión C-RADIO (`vision_model.*`) más proyector (`vision_projector.*`, `mlp1.*`) para un backbone híbrido `nemotron_h_omni` (tipo `vision` en la librería MLX) |
| Parametros totales | No disponible para el extracto; el modelo base se anuncia como 120B-A12B (120B totales, 12B activos, MoE) |
| Parametros activos | 12B (dato del nombre del modelo base; no aplica al extracto visual) |
| Longitud de contexto | No disponible; se verificó una imagen situada al inicio de un chat de unos 27.600 tokens |
| Tipos de cuantizacion | No aplicable a este fichero: únicamente BF16 sin cuantizar |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | OpenMDW License Agreement, version 1.1 (other / openmdw-1.1), heredada del modelo de NVIDIA |
| Formato de pesos | Safetensors (`vision.safetensors`, 1,7 GB, BF16, 396 tensores) |

## Arquitectura y entrenamiento

El fichero contiene exclusivamente los componentes de visión: un encoder C-RADIO bajo el prefijo `vision_model.*`, la normalización final y el proyector hacia el modelo de lenguaje bajo `vision_projector.*` y `mlp1.*`. Se incluye además la capa separada de parcheo para vídeo, aunque el autor indica que no la ha probado. Los pesos son copia literal de NVIDIA (sin cambios, sin cuantización, sin renombrado) y se acompañan de `config.json` y `preprocessor_config.json` originales de NVIDIA; el `llm_config` del primero corresponde a la parte de texto sin cuantizar y los ficheros Python referenciados por `auto_map` no están en este repositorio, sino en el de NVIDIA.

No hay datos sobre el entrenamiento de esta pieza: no se indica número de tokens, composición del dataset, ni si hubo RLHF o DPO en el modelo base. La única verificación funcional publicada es empírica y de alcance reducido: con el build de 4 bits y el SDK de LocalLM Lab en un M5 Max con 128 GB, las respuestas de texto fueron idénticas con y sin la parte visual (un prompt, 200 tokens), superó seis comprobaciones de imagen (un recibo, una captura de error, una foto, dos imágenes a la vez, una imagen con una instrucción escrita y una imagen al principio de un chat de ~27.600 tokens) y leyó correctamente ocho de ocho números de seis dígitos en letra grande. El pico de memoria fue de unos 75 GB.

## Capacidades

- Comprensión de imágenes en un modelo multimodal cuando se empareja con el LLM correspondiente: el autor solo ha validado recepción de recibos, capturas de pantalla de errores, fotografías, múltiples imágenes simultáneas y OCR de letra grande simple.
- Manejo de imágenes con texto incrustado (instrucciones escritas en la propia imagen) y de imágenes situadas en posiciones tempranas de conversaciones largas (~27.600 tokens).
- Inclusión experimental de la capa de parcheo para vídeo (no probada).
- No incluye generación de texto por sí solo, ya que carece de modelo de lenguaje.
- No disponible: tool calling, function calling, soporte de agentes, capacidades multilingües o modos de razonamiento (dependen del LLM con el que se empareje).

## Casos de uso

- Procesado de recibos y facturas en local: el extracto visual permite, junto con el modelo base cuantizado a 4 bits en MLX, extraer datos de documentos fotografiados; el autor validó la comprensión de un recibo.
- Análisis de capturas de error en pipelines de soporte: el modelo responde sobre errores visibles en pantalla, útil para diagnóstico asistido integrado en tooling interno.
- OCR de números y referencias en tipografía grande: el autor verificó la lectura correcta de 8 de 8 números de seis dígitos.
- Asistencia multimodal sobre conversaciones largas: soporta imágenes situadas al inicio de contextos de ~27.600 tokens, adecuado para sesiones con historial extenso y adjuntos visuales.
- Despliegue local en Apple Silicon: pensado para entornos con MLX y chips M-series (validado en M5 Max, 128 GB), útil cuando no se puede depender de GPUs NVIDIA en la nube.
- Integración con el modelo base cuantizado a 4 bits: sustituye la parte visual ausente en `rapid-mlx/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MLX-4bit`, permitiendo ahorrar el coste y el peso de mantener el encoder en BF16 dentro del bundle principal.
- Experimentación con vídeo (no validada): la capa de parcheo incluida permite explorar planos secuenciales, pero sin garantías de funcionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas mediciones reportadas son las verificaciones funcionales descritas en la sección de arquitectura (seis comprobaciones de imagen, 8/8 números leídos, pico de 75 GB de memoria en un M5 Max de 128 GB con el build de 4 bits), que el propio autor califica como comprobaciones pequeñas y no como benchmarks.

## Requisitos de hardware

- El fichero de visión ocupa 1,7 GB en BF16; su uso requiere además un LLM compatible (p. ej. el build de 4 bits del modelo base).
- Pico de memoria medido: unos 75 GB en un M5 Max con 128 GB, ejecutando el conjunto completo con el LLM cuantizado a 4 bits.
- Hardware validado: Apple Silicon M-series (M5 Max, 128 GB) con MLX.
- GPU recomendadas: no disponibles para este extracto; el despliegue publicado se orienta a MLX y no se han probado otros runtimes.
- Opciones de despliegue: exclusivamente el runtime MLX; el único cliente probado es el fork `qwen4-nemotron-vision` de `mlx-swift-lm` (`NemotronHOmni`). Otros runtimes MLX no se han probado. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponibles. En la información proporcionada no figuran modelos comparables; el único artefacto relacionado es el propio modelo base `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16` y su variante cuantizada `rapid-mlx/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MLX-4bit`, con los que este repositorio está diseñado para combinarse.

| Modelo | Parametros | Contexto | Licencia | Uso |
|---|---|---|---|---|
| `thisbrain/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-vision-MLX` | Encoder visual C-RADIO + proyector (sin LLM) | No disponible | OpenMDW 1.1 | Pieza complementaria para MLX |
| `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16` | 120B totales, 12B activos | No disponible | OpenMDW 1.1 | Modelo completo en BF16 |
| `rapid-mlx/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MLX-4bit` | Conjunto cuantizado a 4 bits (sin parte visual aparentemente) | No disponible | No disponible en la información | Complemento de este extracto |

## Limitaciones y advertencias

- El repositorio no contiene modelo de lenguaje: no puede ejecutarse de forma autónoma bajo ninguna configuración.
- Requiere un runtime específico que sepa fusionar encoder y LLM; el único probado es el fork `qwen4-nemotron-vision` de `ancientcomputing/mlx-swift-lm`. En cualquier otro runtime MLX el comportamiento es desconocido.
- La verificación publicada es muy limitada: un prompt de 200 tokens, seis comprobaciones visuales y OCR de números grandes; no sustituye a evaluaciones formales.
- El pico de memoria (~75 GB) lo restringe a estaciones con mucha memoria unificada (validado en M5 Max de 128 GB).
- La capa de parcheo para vídeo está incluida pero no se ha probado; no asumir funcionamiento con vídeo.
- Los ficheros Python de `auto_map` referenciados en `config.json` no están en el repositorio, sino en el de NVIDIA; el `llm_config` del fichero de configuración corresponde a la parte de texto sin cuantizar.
- Licencia OpenMDW 1.1 (no comercial, otros requisitos legales); conviene revisar los términos antes de uso comercial.
- Este repositorio no está hecho ni respaldado por NVIDIA; el modelo y su marca pertenecen a NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/thisbrain/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-vision-MLX
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 (revisión `fb0ee0bc6b3f70342afd8d84cb80dbadbaa8a1fe`)
- Complemento 4-bit MLX: https://huggingface.co/rapid-mlx/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MLX-4bit
- Fork de runtime (`NemotronHOmni`, rama `qwen4-nemotron-vision`): https://github.com/ancientcomputing/mlx-swift-lm (ruta no indicada en la documentación; se cita tal cual la referencia del autor)
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
