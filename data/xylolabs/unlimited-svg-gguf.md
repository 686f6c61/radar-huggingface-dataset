# Xylolabs/Unlimited-SVG-GGUF

## Resumen

Unlimited-SVG GGUF es la versión cuantizada en formato GGUF del modelo baidu/Unlimited-SVG, un modelo multimodal (image-text-to-text) especializado en la generación de gráficos vectoriales SVG a partir de imágenes raster. La conversión y cuantización la ha realizado Xylolabs, que publica tanto los pesos en diversos niveles de cuantización como un parche para llama.cpp necesario para ejecutar el proyector visual del modelo. Con aproximadamente 2.930 millones de parámetros, el modelo está diseñado para tareas de vectorización automática: convertir diagramas, gráficos, planos CAD o fotografías en código SVG editable.

La relevancia de esta publicación radica en que permite ejecutar un modelo de vectorización de imágenes en hardware de consumo mediante llama.cpp, sin necesidad de infraestructura GPU de datacenter. El repositorio incluye cuantizaciones desde BF16 (5,88 GB) hasta IQ4_XS (1,64 GB), además del proyector multimodal en BF16 (868 MB) y una matriz de importancia (imatrix) calculada sobre texto SVG para mejorar la calidad de las cuantizaciones de los pesos de texto.

El modelo base es de Baidu y mantiene licencia MIT. La arquitectura es de tipo MoE (mixture of experts), según las etiquetas del repositorio, con un proyector visual que procesa una vista única de 2048 × 2048 píxeles sin tiles. La ventana de contexto utilizada en los ejemplos de ejecución es de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con proyector visual; transformer multimodal |
| Parametros totales | 2.934.734.080 (aprox. 2,93 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en los ejemplos de la model card) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (pesos de texto); proyector visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); requiere parche `llama.cpp-unlimited-svg.patch` |

## Arquitectura y entrenamiento

El modelo base es baidu/Unlimited-SVG, un modelo multimodal image-text-to-text con arquitectura MoE según las etiquetas del repositorio. La entrada visual se procesa mediante un proyector que recibe una única vista de 2048 × 2048 píxeles sin dividir en tiles, siguiendo el código de inferencia de Baidu, y almacena sus tablas de posición a ese tamaño. La salida es texto SVG generado de forma autorregresiva.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO, ya que la model card del repositorio cuantizado no los incluye. La cuantización de los pesos de texto se realizó con una matriz de importancia (imatrix) calculada sobre texto SVG, lo que mejora la fidelidad de las cuantizaciones bajas en este dominio específico. El parche para llama.cpp es necesario porque la versión sin parchear rechaza el proyector con el error `unknown projector type: unlimitedsvg`.

## Capacidades

- Generación de código SVG a partir de imágenes: vectorización de diagramas, gráficos, planos CAD y fotografías.
- Procesamiento de imágenes de entrada en una vista única de 2048 × 2048 píxeles con transparencia aplanada sobre blanco y relleno en gris.
- Generación de texto autorregresiva con temperatura configurable (0 a 0,3 recomendado para diagramas, gráficos y CAD; 0,5 a 0,8 para fotografías).
- Salida en formato SVG válido y parseable como XML (8/8 en las pruebas de la model card para la mayoría de cuantizaciones).
- Ejecución mediante llama.cpp con `llama-mtmd-cli` y `llama-server`.
- Compatibilidad con plantilla de chat `deepseek-ocr` en la CLI y con `--jinja` en el servidor.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Vectorización de diagramas técnicos: el modelo convierte diagramas de bloques, esquemas eléctricos o de red en SVG editable, adecuado por su entrenamiento específico en texto SVG y la recomendación de temperatura baja (0 a 0,3) para este tipo de entradas.
- Digitalización de planos CAD: a partir de una captura o escaneo de un plano, el modelo genera SVG vectorial que puede importarse en herramientas de diseño, gracias a su proyector visual de 2048 × 2048 que preserva detalle en imágenes grandes.
- Conversión de gráficos y charts a SVG: gráficos de barras, líneas o sectores presentes en informes o papers pueden convertirse en SVG escalable, útil para publicaciones y presentaciones.
- Recreación vectorial de logotipos e iconos: con temperatura media (0,5 a 0,8) para fotografías, el modelo puede generar aproximaciones SVG de imágenes raster, útil en flujos de diseño que requieren assets vectoriales.
- Automatización de pipelines de documentación: integración en `llama-server` con `--jinja` para procesar lotes de imágenes y producir SVG como parte de un pipeline de generación de documentación técnica.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (1,95 GB) e IQ4_XS (1,64 GB) permiten ejecutar el modelo en GPUs consumer con llama.cpp, facilitando prototipado local sin infraestructura cloud.
- Procesamiento por lotes en servidor: mediante `llama-server` y contexto de 32.768 tokens, se pueden encadenar solicitudes de vectorización en un servicio interno.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (divergencia KL media respecto a BF16 y acuerdo top-1 sobre texto SVG retenido, en fragmentos de 512 tokens con llama.cpp) y recuento de SVG válidos sobre ocho imágenes retenidas.

