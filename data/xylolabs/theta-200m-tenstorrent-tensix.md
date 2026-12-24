# Xylolabs/theta-200m-Tenstorrent-Tensix

## Resumen

`theta-200m-Tenstorrent-Tensix` es una exportación de pesos cuantizados del modelo `weightspacelabs/theta-200m`, un transformer autoencoder de 200 millones de parámetros entrenado para operar en el espacio de pesos de redes neuronales (weight-space learning), no sobre texto o imágenes. Lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

El paquete proporciona los 64 matrices lineales del encoder y decoder empaquetadas en formato tileado compatible con los bloques Tensix de Tenstorrent, en dos precisiones de bloque: `bfloat8_b` (carpeta `bfp8-packed/`, 0,27 GB) y `bfloat4_b` (`bfp4-packed/`, 0,17 GB, equivalente a unos 4,5 bits). Las capas AdaLN, proyecciones de E/S, capas del sampler y la tabla `preprocessing/lape.safetensors` permanecen sin cuantizar.

Su relevancia es de nicho pero clara: permite ejecutar o inspeccionar un modelo de espacio de pesos con precisión reducida y layout nativo de Tensix manteniendo una paridad de pesos muy alta respecto al checkpoint original (PCC medio de 0,999973 en bfp8 y 0,993694 en bfp4). Requiere la herramienta `tensix-bfp-gptq` para verificar y desempaquetar los pesos antes de usarlos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autoencoder de espacio de pesos (encoder/decoder sobre 64 matrices lineales) |
| Parámetros totales | 200M (checkpoint base `weightspacelabs/theta-200m`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `bfloat8_b` (bfp8, bloques de 8 bits) y `bfloat4_b` (bfp4, ~4,5 bits), empaquetado en tiles Tensix |
| Idiomas soportados | No disponible (modelo de espacio de pesos, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors tileados empaquetados (`bfp8-packed/`, `bfp4-packed/`) + tabla LAPE en `preprocessing/` |

## Arquitectura y entrenamiento

El modelo subyacente es Theta-200M, un transformer de 200M parámetros que codifica los pesos de una red neuronal en un espacio latente compacto y diferenciable, y los decodifica de vuelta a redes funcionales. El checkpoint mayor de la familia (Theta-3B) se entrenó con 50.000 modelos de pesos abiertos, seleccionados de más de 3,2 millones de modelos de Hugging Face; el objetivo de entrenamiento declarado es únicamente la reconstrucción de pesos.

Esta variante concreta no introduce entrenamiento nuevo: es una cuantización post-entrenamiento de las 64 matrices lineales del encoder y del decoder, empaquetadas en el formato de bloques BFP propio de los núcleos Tensix. Las capas de normalización adaptativa (AdaLN), las proyecciones de entrada/salida, las capas del sampler y la tabla LAPE se conservan en precisión original. El código de referencia (`tensix-bfp-gptq`) permite verificar y desempaquetar el formato, y el autor publica comparativas frente a cuantización por redondeo clásico (RTN) en su `BENCHMARKS.md`.

## Capacidades

- Codificación y decodificación de pesos de redes neuronales en un espacio latente diferenciable.
- Reconstrucción de redes CNN y ViT a partir de latentes; en el checkpoint base Theta-200M alcanza 37,9% de top-1 medio y 44,6% tras 10 pasos de refinamiento (originales: 77,7%).
- Optimización latente: mejora la eficiencia de entrenamiento frente a Adam en el espacio de pesos (aceleración media de 1,33× en Theta-200M sobre un CNN CIFAR-10, un ViT diminuto y un MLP de Higgs ML).
- Comparación y agrupamiento semántico de modelos en el espacio latente: modelos relacionados quedan próximos entre sí.
- Exportación de pesos en dos niveles de precisión para hardware Tensix, con verificación de paridad reproducible.
- No dispone de generación de texto, tool calling, capacidades de agente, visión, audio ni multilingüismo: no es un modelo de lenguaje conversacional.

## Casos de uso

- Compresión de checkpoints para despliegue en hardware Tenstorrent: empaquetar las 64 matrices lineales en bfp8 reduce el peso a 0,27 GB con PCC medio de 0,999973, adecuado para almacenar y transferir modelos en aceleradores Wormhole o Blackhole.
- Evaluación de cuantización agresiva: la variante bfp4 (~4,5 bits, 0,17 GB) permite medir el impacto de precisión reducida (PCC medio 0,993694, rel-L2 medio 0,11205) antes de comprometerse con un pipeline de despliegue.
- Búsqueda y comparación de modelos: codificar pesos de checkpoints públicos en latentes y usar distancias en ese espacio para detectar duplicados, derivaciones o familias de modelos relacionados.
- Optimización de inicialización de entrenamiento: partir de latentes decodificados o refinados en lugar de inicializaciones aleatorias, lo que en el checkpoint base reduce el número de pasos necesario frente a Adam.
- Investigación en weight-space learning: reproducir el pipeline de codificación/decodificación sobre redes propias (ResNet, ViT, MLP) con un modelo de 200M ejecutable en CPU.
- Integración en pipelines de CI para modelos cuantizados: el comando `tensix_bfp.packed verify` permite comprobar la integridad y la paridad numérica de los pesos empaquetados antes de publicar o desplegar una versión.
- Análisis de reconstrucción y refinamiento: cuantificar cuánta precisión de tarea se recupera tras N pasos de refinamiento en latente, como ilustran las tablas por red de la model card.

## Benchmarks y rendimiento

Paridad de pesos frente al checkpoint original `weightspacelabs/theta-200m` (`f7e7f518f777`), medida en CPU con PyTorch 2.15.0 sobre las 64 matrices empaquetadas del encoder y del decoder:

| Carpeta | Tamaño | Matrices empaquetadas | PCC mínimo | PCC medio | Rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 0,27 GB | 64 | 0,999966 | 0,999973 | 0,00728 |
| `bfp4-packed/` | 0,17 GB | 64 | 0,991989 | 0,993694 | 0,11205 |

Resultados del checkpoint base Theta (no de esta cuantización), según la model card:

| Modelo | Reconstrucción top-1 | Tras 10 pasos de refinamiento | Aceleración latente frente a Adam |
|---|---:|---:|---:|
| Theta-200M | 37,9% | 44,6% | 1,33× |
| Theta-1B | 47,7% | 55,1% | 1,23× |
| Theta-3B | 55,0% | 65,3% | 1,46× |

El autor referencia un desglose por subsistema y comparaciones RTN en `BENCHMARKS.md` y `quant_report.json` del repositorio; no se incluyen en la información disponible valores de latencia o throughput en hardware Tensix.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; los pesos empaquetados ocupan 0,27 GB (bfp8) y 0,17 GB (bfp4), más la tabla LAPE sin cuantizar de `preprocessing/`. El repo completo ocupa 2,2 GB.
- GPU recomendadas: el hardware objetivo es Tenstorrent Tensix (Wormhole, Blackhole), dado el layout tileado bfp8/bfp4. La verificación y el desempaquetado se han medido en CPU.
- GPU de consumo: no se publican cifras de VRAM en CUDA para la ruta de ejecución Tensix; el tamaño del modelo (200M parámetros) lo sitúa holgadamente en el rango de GPUs de consumo si se usa el checkpoint base en precisión estándar, pero esta variante está pensada para hardware Tensix.
- Opciones de despliegue: verificación y desempaquetado mediante `tensix-bfp-gptq` (`python -m tensix_bfp.packed verify` y `unpack`); descarga con `hf download` incluyendo `bfp8-packed/*` o `bfp4-packed/*` y `preprocessing/*`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (reconstrucción top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| theta-200m-Tenstorrent-Tensix (bfp8) | 200M | No disponible | No reportado a nivel de tarea; PCC de pesos 0,999973 | MIT | Hugging Face, 28 descargas |
| Theta-200M (original) | 200M | No disponible | 37,9% → 44,6% tras refinamiento | MIT | Hugging Face |
| Theta-1B | 1B | No disponible | 47,7% → 55,1% | MIT | Hugging Face |
| Theta-3B | 3B | No disponible | 55,0% → 65,3% | MIT | Hugging Face |

No hay modelos públicos comparables de cuantización nativa Tensix bfp8/bfp4 para autoencoders de espacio de pesos en la información disponible; la comparación más cercana es con los propios checkpoints de la familia Theta y con cuantización RTN recogida en `BENCHMARKS.md`.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe usarse para generación de texto, razonamiento, código ni tareas conversacionales.
- La cuantización bfp4 degrada considerablemente la fidelidad (rel-L2 medio 0,11205, PCC mínimo 0,991989) frente a bfp8 (rel-L2 medio 0,00728); elegir bfp8 si la fidelidad del espacio de pesos es crítica.
- Los pesos del encoder y del decoder han perdido precisión respecto al checkpoint original, por lo que la reconstrucción de redes puede empeorar especialmente en arquitecturas sensibles como ViT-S en ImageNet (el propio Theta-200M reconstruye con 0,1% en ese caso).
- La model card advierte de que la reconstrucción de redes puede ser imprecisa en arquitecturas o dominios alejados de los 50.000 modelos utilizados para entrenar Theta; las tasas de acierto son bajas en ImageNet para el checkpoint de 200M.
- Licencia MIT, igual que el modelo base; no hay restricciones de uso comercial, pero se pide conservar avisos y `NOTICE` con la revisión fuente y las modificaciones.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a esa empresa.
- El uso requiere la herramienta externa `tensix-bfp-gptq` y los pesos son dependientes del layout Tensix; no es un formato portable a otros backends sin desempaquetado.
- El modelo base está fijado a una revisión concreta (`f7e7f518f777`); cambios en el repositorio upstream pueden romper la paridad de pesos.
- La información disponible no detalla idiomas, longitud de contexto ni sesgos, por lo que no pueden evaluarse.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/theta-200m-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/weightspacelabs/theta-200m
- Revisión concreta del modelo base: https://huggingface.co/weightspacelabs/theta-200m/tree/f7e7f518f777035b8cb0dedf835603145c3caedf
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper de la familia Theta: https://arxiv.org/abs/2612.25075
- Blog de Theta: https://weightspacelabs.ai/theta/
- Código de Theta: https://github.com/weightspacelabs/theta
- Notebook de inicio rápido: https://github.com/weightspacelabs/theta/blob/main/notebooks/quickstart.ipynb
- Checkpoints relacionados: https://huggingface.co/weightspacelabs/theta-1B | https://huggingface.co/weightspacelabs/theta-3B
