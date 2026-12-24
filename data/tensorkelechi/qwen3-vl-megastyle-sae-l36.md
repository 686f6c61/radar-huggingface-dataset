# tensorkelechi/qwen3-vl-megastyle-sae-L36

## Resumen

Qwen3-VL MegaStyle SAE (Layer 36) es un autoencoder disperso (sparse autoencoder, SAE) de tipo top-k entrenado sobre las activaciones de imagen de la capa 36 del modelo vision-lenguaje Qwen3-VL, tal y como lo carga la tubería de Qwen-Image 2.1. Lo publica el usuario tensorkelechi en Hugging Face bajo licencia MIT. No es un modelo generativo: es una herramienta de interpretabilidad cuyo objetivo es descomponer las activaciones de la red en 16.384 características dispersas y medir hasta qué punto cada una está asociada a un estilo visual concreto.

El entrenamiento usa 48.000 imágenes del conjunto MegaStyle, repartidas en 6.000 estilos con 8 sujetos por estilo. El checkpoint es específico de la capa 36: no funciona con activaciones de otras capas. Los resultados publicados indican que 165 de 2.835 características frecuentes tienen un η² de estilo superior a 0,5 y 386 lo superan en 0,3, frente a un valor de azar de 0,125. El FVU de reconstrucción en datos retenidos es 0,280, con 7.307 características activas de las 16.384 totales.

Su relevancia radica en que ofrece una vía cuantitativa para identificar direcciones de activación que codifican estilo en modelos de generación de imagen basados en Qwen3-VL, además de documentar una limitación relevante de la tubería: el DiT de Qwen-Image sobrescribe las filas de tokens de imagen con latentes VAE, por lo que estas características describen lo que ve el codificador y no necesariamente lo que lee el DiT directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder top-k (`d = 4096`, `m = 16384`, `k = 32`) |
| Parametros totales | No disponible (el repo pesa 0,5 GB; el checkpoint son los pesos del SAE) |
| Parametros activos | No aplica (no es MoE); k = 32 caracteristicas activas por token |
| Longitud de contexto | No aplica (modelo de interpretabilidad, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`sae.pt`); metadatos en `summary.json` y `features.jsonl` |

## Arquitectura y entrenamiento

El modelo es un sparse autoencoder top-k con dimensión de entrada `d = 4096`, 16.384 características (`m`) y `k = 32` activaciones por vector. Se entrenó sobre activaciones de tokens de imagen de la capa 36 de Qwen3-VL congelado, cargado a través de Qwen-Image 2.1. La capa 36 es la última capa antes de la normalización.

El conjunto de entrenamiento consta de 48.000 imágenes de MegaStyle, distribuidas en 6.000 estilos con 8 sujetos por estilo, lo que permite separar variación de estilo de variación de sujeto. Se documenta también un checkpoint hermano en la capa 18 (`tensorkelechi/qwen3-vl-megastyle-sae-L18`), con 136 características con η² > 0,3 y 53 con η² > 0,5, y un FVU de 0,010 que el autor considera no directamente comparable porque está dominado por unos pocos canales de activación de gran magnitud.

## Capacidades

- Descomposición de activaciones de la capa 36 de Qwen3-VL en 16.384 características dispersas.
- Extracción de códigos dispersos con `sae.encode(x)` para tensores de forma `(batch, 4096)`.
- Identificación y etiquetado de características asociadas a estilo visual, con estadística η² por característica en `features.jsonl`.
- Recuperación de las imágenes con mayor activación por característica, útil para inspección cualitativa.
- Evaluación de reconstrucción mediante FVU en datos retenidos.
- Solo es válido para la capa 36 y para las activaciones de imagen del modelo especificado; no operará correctamente con otras capas ni con otros codificadores.
- No ofrece generación de texto, visión, tool calling, agentes ni capacidades multilingües: es exclusivamente una herramienta de interpretabilidad.

## Casos de uso

