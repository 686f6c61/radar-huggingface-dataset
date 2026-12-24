# Xylolabs/theta-3b-Tenstorrent-Tensix

## Resumen

`theta-3b-Tenstorrent-Tensix` es una exportación cuantizada y empaquetada en tiles para hardware Tenstorrent Tensix del modelo `weightspacelabs/theta-3b`, un autoencoder de espacio de pesos de 3.000 millones de parámetros. El modelo original está entrenado para codificar los pesos de otras redes neuronales en un espacio latente diferenciable y reconstruirlos después en redes funcionales, en lugar de trabajar sobre texto o imágenes. La conversión la publica Xylolabs como proyecto comunitario independiente, sin afiliación con Tenstorrent Inc.

La aportación relevante de esta ficha no es el modelo base, sino el formato de pesos: 112 matrices lineales del transformer (encoder y decoder) se exportan en `bfloat8_b` (`bfp8-packed/`, 3,75 GB) y `bfloat4_b` (`bfp4-packed/`, 2,17 GB) con empaquetado en tiles compatible con Tensix. Las capas AdaLN, las proyecciones de entrada y salida, las capas del sampler y la tabla `preprocessing/lape.safetensors` permanecen sin cuantizar. Con `bfp8` la fidelidad de pesos es prácticamente exacta (PCC medio de 0,999970); con `bfp4` se reduce el tamaño un 42% a cambio de una PCC media de 0,993310.

