# skhromov/caramel-2-q4_k_m

## Resumen

Caramel-2 Q4_K_M es una cuantización mixta de precisión del modelo text-to-speech Caramel-2, desarrollado originalmente por Cloudy (cloudy.so) y cuantizado por el usuario skhromov. El modelo base es un sistema TTS de 698,6 millones de parámetros (aproximadamente 1,1B según la model card) orientado a la síntesis de voz en inglés, con una arquitectura que combina un LM base, un estimador de flujo y un vocoder.

Esta versión cuantizada reduce el tamaño de descarga de 2,4 GB a aproximadamente 1,1 GB y el uso de memoria GPU de unos 2 GiB a unos 840 MiB, lo que permite ejecutar el modelo en navegador mediante WebGPU. La cuantización emplea una receta por capas (q8, q4a, q3a) elegida mediante barridos de sensibilidad por capa, manteniendo en 8 bits las partes donde los errores son audibles y reduciendo a 4 o 3 bits las tolerantes.

El modelo es relevante porque demuestra una ruta práctica para desplegar TTS de calidad en entornos con recursos limitados, como aplicaciones web del lado del cliente, sin depender de infraestructura de servidor. La licencia Apache 2.0 facilita su uso comercial con atribución a Cloudy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multi-stack (LM base, estimador de flujo, encoder de características) con vocoder; arquitectura exacta no disponible |
| Parametros totales | 698.569.280 (según metadatos del Hub; la model card indica ~1,1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta por capas: q8 (simétrica, grupo 64), q4a (asimétrica 4 bits, G=64 o G=32), q3a (asimétrica 3 bits, G=64); embeddings, norms, biases y proyecciones pequeñas en bf16; vocoder con 22 de 25 capas lineales en q8 y resto float32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (no GGUF, pese a la nomenclatura `q4_k_m`) |

## Arquitectura y entrenamiento

El modelo base Caramel-2 es un sistema text-to-speech con múltiples componentes: un LM base, un estimador de flujo (`feat_decoder`), un encoder de características, proyecciones puente (`enc_to_lm_proj`, `fusion_concat_proj`, `stop_proj`) y un vocoder. La model card de esta cuantización describe la asignación de precisión por componente: el transformer del estimador de flujo, el LM residual, las proyecciones puente, el `down_proj` del LM base y todas las proyecciones de las capas 12-13 se mantienen en q8; las proyecciones `q/k/v_proj` y `gate/up_proj` de las capas 0-11 usan q4a con G=64; el `o_proj` de capas 0-11 usa q4a con G=32; el encoder de características usa q4a en capas 0-1 y q3a en capas 2+.

El formato de cuantización almacena cada peso cuantizado `X` junto a `X_scale`, agrupado por la dimensión de entrada. q8 es simétrico con valores en [-127, 127]; q4a y q3a son asimétricos con valores en [0, 15] y [0, 7] respectivamente. El header de safetensors incluye una entrada JSON `quantization` con versión 2, preset `q4_k_m` y el formato y tamaño de grupo por tensor.

Según la model card, Caramel-2 fue destilado de VoxCPM2 de OpenBMB (Apache 2.0). No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto.
- Soporte de voces: el repositorio incluye `voices.safetensors`, lo que indica capacidad de condicionamiento por voz.
- Generación con control de semilla y pasos de flujo (la evaluación usa 16 pasos de flujo).
- Ejecución en navegador mediante WebGPU con el runtime de `khromov/caramel-2`.
- No se dispone de información sobre tool calling, capacidades de agente, razonamiento multi-paso, visión, audio de entrada u otras modalidades.

## Casos de uso

- Síntesis de voz en aplicaciones web del lado del cliente: el modelo puede cargarse en el navegador vía WebGPU con unos 840 MiB de memoria GPU, permitiendo TTS sin servidor backend para lectores de contenido, accesibilidad o asistentes web.
- Lectura de artículos y documentos en el navegador: integrado en extensiones o aplicaciones web para convertir texto seleccionado en audio en inglés, aprovechando la reducción de tamaño (1,1 GB) frente al modelo original (2,4 GB).
- Sistemas de accesibilidad para personas con discapacidad visual: generación de voz en local en dispositivos con GPU integrada, sin enviar texto a servicios en la nube.
- Prototipado de interfaces conversacionales: evaluación rápida de voces y calidad TTS en entornos de desarrollo con recursos limitados, usando el runtime WebGPU y el script `caramel.py` con `--quant q4_k_m`.
- Generación de audio para contenido educativo o narración de material en inglés: síntesis por lotes en equipos de gama media gracias al menor consumo de memoria.
- Aplicaciones de privacidad: procesamiento de texto a voz completamente local en el cliente, evitando la transmisión de datos sensibles a servidores externos.

## Benchmarks y rendimiento

La model card proporciona métricas de deriva (distancia log-mel alineada por DTW, menor es más cercano) frente a los pesos bf16 originales en el mismo runtime WebGPU, con el mismo texto, voz, semilla y 16 pasos de flujo:

| Modelo | 8 líneas de evaluación | 12 tomas de test de escucha |
|---|---|---|
| int8 | 4,21 dB | 5,19 dB |
| Q4_K_M (este repo) | 4,99 dB | 6,13 dB |
| Referencia: bf16 en MLX vs WebGPU | – | 3,83 dB |

La model card advierte que estas distancias miden deriva, no artefactos: una toma cuantizada puede seguir una trayectoria ligeramente distinta de la original manteniéndose limpia. En pruebas de escucha, ambas builds de precisión mixta sonaron bien. La receta por capas se ajustó con tres de las líneas de evaluación; las otras cinco y las tomas de escucha no se usaron para el ajuste. No se han publicado resultados de benchmarks estándar (MOS, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 840 MiB de memoria GPU con esta cuantización Q4_K_M (el original bf16 requiere unos 2 GiB; la versión int8, unos 1,1 GiB).
- GPU recomendadas: no se especifican modelos concretos; el requisito principal es soporte de WebGPU para el runtime de navegador. Para ejecución nativa con MLX se requiere hardware Apple Silicon (implícito por el uso de MLX en `caramel.py`).
- Cabe en GPU consumer: sí, con 840 MiB de memoria GPU es viable en GPUs integradas y dedicadas de gama baja con soporte WebGPU.
- Opciones de despliegue: runtime WebGPU de `khromov/caramel-2` (`webgpu/`), que carga el formato tal cual está almacenado; `caramel.py` del mismo fork con `--quant q4_k_m` aplica el mapa de capas a los pesos bf16 originales en tiempo de carga usando el cuantizador de MLX (resultados cercanos pero no idénticos bit a bit a los de WebGPU). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (el formato no es GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (deriva vs bf16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caramel-2 Q4_K_M (este repo) | 698,6M (metadatos) / ~1,1B (card) | No disponible | 4,99 dB (8 líneas) / 6,13 dB (12 tomas) | Apache 2.0 | Hugging Face, ~1,1 GB |
| Caramel-2 int8 (`skhromov/caramel-2-int8`) | Igual que el base | No disponible | 4,21 dB / 5,19 dB | Apache 2.0 | Hugging Face, ~1,1 GiB GPU |
| Caramel-2 Q4_K_S (`skhromov/caramel-2-q4_k_s`) | Igual que el base | No disponible | No disponible (mayor deriva según la card) | Apache 2.0 | Hugging Face, 0,83 GB |
| Caramel-2 original (`naklecha/caramel-2`) | ~1,1B | No disponible | Referencia bf16 | Apache 2.0 | Hugging Face, 2,4 GB |

No se dispone de comparación con modelos TTS de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay indicación de capacidades multilingües.
- La cuantización introduce deriva respecto a los pesos bf16 originales (4,99 dB en las líneas de evaluación, 6,13 dB en las tomas de escucha); las tomas pueden seguir trayectorias ligeramente distintas aunque suenen limpias.
- La receta por capas se ajustó con solo tres líneas de evaluación, lo que limita la generalización de la calibración.
- El formato no es GGUF pese a la nomenclatura `q4_k_m`; requiere el runtime WebGPU específico o el script `caramel.py` con MLX, lo que restringe las opciones de despliegue.
- Licencia Apache 2.0 con obligación de conservar `LICENSE` y `NOTICE` y dar crédito a Cloudy (© 2026 Cloudy Softwares Inc.) al compartir el modelo o trabajos derivados.
- Caramel-2 fue destilado de VoxCPM2 de OpenBMB (Apache 2.0); deben respetarse también las condiciones de la obra original.
- No se dispone de información sobre sesgos, riesgo de alucinación en el sentido de contenido sintetizado, ni límites de longitud de texto de entrada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/skhromov/caramel-2-q4_k_m
- Modelo base: https://huggingface.co/naklecha/caramel-2
- Versión int8: https://huggingface.co/skhromov/caramel-2-int8
- Versión Q4_K_S: https://huggingface.co/skhromov/caramel-2-q4_k_s
- Runtime WebGPU y fork: https://github.com/khromov/caramel-2
- Informe de cuantización: https://github.com/khromov/caramel-2/blob/webgpu-runtime/webgpu/docs/quantization-report.md
- Cloudy: https://cloudy.so
