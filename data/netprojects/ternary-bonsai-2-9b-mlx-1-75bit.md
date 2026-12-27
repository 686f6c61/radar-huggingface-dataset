# netprojects/Ternary-Bonsai-2-9B-mlx-1.75bit

## Resumen

Ternary-Bonsai-2-9B-mlx-1.75bit es un reempaquetado sin pérdida de pesos ternarios de 9B de parámetros desarrollado por netprojects (Paris Michalas) a partir de prism-ml/Ternary-Bonsai-2-9B-mlx-2bit, el modelo ternario multimodal de PrismML para Apple Silicon. El modelo original es un transformer multimodal (pipeline image-text-to-text) cuyos pesos empaquetados son únicamente -1, 0 o +1 multiplicados por una escala por grupo; esta versión reduce el almacenamiento de códigos de 2 bits a 1,75 bits por peso con el formato `mlx-ternary-pack`.

El problema que resuelve es el consumo de memoria en inferencia local sobre Apple Silicon: el empaquetado de 5 pesos por byte reduce el tamaño de los ficheros de pesos de 3,46 GB a 2,97 GB (un 14 % menos) y las 201 capas empaquetadas se reducen un 22 %, mientras que la torre de visión y las capas norm se mantienen intactas. La importancia práctica es que, con 5,1 GB de memoria pico en el modo `small`, el modelo completo cabe en un Mac con Apple Silicon, y en modo `fast` alcanza 158 tok/s de decodificación.