| Cuantización | Tamano | KL | Top-1 | SVG válidos |
|---|---:|---:|---:|---:|
| BF16 | 5,88 GB | — | — | 8/8 |
| Q8_0 | 3,13 GB | 0,0025 | 96,9% | 8/8 |
| Q6_K | 2,61 GB | 0,0079 | 93,7% | 8/8 |
| Q5_K_M | 2,22 GB | 0,0194 | 92,3% | 8/8 |
| Q4_K_M | 1,95 GB | 0,0565 | 88,0% | 7/8 |
| IQ4_XS | 1,64 GB | 0,0751 | 86,0% | 8/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo GGUF más el proyector visual (868 MB). Con Q4_K_M (1,95 GB) más proyector, el total ronda los 2,8 GB; con Q8_0 (3,13 GB) más proyector, unos 4 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones bajas; A100 o H100 para BF16 y despliegues de mayor throughput.
- Cabe en GPU consumer: sí, con cuantizaciones Q4_K_M, IQ4_XS o Q5_K_M en GPUs de 8 GB o más (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: llama.cpp con el parche `llama.cpp-unlimited-svg.patch` (commit `ce94c09`), usando `llama-mtmd-cli` o `llama-server`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card usa `-n 30000` y `-c 32768` en los ejemplos, lo que sugiere generaciones largas de SVG.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con otras alternativas de vectorización o generación de SVG.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Unlimited-SVG GGUF (Xylolabs) | ~2,93 mil millones | 32.768 tokens (ejemplo) | MIT | GGUF en Hugging Face |
| baidu/Unlimited-SVG (base) | ~2,93 mil millones | no disponible | MIT | Pesos originales en Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere un parche específico de llama.cpp (commit `ce94c09`); versiones sin parchear rechazan el proyector con `unknown projector type: unlimitedsvg`.
- El preprocesado de imagen es estricto: hay que aplanar transparencia sobre blanco y rellenar a 2048 × 2048 en gris con `ImageOps.pad`; no seguir este proceso puede degradar la salida.
- La cuantización Q4_K_M produjo 7/8 SVG válidos en las pruebas del autor, frente a 8/8 del resto; para producción con requisitos estrictos de validez, se recomienda Q5_K_M o superior.
- Riesgo de alucinación en la reconstrucción visual: el modelo genera SVG aproximados, no una vectorización exacta píxel a píxel; puede omitir o inventar elementos en imágenes complejas.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: no disponible; la model card no documenta idiomas soportados.
- Restricciones de licencia: MIT permite uso comercial, pero se debe conservar el aviso de licencia; el modelo base es de Baidu y la conversión es de Xylolabs.
- El contexto de 32.768 tokens es el usado en los ejemplos, no necesariamente el máximo del modelo; no se documenta el límite real.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Licencia: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Gráfico KL por tamaño: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF/resolve/main/mean-kl-by-size-dark.png
- Gráfico top-1 por tamaño: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF/resolve/main/top1-by-size-dark.png
