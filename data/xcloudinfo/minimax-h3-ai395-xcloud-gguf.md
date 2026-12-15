# xCloudinfo/MiniMax-H3-AI395-xCloud-GGUF

## Resumen

MiniMax-H3-AI395-xCloud-GGUF es una cuantización en formato GGUF del modelo de generación de vídeo MiniMax H3, publicada por xCloudinfo (云碩科技). MiniMax H3 es un modelo de difusión para generación de vídeo con audio estéreo sincronizado, que acepta texto e imágenes de referencia (pipeline `image-text-to-video`). El modelo base completo en bf16 ocupa 40,2 GB (versión podada) y su codificador de texto (Qwen3-VL-32B truncado a 50 capas) otros 51,5 GB, lo que impide ejecutarlo en una sola GPU de memoria unificada de 96 GiB como la del Ryzen AI Max+ 395.

La aportación de esta ficha es la cuantización a GGUF mediante `stable-diffusion.cpp`, que reduce el conjunto a unos 49 GB (denoiser Q8_0 + codificador de texto Q8_0) y permite generar vídeo en un AMD Ryzen AI Max+ 395 (gfx1151, ROCm) o en un NVIDIA DGX Spark (GB10). El repositorio pesa 112,3 GB e incluye varias cuantizaciones del denoiser (Q8_0 a Q4_K) y del codificador de texto (Q8_0 y Q6_K). Los metadatos del Hub indican 20.111.438.744 parámetros de pesos completos. La licencia es la MiniMax H3 Community License Agreement, con restricciones geográficas y comerciales relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo con codificador de texto Qwen3-VL-32B truncado a 50 capas; decodificadores VAE de vídeo y audio separados |
| Parametros totales | 20.111.438.744 (metadatos del Hub, pesos completos) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Denoiser: Q8_0, Q6_K, Q5_K, Q4_K. Codificador de texto: Q8_0, Q6_K. VAE sin cuantizar (fp16 vídeo, fp32 audio) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MiniMax H3 Community License Agreement (con restricciones geográficas y comerciales) |
| Formato de pesos | GGUF (denoiser y codificador de texto); safetensors para los VAE |

## Arquitectura y entrenamiento

MiniMax H3 es un modelo de difusión para generación de vídeo que produce simultáneamente fotogramas y una pista de audio estéreo. El pipeline combina un denoiser de difusión (podado, 40,2 GB en bf16) con un codificador de texto basado en Qwen3-VL-32B truncado a 50 capas (51,5 GB en bf16), más dos VAE separados: uno de vídeo en fp16 y otro de audio en fp32. La variante disponible en este repositorio es la `fl2va` (texto más primer y último fotograma); la variante `ref2va` (referencia imagen-vídeo-audio) es otro checkpoint no incluido aquí.

La cuantización se realizó con `stable-diffusion.cpp` (`master-1245-42c0a99`) mediante `sd-cli -M convert`, sin matriz de importancia. Solo se ofrece la versión podada del denoiser: en la comparación de los safetensors originales, los 52 bloques principales son idénticos bit a bit y la diferencia está en la proyección adaln de cada bloque (matriz 2688×96768 en la versión sin podar frente a una tabla temporal 8×96768 en la podada). Como 2688 no es múltiplo de 256, las cuantizaciones K dejan esos tensores en BF16, por lo que las versiones sin podar Q4_K–Q6_K (37–43 GB) resultan más grandes que Q8_0 (35,2 GB) sin ganancia apreciable de calidad. El modelo es destilado: `--cfg-scale` debe ser exactamente 1.0 o la ejecución se aborta.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) y de texto más primer/último fotograma (image-text-to-video).
- Generación simultánea de audio estéreo sincronizado con el vídeo.
- Resolución y duración medidas: 864×480, 56 fotogramas (unos 2,3 segundos a 24 fps), 20 pasos de muestreo.
- Control de semilla y RNG determinista (`--rng cpu`).
- Soporte multilingüe limitado a chino e inglés en las indicaciones.
- No dispone de tool calling, function calling ni modo agente: es un modelo generativo de medios, no un modelo de lenguaje conversacional.

