# TucciWrld/FlashRobo-27B

## Resumen

FlashRobo-27B es un checkpoint de investigación publicado por TucciWrld que actúa como política robótica (robot policy) construida sobre el modelo visión-lenguaje mit-han-lab/Qwen3.8-27B-PEAR. El modelo aborda el problema de la inferencia eficiente en tareas de razonamiento encarnado (embodied reasoning): en lugar de generar largas cadenas de pensamiento antes de emitir una acción motora, FlashRobo-27B produce acciones en el formato del framework PEAR con un coste de generación notablemente menor. Según la model card, alcanza un éxito igual o superior en los cuatro benchmarks PEAR generando de media 0,66 veces los tokens del modelo base.

La arquitectura es un transformer híbrido de atención lineal y atención completa (Qwen3_5ForConditionalGeneration) con 27 356 728 560 parámetros en precisión BF16. Acepta entradas de texto e imagen y soporta una longitud de contexto de hasta 262 144 tokens, lo que permite mantener historiales de observaciones robóticas y razonamiento multi-paso dentro de una sola ventana.

Su relevancia actual reside en la combinación de tres piezas: un post-entrenamiento orientado a reducir la verbosidad del razonamiento, un drafter de predicción multi-token (DFlash2) que acelera la decodificación especulativa y un despliegue optimizado con SGLang que alcanza más de 1000 tokens/s en una sola petición hasta 16K de contexto. Es, por tanto, un banco de pruebas para quienes investigan políticas VLM en robótica simulada con requisitos de latencia estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención lineal + atención completa), clase Qwen3_5ForConditionalGeneration |
| Parametros totales | 27 356 728 560 (27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262 144 tokens |
| Tipos de cuantizacion | BF16 (checkpoint principal); NVFP4 (checkpoint DCTR/FlashRobo-27B-NVFP4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de mit-han-lab/Qwen3.8-27B-PEAR, un VLM de la familia Qwen3.8 con arquitectura transformer que combina capas de atención lineal con capas de atención completa, lo que reduce el coste computacional en contextos largos sin renunciar a la atención global. FlashRobo-27B se obtiene mediante post-entrenamiento sobre ese checkpoint para convertirlo en una política robótica que emite acciones en el formato de PEAR, el framework de entornos y bucle de agente del MIT HAN Lab. La model card remite a la sección de post-entrenamiento del repositorio (1_post_training/) para la receta exacta; no se detalla en el texto el número de tokens de entrenamiento ni la composición del dataset.

La innovación principal es la eficiencia del razonamiento: el modelo genera aproximadamente 0,66 veces los tokens del base manteniendo o mejorando la tasa de éxito, lo que se traduce en decisiones más rápidas. A esto se suma el drafter DFlash2, un modelo auxiliar de predicción multi-token con longitud de aceptación 4,06 que habilita decodificación especulativa. El despliegue de referencia usa SGLang con backend de atención fa3, dtype float32 para el estado SSM (mamba-ssm-dtype) y un megakernel tensor-parallel 2 sobre 2× B300 con el checkpoint NVFP4.

## Capacidades

- Razonamiento encarnado: genera trazas de razonamiento y acciones robóticas en el formato PEAR a partir de observaciones visuales y texto.
- Comprensión de imagen y texto: pipeline image-text-to-text, con entrada conjunta de imágenes y lenguaje.
- Contexto largo: ventana de hasta 262K tokens para historiales de episodios, observaciones acumuladas y razonamiento multi-paso.
- Razonamiento multi-paso y planificación de acciones dentro de un episodio robótico.
- Decodificación especulativa: compatible con el drafter DFlash2 para predicción multi-token.
- Eficiencia de generación: produce menos tokens de pensamiento que el modelo base manteniendo el rendimiento.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Manipulación robótica en simulación: ejecutar tareas de LIBERO o RoboDojo con el bucle de agente PEAR, aprovechando la reducción de tokens por episodio (por ejemplo, de 25,9K a 17,3K en LIBERO a presupuesto de 64K) para aumentar el número de episodios evaluados por hora de GPU.
- Investigación en políticas VLM: usar el checkpoint como línea base reproducible para comparar recetas de post-entrenamiento que acortan el razonamiento sin perder tasa de éxito.
- Evaluación de generalización: probar el modelo en tareas no vistas de LIBERO-Pro o en RoboLab (brazo Franka con pinza Robotiq en otro simulador) para medir transferencia entre entornos.
- Despliegue de baja latencia: servir el modelo con SGLang y el drafter DFlash2 para obtener decisiones con mediana de 0,73 s en LIBERO, adecuado para bucles de control que requieren respuestas rápidas.
- Aceleración de pipelines de evaluación: integrar el checkpoint NVFP4 y el megakernel TP2 en 2× B300 para alcanzar 803-880 tokens/s de extremo a extremo en los benchmarks.
- Prototipado de agentes visuales: emplear la ventana de 262K tokens para mantener observaciones e historial de razonamiento en tareas de navegación o manipulación de varios pasos.
- Estudio de decodificación especulativa: analizar el impacto del drafter DFlash2 (aceptación 4,06) en la latencia frente a SGLang sin aceleración, con una mejora reportada de 1,7×.

## Benchmarks y rendimiento

Tasa de éxito (%) y tokens medios generados por episodio, con presupuestos de generación de 64K y 128K tokens por episodio. Comparación entre Qwen3.8-27B-PEAR y FlashRobo-27B (ambas ejecuciones propias de los autores):

| Benchmark | Episodios (PEAR / propios) | Éxito 64K (PEAR → FlashRobo) | Éxito 128K (PEAR → FlashRobo) | Tokens/episodio 64K | Tokens/episodio 128K |
|---|---|---|---|---|---|
| LIBERO | 2 000 / 4 000 | 68,3 → 73,1 (+4,8) | 71,6 → 74,3 (+2,7) | 25,9K → 17,3K | 38,5K → 22,2K |
| LIBERO-Pro | 1 600 / 3 200 | 57,9 → 62,8 (+4,9) | 62,6 → 63,6 (+1,0) | 30,3K → 20,9K | 45,8K → 26,3K |
| RoboDojo | 328 / 328 | 52,1 → 66,2 (+14,1) | 71,3 → 69,5 (−1,8) | 38,7K → 25,0K | 52,1K → 28,9K |
| RoboLab | 120 / 240 | 20,0 → 27,9 (+7,9) | 31,7 → 33,3 (+1,6) | 49,2K → 38,9K | 89,0K → 66,3K |

Notas de los autores: LIBERO y RoboDojo son benchmarks de entrenamiento (episodios de evaluación disjuntos); LIBERO-Pro incluye tareas no vistas; RoboLab evalúa tareas no vistas en un brazo Franka con pinza Robotiq en otro simulador. La diferencia en RoboDojo a 128K está dentro del ruido.

Rendimiento de velocidad con el drafter DFlash2 y megakernel TP2 sobre 2× B300 (checkpoint NVFP4):

| Métrica | Valor |
|---|---|
| Throughput en una petición hasta 16K de contexto | más de 1 000 tokens/s |
| Throughput de extremo a extremo en los cuatro benchmarks | 803-880 tokens/s |
| Mejora frente a SGLang con el mismo drafter | 1,7× |
| Longitud de aceptación del drafter | 4,06 |
| Mediana de decisión en LIBERO (primer token + pensamiento) | 0,73 s |
| Reducción del pensamiento por decisión frente al base sin acelerar | aproximadamente 14× |

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 55 GB solo para pesos (tamaño del repo 55,7 GB), más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB por GPU o tensor-parallel entre varias.
- Checkpoint NVFP4: reduce sustancialmente el peso en memoria frente a BF16 y es el recomendado para el despliegue acelerado con megakernel en 2× B300.
- GPU de referencia de los autores: 2× NVIDIA B300 con tensor-parallel 2, backend de atención fa3 y megakernel propio.
- GPU profesionales viables: A100 80 GB, H100 80 GB, H200; en configuraciones multi-GPU para tensor-parallel.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; requeriría cuantización agresiva no publicada en la información disponible. El checkpoint NVFP4 está pensado para hardware Blackwell de centro de datos.
- Opciones de despliegue: SGLang (recomendado, con soporte del drafter DFLASH); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: más de 1 000 tokens/s en una petición hasta 16K de contexto; 803-880 tokens/s de extremo a extremo en benchmarks; mediana de 0,73 s por decisión en LIBERO.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlashRobo-27B | 27B | 262K | LIBERO 73,1 % (64K); RoboDojo 66,2 % (64K) | Apache 2.0 | Hugging Face (TucciWrld/FlashRobo-27B) y DCTR/FlashRobo-27B |
| Qwen3.8-27B-PEAR (base) | 27B | no disponible | LIBERO 68,3 % (64K); RoboDojo 52,1 % (64K) | Apache 2.0 | Hugging Face (mit-han-lab/Qwen3.8-27B-PEAR) |
| FlashRobo-27B-NVFP4 | 27B | 262K | mismo modelo cuantizado; sin resultados propios publicados | Apache 2.0 | Hugging Face (DCTR/FlashRobo-27B-NVFP4) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en simulación (LIBERO, RoboDojo, LIBERO-Pro y RoboLab); el comportamiento en robots reales no se ha probado.
- Es un checkpoint de investigación, no un modelo listo para producción.
- Hereda las limitaciones del modelo base Qwen3.8-27B-PEAR, que no se detallan en la información disponible.
- Riesgo de alucinación inherente a los VLM: puede generar trazas de razonamiento o acciones incoherentes con la observación visual.
- Idiomas soportados no documentados; el uso multilingüe no está garantizado.
- La ventaja en RoboDojo a 128K (−1,8 puntos) está dentro del ruido según los autores, lo que indica que la mejora no es uniforme en todos los presupuestos.
- El rendimiento de velocidad reportado depende de hardware específico (2× B300), del checkpoint NVFP4, del drafter DFlash2 y del megakernel propio; no es extrapolable a otros despliegues.
- Licencia Apache 2.0: permite uso comercial, pero al ser un checkpoint de investigación conviene validar el comportamiento antes de integrarlo en sistemas críticos.
- El repo de TucciWrld tiene 0 descargas y 0 likes, y el modelo canónico parece ser DCTR/FlashRobo-27B; conviene verificar la procedencia de los pesos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TucciWrld/FlashRobo-27B
- Modelo canónico: https://huggingface.co/DCTR/FlashRobo-27B
- Checkpoint NVFP4: https://huggingface.co/DCTR/FlashRobo-27B-NVFP4
- Drafter DFlash2: https://huggingface.co/DCTR/FlashRobo-27B-DFlash2
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR
- Colección FlashRobo: https://huggingface.co/collections/DCTR/flashrobo-6b1224b4b49760f678db3fc1
- Paper: https://xiyuanyang45.github.io/FlashRobo/paper/FlashRobo.pdf
- Página del proyecto: https://xiyuanyang45.github.io/FlashRobo/
- Código: https://github.com/xiyuanyang45/FlashRobo
- Receta de post-entrenamiento: https://github.com/xiyuanyang45/FlashRobo/tree/main/1_post_training
- Despliegue: https://github.com/xiyuanyang45/FlashRobo/tree/main/3_deployment
- Evaluación: https://github.com/xiyuanyang45/FlashRobo/tree/main/evaluation
- Entornos PEAR: https://github.com/mit-han-lab/pear
- SGLang: https://github.com/sgl-project/sglang
