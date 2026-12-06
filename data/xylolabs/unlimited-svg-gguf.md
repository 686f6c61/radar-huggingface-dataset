# Xylolabs/Unlimited-SVG-GGUF

## Resumen

Unlimited-SVG GGUF es la conversión a formato GGUF y la cuantización del modelo baidu/Unlimited-SVG, un modelo multimodal de tipo image-text-to-text especializado en generar código SVG a partir de una imagen de entrada. Lo desarrolla Xylolabs, que no entrena el modelo sino que transforma los pesos originales de Baidu a un formato ejecutable con llama.cpp y publica varias cuantizaciones con una matriz de importancia (imatrix) calculada sobre texto SVG. El modelo base es de Baidu y la licencia resultante es MIT.

El modelo resuelve un problema concreto: la vectorización automática de imágenes raster a gráficos vectoriales SVG editables, algo útil para diagramas, gráficos, CAD y fotografías. La arquitectura es de tipo MoE (mezcla de expertos) según las etiquetas del repositorio, con 2.934.734.080 parámetros totales y un proyector de visión que procesa una vista única de 2048 × 2048 píxeles sin mosaicos (tiles), siguiendo el código de inferencia de Baidu.

Su relevancia actual radica en que permite ejecutar un modelo de vectorización de imágenes de casi 3.000 millones de parámetros en hardware de consumo gracias a las cuantizaciones de 4 y 5 bits (entre 1,64 y 2,22 GB para los pesos de texto), manteniendo una fidelidad alta respecto a BF16. El repositorio tiene 11.913 descargas y 14 likes, y requiere un parche específico sobre llama.cpp para cargar el proyector de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con proyector de visión; transformer multimodal image-text-to-text |
| Parametros totales | 2.934.734.080 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en los ejemplos de ejecución con `-c 32768`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (pesos de texto); proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es baidu/Unlimited-SVG, un modelo multimodal que combina un codificador de visión con un tronco de lenguaje de tipo mezcla de expertos. El proyector de visión procesa una única vista de 2048 × 2048 píxeles sin mosaicos, tal como hace el código de inferencia original de Baidu, y almacena sus tablas de posición a ese tamaño. La conversión a GGUF mantiene el proyector en BF16 (868 MB) y cuantiza únicamente los pesos de texto.

La cuantización se realizó con una matriz de importancia (imatrix) derivada de texto SVG, lo que sesga la preservación de precisión hacia los patrones típicos de la generación de código vectorial. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original, ya que la model card del repositorio cuantizado no los detalla.

## Capacidades

- Generación de código SVG a partir de una imagen de entrada (image-to-SVG), con salida de hasta 30.000 tokens en los ejemplos proporcionados.
- Vectorización de diagramas, gráficos, planos de CAD y fotografías, con rangos de temperatura recomendados distintos según el tipo de imagen (0 a 0,3 para diagramas y CAD; 0,5 a 0,8 para fotos).
- Procesamiento de imágenes con transparencia (se aplanan sobre blanco) y relleno a 2048 × 2048 sobre fondo gris.
- Salida de SVG válido y parseable como XML en la mayoría de configuraciones (8/8 imágenes en BF16, Q8_0, Q6_K, Q5_K_M e IQ4_XS; 7/8 en Q4_K_M).
- Modo conversacional (`conversational` en las etiquetas) con plantilla de chat `deepseek-ocr`.
- Soporte de inferencia determinista con temperatura 0 para resultados reproducibles.
- No se documentan capacidades de tool calling, agentes, audio ni otros idiomas distintos del inglés en la información disponible.

## Casos de uso

- Vectorización de logotipos y gráficos vectoriales: se introduce una imagen raster y el modelo genera el SVG correspondiente, útil para sustituir herramientas de autotrazado en pipelines de diseño.
- Conversión de diagramas técnicos y de flujo a SVG editable: con temperatura baja (0 a 0,3) el modelo produce código vectorial limpio que puede editarse posteriormente en Inkscape o Illustrator.
- Digitalización de planos de CAD: el modelo está pensado para imágenes de tipo CAD, lo que permite obtener geometría vectorial a partir de capturas o escaneos.
- Generación de ilustraciones vectoriales a partir de fotografías: con temperatura 0,5 a 0,8 se obtienen estilizaciones SVG de imágenes fotográficas.
- Automatización en pipelines de documentación: integrado mediante `llama-server` con `--jinja`, puede recibir imágenes y devolver SVG en un servicio HTTP para generar diagramas en documentación técnica.
- Procesamiento por lotes en local: gracias a las cuantizaciones de 1,64 a 2,22 GB, puede ejecutarse en estaciones de trabajo sin GPU dedicada de gran tamaño para convertir lotes de imágenes a SVG.
- Prototipado de herramientas de accesibilidad: convertir imágenes en gráficos vectoriales escalables que mantengan calidad al ampliarse en interfaces.