## Casos de uso

- Generación de clips cortos para redes sociales: con 864×480 y 56 fotogramas (unos 2,3 segundos) el modelo produce vídeo con audio en 205–219 segundos en un DGX Spark y 383 segundos en un Ryzen AI Max+ 395, suficiente para prototipado de piezas cortas.
- Creación de vídeo con audio ambiental integrado: al generar la pista estéreo junto con los fotogramas, se evita el paso separado de doblaje o sonorización en escenas como lluvia, tráfico o ambientes urbanos.
- Interpolación entre primer y último fotograma: la variante `fl2va` permite fijar el fotograma inicial y final y generar la transición intermedia, útil para animar storyboards o viñetas.
- Prototipado en hardware de memoria unificada: la cuantización Q8_0 (49 GB en total) cabe en los 96 GiB asignados a GPU de un Ryzen AI Max+ 395 o en un DGX Spark GB10, lo que permite ejecutar el modelo en estaciones de trabajo sin GPU dedicada de gran VRAM.
- Evaluación comparativa de cuantizaciones: el repositorio incluye medidas de SSIM por nivel de cuantización (Q8_0 = 0,865; Q6_K = 0,831; Q5_K = 0,719; Q4_K = 0,737 frente al bf16 podado), útiles para decidir el compromiso entre tamaño y fidelidad.
- Integración en pipelines de generación de contenido con `ffmpeg`: `stable-diffusion.cpp` invoca `ffmpeg` externo para escribir el MP4, por lo que el modelo se puede encadenar con utilidades de postprocesado ya existentes.
- Investigación sobre cuantización de modelos de difusión de vídeo: el repositorio documenta el efecto de la cuantización del codificador de texto (bf16 = 0,855; Q8_0 = 0,865; Q6_K = 0,832; Q4_K = 0,795), un dato poco habitual en modelos de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica mediciones de tiempo y fidelidad (SSIM) en hardware real:

| Configuración | Tamaño | SSIM (vs. bf16 podado) | Tiempo por vídeo | Memoria mínima libre |
|---|---|---|---|---|
| Denoiser bf16 podado (referencia) | 40,2 GB | — | 234–237 s (GB10) | 51,9 GB |
| Denoiser Q8_0 | 21,41 GB | 0,865 | 205–219 s (GB10); 383 s (AI 395) | 70,5 GB |
| Denoiser Q6_K | 16,55 GB | 0,831 | 212–224 s (GB10) | 73,0 GB |
| Denoiser Q5_K | 13,89 GB | 0,719 | 202–207 s (GB10) | 73,0 GB |
| Denoiser Q4_K | 11,38 GB | 0,737 | 199–203 s (GB10); 457–490 s (AI 395) | 72,9 GB |
| Denoiser bf16 sin podar (oficial) | 66,3 GB | 0,740 | 246–251 s (GB10) | 24,3 GB |

| Codificador de texto (denoiser fijo Q8_0) | Tamaño | SSIM |
|---|---|---|
| bf16 | 51,5 GB | 0,855 |
| Q8_0 | 27,49 GB | 0,865 |
| Q6_K | 21,62 GB | 0,832 |
| Q4_K | 15,08 GB | 0,795 |

El autor advierte que el SSIM refleja diferencias de trayectoria de muestreo (composición o movimiento distintos), no degradación de calidad; la revisión visual de los fotogramas no mostró artefactos. En el Ryzen AI Max+ 395, Q8_0 resultó más rápido que Q4_K porque la desquantización K en HIP es más lenta. Desglose de tiempos en AI 395: muestreo 19–28 s por paso, decodificación de vídeo unos 17 s, codificación de texto unos 38 s.

## Requisitos de hardware

