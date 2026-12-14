# Xylolabs/Unlimited-SVG-MLX-bf16

## Resumen

Unlimited-SVG MLX BF16 es una conversión a formato MLX en precisión bfloat16 del modelo baidu/Unlimited-SVG, desarrollada por Xylolabs. El modelo original, obra de Baidu, resuelve una tarea muy específica: recibe una imagen como entrada y genera un gráfico vectorial SVG como salida. Es decir, vectoriza imágenes rasterizadas produciendo código SVG editable, no una simple traza de píxeles.

Se trata de un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 3.336 millones de parámetros totales según los metadatos del Hub, y con un componente de visión (encoder más proyector) que procesa la imagen de entrada. La conversión de Xylolabs mantiene la precisión bfloat16 original y se distribuye con la librería mlx-vlm, lo que permite ejecutar el modelo de forma nativa en hardware Apple Silicon.

La relevancia de esta ficha radica en que ofrece una alternativa ejecutable en local (Mac con chip Apple) para una tarea de nicho pero muy útil en diseño, ingeniería y documentación técnica: convertir diagramas, gráficos y fotografías en SVG vectorial sin depender de servicios en la nube. La licencia MIT facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con encoder de visión y proyector; conversión MLX |
| Parametros totales | 3.336.106.240 (aprox. 3,34 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la decodificación codiciosa se limita a 30.000 tokens de salida) |
| Tipos de cuantizacion | bfloat16 (esta versión); existen variantes 8-bit, 5-bit y 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería mlx) |
| Modelo base | baidu/Unlimited-SVG |
| Tarea (pipeline) | image-text-to-text |
| Tamano del repositorio | 6,7 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts según las etiquetas del repositorio, con un pipeline de imagen a texto que en la práctica genera SVG. La conversión de Xylolabs preserva la precisión bfloat16 en todos los pesos, tal como los almacena el modelo base de Baidu, y ejecuta el encoder de visión y el proyector en float32 durante la inferencia para mayor estabilidad numérica. El script de inferencia preprocesa la imagen aplanando la transparencia sobre blanco, aplicando la orientación EXIF, y rellenándola a una vista única de 2048 × 2048 sobre gris (127, 127, 127) con remuestreo bicúbico y sin teselas.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card proporcionada no los detalla. La decodificación recomendada es codiciosa (greedy) hasta 30.000 tokens, con temperatura sugerida de 0 a 0,3 para diagramas, gráficos y CAD, y de 0,5 a 0,8 para fotografías.

## Capacidades

- Generación de SVG vectorial a partir de imágenes rasterizadas (diagramas, gráficos, planos CAD, fotografías).
- Comprensión de imagen y texto conjunta (pipeline image-text-to-text).
- Producción de código SVG válido y parseable como XML.
- Ajuste de temperatura para distintos tipos de entrada (baja para geometría precisa, alta para fotografías).
- Ejecución local en hardware Apple Silicon mediante MLX.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento extendido.

## Casos de uso

- Vectorización de diagramas técnicos: a partir de una captura de un esquema eléctrico o de flujo, el modelo genera un SVG editable que puede importarse en herramientas de diseño vectorial.
- Conversión de gráficos y charts a SVG: informes y dashboards rasterizados pueden transformarse en vectores escalables para publicación web o impresión.
- Digitalización de planos CAD: con temperatura baja (0-0,3) el modelo produce geometría más precisa, útil para reconstruir planos escaneados.
- Recreación vectorial de logotipos e iconos: partiendo de imágenes de baja resolución, se obtiene un SVG que puede retocarse manualmente.
- Documentación técnica accesible: convertir figuras rasterizadas en SVG mejora la accesibilidad y la escalabilidad en manuales y wikis.
- Prototipado en diseño: generar borradores vectoriales rápidos a partir de fotos o bocetos para iterar posteriormente en Illustrator o Inkscape.
- Automatización en pipelines de diseño: integrado vía mlx-vlm en scripts locales para procesar lotes de imágenes en un Mac con Apple Silicon.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización respecto a MLX BF16, medidas sobre los SVG de ocho imágenes reservadas (9.066 tokens, con la imagen en contexto; el SVG de la fotografía se corta en sus primeros 4.000 tokens).

| Variante | Tamano | KL | top-1 | SVG valido |
|---|---:|---:|---:|---:|
| MLX BF16 (esta) | 6,68 GB | referencia | referencia | 7/8 |
| MLX 8-bit | 3,93 GB | 0,005305 | 96,29% | 8/8 |
| MLX 5-bit | 3,02 GB | 0,010589 | 95,21% | 8/8 |
| MLX 4-bit | 2,72 GB | 0,030217 | 92,76% | 8/8 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 6,7 GB en bfloat16; se recomienda al menos 8-10 GB de memoria unificada para cargar los pesos y procesar la imagen a 2048 × 2048.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no está pensado para GPU NVIDIA ni CUDA.
- Cabe en equipos consumer con chip Apple de gama media-alta; las variantes 8-bit, 5-bit y 4-bit reducen el requisito a entre 2,7 y 3,9 GB.
- Despliegue: mlx-vlm 0.8.1 junto con el script `unlimited_svg_mlx.py` incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la generación puede alcanzar hasta 30.000 tokens por imagen en decodificación codiciosa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG MLX BF16 (esta) | ~3,34 mil millones (MoE) | no disponible | Imagen a SVG | MIT | Hugging Face (MLX) |
| baidu/Unlimited-SVG (base) | ~3,34 mil millones (MoE) | no disponible | Imagen a SVG | MIT | Hugging Face |
| Variantes MLX 8/5/4-bit de Xylolabs | ~3,34 mil millones (MoE) | no disponible | Imagen a SVG | MIT | Hugging Face (MLX) |
| Otros modelos de vectorización imagen-SVG | no disponible | no disponible | Imagen a SVG | no disponible | no disponible |

No se dispone de información sobre modelos competidores directos en la información proporcionada.

## Limitaciones y advertencias

- Tarea muy especializada: solo genera SVG a partir de imágenes; no es un modelo conversacional general ni soporta tool calling.
- La model card reporta 7/8 SVG válidos en BF16 frente a 8/8 en las variantes cuantizadas, lo que sugiere cierta variabilidad en la validez de la salida.
- Riesgo de alucinación geométrica: el modelo puede inventar o simplificar formas, especialmente en fotografías complejas.
- El preprocesado impone una vista única de 2048 × 2048 sobre fondo gris, lo que puede afectar a imágenes con transparencia o relaciones de aspecto extremas.
- No se documentan idiomas soportados ni sesgos específicos.
- Licencia MIT permite uso comercial, pero se recomienda revisar el archivo LICENSE y NOTICE del repositorio, que provienen del modelo base de Baidu.
- Dependencia de hardware Apple Silicon y de la versión concreta de mlx-vlm (0.8.1); no hay soporte documentado para otras plataformas.
- La salida puede requerir postprocesado manual para garantizar XML bien formado en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-bf16
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Variante 8-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Variante 5-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