No se re-cuantiza nada: los pesos empaquetados son bit a bit idénticos a los originales (verificación con 0 diferencias y comprobación de los primeros 32 tokens greedy coincidentes con el modelo original), por lo que todas las métricas de calidad de PrismML siguen siendo válidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con pesos ternarios; empaquetado MLX |
| Parametros totales | 9B (según nombre del modelo; recuento de parámetros no verificado por la plataforma) |
| Parametros activos | No disponible (no se indica que sea MoE en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria (pesos -1/0/+1 con escala fp16 por grupo); 1,75 bits por peso (5 pesos/byte); `mode` de ejecución: `small`, `fast`, `stock` (MLX 2-bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (empaquetado MLX), runtime incluido como `mlx_ternary_pack_model.py` |
| Tamano del repo | 3,0 GB (2,97 GB de ficheros de pesos) |
| Libreria | MLX (requiere mlx-lm >= 0.32.2, MLX >= 0.33.0) |
| Base model | prism-ml/Ternary-Bonsai-2-9B-mlx-2bit (revisión `f4e28a59`) |

## Arquitectura y entrenamiento

El modelo original es un transformer multimodal con pesos ternarios: cada peso empaquetado pertenece al conjunto {-1, 0, +1} y se multiplica por una escala compartida por grupo. PrismML lo distribuye como códigos de 2 bits; este reempaquetado combina 5 pesos en cada byte (1,75 bits por peso, contando la escala fp16 de grupo), reduciendo las capas empaquetadas (201) un 22 % y el total del repo un 14 %. La torre de visión y las capas norm conservan su representación original.

No hay re-entrenamiento ni re-cuantización: el repack conserva exactamente los pesos del base y el autor reporta 0 diferencias bit a bit en cada capa empaquetada y coincidencia de los primeros 32 tokens greedy con el modelo original. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) en la documentación proporcionada. El runtime ofrece tres modos: `small` (pesos empaquetados en memoria, 145 tok/s, 5,1 GB pico), `fast` (desempaquetado en carga y kernels propios, 158 tok/s, 6,8 GB pico) y `stock` (capas MLX 2-bit para salida idéntica al 2-bit original, 128 tok/s, 7,2 GB). Mediciones realizadas en MacBook Pro M5 Max con mlx-ternary-pack 0.3.0, decodificación greedy de 128 tokens tras prompt de ~2.000 tokens.

## Capacidades

- Generación de texto y conversación multi-turno (`conversational`).
- Comprensión de imagen (image-text-to-text) mediante la torre de visión del modelo base, sin cambios en el repack.
- Modo vision a través de `mlx-ternary-pack vlm-generate`.
- Servidor OpenAI-compatible (`mlx-ternary-pack server --port 8080`).
- Ejecución en tres modos: `small` (mínima memoria), `fast` (mayor velocidad) y `stock` (fidelidad exacta al 2-bit original).
- Dos puntos de integración: CLI de `mlx-ternary-pack` o `mlx_lm` estándar con `--trust-remote-code`.
- Capacidades de tool calling, agentes, razonamiento multi-paso y multilingüismo: no disponible en la información.

## Casos de uso

- Inferencia de un modelo multimodal de 9B completamente en local en un portátil con Apple Silicon (p. ej. MacBook Pro): el modo `small` deja el pico de memoria en 5,1 GB, lo que permite ejecutar el modelo con otros procesos abiertos.
- Prototipado de asistentes de conversación sin GPU: el servidor OpenAI-compatible (`mlx-ternary-pack server`) permite conectar clientes HTTP existentes sin escribir integración propia.
- Descripción y análisis de imágenes en escritorio (`vlm-generate --image photo.jpg --prompt ...`): útil para clasificación o descripción de fotos en flujos de trabajo locales con privacidad de datos.
- Evaluaciones de modelos ternarios en Apple Silicon: el modo `stock` reproduce la salida exacta del build 2-bit de PrismML, permitiendo comparar mediciones contra el modelo de referencia.
- Experimentos de formatos de empaquetado: el repositorio incluye el manifiesto `trit-manifest.json` con SHA-256 por fichero y tensor, lo que facilita auditoría y reproducibilidad de pesos.
- Pipelines de CI/CD en macOS: la verificación `mlx-ternary-pack verify` permite comprobar bit a bit una descarga o copia antes de usarla en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Únicos datos de rendimiento proporcionados (MacBook Pro M5 Max, mlx-ternary-pack 0.3.0, MLX 0.33.0, mlx-lm 0.32.2, greedy, 128 tokens tras prompt de ~2.000 tokens, mediana de 3 ejecuciones):

| Modo | Decodificacion | Memoria pico |
|---|---|---|
| `small` | 145 tok/s | 5,1 GB |
| `fast` | 158 tok/s | 6,8 GB |
| `stock` (MLX 2-bit) | 128 tok/s | 7,2 GB |

## Requisitos de hardware

- Entorno objetivo: Apple Silicon (MLX). No hay soporte documentado para CUDA ni CPU genérica en esta información.
- Memoria: 5,1 GB pico en modo `small`, 6,8 GB en `fast` y 7,2 GB en `stock` (medido en M5 Max con prompt de ~2.000 tokens).
- Equipos recomendados: Mac con chip de la serie M (la medición es en M5 Max). No se publican datos para M1/M2/M3/M4, ni para GPUs NVIDIA (A100, H100, RTX 4090).
- Despliegue: `mlx-ternary-pack` (CLI generate/chat/server/vlm-generate/verify) o `mlx_lm.generate --trust-remote-code` (MLX la carga como runtime propio del repo).
- Integración: servidor OpenAI-compatible puerto 8080; `mlx_ternary_pack.patch_mlx_lm()` para usar la librería en código propio.
- Latencia y throughput: 128–158 tok/s de decodificación (ver tabla de benchmarks) en el entorno medido.

## Comparativa con modelos similares

| Modelo | Parametros | Formato de pesos | Tamanio de pesos | Decodificacion | Licencia |
|---|---|---|---|---|---|
| netprojects/Ternary-Bonsai-2-9B-mlx-1.75bit | 9B (sin verificar) | Ternaria 1,75 bits, MLX | 2,97 GB | 128–158 tok/s (M5 Max) | Apache 2.0 |
| prism-ml/Ternary-Bonsai-2-9B-mlx-2bit | 9B (sin verificar) | Ternaria 2 bits, MLX | 3,46 GB | 128 tok/s (`stock`, misma medición) | Apache 2.0 |

No se dispone en la información proporcionada de modelos comparables adicionales de la misma categoría (multimodal ternario para Apple Silicon), por lo que el resto de la comparativa se considera no disponible.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos, alucinaciones, cobertura lingüística ni longitud de contexto; no se puede caracterizar el comportamiento en producción con esos factores.
- Los modos `small` y `fast` alteran el orden de las sumas respecto a las capas 2-bit de MLX, por lo que respuestas largas pueden elegir otra palabra en casos de empate prácticamente estrecho frente al original.
- El paquete no incluye las notas de runtime de PrismML (`MTP.md`, `PACK-RUNTIME.md`, `quickstart.py`), que describen carpetas de runtime ajenas a este repack.
- Está destinado a Apple Silicon con MLX; no hay rutas documentadas para vLLM, llama.cpp, Ollama ni TGI. Cualquier despliegue en GPU NVIDIA o en Linux queda fuera de la información disponible.
- Licencia Apache 2.0 del modelo original, mantenida junto con su aviso; el reempaquetado no cambia la licencia, pero la información no detalla condiciones adicionales específicas para uso comercial.
- El recuento de parámetros (9B) procede del nombre del modelo y no está verificado por la plataforma; no se debe inferir VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-2-9B-mlx-1.75bit
- Modelo base (PrismML 2-bit): https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-mlx-2bit
- Repositorio del runtime `mlx-ternary-pack`: https://github.com/internet-projects/mlx-ternary-pack
- Informe técnico (DOI/Zenodo): https://doi.org/10.5281/zenodo.25680871
- Sitio del autor (NetProjects): https://netprojects.com
