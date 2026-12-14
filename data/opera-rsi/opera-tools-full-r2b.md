# opera-rsi/opera-tools-full-r2b

## Resumen

opera-tools-full-r2b es un conjunto de pesos de herramientas expertas de restauración de imagen (SwinIR, Restormer y X-Restormer) afinadas de extremo a extremo por el autor opera-rsi dentro del proyecto OPERA. No es un modelo generativo de lenguaje ni un transformer multimodal al uso, sino un paquete de 12 checkpoints de redes de restauración que se entrenan siguiendo las cadenas de decisión producidas por un planificador congelado (`opera-rsi/opera-planner-sft-r2`) sobre el conjunto sintético de entrenamiento `synth_5k_135`. El objetivo es que las herramientas neuronales se adapten a las secuencias de operaciones concretas que el planificador elige en la práctica, en lugar de usarse con sus pesos preentrenados originales.

El modelo se corresponde con la etapa "Full" del protocolo descrito en el apéndice D del paper de OPERA, en su segunda ejecución (run 2), y corrige un fallo de la primera ejecución: las imágenes cuyas cadenas contienen un paso de brillo de OpenCV se descartan por completo, porque ese paso no tiene parámetros y eliminar solo la operación enseñaría a las herramientas neuronales a aplicar el brillo por su cuenta. El repositorio ocupa 1,3 GB e incluye los pesos, métricas de validación interna por época, configuraciones de entrenamiento y la evaluación sobre MiO100.

La relevancia es acotada pero específica: sirve como referencia reproducible para investigar el ajuste conjunto de herramientas dentro de pipelines guiados por un planificador (restauración de imagen en cascada, selección dinámica de operadores) y para comparar el rendimiento de herramientas afinadas frente a las preentrenadas sobre el mismo planificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de herramientas de restauración: SwinIR (transformer basado en ventanas), Restormer (transformer con atención por canales) y X-Restormer; planificador congelado externo |
| Parametros totales | No disponible (12 checkpoints independientes; el tamaño no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión para restauración de imagen) |
| Tipos de cuantizacion | No disponible (pesos en fp32 durante el entrenamiento) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | other |
| Formato de pesos | `.pth` (state dicts en el formato de checkpoint del entrenador) |

## Arquitectura y entrenamiento

El paquete agrupa 12 herramientas neuronales de restauración, cada una con su propia arquitectura: SwinIR, Restormer y X-Restormer, especializadas por tarea (superresolución real, dehaze, derain, deblur de movimiento y desenfoque de foco, denoising con sigma 25 y 50, compresión JPEG con calidad 40). El entrenamiento es end-to-end a lo largo de las cadenas que genera el planificador congelado `opera-planner-sft-r2` sobre el conjunto sintético `synth_5k_135`, con 3.221 pares de entrenamiento y 741 de validación. Las imágenes cuya cadena incluye un paso de brillo de OpenCV se omiten deliberadamente para no enseñar a las herramientas a replicar esa operación.

La configuración de entrenamiento es Adam con lr 1e-6, parches de 128, batch 1 con acumulación de gradiente 4, recorte de gradiente 0,5, pérdida L1 más una pérdida perceptual progresiva basada en VGG con peso creciente durante el primer 30 % de las épocas, precisión fp32 (el autocast fp16 produjo NaN en el primer batch) y 12 épocas frente a las 23 del paper. Se guardan checkpoints en cada época y la selección final se hace por PSNR-Y de validación interna tras el ramp-up de pérdida, eligiendo la época 9 (24,37). Las herramientas efectivamente actualizadas y sus recuentos de pares son: swinir.car.jpeg40 (1.418), xrestormer.dehaze (956), restormer.deblur.defocus-single (832), restormer.derain (795), xrestormer.sr.real (723), restormer.deblur.motion (613), restormer.denoise.color-sigma50 (491), swinir.sr.real-psnr (424), restormer.denoise.color-sigma25 (261), xrestormer.derain (206), swinir.denoise.color-sigma25 (98) y xrestormer.deblur.motion (34). Las herramientas que nunca aparecen en una cadena (restormer.denoise.color-sigma15, swinir.denoise.color-sigma15/50, xrestormer.denoise.gaussian) no se incluyen y deben usarse con sus pesos originales.

## Capacidades

- Restauración de imagen por herramientas especializadas: superresolución real, eliminación de niebla (dehaze), eliminación de lluvia (derain), deblur de movimiento y de foco, denoising con niveles de ruido sigma 25 y 50, y corrección de artefactos de compresión JPEG.
- Ejecución de cadenas de operaciones definidas por un planificador externo: las herramientas están afinadas para funcionar en la secuencia concreta que produce `opera-planner-sft-r2`, no de forma aislada.
- Compatibilidad con el pipeline de evaluación del proyecto mediante variables de entorno (`TOOLS_CKPT`, `TOOLS_EPOCH`, `SKIP_PLAN`) para cargar los checkpoints de la época 9.
- Proporciona métricas internas de validación por época (PSNR-Y) y métricas por categoría sobre MiO100.
- No soporta tool calling, razonamiento multi-paso, generación de texto, código, matemáticas, visión semántica ni capacidades multilingües: es exclusivamente un conjunto de modelos de restauración de imagen.

## Casos de uso

