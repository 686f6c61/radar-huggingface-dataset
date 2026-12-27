# netprojects/Ternary-Bonsai-2.5-27B-mlx-1.75bit

## Resumen
Ternary-Bonsai-2.5-27B-mlx-1.75bit es un repack cuantizado del modelo PrismML Ternary-Bonsai-2.5-27B en su variante MLX de 2 bits, perteneciente a la familia Bonsai 2.5 (arquitectura base no detallada en la card) y adaptado a Apple Silicon. El implementado por NetProjects (Paris Michalas) mediante la herramienta `mlx-ternary-pack`, y su proposito es reducir el peso de los pesos ternarios empaquetados a 1,75 bits por parametro (5 pesos por byte mas escala de grupo en fp16) sin recuantizar.

EL modelo es relevante porque consigue un ahorro del 19% en descarga (7,00 GB frente a 8,60 GB) y del 22% en las capas empaquetadas, manteniendo identidad bit a bit con el original, y ofrece tres modos de ejecucion (small, fast, stock) con distintos compromisos de memoria (hasta 10,7 GB) y velocidad (hasta 55 tok/s) medidos en un MacBook Pro con M5 Max. Esto lo convierte en una opcion practica para ejecutar modelos multimodales de 27B parametros en portatiles y equipos Apple Silicon con memoria unificada moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto-imagen) con pesos ternarios; arquitectura interna concreta no disponible |
| Parametros totales | 27B nominales (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (se desconoce si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternario (-1, 0, +1) con escala de grupo en fp16; almacenamiento a 1,75 bits por peso (repack). Compatible con 2-bit MLX en modo stock |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (biblioteca MLX); 401 capas empaquetadas |

## Arquitectura y entrenamiento
La arquitectura interna del modelo base (PrismML Ternary-Bonsai-2.5-27B) no se documenta en la card de este repack; si se indica que todos los pesos empaquetados son ternarios (-1, 0, +1) multiplicados por una escala por grupo, y que el repo conserva intacta la torre de vision, lo que confirma un pipeline image-text-to-text.

Este repack no reentrena ni recuantiza: los pesos empaquetados son exactamente los del original PrismML 2-bit MLX (revision `aa432fd0`), y se ha validado bit a bit con 0 diferencias en todas las capas empaquetadas (manifest SHA-256 por fichero y tensor en `trit-manifest.json`). El proceso de empaquetado, la motivacion tecnica y el analisis denso vs MoE en Apple Silicon se documentan en el informe tecnico "When Does Packing Ternary Weights Pay Off? Dense and Mixture-of-Experts Models on Apple Silicon". No se dispone de detalles sobre datos de entrenamiento, tokens, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades
- Generacion de texto conversacional (pipeline conversational)
- Procesamiento multimodal imagen-texto: entrada de imagenes y descripcion mediante la torre de vision conservada
- Ejecucion en Apple Silicon con MLX; servidor compatible OpenAI incluido en `mlx-ternary-pack`
- Tres modos de ejecucion (small, fast, stock) con distinto consumo de memoria y velocidad
- Carga mediante `mlx-lm` 0.32.2+ con `--trust-remote-code` (runtime incluido en el repo como `mlx_ternary_pack_model.py`)
- Soporte de tool calling, agentes, razonamiento, codigo o matematicas: no disponible en la informacion

## Casos de uso
- Asistentes conversacionales locales en Mac: ejecucion de un modelo 27B con 10,7-15,9 GB de memoria pico segun modo, adecuado para portatiles Apple Silicon con memoria unificada de 16-32 GB.
- Descripcion y analisis de imagenes en local: la torre de vision permitir usar `mlx-ternary-pack vlm-generate` para clasificar fotos, extraer texto o generar captions sin enviar datos a la nube.
- Servidor OpenAI-compatible en desarrollo: el comando `mlx-ternary-pack server` expone una API compatible con OpenAI para prototipar clientes y pipelines sin GPU dedicada.
- Evaluacion comparativa de esquemas de empaquetado ternario: util para investigadores que comparan modos small/fast/stock con la misma base de pesos y metricas objetivas de memoria y tok/s.
- Prototipado offline en campo sin conexion: modelos locales de 27B aptos para dispositivos Apple Silicon en entornos con requisitos de privacidad.
- Despliegue educativo y de investigacion sobre cuantizacion ternaria: reproducir resultados del informe tecnico con verificacion bit a bit via `mlx-ternary-pack verify`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La card indica que "todas las cifras de calidad del modelo original aplican sin cambios" porque el repack es lossless.

Rendimiento de inferencia medido en MacBook Pro M5 Max con `mlx-ternary-pack` 0.3.0, MLX 0.33.0 y `mlx-lm` 0.32.2, greedy decode de 128 tokens tras prompt de aproximadamente 2.000 tokens (mediana de tres ejecuciones):

| Modo | Decode | Memoria pico |
|---|---|---|
| small | 46 tok/s | 10,7 GB |
| fast | 55 tok/s | 15,3 GB |
| stock (MLX 2-bit) | 44 tok/s | 15,9 GB |

## Requisitos de hardware
- Memoria pico medida: 10,7 GB (modo small), 15,3 GB (fast), 15,9 GB (stock) en Apple Silicon.
- GPU recomendada: chip Apple Silicon de gama alta tipo M5 Max para las cifras anteriores; otros chips Apple no documentados.
- No es ejecutable en GPU consumer NVIDIA/AMD con este runtime: la libreria es MLX (Apple Silicon).
- Despliegue: `mlx-ternary-pack` (generate, chat, server OpenAI-compatible, vlm-generate) o `mlx-lm` 0.32.2+ con `--trust-remote-code` (solo texto).
- No disponible soporte en vLLM, llama.cpp, Ollama o TGI para este formato 1,75-bit.
- Throughput estimado: 44-55 tok/s segun modo (medidos en M5 Max); no hay datos de latencia publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano repo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Ternary-Bonsai-2.5-27B-mlx-1.75bit | 27B (nominal) | 1,75-bit ternario | 7,00 GB | Apache 2.0 | HF, MLX |
| prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit | 27B (nominal) | 2-bit | 8,60 GB | Apache 2.0 | HF, MLX |
| Otros modelos 27B MLX cuantizados | no disponible | no disponible | no disponible | no disponible | no disponible |

El repack ofrece un 19% menos de descarga y hasta un 25% mas de throughput (55 vs 44 tok/s) que el original en modo fast, a costa de que small/fast pueden diferir en tokens ante empates practicos al sumar en orden distinto.

## Limitaciones y advertencias
- El repack no es una recuantizacion: la calidad depende integramente del modelo base PrismML, cuyas limitaciones de sesgo, alucinacion y contexto no se documentan aqui.
- Idiomas soportados no disponibles; no se garantiza calidad en espanol u otros idiomas.
- Longitud de contexto no disponible.
- Modos small y fast pueden elegir una palabra distinta al modo original en respuestas largas ante empates practicos; solo stock reproduce exactamente la salida del 2-bit.
- Restricciones de ejecucion: requiere Apple Silicon y MLX; no funciona en CUDA. El uso con `mlx-lm` sin `mlx-ternary-pack` solo cubre texto y exige `--trust-remote-code`.
- El repositorio omite `quickstart.py` del autor original; las notas de runtime de PrismML sobre carpetas propias no aplican.
- Licencia Apache 2.0 permite uso comercial; sin embargo, el modelo base puede estar sujeto a los avisos de PrismML, conservados en el repo (deben revisarse).
- Alcance del recuento de parametros sin verificar: no se infiera VRAM a partir de los 27B nominales, usar las cifras medidas de memoria.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-2.5-27B-mlx-1.75bit
- Modelo base (PrismML 2-bit MLX): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit
- Repositorio de la herramienta: https://github.com/internet-projects/mlx-ternary-pack
- Informe tecnico: https://doi.org/10.5281/zenodo.25680871
- Sitio del autor: https://netprojects.com
