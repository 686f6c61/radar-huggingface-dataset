# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit

## Resumen
NemoChonk-Flash-422B-A24B-Preview-MLX-3bit es una cuantización en formato MLX a 3 bits del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview (también conocido como Mistral 5 Flash Preview), publicada por Xylolabs el 18 de diciembre de 2026. El modelo base es un transformer de arquitectura mixture-of-experts (MoE) con 422,1 mil millones de parámetros totales y 24,1 mil millones activos, capaz de procesar entradas de texto e imagen y generar texto con una ventana de contexto de 1 millón de tokens.

Esta versión MLX-3bit reduce el peso del repositorio a 198,48 GB para que el modelo quepa en memoria unificada de Apple Silicon de 256 GB, manteniendo los expertos enrutados en 3 bits afines (group_size=64), las proyecciones de texto no enrutadas en 8 bits y los pesos de visión en BF16. El modelo destaca en cargas de trabajo agénticas y de programación, con soporte para múltiples niveles de esfuerzo de razonamiento (low, high, max) seleccionables por petición.

Su relevancia radica en que hace accesible un modelo de escala fronteriza de 422B a hardware Apple Silicon, aunque requiere un loader propio (`mlx_mistral_large5.py`) porque el soporte de `mlx-lm` para `mistral_large5` aún está pendiente. Licenciado bajo Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), familia `mistral_large5` |
| Parametros totales | 422,1B (modelo base) |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 3-bit afín (group_size=64) en expertos enrutados; 8-bit afín (group_size=64) en proyecciones de texto no enrutadas; BF16 en visión |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (MLX), con `tekken.json` como tokenizador |
| Tokenizador | n4-v6 (~262k vocabulario) |
| Tamaño del repo | 198,48 GB (3,76 bpw) |
| Modalidades | Entrada texto e imagen; salida texto |
| Esfuerzo de razonamiento | Low / High (por defecto) / Max |
| Librería | mlx |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura transformer con mezcla de expertos (MoE) que combina 422,1B parámetros totales con 24,1B activos por token, lo que permite mantener una ventana de contexto de 1M tokens dentro de un recuento total de parámetros menor que el de otros modelos fronterizos abiertos comparables. El pipeline declarado es `image-text-to-text`, indicando un codificador de visión integrado que permanece en BF16 en esta cuantización.

Mistral 5 Flash Preview fue preentrenado de forma conjunta con NVIDIA a través de la Nemotron Coalition. La model card del modelo base no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. En la cuantización de Xylolabs, los expertos enrutados usan 3 bits afines calibrados (group_size=64), mientras que las proyecciones de texto no enrutadas conservan 8 bits para mitigar el impacto en calidad. Existe un loader Metal independiente empaquetado en el repo junto con los safetensors estándar.

## Capacidades
- Generación de texto y razonamiento con múltiples niveles de esfuerzo (low, high, max) para equilibrar latencia y precisión por petición.
- Razonamiento agéntico multi-paso y uso prolongado de herramientas (tool calling / function calling).
- Programación y tareas de código, con especial énfasis del modelo base en cargas agénticas y de coding.
- Procesamiento multimodal de entrada: texto e imagen, con salida textual.
- Contexto extenso de 1M tokens para documentos largos y sesiones agénticas prolongadas.
- Capacidad de razonamiento jerárquico seleccionable mediante `reasoning_effort` (por ejemplo, `low` en el quickstart).

## Casos de uso
- Copilotos de programación: el modelo puede integrarse en IDEs o pipelines de CI/CD para generación y revisión de código en tareas multi-paso, apoyándose en el soporte de tool calling y en sus 24,1B parámetros activos por token.
- Flujos agénticos de larga duración: sesiones de agentes que necesitan mantener estado durante muchas iteraciones se benefician de la ventana de 1M tokens y del esfuerzo de razonamiento configurable (high/max).
- Análisis de documentos extensos en Apple Silicon: para usuarios con equipos de 256 GB de memoria unificada, la cuantización 3-bit permite procesar documentos muy largos sin dividir el contexto.
- Asistencia multimodal con entrada de imagen: aplicación puede pasar capturas, diagramas o imágenes de documentos junto con el prompt para obtener descripciones, extracciones o respuestas de texto.
- Desarrollo local y prototipado en macOS: investigadores con Mac Studio o Mac Pro pueden ejecutar un modelo de escala fronteriza localmente usando el loader `mlx_mistral_large5.py`.
- Evaluación de calidad de cuantizaciones: el repo incluye `BENCHMARKS.md` con KL y coincidencia top-1 frente al referente MXFP4+BF16, útil para comparar trade-offs de cuantización antes de desplegar.
- Despliegue experimental en entornos gubernamentales o empresariales con requisitos de soberanía de datos en hardware Apple, sujeto a la licencia Mistral 5 Ecosystem.

## Benchmarks y rendimiento
Datos publicados por Xylolabs para esta cuantización frente al referente nativo MXFP4 + BF16, medidos sobre WikiText-2, Mistral v15 chat y texto reservado (`160×512` tokens):

| Variante | Tamaño | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-3bit (3-bit + 8-bit) | 198,48 GB | 3,76 | 0,05525 | 0,07828 | 0,02303 | 0,06443 | 92,46% | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM o memoria unificada: 198,48 GB para el repo de esta cuantización; la model card indica que cabe en 256 GB de memoria unificada de Apple Silicon.
- GPU recomendadas para el modelo base sin cuantizar: 8×H100, 4×H200, 2×B200 o 2×B300 (referencia de la model card).
- Hardware Apple Silicon: requerido para esta versión MLX; imprescindible disponer de 256 GB de memoria unificada.
- No cabe en GPUs de consumo estándar (RTX 4090, etc.) por tamaño.
- Opciones de despliegue: MLX con el loader incluido `mlx_mistral_large5.py`; el soporte de `mlx-lm` para `mistral_large5` está pendiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
La información disponible no permite una comparativa detallada frente a modelos específicos, ya que no cita alternativas concretas con datos medidos.

| Modelo | Parámetros totales / activos | Contexto | Licencia | Estado |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview (MLX-3bit) | 422,1B / 24,1B | 1M | Mistral 5 Ecosystem Open-Weight License | Disponible (cuantizado, 198,48 GB) |
| Mistral 5 Flash Preview (base) | 422,1B / 24,1B | 1M | Mistral 5 Ecosystem Open-Weight License | Disponible |
| Alternativas de escala fronteriza comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La cuantización introduce degradación medible: KL medio de 0,05525 y top-1 de 92,46% frente al referente MXFP4+BF16.
- El soporte de `mlx-lm` para la arquitectura `mistral_large5` está pendiente; es necesario usar el loader propio incluido en el repo, lo que implica riesgo de mantenimiento.
- Los expertos enrutados están en 3 bits, lo que puede afectar tareas que dependan de matiz o precisión en dominios especializados.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones específicas de uso; no es una licencia permisiva estándar y conviene revisarla antes de uso comercial o en producción.
- El modelo base está explícitamente contraindicado para diagnóstico médico, asesoramiento legal y decisiones de alto impacto sin revisión humana.
- Idiomas soportados no documentados en la información disponible.
- Tamaño de repositorio de 198,48 GB: alto consumo de almacenamiento y ancho de banda de descarga.
- Riesgo de alucinación propio de modelos generativos; no se documenta en la información disponible un análisis específico.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Run guide (Model Zoo de Xylolabs): https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-mlx-3bit/
- Repositorio ml-explore/mlx: https://github.com/ml-explore/mlx
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-3bit/blob/main/BENCHMARKS.md
