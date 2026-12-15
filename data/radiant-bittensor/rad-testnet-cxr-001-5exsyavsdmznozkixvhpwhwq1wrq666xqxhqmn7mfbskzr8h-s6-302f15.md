# radiant-bittensor/rad-testnet-cxr-001-5EXSyavsdmznoZKiXvHPWHwQ1WRQ666xQXhQmN7MfBskzr8h-s6-302f15

## Resumen

RADiant es un modelo de clasificacion de radiografias de torax basado en DenseNet-121, publicado por el usuario `radiant-bittensor` en Hugging Face. Se trata de una conversion a formato safetensors de los pesos originales de `torchxrayvision/densenet121-res224-all`, un checkpoint ampliamente utilizado en la libreria TorchXRayVision. La conversion tiene como objetivo permitir la carga de los pesos sin ejecutar codigo arbitrario (el formato original de torchxrayvision emplea modulos pickleados), manteniendo exactamente las mismas salidas que el cargador original.

El modelo no ha sido reentrenado: reproduce el comportamiento del checkpoint `densenet121-res224-all` de TorchXRayVision, entrenado por Cohen et al. sobre conjuntos de datos publicos de radiografia de torax como NIH, CheXpert, MIMIC-CXR y PadChest. Cuenta con aproximadamente 7,05 millones de parametros y produce 18 etiquetas de salida con umbrales de operacion definidos en el `config.json`.

Su relevancia radica en el contexto de los mineros de referencia de la red Bittensor (RADiant), donde se necesita un modelo de vision medica reproducible, cargable de forma segura y con pesos verificables. La licencia declarada es Apache-2.0, aunque los datos de entrenamiento originales incluyen conjuntos con restricciones de uso exclusivamente investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (red convolucional densa) |
| Parametros totales | 7.049.682 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura DenseNet-121, una red neuronal convolucional con conexiones densas entre capas, adaptada para clasificacion multi-etiqueta de radiografias de torax. La salida consta de 18 etiquetas patologicas, cuyos nombres en orden, junto con los umbrales de operacion que aplica TorchXRayVision, se almacenan en el archivo `config.json` del repositorio.

No se ha realizado ningun reentrenamiento en esta publicacion: se trata de una conversion directa de los pesos originales de `torchxrayvision/densenet121-res224-all` (commit `588eadcc6a744da71f8dce768bc974ec629443f5`) desde un modulo pickleado de torchxrayvision a safetensors. Segun la model card, las salidas coinciden exactamente con las del cargador original. Los pesos originales fueron entrenados por Cohen et al. (TorchXRayVision) sobre datasets publicos como NIH, CheXpert, MIMIC-CXR y PadChest. El `config.json` incluye tambien el sha256 del archivo fuente para verificar la procedencia.

## Capacidades

- Clasificacion multi-etiqueta de radiografias de torax en 18 categorias patologicas.
- Inferencia sobre imagenes medicas en escala de grises mediante la libreria torchxrayvision.
- Carga segura de pesos en formato safetensors, sin ejecucion de codigo arbitrario.
- Aplicacion de umbrales de operacion predefinidos para convertir probabilidades en etiquetas binarias.
- Verificabilidad de procedencia mediante el sha256 del archivo fuente incluido en `config.json`.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Mineria de referencia en la red Bittensor: el modelo actua como referencia determinista para validar las predicciones de otros nodos en la subred RADiant, gracias a que sus salidas coinciden exactamente con las de TorchXRayVision.
- Clasificacion automatizada de radiografias en pipelines de investigacion: permite etiquetar estudios de torax en 18 patologias con umbrales calibrados, integrandose en flujos de preprocesado de datasets medicos publicos.
- Reproduccion de experimentos academicos: al ser una conversion fiel del checkpoint `densenet121-res224-all`, sirve para replicar resultados de articulos que emplean TorchXRayVision sin depender de la carga de pickles.
- Despliegue seguro en entornos con restricciones de ejecucion de codigo: el formato safetensors evita el riesgo de deserializacion insegura asociado a los modulos pickleados originales.
- Benchmarking de modelos de vision medica: puede usarse como linea base para comparar modelos propios frente a un clasificador de referencia ampliamente citado.
- Filtrado y curacion de datasets: permite descartar o priorizar imagenes segun la presencia de hallazgos patologicos antes de entrenar otros modelos.
- Auditoria de cadena de custodia de pesos: el sha256 del archivo fuente en `config.json` facilita verificar que los pesos desplegados corresponden al checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (7,05 millones de parametros, aproximadamente 28 MB en fp32), mas el espacio de activaciones de DenseNet-121 para el tamano de imagen de entrada.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien cabe en CPU para inferencia por lotes pequenos.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: carga directa con la libreria torchxrayvision; exportacion a ONNX o TorchScript para servir con Triton o similares; no aplica vLLM, llama.cpp ni Ollama por no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| RADiant (esta ficha) | 7.049.682 | Clasificacion de radiografia de torax (18 etiquetas) | Apache-2.0 | Hugging Face, safetensors |
| torchxrayvision/densenet121-res224-all | mismo checkpoint original | Clasificacion de radiografia de torax (18 etiquetas) | Apache-2.0 | Hugging Face, modulo pickleado |
| DenseNet-121 ImageNet (torchvision) | ~8 millones | Clasificacion de imagenes naturales (1000 clases) | BSD-3-Clause | torchvision |

El modelo es funcionalmente identico a `torchxrayvision/densenet121-res224-all`; la unica diferencia es el formato de serializacion (safetensors frente a pickle) y la inclusion de metadatos de verificacion en `config.json`.

## Limitaciones y advertencias

- Los datos de entrenamiento originales incluyen conjuntos (como MIMIC-CXR) con licencias restringidas a uso investigador, lo que puede afectar al uso comercial aunque la licencia del artefacto sea Apache-2.0.
- Modelo de vision sin componente textual: no soporta generacion de texto, razonamiento ni interaccion conversacional.
- Riesgo de falsos positivos y negativos inherente a la clasificacion automatica de radiografias; no debe usarse como herramienta diagnostica sin supervision clinica.
- Sesgos potenciales derivados de la composicion de los datasets publicos de entrenamiento (poblaciones, equipos y protocolos de adquisicion concretos).
- No se han publicado metricas de rendimiento especificas para esta conversion en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, y el tamano declarado es 0.0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o que los metadatos no reflejan el contenido real.
- La fecha de creacion indicada (2026-12-15) es posterior a la fecha actual, lo que conviene verificar antes de confiar en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5EXSyavsdmznoZKiXvHPWHwQ1WRQ666xQXhQmN7MfBskzr8h-s6-302f15
- Checkpoint original: https://huggingface.co/torchxrayvision/densenet121-res224-all
- Repositorio TorchXRayVision: https://github.com/mlmed/torchxrayvision
