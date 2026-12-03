# Xylolabs/Unlimited-SVG-MLX-8bit

## Resumen

Unlimited-SVG MLX 8-bit es una cuantización en 8 bits del modelo baidu/Unlimited-SVG, un modelo multimodal de tipo image-text-to-text especializado en convertir imágenes en gráficos vectoriales SVG. La versión aquí descrita la publica Xylolabs y está empaquetada para el framework MLX de Apple, lo que permite ejecutarla en hardware de Apple Silicon (chips M-series). El modelo resuelve el problema de la vectorización automática: dada una imagen rasterizada (diagrama, gráfico, plano CAD o fotografía), genera el código SVG correspondiente.

El modelo base es un Mixture of Experts (MoE) de aproximadamente 3.336 millones de parámetros totales, según los pesos en safetensors del repositorio. La cuantización emplea precisión afín de 8 bits con grupo de 64 en las capas lineales del decodificador, embeddings y cabeza de salida, mientras que el codificador visual, el proyector, el router de expertos y las normas se mantienen en bfloat16. El resultado es un paquete de 3,9 GB que reduce a la mitad el peso del modelo en BF16 (6,68 GB) con una degradación mínima de la calidad.

Es relevante porque ofrece una vía práctica para ejecutar localmente en un Mac una tarea de visión especializada con calidad casi idéntica al modelo original: la divergencia KL media frente a BF16 es de 0,0053 y la coincidencia top-1 del 96,3%. La licencia MIT del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal image-text-to-text, basada en deepseekocr |
| Parametros totales | 3.336.106.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín (grupo 64) en decodificador, embeddings y cabeza; bfloat16 en codificador visual, proyector, router y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal construido sobre una base de tipo deepseekocr, con un codificador visual que procesa la imagen de entrada y un decodificador de lenguaje que genera el SVG como secuencia de tokens. La arquitectura MoE implica un router que selecciona expertos por token; en esta cuantización el router se conserva en bfloat16 para preservar la estabilidad de la selección de expertos. El codificador visual y el proyector también se mantienen en bfloat16, mientras que las capas lineales del decodificador, los embeddings y la cabeza de salida se cuantizan a 8 bits afín con grupo de 64.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card no los detalla. La innovación técnica destacable de esta versión es el pipeline de cuantización de Xylolabs, que logra una divergencia KL muy baja (0,0053) frente al modelo en BF16 manteniendo la validez estructural de los SVG generados (8 de 8 frente a 7 de 8 en BF16). El script de inferencia `unlimited_svg_mlx.py` normaliza la imagen (fondo blanco, orientación EXIF, padding a 2048×2048 sobre gris con remuestreo bicúbico) y decodifica de forma voraz hasta 30.000 tokens.

## Capacidades

- Conversión de imagen a SVG: recibe una imagen y genera código SVG vectorial como salida.
- Procesamiento de diagramas, gráficos y planos CAD, con temperatura recomendada de 0 a 0,3.
- Procesamiento de fotografías, con temperatura recomendada de 0,5 a 0,8.
- Generación de SVG estructuralmente válido, que cierra y parsea como XML.
- Salida de hasta 30.000 tokens por generación.
- Soporte de razonamiento multimodal image-text-to-text (pipeline declarado).
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multilingües explícitas.

## Casos de uso

- Vectorización de logotipos y gráficos corporativos: a partir de un PNG o JPG se obtiene un SVG editable y escalable, adecuado para manuales de marca y web.
- Conversión de diagramas técnicos y de flujo: el modelo genera SVG limpio de esquemas y diagramas, útil para documentación técnica que requiere vectorización.
- Digitalización de planos CAD y esquemas de ingeniería: con temperatura baja (0-0,3) produce trazos precisos, adecuado para pipelines de ingeniería que necesitan vectores editables.
- Recreación vectorial de gráficos estadísticos: convierte capturas de gráficos de barras o líneas en SVG modificable para informes y presentaciones.
- Preparación de ilustraciones para impresión y corte: la salida SVG escala sin pérdida, útil en flujos de vinilo, serigrafía o corte láser.
- Prototipado local en Mac: al ejecutarse con MLX en Apple Silicon, permite iterar sobre vectorizaciones sin depender de servicios en la nube ni enviar imágenes a terceros.
- Automatización de conversión por lotes: el script de inferencia permite procesar imágenes una a una en local, integrable en scripts de preprocesado de assets.

## Benchmarks y rendimiento

Datos de la model card sobre ocho imágenes de validación (9.066 tokens, imagen en contexto; el SVG de la fotografía se trunca a sus primeros 4.000 tokens):

| Cuantizacion | Tamano | KL media | Top-1 | SVG valido |
|---|---:|---:|---:|---:|
| MLX BF16 | 6,68 GB | no disponible | no disponible | 7/8 |
| MLX 8-bit | 3,93 GB | 0,0053 | 96,3% | 8/8 |
| MLX 5-bit | 3,02 GB | 0,0106 | 95,2% | 8/8 |
| MLX 4-bit | 2,72 GB | 0,0302 | 92,8% | 8/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete ocupa 3,9 GB en disco; en memoria unificada de Apple Silicon se requiere espacio para los pesos más las activaciones del codificador visual a 2048×2048 y la caché KV de hasta 30.000 tokens de salida.
- Hardware recomendado: Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no está pensado para GPU NVIDIA ni CUDA.
- Cabe en equipos consumer de Apple con memoria unificada suficiente (orientativamente 16 GB o más por el margen de activaciones y caché).
- Despliegue: requiere `mlx-vlm` 0.8.1 y el script `unlimited_svg_mlx.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Unlimited-SVG-MLX-8bit | 3.336.106.240 | no disponible | safetensors MLX | MIT | Hugging Face |
| Xylolabs/Unlimited-SVG-MLX-5bit | no disponible | no disponible | safetensors MLX | MIT | Hugging Face |
| Xylolabs/Unlimited-SVG-MLX-4bit | no disponible | no disponible | safetensors MLX | MIT | Hugging Face |
| Xylolabs/Unlimited-SVG-MLX-bf16 | no disponible | no disponible | safetensors MLX | MIT | Hugging Face |

Las alternativas comparables son las otras cuantizaciones del mismo modelo base publicadas por Xylolabs. La 8-bit ofrece el mejor equilibrio entre tamaño (3,93 GB) y fidelidad (KL 0,0053, top-1 96,3%), mientras que la 4-bit reduce a 2,72 GB con KL 0,0302 y top-1 92,8%. No se dispone de información sobre otros modelos de conversión imagen-SVG comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: el modelo puede generar SVG que no representen fielmente la imagen de entrada; la model card mide validez estructural (cierre y parseo XML) pero no fidelidad semántica.
- Limitaciones de contexto: la longitud de contexto no está documentada; la generación se limita a 30.000 tokens y el SVG de fotografías complejas puede truncarse.
- Idiomas: no se documenta qué idiomas soporta el modelo.
- Restricciones de licencia: MIT, permite uso comercial; el archivo LICENSE es el del modelo base y los cambios se listan en NOTICE.
- Requiere hardware Apple Silicon y MLX; no es portable a CUDA sin conversión.
- La temperatura afecta a la calidad según el tipo de imagen: 0-0,3 para diagramas y CAD, 0,5-0,8 para fotos.
- La cuantización introduce una degradación medible (KL 0,0053) respecto a BF16, aunque pequeña.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Cuantización BF16: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-bf16
- Cuantización 5-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Cuantización 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Framework MLX: https://github.com/ml-explore/mlx
- Licencia: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit/blob/main/LICENSE