## Benchmarks y rendimiento

Los datos publicados miden la fidelidad de la cuantización respecto a BF16 (divergencia KL media y acuerdo top-1 sobre texto SVG retenido, en fragmentos de 512 tokens con llama.cpp) y el número de SVG válidos generados de forma greedy sobre ocho imágenes retenidas que cierran y parsean como XML.

| Cuantizacion | Tamano | KL | Top-1 | SVG validos |
|---|---:|---:|---:|---:|
| BF16 | 5,88 GB | — | — | 8/8 |
| Q8_0 | 3,13 GB | 0,0025 | 96,9% | 8/8 |
| Q6_K | 2,61 GB | 0,0079 | 93,7% | 8/8 |
| Q5_K_M | 2,22 GB | 0,0194 | 92,3% | 8/8 |
| Q4_K_M | 1,95 GB | 0,0565 | 88,0% | 7/8 |
| IQ4_XS | 1,64 GB | 0,0751 | 86,0% | 8/8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para los pesos de texto: entre 1,64 GB (IQ4_XS) y 5,88 GB (BF16), más 868 MB del proyector de visión en BF16.
- En total, la inferencia completa requiere aproximadamente entre 2,5 GB y 6,75 GB de memoria, según la cuantización elegida.
- Cabe en GPU de consumo: RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090 con holgura; también en GPUs de 8 GB con las cuantizaciones IQ4_XS o Q4_K_M.
- GPUs profesionales recomendadas: A100, H100 o L40S para despliegues de mayor concurrencia.
- Despliegue mediante llama.cpp (requiere el commit `ce94c09` y el parche `llama.cpp-unlimited-svg.patch`); el binario `llama-mtmd-cli` para CLI y `llama-server` para servicio HTTP con `--jinja`.
- En los ejemplos se usa `--flash-attn off` y `-ngl 99` (todas las capas en GPU).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos alternativos de vectorización de imágenes a SVG en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A nivel de categoría, el modelo compite con herramientas de autotrazado (como potrace o vtracer) y con modelos generativos de imagen a SVG, pero no se aportan métricas comparativas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Unlimited-SVG GGUF (Xylolabs) | 2,93 B (MoE) | 32.768 | MIT | GGUF |
| baidu/Unlimited-SVG (base) | 2,93 B (MoE) | no disponible | MIT | safetensors |
| Alternativas de vectorización | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere un parche específico sobre llama.cpp (commit `ce94c09`); las versiones sin parche rechazan el proyector con el error `unknown projector type: unlimitedsvg`.
- El proyector de visión solo acepta una vista de 2048 × 2048; las imágenes deben rellenarse y aplanarse según el procedimiento documentado, lo que añade un paso de preprocesado obligatorio.
- La cuantización Q4_K_M produjo 7/8 SVG válidos frente a 8/8 en el resto, por lo que puede generar salidas no parseables en algunos casos.
- La fidelidad respecto a BF16 disminuye con cuantizaciones agresivas: IQ4_XS tiene un acuerdo top-1 del 86,0% y KL de 0,0751.
- No se documentan sesgos conocidos ni el comportamiento multilingüe; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinación en la geometría generada: el SVG puede ser sintácticamente válido pero no corresponder fielmente a la imagen de entrada.
- La licencia MIT permite uso comercial, pero el modelo base es de Baidu y se recomienda revisar los avisos del repositorio original.
- El modelo está especializado en SVG; no debe esperarse un rendimiento generalista en otras tareas de texto o visión.
- El contexto de 32.768 tokens y la salida de hasta 30.000 tokens limitan la complejidad de los SVG generados en una sola pasada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Licencia: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico KL por tamano: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF/resolve/main/mean-kl-by-size-dark.png
- Grafico top-1 por tamano: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF/resolve/main/top1-by-size-dark.png