- Restauración de fotografías digitales degradadas: aplicar la cadena de herramientas adecuada (denoising, deblur, superresolución) sobre imágenes con ruido de sensor o desenfoque, aprovechando que los pesos están afinados para las secuencias que el planificador elige con más frecuencia.
- Preprocesado en pipelines de visión por computador: mejorar la calidad de imágenes de entrada antes de tareas de detección o segmentación, usando las herramientas de dehaze y derain en escenarios de exterior con condiciones meteorológicas adversas.
- Recuperación de imágenes comprimidas con JPEG: la herramienta `swinir.car.jpeg40`, con 1.418 pares de entrenamiento (la más representada), está orientada a corregir artefactos de compresión con calidad 40.
- Reproducción de experimentos académicos: el repositorio incluye configuraciones exactas (`configs/train_config.json`, `configs/val_config.json`) y scripts del proyecto (`overlay/full_r2_chain.sh`, `overlay/train_smoke.sh`) para replicar el ajuste sobre el conjunto `synth_5k_135`.
- Evaluación comparativa de estrategias de ajuste: sirve como referencia para medir la diferencia entre usar herramientas preentrenadas y herramientas afinadas sobre las cadenas de un planificador concreto (22,09 frente a 22,84 de PSNR medio en MiO100).
- Investigación sobre planificación de operadores: al estar las herramientas alineadas con las decisiones de `opera-planner-sft-r2`, permiten estudiar cómo la adaptación de las herramientas afecta a la selección de operaciones en sistemas de restauración guiados por planificador.

## Benchmarks y rendimiento

Resultados sobre MiO100 (1.440 imágenes, canal Y; planes del planificador r2 combinados con estas herramientas):

| Modelo | A | B | C | Avg PSNR | SSIM | LPIPS | CLIPIQA |
|---|---|---|---|---|---|---|---|
| r2 Planning (herramientas preentrenadas) | 22,57 | 22,71 | 20,99 | 22,09 | 0,710 | 0,364 | 0,408 |
| r2 + estas herramientas (época 9 de 12) | 23,39 | 23,62 | 21,51 | 22,84 | 0,727 | 0,334 | 0,451 |
| OPERA paper Full (reportado) | 24,81 | 24,63 | 23,04 | 24,16 | 0,74 | 0,24 | no disponible |

Validación interna PSNR-Y por época: 23,45 · 23,93 · 23,94 · 23,86 · 23,97 · 24,17 · 24,34 · 24,18 · **24,37** · 24,24 · 24,20 · 24,32. MiO se evaluó una única vez sobre la época seleccionada (época 9).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño de cada herramienta individual y de la resolución de imagen de entrada.
- GPU recomendadas: no disponible; el entrenamiento se realizó en fp32 con parches de 128, batch 1 y acumulación de gradiente 4, lo que sugiere requisitos moderados por herramienta, pero no se especifica el hardware empleado.
- ¿Cabe en GPU de consumo? No disponible; al tratarse de 12 checkpoints independientes que se cargan por separado, es plausible ejecutar cada herramienta individualmente en GPUs de consumo, pero no hay datos que lo confirmen.
- Opciones de despliegue: carga mediante el script del proyecto (`TOOLS_CKPT=<dir> TOOLS_EPOCH=9 SKIP_PLAN=1 bash overlay/step0_eval.sh`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Herramientas | Ajuste sobre planificador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opera-tools-full-r2b | SwinIR / Restormer / X-Restormer | 12 | Sí (planner r2, run 2) | other | Hugging Face |
| Herramientas preentrenadas de OPERA (r2 Planning) | SwinIR / Restormer / X-Restormer | Las originales | No | Según proyecto OPERA | Referenciadas en el mismo repo |
| OPERA paper Full (reportado) | SwinIR / Restormer / X-Restormer | No especificado | Sí (protocolo original) | Según paper | No disponible en este repo |

La comparación directa con las herramientas preentrenadas y con el resultado reportado en el paper muestra que este run se queda por debajo del paper (22,84 frente a 24,16 de PSNR medio en MiO100), probablemente por las 12 épocas frente a las 23 del protocolo original. No se dispone de comparación con otros conjuntos de herramientas de restauración ajenos al proyecto OPERA.

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos exactos, por lo que el uso comercial requiere revisar las condiciones del proyecto antes de desplegar.
- El ajuste está atado a las cadenas del planificador `opera-planner-sft-r2`; usar estas herramientas con otro planificador o con secuencias distintas puede degradar el rendimiento.
- Solo se incluyen 12 herramientas; las que nunca aparecen en las cadenas del planificador (restormer.denoise.color-sigma15, swinir.denoise.color-sigma15/50, xrestormer.denoise.gaussian) no están afinadas y deben usarse con sus pesos originales.
- El entrenamiento se detuvo en 12 épocas frente a las 23 del paper, y el resultado en MiO100 queda por debajo del reportado (22,84 frente a 24,16 de PSNR medio), lo que indica margen de mejora no explotado.
- Las imágenes con pasos de brillo de OpenCV se excluyeron del entrenamiento; el modelo no está entrenado para cadenas que incluyan ese tipo de operación.
- No hay datos sobre sesgos, alucinación o comportamiento multilingüe porque no es un modelo de lenguaje; los riesgos se limitan a artefactos de restauración en dominios no representados en `synth_5k_135` y MiO100.
- Las rutas de las configuraciones son locales del clúster del autor, lo que complica la reproducción directa sin adaptarlas.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/opera-rsi/opera-tools-full-r2b
- Planificador referenciado: https://huggingface.co/opera-rsi/opera-planner-sft-r2
- Código de reproducción: https://huggingface.co/opera-rsi/opera-repro-code
- Conjunto de datos sintético: `synth_5k_135` (referenciado en la model card, sin URL directa)
- Paper de OPERA: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
