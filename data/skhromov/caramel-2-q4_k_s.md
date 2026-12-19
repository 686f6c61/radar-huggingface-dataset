# skhromov/caramel-2-q4_k_s

## Resumen

Caramel-2 Q4_K_S es una cuantización mixta de precisión reducida del modelo de texto a voz Caramel-2 (1.100 millones de parámetros), desarrollado por Cloudy. Esta variante, publicada por el usuario skhromov, reduce el peso de descarga de 2,4 GB a unos 0,88 GB y el uso de memoria GPU de aproximadamente 2 GiB a unos 610 MiB, con el objetivo de ejecutar el modelo directamente en el navegador mediante WebGPU.

La cuantización aplica precisión por capas según barridos de sensibilidad: las partes donde los errores son audibles mantienen 8 bits y las tolerantes bajan a 4 o 3 bits. Aunque el nombre sigue la convención `_M`/`_S` de llama.cpp, los pesos son ficheros safetensors estándar, no GGUF. El modelo está orientado a la síntesis de voz en inglés y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multi-pila para texto a voz (flow estimator, residual LM, base LM, encoder de características y vocoder) |
| Parametros totales | 296.587.840 (pesos del repo cuantizado; el original declara 1,1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8, q4a (asimétrica, grupo 32/64), q3a (asimétrica, grupo 64); embeddings, normas, sesgos y proyecciones pequeñas en bf16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors y vocoder.safetensors cuantizados; resto copiado del original) |

## Arquitectura y entrenamiento

El modelo base Caramel-2 es un sistema de texto a voz de 1,1B parámetros compuesto por cuatro pilas transformer (encoder de características, base LM, residual LM y flow estimator) más un vocoder. Fue destilado de VoxCPM2 de OpenBMB (Apache 2.0). La cuantización de esta variante afecta a las capas lineales de las cuatro pilas y a las proyecciones puente (`enc_to_lm_proj`, `fusion_concat_proj`, `stop_proj`): el flow estimator, el residual LM y los puentes usan q4a con grupo 32; en la base LM, `down_proj` de las capas 12-13 usa q8, `down_proj` de las capas 0-11 usa q4a con grupo 32, `o_proj` usa q4a con grupo 64 y `q/k/v_proj` y `gate/up_proj` usan q3a con grupo 64; el encoder de características usa q3a con grupo 64. En total hay 2 tensores q8, 141 q4a y 154 q3a. El vocoder cuantiza 22 de sus 25 capas lineales a q8 y mantiene el resto en float32.

Cada peso cuantizado se almacena como `X` más `X_scale` agrupado por la dimensión de entrada. El formato q8 es simétrico (`w = q * scale`, q en [-127, 127]); q4a y q3a son asimétricos (`w = q * scale + min`) con escalas empaquetadas como dos float16 en un U32 al estilo WGSL `pack2x16float`. La cabecera safetensors incluye una entrada JSON `quantization` con versión, preset y formato por tensor. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto y una voz de referencia del fichero `voices.safetensors`.
- Generación de audio con control de pasos de flujo (16 pasos en las evaluaciones publicadas).
- Ejecución en navegador mediante WebGPU con el runtime de `khromov/caramel-2` (`webgpu/`).
- Carga directa de los safetensors cuantizados sin conversión previa en el runtime WebGPU.
- Compatibilidad con el script `caramel.py` del fork, que aplica el mismo mapa de capas con `--quant q4_k_s` usando el cuantizador de MLX (resultados cercanos, no idénticos bit a bit).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz en el navegador: el modelo cabe en unos 610 MiB de VRAM y se carga con WebGPU, lo que permite generar voz en cliente sin servidor y sin enviar texto a terceros.
- Aplicaciones web de accesibilidad: lectura en voz alta de contenido dinámico en el navegador con descarga inicial de 0,88 GB, viable para usuarios que necesitan TTS local.
- Prototipado de interfaces conversacionales: integración en demos web con WebGPU para evaluar voces y prosodia antes de desplegar el modelo completo en servidor.
- Edición y doblaje de contenido en inglés: generación de pistas de voz a partir de guiones con una voz de referencia fija, útil para vídeos, audiolibros o material formativo.
- Sistemas embebidos con GPU integrada: al requerir solo 610 MiB, puede ejecutarse en equipos con iGPU o portátiles modestos donde el modelo original de 2 GiB no cabe.
- Evaluación comparativa de cuantizaciones: el repo documenta distancias log-mel frente al original, lo que permite medir el impacto de la cuantización en pipelines de investigación de TTS.
- Generación de avisos y notificaciones por voz en aplicaciones de escritorio: el formato safetensors y el runtime MLX permiten ejecución local con latencia baja en Apple Silicon.