- VRAM/memoria unificada estimada: Q8_0 (denoiser + codificador de texto) ronda los 49 GB; Q4_K + Q6_K baja a unos 33 GB. Los VAE se cargan aparte sin cuantizar.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (gfx1151, ROCm 7.1.1, 96 GiB asignados a GPU) y NVIDIA DGX Spark (GB10). No se han medido otras GPU en la información disponible.
- Cabe en GPU de consumo: no en tarjetas con menos de 48 GB de VRAM; requiere memoria unificada de 96 GiB o GPU profesional de gran capacidad.
- Opciones de despliegue: `stable-diffusion.cpp` compilado con HIP (`-DSD_HIPBLAS=ON -DGPU_TARGETS=gfx1151`) o con soporte CUDA; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: 205–219 s por vídeo de 2,3 s en GB10 y 383 s en AI 395 con Q8_0. En AI 395 es obligatorio usar `--mmap --max-ram 2` para no agotar los 31 GiB de memoria del sistema.
- Requisito adicional: `ffmpeg` instalado en la máquina, porque `stable-diffusion.cpp` lo invoca para escribir el MP4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-AI395-xCloud-GGUF | 20.111.438.744 | No disponible | 205–383 s por clip de 2,3 s (864×480, 56 fotogramas) | MiniMax H3 Community License | Hugging Face, GGUF |
| MiniMax H3 bf16 oficial (Comfy-Org) | No disponible | No disponible | 234–251 s por clip en GB10 | MiniMax H3 Community License | Hugging Face, safetensors |
| Qwen3-VL-32B (codificador de texto) | 32B (truncado a 50 capas) | No disponible | No aplica (solo codificación) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de generación de vídeo con audio comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo se ofrece la variante `fl2va` (texto más primer y último fotograma); la variante `ref2va` no está incluida.
- Todas las mediciones corresponden a clips cortos (864×480, 56 fotogramas, 20 pasos); el tiempo y la memoria para mayor resolución o duración no se han medido.
- En el Ryzen AI Max+ 395 se observó un reinicio de GPU (`MES failed to respond`) en 1 de 5 ejecuciones durante la decodificación final; el autor lo atribuye a un problema de controlador y sugiere `--vae-tiling` sin haberlo verificado.
- `--cfg-scale` debe ser 1.0 por ser un modelo destilado; valores mayores abortan la ejecución.
- Restricción geográfica de licencia: quedan excluidos la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos; los residentes en esas zonas no pueden descargar ni usar el modelo ni sus resultados.
- Uso comercial: los productos o servicios con ingresos anuales superiores a 20 millones de dólares requieren autorización escrita previa de MiniMax; además, los productos comerciales deben mostrar de forma destacada "MiniMax H3" en la interfaz.
- Redistribución: obligatorio adjuntar la licencia completa y el archivo `NOTICE`; los servicios que ofrezcan vídeos generados deben implantar mecanismos antiabuso y un canal de denuncia.
- Prohibiciones: no usar H3 ni sus resultados para mejorar otros modelos de IA, no usar con fines militares y marcar claramente como generado por máquina cualquier resultado publicado en público.
- El codificador de texto deriva de Qwen3-VL-32B bajo Apache 2.0; el resto del modelo queda bajo la licencia comunitaria de MiniMax.
- Riesgo de alucinación visual: al ser un modelo generativo de medios, puede producir contenido incoherente o no fiel a la indicación; no se han publicado tasas de fallo.
- Idiomas limitados a chino e inglés en las indicaciones.
- Los VAE no están cuantizados y deben descargarse de Comfy-Org/MiniMax-H3.
- xCloudinfo declina toda responsabilidad sobre los resultados del modelo y su uso posterior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xCloudinfo/MiniMax-H3-AI395-xCloud-GGUF
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio de pesos bf16 y VAE: https://huggingface.co/Comfy-Org/MiniMax-H3
- Otros modelos de xCloudinfo: https://hf.co/xCloudinfo
- Licencia: archivo `LICENSE` dentro del repositorio