El modelo base se entrenó sobre 50.000 modelos de pesos abiertos seleccionados de más de 3,2 millones en Hugging Face, y a pesar de entrenarse solo para reconstruir pesos muestra capacidades emergentes de optimización en el espacio latente. Es un modelo de nicho orientado a investigación en meta-aprendizaje y a despliegue en aceleradores Tensix, con 26 descargas y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (autoencoder de espacio de pesos: encoder y decoder con 112 matrices lineales) |
| Parametros totales | 3.000 millones (checkpoint de 3B del modelo Theta) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat8_b` / bfp8 tile-packed (3,75 GB) y `bfloat4_b` / bfp4 tile-packed (2,17 GB, aproximadamente 4,5 bits) |
| Idiomas soportados | No disponible: el modelo opera sobre pesos de redes, no sobre texto |
| Licencia | MIT |
| Formato de pesos | Tiles Tenstorrent Tensix empaquetados (`bfp8-packed/`, `bfp4-packed/`), verificables y desempaquetables con `tensix-bfp-gptq`; el repositorio original incluía safetensors |

## Arquitectura y entrenamiento

Theta-3B es un transformer de 3.000 millones de parámetros que funciona como autoencoder sobre el espacio de pesos de redes neuronales. El encoder comprime las matrices de pesos de un modelo dado en un latente compacto y diferenciable, y el decoder reconstruye un conjunto de pesos funcional a partir de ese latente. En el repositorio original, el checkpoint cubre un transformer de espacio de pesos con 112 matrices lineales entre encoder y decoder. Esta exportación cuantiza únicamente esas 112 matrices, dejando sin cuantizar AdaLN, las proyecciones de entrada y salida, las capas del sampler y la tabla LAPE de `preprocessing/`.

El modelo base se entrenó con 50.000 modelos de pesos abiertos curados a partir de más de 3,2 millones de modelos publicados en Hugging Face, con el objetivo único de reconstrucción de pesos. No se ha publicado en la información disponible el número exacto de tokens o muestras de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Como innovación destacable del proceso de cuantización, la exportación emplea GPTQ en espacio de pesos con empaquetado en tiles Tensix en lugar de cuantización por redondeo al más próximo (RTN), y publica un informe de precisión por subsistema frente a la línea base RTN.

## Capacidades

- Reconstrucción de pesos: decodifica latentes en redes neuronales funcionales; en el modelo base, el promedio de top-1 sobre seis redes reconstruidas es de 55,0%, que sube a 65,3% tras 10 pasos de refinamiento en el espacio latente (originales: 77,7%).
- Optimización en espacio latente: optimiza el latente en lugar de los pesos, con una aceleración geométrica media de 1,46× respecto a Adam en pasos hasta alcanzar la misma exactitud de test sobre un CNN de CIFAR-10, un ViT pequeño y un MLP de Higgs.
- Comparación y agrupación de modelos: modelos relacionados tienden a agruparse en el espacio latente, lo que permite comparaciones y búsquedas por similitud de pesos.
- Escalado del cuello de botella de reconstrucción en modelos pequeños: en GPT-2 (6 capas × 128) sobre LM1B, la pérdida de next-token pasa de 6,49 a 5,75 tras refinamiento con Theta-3B.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento en lenguaje natural ni matemáticas por prompting.
- No dispone de tool calling, function calling ni capacidades de agente.
- Capacidades multilingües: no disponibles (sin sentido en este dominio).
- Capacidades especiales: exportación en formato tile-packed nativo de Tensix (`bfloat8_b` y `bfloat4_b`) con herramientas de verificación y desempaquetado para integrar en flujos de despliegue en Blackhole y Wormhole.

## Casos de uso

- Investigación en meta-aprendizaje y aprendizaje en espacio de pesos: usar el encoder para obtener latentes de redes propias y estudiar la geometría del latente (clustering, interpolación, distancia entre modelos) con `theta-3b` como referencia de 3B parámetros.
- Optimización de pesos como alternativa a optimizadores clásicos: optimizar parámetros en el espacio latente del encoder y decodificar a pesos finales, con una reducción de pasos de hasta 1,46× frente a Adam en los experimentos publicados del modelo base.
- Empaquetado de checkpoints para aceleradores Tenstorrent: convertir y validar pesos bfp8 o bfp4 con `tensix_bfp.packed` antes de desplegar en hardware Tensix, reduciendo el tamaño de 3,75 GB a 2,17 GB con bfp4.
- Evaluación de metodologías de cuantización: usar este repositorio como referencia de GPTQ en espacio de pesos frente a RTN, comparando `quant_report.json` y `BENCHMARKS.md` con cuantizaciones propias sobre las mismas 112 matrices.
- Reconstrucción de redes pequeñas para prototipado: decodificar latentes de redes de visión de tipo CIFAR-10 o ImageNet como punto de partida, sabiendo que el modelo base recupera un 60,4% de top-1 en ResNet-50/ImageNet y un 67,4% tras 10 pasos de refinamiento.
- Integración en pipelines de investigación reproducibles: fijar el commit upstream `9b4d99992ce2` y verificar la integridad de los tiles descargados con `python -m tensix_bfp.packed verify` antes de cualquier experimento.

## Benchmarks y rendimiento

Precisión de cuantización publicada por el autor de la exportación, medida en CPU con PyTorch 2.15.0 frente al checkpoint upstream sobre las 112 matrices empaquetadas:

| Carpeta | Tamano | Matrices empaquetadas | PCC minima de pesos | PCC media de pesos | Rel-L2 media |
|---|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 3,75 GB | 112 | 0,999933 | 0,999970 | 0,00763 |
| `bfp4-packed/` | 2,17 GB | 112 | 0,988268 | 0,993310 | 0,11491 |

Resultados del modelo base `weightspacelabs/theta-3b` publicados en el repositorio original (top-1 tras reconstrucción y tras 10 pasos de refinamiento; los originales promedian 77,7%):

| Modelo | Reconstruccion | Tras 10 pasos | Aceleracion vs Adam |
|---|---:|---:|---:|
| Theta-200M | 37,9% | 44,6% | 1,33× |
| Theta-1B | 47,7% | 55,1% | 1,23× |
| Theta-3B | 55,0% | 65,3% | 1,46× |

Desglose por red para Theta-3B: ResNet-18 CIFAR-10 no vista 83,0 → 84,4 (original 86,3); ResNet-50 ImageNet 60,4 → 67,4 (original 76,3); ViT-S ImageNet 0,8 → 30,6 (original 79,4); GPT-2 en LM1B, pérdida de next-token 6,49 → 5,75 (original 4,75). No se han publicado datos de throughput ni latencia para esta exportación en Tensix.

## Requisitos de hardware

- VRAM estimada para inferencia: como referencia de memoria, el checkpoint en bfp8 ocupa 3,75 GB y en bfp4 2,17 GB, más los tensores no cuantizados (AdaLN, proyecciones de E/S, sampler, LAPE) y los estados en memoria durante el empaquetado y desempaquetado en CPU.
- GPU recomendadas: no disponible; el destino de la exportación es hardware Tenstorrent Tensix (Blackhole y Wormhole, según las marcas citadas por el autor). No se publican requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: previsiblemente sí en cualquier GPU con más de 6 GB de VRAM para bfp8 y más de 4 GB para bfp4, pero la ejecución en GPU requiere desempaquetar primero y no está documentada por el autor.
- Opciones de despliegue: verificación y desempaquetado con `tensix-bfp-gptq` (`python -m tensix_bfp.packed verify` y `python -m tensix_bfp.packed unpack`), más la descarga con `hf download` filtrando `bfp8-packed/*` o `bfp4-packed/*` junto con `preprocessing/*`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (reconstruccion / tras 10 pasos) | Licencia | Formato |
|---|---|---|---|---|---|
| `theta-3b-Tenstorrent-Tensix` | 3B | no disponible | No aplica; exportación cuantizada de Theta-3B | MIT | tiles Tensix bfp8 y bfp4 |
| `weightspacelabs/theta-3b` | 3B | no disponible | 55,0% / 65,3% | MIT | safetensors |
| `weightspacelabs/theta-1B` | 1B | no disponible | 47,7% / 55,1% | MIT | safetensors |
| `weightspacelabs/theta-200M` | 200M | no disponible | 37,9% / 44,6% | MIT | safetensors |

La comparación con alternativas fuera de la familia Theta (por ejemplo, autoencoders de pesos de otros autores) no está disponible en la información consultada.

## Limitaciones y advertencias

- El modelo no procesa ni genera texto: no debe emplearse para tareas de lenguaje natural, chat, código o razonamiento conversacional pese a tener 3B parámetros de arquitectura transformer.
- Precisión de cuantización: bfp8 mantiene PCC media de 0,999970, pero bfp4 baja a 0,993310 con rel-L2 media de 0,11491, lo que puede degradar atributos sutiles del latente; la decisión depende del presupuesto de memoria en Tensix.
- La reconstrucción y refinamiento se han medido en el modelo base, no en esta exportación cuantizada; no hay datos publicados de exactitud extremo a extremo tras cuantizar las 112 matrices.
- Los resultados de ViT-S en ImageNet son muy pobres en el modelo base (0,8% top-1, 30,6% tras refinamiento): el modelo no es adecuado para reconstruir transformers de visión grandes.
- Algunas capas declaradas como no cuantizadas (sampler y LAPE) siguen ocupando espacio y su compatibilidad con Tenseix no está detallada más allá del flujo de desempaquetado.
- Licencia MIT, sin restricciones de uso comercial, pero el proyecto no está afiliado ni respaldado por Tenstorrent Inc.
- No hay documentación sobre sesgos, porque el modelo no trabaja con datos textuales; el sesgo relevante sería el del conjunto de 50.000 modelos de pesos abiertos usado en el entrenamiento, del que no se publica desglose.
- No se ha publicado pipeline de inferencia en Hugging Face ni resultados de latencia en hardware Tensix.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/theta-3b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/weightspacelabs/theta-3b (revisión `9b4d99992ce291f616db9218e8b4ba546d3dd9f2`)
- Herramienta de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Theta: https://weightspacelabs.ai/theta/
- Articulo: https://arxiv.org/abs/2612.25075
- Codigo de Theta: https://github.com/weightspacelabs/theta
- Notebook de inicio rapido: https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Modelos relacionados: https://huggingface.co/weightspacelabs/theta-1B y https://huggingface.co/weightspacelabs/theta-200M
