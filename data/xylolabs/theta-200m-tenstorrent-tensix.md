# Xylolabs/theta-200m-Tenstorrent-Tensix

## Resumen

`Xylolabs/theta-200m-Tenstorrent-Tensix` es una exportación cuantizada en formato tile-packed para la arquitectura Tensix de Tenstorrent del modelo `weightspacelabs/theta-200m`, un autoencoder transformer de 200 millones de parámetros que opera en espacio de pesos: codifica los pesos de otras redes neuronales en un espacio latente compacto y diferenciable y los decodifica de vuelta a redes funcionales. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con Tenstorrent Inc.

El paquete redistribuye únicamente las 64 matrices lineales de los transformers de encoder y decoder, empaquetadas en dos variantes de precisión propia de los núcleos Tensix: `bfloat8_b` (`bfp8-packed/`) y `bfloat4_b` (`bfp4-packed/`). Las capas AdaLN, las proyecciones de entrada/salida, las capas del sampler y la tabla LAPE de preprocesado (`preprocessing/lape.safetensors`) permanecen sin cuantizar y deben obtenerse aparte o mantenerse del checkpoint original.

Su relevancia es doble: por un lado permite ejecutar análisis y reconstrucción de pesos sobre hardware Tenstorrent (Wormhole y Blackhole) con pesos ya empaquetados en el formato nativo del chip; por otro, ofrece una referencia pública de cuantización GPTQ aplicada a un modelo de weight-space learning, con métricas de paridad frente al checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoencoder en espacio de pesos (encoder + decoder, 64 matrices lineales cuantizadas) |
| Parametros totales | 200M (modelo base `weightspacelabs/theta-200m`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat8_b` (bfp8-packed) y `bfloat4_b` (bfp4-packed); capas no lineales sin cuantizar |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetado en tiles Tensix (`bfp8-packed/`, `bfp4-packed/`) y `preprocessing/lape.safetensors` |

## Arquitectura y entrenamiento

Theta es un modelo fundacional de redes neuronales: en lugar de aprender de texto o imágenes, aprende de los propios pesos de otras redes. El checkpoint de 200M es un autoencoder transformer con un encoder que proyecta las matrices de un modelo dado a un latente compacto y un decoder que reconstruye los pesos desde ese latente. El latente es diferenciable, lo que permite comparar modelos, reconstruirlos y optimizarlos directamente en espacio latente. El checkpoint mayor de la familia, Theta-3B, se entrenó sobre 50.000 modelos de pesos abiertos seleccionados de más de 3,2 millones en Hugging Face; el detalle del corpus de entrenamiento del checkpoint de 200M no está disponible en la ficha.

Esta exportación concreta no entrena el modelo: aplica cuantización GPTQ con empaquetado en tiles Tensix (`tensix-bfp-gptq`) sobre las 64 matrices lineales del encoder y del decoder, dejando intactos AdaLN, proyecciones de E/S, capas del sampler y la tabla LAPE. La paridad se midió en CPU con PyTorch 2.15.0 frente al checkpoint upstream: PCC mínimo de pesos 0,999966 y rel-L2 medio 0,00728 en bfp8; PCC mínimo 0,991989 y rel-L2 medio 0,11205 en bfp4.

## Capacidades

- Codificación de los pesos de una red neuronal en un latente compacto y diferenciable.
- Decodificación de latentes de vuelta a redes funcionales (reconstrucción de pesos).
- Refinamiento en espacio latente: pasos de optimización sobre el latente que mejoran la precisión de la red reconstruida.
- Optimización de pesos en espacio latente más rápida que Adam en número de pasos (1,33× de aceleración para Theta-200M, media geométrica sobre un CNN de CIFAR-10, un ViT diminuto y un MLP de Higgs).
- Comparación y agrupación de modelos por similitud en el espacio latente.
- Ejecución sobre hardware Tenstorrent Tensix con pesos ya empaquetados en `bfloat8_b` o `bfloat4_b`.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: no es un modelo de lenguaje.

## Casos de uso

- Reconstrucción y compresión de checkpoints en producción: codificar los pesos de una red pequeña en latente y almacenar el latente en lugar de los tensores completos, decodificando bajo demanda.
- Ajuste fino sin acceso a datos de entrenamiento: optimizar directamente el latente decodificado para mejorar la precisión de una red preentrenada sin retropropagar por el dataset original.
- Aceleración de la optimización de pesos: usar la optimización en espacio latente como inicializador (1,33× menos pasos que Adam en Theta-200M) antes de un ajuste fino convencional.
- Búsqueda y deduplicación de modelos en un registro interno: agrupar checkpoints por proximidad en el espacio latente para detectar derivados, duplicados o familias relacionadas.
- Despliegue en hardware Tenstorrent: servir el autoencoder en Wormhole o Blackhole aprovechando los pesos tile-packed en bfp8 o bfp4 sin conversión en tiempo de carga.
- Investigación en weight-space learning: reproducir los experimentos de reconstrucción y refinamiento sobre ResNet-18, ResNet-50, ViT-S y CNNs de CIFAR con una huella de 0,17-0,27 GB.
- Estudio de cuantización de bajo bit en modelos no lingüísticos: comparar bfp8 frente a bfp4 con las métricas de paridad publicadas (PCC y rel-L2) como referencia reproducible.

## Benchmarks y rendimiento

Paridad de pesos frente al checkpoint upstream `weightspacelabs/theta-200m` (revisión `f7e7f518f777`), medida en CPU con PyTorch 2.15.0 sobre las 64 matrices empaquetadas:

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo de pesos | PCC medio de pesos | rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 0,27 GB | 64 | 0,999966 | 0,999973 | 0,00728 |
| `bfp4-packed/` | 0,17 GB | 64 | 0,991989 | 0,993694 | 0,11205 |

Resultados funcionales del checkpoint base Theta-200M publicados por el autor (reconstrucción media top-1 de 6 redes decodificadas desde los latentes, originales 77,7%):

| Metrica | Theta-200M | Theta-1B | Theta-3B |
|---|---:|---:|---:|
| Reconstruccion top-1 | 37,9% | 47,7% | 55,0% |
| Tras 10 pasos de refinamiento | 44,6% | 55,1% | 65,3% |
| Aceleracion en optimizacion latente vs Adam | 1,33× | 1,23× | 1,46× |

Detalle por red para Theta-200M (antes y despues de 10 pasos de refinamiento): ResNet-18 CIFAR-10 (no vista) 79,0 → 80,6% frente a 86,3% original; ResNet-18 CIFAR-100 (no vista) 59,1 → 63,2% frente a 69,6%; ViT-S CIFAR-10 (no vista) 39,2 → 60,9% frente a 85,1%; ResNet-18 ImageNet 34,0 → 42,6% frente a 69,7%; ResNet-50 ImageNet 16,2 → 19,9% frente a 76,3%; ViT-S ImageNet 0,1 → 0,1% frente a 79,4%. No se han publicado benchmarks funcionales medidos específicamente sobre esta exportación cuantizada en bfp8/bfp4; las cifras anteriores corresponden al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 2,2 GB y los pesos cuantizados empaquetados suman 0,27 GB (bfp8) o 0,17 GB (bfp4), más el material no cuantizado del checkpoint base (AdaLN, E/S, sampler y tabla LAPE).
- GPU recomendadas: no disponible; el destino declarado es hardware Tenstorrent con núcleos Tensix (Wormhole y Blackhole), no GPUs convencionales.
- Cabe en GPU de consumo: el tamaño del checkpoint de 200M lo permite, pero esta exportación en bfp8/bfp4 tile-packed requiere desempaquetar a BF16 con `tensix-bfp-gptq` antes de ejecutarse en un entorno PyTorch estándar.
- Opciones de despliegue: `tensix-bfp-gptq` para verificar y desempaquetar (`python -m tensix_bfp.packed verify` / `unpack`); ejecución en Tensix nativo tras el empaquetado; en GPU/CPU, desempaquetado a BF16 y uso con el código de `weightspacelabs/theta`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Reconstruccion top-1 | Refinamiento (10 pasos) | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| theta-200m-Tenstorrent-Tensix (esta exportacion) | 200M | No disponible | No medido; paridad de pesos PCC 0,999966 (bfp8) / 0,991989 (bfp4) | No medido | MIT | safetensors tile-packed Tensix |
| weightspacelabs/theta-200m | 200M | No disponible | 37,9% | 44,6% | MIT | safetensors BF16 |
| weightspacelabs/theta-1B | 1B | No disponible | 47,7% | 55,1% | No disponible | safetensors |
| weightspacelabs/theta-3B | 3B | No disponible | 55,0% | 65,3% | No disponible | safetensors |

No se conocen alternativas públicas de autoencoders de pesos comparables fuera de la propia familia Theta.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni código y no tiene capacidades de instrucción, tool calling o agentes.
- El alcance de la ficha del autor solo cubre las 64 matrices lineales del encoder y del decoder; AdaLN, proyecciones de E/S, capas del sampler y la tabla LAPE no están cuantizadas y deben gestionarse aparte.
- La variante bfp4 introduce una pérdida apreciable: rel-L2 medio de 0,11205 frente a 0,00728 en bfp8, con PCC mínimo por debajo de 0,992. Para tareas sensibles a la fidelidad de los pesos, bfp8 es la opción recomendada.
- La paridad publicada es de pesos, no funcional: no hay medición de precisión de reconstrucción de redes tras la cuantización en bfp8/bfp4.
- La reconstrucción es intrínsecamente imperfecta: Theta-200M parte de un 37,9% de top-1 medio frente al 77,7% de las redes originales, y en ViT-S sobre ImageNet la caída es prácticamente total (0,1%).
- La exportación está orientada a hardware Tensix; usarla en GPU o CPU exige desempaquetar a BF16, lo que elimina la ventaja de tamaño.
- Licencia MIT, coherente con el modelo base, sin restricciones de uso comercial declaradas; consultar `NOTICE` para la revisión de origen y las modificaciones.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La ficha no declara idiomas soportados ni longitud de contexto; estos campos no son aplicables a un modelo de espacio de pesos.
- El repositorio tiene 51 descargas y 0 likes en el momento de la consulta, por lo que existe poca validación externa de la exportación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/theta-200m-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/weightspacelabs/theta-200m (revision `f7e7f518f777035b8cb0dedf835603145c3caedf`)
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Theta: https://weightspacelabs.ai/theta/
- Paper de Theta (arXiv:2612.25075): https://arxiv.org/abs/2612.25075
- Codigo de Theta: https://github.com/weightspacelabs/theta
- Notebook de inicio rapido: https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Otros modelos: https://huggingface.co/weightspacelabs/theta-1B y https://huggingface.co/weightspacelabs/theta-3B
- Referencias citadas en los tags (sin contenido disponible en la informacion suministrada): arXiv:2406.09997, arXiv:2603.23408, arXiv:2510.02096, arXiv:2607.03551, arXiv:2409.04434, arXiv:2303.04143, arXiv:2603.10090
