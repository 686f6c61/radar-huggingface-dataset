# radiant-bittensor/rad-testnet-cxr-001-5GjDFmaR3He7a9db5Tku3GRwgCrz2umPfaacjk7PzCERfSCH-s33-39ba52

## Resumen

RADiant reference miner es un modelo de clasificación de radiografías de tórax basado en DenseNet-121, publicado por radiant-bittensor como parte de su infraestructura de minería en la red Bittensor. No es un modelo entrenado desde cero: se trata de una conversión a formato safetensors de los pesos de `torchxrayvision/densenet121-res224-all` (Cohen et al., TorchXRayVision), realizada para que la carga de pesos no requiera ejecutar código Python arbitrario (el formato original emplea un módulo pickleado de torchxrayvision).

El modelo resuelve la tarea de clasificación multi-etiqueta de 18 hallazgos patológicos en radiografías de tórax (por ejemplo, atelectasia, cardiomegalia, derrame pleural, neumotórax, consolidación, etc.), aplicando los umbrales de punto de operación de torchxrayvision definidos en su `config.json`. Con 7.049.682 parámetros y una arquitectura CNN DenseNet-121, es un modelo ligero pensado para inferencia sobre imágenes médicas, no para generación de texto ni tareas de lenguaje.

Su relevancia ahora es acotada y operativa: sirve como referencia verificable para los mineros de la subred RADiant de Bittensor, con pesos en safetensors que garantizan carga segura y reproducibilidad exacta respecto al cargador original de torchxrayvision. No hay datos publicados sobre descargas, likes ni benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN, torchxrayvision `densenet121-res224-all`) |
| Parametros totales | 7.049.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es DenseNet-121, una red convolucional con conexiones densas entre capas, adaptada por TorchXRayVision para clasificación multi-etiqueta de radiografías de tórax. En esta conversión no se ha reentrenado nada: los pesos provienen de `torchxrayvision/densenet121-res224-all` en el commit `588eadcc6a744da71f8dce768bc974ec629443f5`, y según la model card las salidas coinciden exactamente con las del cargador propio de torchxrayvision. El `config.json` incluye los 18 etiquetas de salida en orden, los umbrales de punto de operación que aplica torchxrayvision y el sha256 del fichero original.

El entrenamiento original (Cohen et al.) se realizó sobre conjuntos de datos públicos de radiografía de tórax, entre ellos NIH, CheXpert, MIMIC-CXR y PadChest. La model card advierte que algunos de esos conjuntos están licenciados únicamente para uso en investigación. No se dispone de información sobre número de tokens (no aplica), composición exacta del dataset, ni si hubo etapas de ajuste fino o calibración adicional.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax en 18 hallazgos patológicos.
- Aplicación de umbrales de punto de operación predefinidos (incluidos en `config.json`).
- Carga segura de pesos en safetensors sin ejecución de código (a diferencia del formato pickle original).
- Compatibilidad con la librería `torchxrayvision` para inferencia.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (etiquetas think) ni de capacidades de audio o vídeo.

## Casos de uso

- Clasificación de radiografías en pipelines de investigación: el modelo puede integrarse con `torchxrayvision` para obtener las 18 probabilidades por imagen y aplicar los umbrales incluidos en `config.json`, reproduciendo exactamente el comportamiento del cargador original.
- Verificación de mineros en la subred RADiant de Bittensor: los mineros pueden cargar estos pesos en safetensors como referencia para comparar sus propias inferencias frente a las salidas canónicas.
- Despliegue seguro en entornos con restricciones de seguridad: al evitar el formato pickle, la carga de pesos no ejecuta código arbitrario, lo que facilita auditorías y despliegues en entornos aislados.
- Prototipado de sistemas de triaje radiológico: sirve como línea base ligera (7 M de parámetros) para experimentar con umbrales y métricas antes de pasar a modelos más grandes.
- Evaluación comparativa de modelos de visión médica: al ser una conversión fiel de un modelo ampliamente usado, es un punto de referencia reproducible para comparar con arquitecturas propias.
- Integración en pipelines de control de calidad de datasets: puede usarse para etiquetar automáticamente grandes volúmenes de radiografías de tórax y detectar imágenes con hallazgos relevantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 30 MB en FP32 (7,05 M de parámetros × 4 bytes); en FP16/BF16, unos 15 MB. La memoria real depende del tamaño de lote y de la resolución de entrada.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 2-4 GB de VRAM es suficiente; también funciona en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en GPUs integradas o CPU.
- Opciones de despliegue: inferencia directa con PyTorch y `torchxrayvision`; exportación a ONNX o TorchScript para servir con Triton u otros servidores; no se han documentado integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo CNN de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADiant reference miner (este modelo) | DenseNet-121 | 7.049.682 | no aplica | Apache-2.0 | safetensors en HF |
| torchxrayvision/densenet121-res224-all | DenseNet-121 | no disponible en la informacion | no aplica | Apache-2.0 | modulo pickleado en HF |
| Otras variantes de torchxrayvision (p. ej. DenseNet-121 res224) | DenseNet-121 | no disponible en la informacion | no aplica | Apache-2.0 | HF |

La comparativa se limita al ecosistema TorchXRayVision, ya que no se dispone de datos de otros modelos de clasificación de radiografías en la información proporcionada. La diferencia clave frente al original es el formato de pesos (safetensors frente a pickle), sin cambios en arquitectura ni rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: los pesos originales se entrenaron con conjuntos públicos (NIH, CheXpert, MIMIC-CXR, PadChest y otros) cuya composición demográfica y de equipos puede introducir sesgos; no se documentan análisis de sesgo en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, dependientes de los umbrales de punto de operación.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene capacidades multilingües.
- Restricciones de licencia: la conversión es Apache-2.0, pero la model card advierte que algunos datasets de entrenamiento originales están licenciados solo para investigación; conviene revisar las condiciones antes de uso comercial.
- Caveat para producción: es un modelo de referencia para minería en Bittensor, no un dispositivo médico validado; no debe usarse para diagnóstico clínico sin validación regulatoria adicional.
- No hay información sobre cuantizaciones, latencias ni benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5GjDFmaR3He7a9db5Tku3GRwgCrz2umPfaacjk7PzCERfSCH-s33-39ba52
- Modelo original: https://huggingface.co/torchxrayvision/densenet121-res224-all
- Repositorio TorchXRayVision (referencia en la model card): https://github.com/mlmed/torchxrayvision