- Investigación en interpretabilidad mecanística: analizar cómo se representa el estilo visual en las capas finales de un encoder de visión-lenguaje, mediante las características con η² alto.
- Control de generación de imagen: usar las direcciones de estilo detectadas como candidatas a intervenciones (ablación o refuerzo de activaciones) en pipelines basados en Qwen-Image, siempre teniendo en cuenta la advertencia del DiT.
- Curaduría y análisis de datasets: detectar si un conjunto de imágenes contiene estilos sobrerrepresentados o ausentes, comparando la distribución de activaciones de características de estilo.
- Búsqueda de imágenes por estilo: construir un índice a partir de los códigos dispersos y recuperar imágenes con estilos similares sin depender de etiquetas textuales.
- Auditoría de sesgos estilísticos: medir qué estilos dominan en las activaciones del codificador para un lote de producción y corregir desequilibrios antes de entrenar o afinar un modelo.
- Reproducción académica: validar experimentos de SAE top-k sobre encoders multimodales comparando curvas de η² entre capas (36 frente a 18) con el mismo protocolo.
- Control de calidad en entrenamiento de modelos: monitorizar durante el ajuste si las activaciones de estilo se desplazan, usando el SAE congelado como sonda externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Métricas internas documentadas por el autor:

| Metrica | Valor |
|---|---|
| FVU (datos retenidos) | 0,280 |
| Caracteristicas activas | 7.307 de 16.384 |
| Caracteristicas frecuentes analizadas | 2.835 |
| Caracteristicas con η² > 0,5 | 165 |
| Caracteristicas con η² > 0,3 | 386 |
| η² en caso de azar / mediana | 0,125 / 0,125 |

## Requisitos de hardware

- El checkpoint ocupa 0,5 GB en el repositorio; la inferencia del SAE sobre una dirección de 4096 con 16.384 características es ligera.
- El cuello de botella no es el SAE, sino la extracción de activaciones de la capa 36 de Qwen3-VL, que requiere cargar el modelo base con sus pesos completos y ejecutar el codificador sobre las imágenes.
- GPU recomendadas para la extracción de activaciones: A100 o H100 para procesar lotes grandes; en consumer, memorias de 24 GB (RTX 3090, RTX 4090) son el mínimo práctico para Qwen3-VL en precisión reducida.
- El SAE en sí puede ejecutarse en CPU con PyTorch, como muestra el propio snippet de uso (`map_location="cpu"`).
- Opciones de despliegue: PyTorch directo; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, ni tendría sentido por su naturaleza de sonda interna.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Caracteristicas | Capa | FVU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `tensorkelechi/qwen3-vl-megastyle-sae-L36` | Top-k SAE, d=4096, m=16384, k=32 | 165 con η² > 0,5; 386 con η² > 0,3 | 36 | 0,280 | MIT | Hugging Face |
| `tensorkelechi/qwen3-vl-megastyle-sae-L18` | Top-k SAE | 53 con η² > 0,5; 136 con η² > 0,3 | 18 | 0,010 (no comparable según el autor) | MIT | Hugging Face |
| Otros SAE publicados para Qwen3-VL | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Específico de capa: solo funciona con activaciones de la capa 36; usarlo con otra capa produce resultados inválidos.
- Específico de la tubería: depende de cómo Qwen-Image 2.1 carga Qwen3-VL; un cambio de versión o de implementación puede alterar las activaciones.
- Advertencia sobre el DiT: el DiT de Qwen-Image sobrescribe las filas de tokens de imagen con latentes VAE, así que estas características describen lo que ve el codificador, no necesariamente lo que consume el DiT. Las conclusiones sobre control generativo deben validarse empíricamente.
- El FVU de 0,280 implica reconstrucción imperfecta; las características no capturan toda la información de la activación.
- Solo 7.307 de 16.384 características están activas, y el número de características frecuentes analizadas es 2.835; el resto puede tener soporte muy bajo y ser poco fiable.
- El autor no documenta idiomas soportados, sesgos detectados ni riesgos de alucinación; al no ser un modelo generativo, el riesgo se traslada a malinterpretar sus características.
- Licencia MIT, sin restricción conocida para uso comercial, pero sin garantías.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ausencia de validación por terceros.
- No dispone de pipeline de Hugging Face declarado, por lo que la integración debe hacerse manualmente con PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/tensorkelechi/qwen3-vl-megastyle-sae-L36
- Checkpoint capa 18: https://huggingface.co/tensorkelechi/qwen3-vl-megastyle-sae-L18
- Artículo: https://artifacts.kelechi.cc/articles/qwen3-vl-style-sae
- Style Atlas: https://artifacts.kelechi.cc/style_atlas/
- Repositorio de código: https://github.com/kelechi-c/style-sae
