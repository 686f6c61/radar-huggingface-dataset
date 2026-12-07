# thomasdekerf/unet-hemit

## Resumen

U-Net — hemit_dataset es un modelo de traducción imagen-a-imagen desarrollado por thomasdekerf que convierte imágenes de histopatología teñidas con hematoxilina y eosina (H&E, RGB) en una pila numérica de tres marcadores de inmunofluorescencia multiplex: DAPI, CD3 y panCK. El modelo resuelve el problema del "virtual staining" o tinción virtual, permitiendo inferir canales de proteínas a partir de una tinción H&E convencional sin necesidad de realizar el ensayo de inmunofluorescencia real, lo que ahorra coste de reactivos y tiempo de laboratorio.

Técnicamente es una adaptación de la arquitectura U-Net con 48 canales base, GroupNorm y activaciones SiLU, implementada en PyTorch con 17.465.907 parámetros. No se trata de un checkpoint preentrenado de autor, sino de un estado de entrenamiento seleccionado por criterios de benchmark sobre el dataset HEMIT. La entrada nativa es RGB uint8 de al menos 256×256, con un recorte central fijo de 256×256 dividido entre 255 y sin reescalado.

El modelo es relevante para investigadores en patología computacional que trabajen con el dataset HEMIT y necesiten una línea base reproducible de traducción H&E a mIF. Su licencia BSD-3-Clause permite uso comercial, aunque el modelo es de nicho, con cero descargas y sin datos de benchmarks comparativos publicados más allá de las métricas de validación del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net adaptada (48 canales base, GroupNorm, SiLU) |
| Parametros totales | 17.465.907 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | BSD-3-Clause (pesos y código) |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo es una adaptación de U-Net, no una implementación canónica ni un checkpoint preentrenado de autor. Emplea 48 canales base, normalización por grupos (GroupNorm) y activaciones SiLU. La entrada nativa se almacena como RGB uint8 con un mínimo de 256×256 píxeles; el preprocesado aplica un recorte central fijo de 256×256 y divide entre 255, sin reescalado. La salida es una pila HWC float32 en el orden de canales declarado (DAPI, CD3, panCK), recortada al rango [0,1]. El modelo produce además `prediction.raw.npy` con la salida forward nativa sin modificar.

El entrenamiento se realizó sobre el dataset HEMIT (H&E and multiplex immunofluorescence image translation dataset), publicado por Chang Bian, Beth Phillips, Tim Cootes y Martin Fergie (2024) bajo licencia CC BY 4.0. Durante la ingesta, el almacenamiento de los canales objetivo panCK/CD3/DAPI fue reindexado a DAPI/CD3/panCK. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de imagen de este tipo). No se realiza ajuste de intensidad sobre los campos de validación retenidos. El estado de pesos distribuido corresponde al seleccionado por el benchmark sobre la frontera de Pareto LPIPS/SSIM/PSNR en el conjunto completo de validación (VAL), y el conjunto de test (TEST) no participó en la selección del modelo.

## Capacidades

- Traducción imagen-a-imagen de H&E RGB a pila numérica de inmunofluorescencia multiplex (DAPI, CD3, panCK).
- Generación de salida en formato HWC float32 con tres canales independientes, recortada a [0,1].
- Producción de una previsualización con tres paneles de escala de grises fijos [0,1] independientes (la pila mIF numérica no es una imagen de tejido RGB).
- Preservación de la salida forward nativa sin modificar en `prediction.raw.npy`.
- Inferencia en CPU por defecto y en GPU CUDA mediante `--device cuda`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá de la tinción virtual.

## Casos de uso