## Benchmarks y rendimiento

Distancias log-mel alineadas por DTW frente a los pesos bf16 originales en el mismo runtime WebGPU, mismo texto, voz, semilla y 16 pasos de flujo (menor es más cercano):

| Variante | 8 líneas de evaluación | 12 tomas de test de escucha |
|---|---|---|
| int8 | 4,21 dB | 5,19 dB |
| Q4_K_S (este repo) | 8,42 dB | 8,69 dB |
| Referencia: bf16 en MLX vs WebGPU | – | 3,83 dB |

Estas distancias miden deriva respecto al original, no artefactos: en pruebas de escucha ambas variantes de precisión mixta sonaron bien. La receta por capas se ajustó con tres de las líneas de evaluación; las otras cinco y las tomas de escucha no se usaron para el ajuste. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 610 MiB con el modelo cargado (el original necesita unos 2 GiB; la variante int8, unos 1,1 GiB).
- Tamaño en disco: aproximadamente 0,88 GB de descarga (el repo ocupa 0,9 GB).
- GPU recomendadas: cualquier GPU con soporte WebGPU para el runtime de navegador; en escritorio, el fork admite MLX en Apple Silicon. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, por su huella de 610 MiB, aunque no se detallan modelos concretos.
- Opciones de despliegue: runtime WebGPU de `khromov/caramel-2` (`webgpu/`) y `caramel.py` con `--quant q4_k_s` sobre MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (los pesos no son GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (distancia log-mel) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caramel-2 Q4_K_S (este repo) | 296,6M en repo cuantizado (base 1,1B) | no disponible | 8,42 dB (8 líneas) / 8,69 dB (12 tomas) | Apache 2.0 | Hugging Face, safetensors |
| Caramel-2 int8 | no disponible | no disponible | 4,21 dB / 5,19 dB | Apache 2.0 | Hugging Face, safetensors |
| Caramel-2 Q4_K_M | no disponible | no disponible | no disponible (1,07 GB, más cercano al original) | Apache 2.0 | Hugging Face, safetensors |
| Caramel-2 original (bf16) | 1,1B | no disponible | referencia (3,83 dB MLX vs WebGPU) | Apache 2.0 | Hugging Face, safetensors |

## Limitaciones y advertencias

- Solo soporta inglés; no hay datos de otros idiomas.
- La cuantización introduce deriva audible medible (8,42 dB frente a 4,21 dB de int8); las tomas pueden seguir una trayectoria ligeramente distinta a la del original aunque suenen limpias.
- Los pesos no están en formato GGUF: no son compatibles con llama.cpp, Ollama ni vLLM; requieren el runtime WebGPU del fork o el script MLX.
- El repo cuantizado tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria.
- Riesgo de alucinación en el texto de entrada o en la prosodia no cuantificado en la documentación disponible.
- Restricciones de licencia: Apache 2.0 obliga a conservar `LICENSE` y `NOTICE` y a acreditar a Cloudy Softwares Inc. al compartir el modelo o trabajos derivados; Caramel-2 fue destilado de VoxCPM2 de OpenBMB (Apache 2.0).
- El ajuste de la receta por capas se hizo con solo tres líneas de evaluación, lo que limita la generalización de las métricas publicadas.
- No se documentan sesgos conocidos ni límites de longitud de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/skhromov/caramel-2-q4_k_s
- Modelo base: https://huggingface.co/naklecha/caramel-2
- Variante int8: https://huggingface.co/skhromov/caramel-2-int8
- Variante Q4_K_M: https://huggingface.co/skhromov/caramel-2-q4_k_m
- Fork con runtime WebGPU: https://github.com/khromov/caramel-2
- Informe de cuantización: https://github.com/khromov/caramel-2/blob/webgpu-runtime/webgpu/docs/quantization-report.md
- Cloudy: https://cloudy.so