- Tinción virtual en investigación de patología: dado un portaobjetos teñido con H&E, el modelo genera una aproximación numérica de los canales DAPI, CD3 y panCK, permitiendo explorar la expresión de marcadores sin realizar el ensayo de inmunofluorescencia real.
- Reproducción de líneas base en el dataset HEMIT: investigadores que trabajen con este dataset pueden usar el modelo como referencia reproducible de traducción H&E a mIF, con métricas de validación documentadas (LPIPS, SSIM, PSNR).
- Ahorro de coste de reactivos en estudios piloto: al inferir canales proteicos a partir de H&E, se reduce la necesidad de consumibles de inmunofluorescencia en fases exploratorias, siempre con validación posterior.
- Análisis de cohortes retrospectivas: permite estimar marcadores DAPI/CD3/panCK sobre imágenes H&E archivadas para las que no existe tinción mIF, facilitando estudios retrospectivos.
- Integración en pipelines de patología computacional: el script `predict.py` con entrada PNG y salida `.npy` permite encadenar la inferencia con herramientas de análisis cuantitativo de canales.
- Docencia y divulgación: la previsualización de tres paneles en escala de grises permite ilustrar el concepto de tinción virtual y la correspondencia entre tinción H&E y canales de inmunofluorescencia.
- Evaluación de arquitecturas U-Net en tareas de traducción de imagen médica: sirve como punto de partida para comparar variantes de U-Net en virtual staining.

## Benchmarks y rendimiento

Métricas de validación publicadas por el autor sobre el conjunto completo de validación (n=630):

| Metrica | Valor |
|---|---|
| LPIPS | 0,512056 |
| SSIM | 0,732801 |
| PSNR | 26,131195 |
| Tamano de validacion | n=630 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de imagen y no de texto. El autor indica que los agregados completos de VAL y TEST, así como la cobertura de marcadores, se conservan en `evaluation.json`, pero no se proporcionan en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 17,5 millones de parámetros, el modelo es muy ligero; en FP32 ocupa aproximadamente 70 MB de pesos, por lo que la VRAM necesaria es mínima (menos de 1 GB en la mayoría de configuraciones).
- GPU recomendadas: cualquier GPU CUDA compatible; no requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja son suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con soporte CUDA; también funciona en CPU por defecto.
- Opciones de despliegue: el propio script `predict.py` del repositorio (PyTorch), con soporte CPU y CUDA. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un modelo de nicho (traducción H&E a mIF sobre el dataset HEMIT) con cero descargas y sin benchmarks comparativos publicados. No disponible.

## Limitaciones y advertencias

- Modelo de nicho: entrenado específicamente sobre el dataset HEMIT; su generalización a otras cohortes, tejidos o protocolos de tinción no está validada.
- No es un checkpoint preentrenado de autor, sino una adaptación de U-Net con estado seleccionado por benchmark; no debe tratarse como un modelo fundacional de patología.
- La salida es una pila numérica de canales independientes, no una imagen RGB de tejido; la previsualización en escala de grises no debe interpretarse como una tinción real.
- No se realiza ajuste de intensidad sobre los campos de validación retenidos, lo que puede limitar la calibración cuantitativa de las intensidades predichas.
- Riesgo de alucinación: como todo modelo generativo de imagen, puede producir estructuras plausibles pero incorrectas en los canales inferidos; requiere validación biológica.
- Sesgos: no documentados en la información disponible; dependen de la composición del dataset HEMIT.
- Restricciones de licencia: pesos y código bajo BSD-3-Clause, lo que permite uso comercial; el dataset HEMIT subyacente está bajo CC BY 4.0 y requiere atribución.
- No se distribuyen imágenes de tejido, optimizador, checkpoint de entrenamiento en pickle ni rutas privadas del dataset.
- El modelo no ha sido seleccionado con el conjunto TEST, por lo que las métricas de TEST no deben usarse para afirmar superioridad frente a otros modelos.
- Las comprobaciones de exportación establecen portabilidad de software, no un nuevo estudio de rendimiento en datos no vistos.

## Enlaces

- Hugging Face: https://huggingface.co/thomasdekerf/unet-hemit
- Dataset HEMIT (DOI): https://doi.org/10.17632/3gx53zm49d.1
- Referencia del dataset: Chang Bian, Beth Phillips, Tim Cootes y Martin Fergie (2024), "H&E and multiplex immunofluorescence image translation dataset", CC BY 4.0.
