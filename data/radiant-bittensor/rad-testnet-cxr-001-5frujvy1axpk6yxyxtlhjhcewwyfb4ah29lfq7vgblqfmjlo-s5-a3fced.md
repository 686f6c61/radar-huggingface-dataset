# radiant-bittensor/rad-testnet-cxr-001-5FRUjvY1AxpK6YxYxTLHjHcEwwYfb4Ah29LFQ7vGbLqFmJLo-s5-a3fced

## Resumen

`radiant-bittensor/rad-testnet-cxr-001-...` es una conversion a formato safetensors de los pesos de DenseNet-121 del paquete torchxrayvision (`densenet121-res224-all`), publicada por el usuario radiant-bittensor como parte de la infraestructura de su "reference miner" en la testnet de Bittensor. No es un modelo nuevo: no se ha reentrenado nada y las salidas coinciden exactamente con las del loader original de torchxrayvision. El objetivo de la conversion es eliminar la dependencia de un modulo pickle de PyTorch, de modo que cargar los pesos no pueda ejecutar codigo arbitrario.

El modelo es una red convolucional DenseNet-121 de 7.049.682 parametros que realiza clasificacion multi-etiqueta sobre radiografias de torax (chest X-ray), con 18 etiquetas de salida y umbrales de operacion definidos en el `config.json` del repositorio. Los pesos originales provienen de Cohen et al. (TorchXRayVision, Apache-2.0) y fueron entrenados sobre datasets publicos como NIH, CheXpert, MIMIC-CXR y PadChest, algunos de ellos con licencia solo para investigacion.

Su relevancia es acotada: se trata de un artefacto de infraestructura para un pipeline concreto (mineria de referencia en Bittensor) mas que de un modelo de proposito general. Resulta util para quien necesite los pesos de torchxrayvision en un formato seguro de cargar y con los metadatos de etiquetas y umbrales empaquetados junto al modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN, torchxrayvision) |
| Parametros totales | 7.049.682 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (entrada de imagen; etiquetas en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DenseNet-121 es una red neuronal convolucional con conexiones densas por bloques: cada capa recibe como entrada las salidas de todas las capas anteriores del mismo bloque, lo que reduce el numero de parametros y favorece la reutilizacion de caracteristicas. En torchxrayvision se emplea como backbone de clasificacion multi-etiqueta sobre imagenes de rayos X de torax, con una cabeza que produce 18 salidas (patologias y hallazgos) y umbrales de operacion por etiqueta.

Esta publicacion concreta no ha sido entrenada ni ajustada: es una conversion directa desde el modulo pickle de torchxrayvision (`densenet121-res224-all`, commit `588eadcc6a744da71f8dce768bc974ec629443f5`) a safetensors. El `config.json` incluye las 18 etiquetas en orden, los umbrales de operacion que aplica torchxrayvision y el sha256 del fichero fuente. El entrenamiento original de los pesos, segun la model card, se realizo sobre datasets publicos (NIH, CheXpert, MIMIC-CXR, PadChest y otros); no se detallan en la informacion disponible el numero de imagenes, la composicion exacta del dataset ni si hubo tecnicas de regularizacion o ajuste adicional.

## Capacidades

- Clasificacion multi-etiqueta de radiografias de torax en 18 hallazgos o patologias.
- Inferencia sobre imagenes individuales en formato tensor compatible con torchxrayvision.
- Carga segura de pesos sin ejecucion de codigo (safetensors en lugar de pickle).
- Umbrales de operacion por etiqueta incluidos en el `config.json` para convertir probabilidades en decisiones binarias.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- No dispone de modo "thinking", vision general, audio ni ninguna capacidad fuera de la clasificacion de radiografias.

## Casos de uso

- Clasificacion de radiografias de torax en pipelines de investigacion: el modelo permite obtener probabilidades por hallazgo sobre imagenes de datasets publicos (NIH, CheXpert, MIMIC-CXR, PadChest) usando los umbrales del `config.json` para derivar etiquetas binarias.
- Mineria de referencia en Bittensor: tal como indica la model card, es el artefacto de pesos del "reference miner" de RADiant en la testnet; se usaria como referencia para comparar o validar salidas de otros mineros.
- Carga segura en entornos no confiables: al estar en safetensors, puede desplegarse en servicios donde no se permite cargar modulos pickle de terceros, sin riesgo de ejecucion de codigo al importar el modelo.
- Reproduccion de resultados de torchxrayvision: al coincidir exactamente las salidas con el loader original, sirve para verificar que una implementacion propia reproduce las predicciones de la libreria.
- Preprocesado y etiquetado de datasets de radiografia: el modelo puede generar etiquetas automaticas preliminares sobre lotes de imagenes para tareas de curacion o filtrado de datos.
- Prototipado de sistemas de triaje o apoyo a la lectura en investigacion: como componente de un pipeline experimental que priorice estudios con mayor probabilidad de hallazgos, siempre con validacion clinica externa y sin uso diagnostico directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 7,05 millones de parametros en float32 el modelo ocupa aproximadamente 28 MB, por lo que cabe holgadamente en cualquier GPU consumer (incluso GPUs integradas o CPU).
- GPU recomendadas: no requiere GPU dedicada; cualquier RTX, A100 o H100 funciona, pero el modelo es lo bastante pequeno para ejecutarse en CPU con latencia aceptable.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: carga mediante la libreria torchxrayvision (sustituyendo el loader pickle por la carga de safetensors) o mediante PyTorch estandar; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| radiant-bittensor/rad-testnet-cxr-001 (esta ficha) | 7.049.682 | Clasificacion de radiografia de torax (18 etiquetas) | no aplica | apache-2.0 | Hugging Face, safetensors |
| torchxrayvision/densenet121-res224-all | 7.049.682 | Clasificacion de radiografia de torax (18 etiquetas) | no aplica | apache-2.0 | Hugging Face, modulo pickle de torchxrayvision |
| Otras arquitecturas de torchxrayvision (p. ej. ResNet, DenseNet variantes) | no disponible | Clasificacion de radiografia de torax | no aplica | apache-2.0 | Hugging Face / libreria torchxrayvision |

La diferencia principal frente al modelo original de torchxrayvision es el formato de pesos (safetensors en lugar de pickle) y la inclusion de etiquetas, umbrales y sha256 en `config.json`; el rendimiento es identico por construccion, ya que no se ha reentrenado.

## Limitaciones y advertencias

- No es un modelo nuevo ni reentrenado: cualquier limitacion del `densenet121-res224-all` original se hereda integramente.
- Los datasets de entrenamiento originales (NIH, CheXpert, MIMIC-CXR, PadChest y otros) incluyen algunos con licencia solo para investigacion; el uso comercial de los pesos puede estar sujeto a restricciones adicionales mas alla de la licencia apache-2.0 declarada en el repositorio.
- Riesgo de sesgo por dominio: el modelo esta entrenado con radiografias de determinados centros y equipos, por lo que su generalizacion a otras poblaciones o protocolos de imagen no esta garantizada.
- No debe usarse como herramienta diagnostica: es un modelo de investigacion y clasificacion automatica, sin validacion clinica documentada en esta publicacion.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos en las 18 etiquetas; los umbrales del `config.json` son los de torchxrayvision y no se han recalibrado para este repositorio.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia, lo que sugiere un artefacto de testnet sin validacion comunitaria.
- No se documentan versiones cuantizadas ni soporte para motores de inferencia fuera de PyTorch/torchxrayvision.
- El nombre del repositorio incluye un identificador largo y especifico de testnet; puede tratarse de un artefacto efimero o sujeto a retirada.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5FRUjvY1AxpK6YxYxTLHjHcEwwYfb4Ah29LFQ7vGbLqFmJLo-s5-a3fced
- Modelo original: https://huggingface.co/torchxrayvision/densenet121-res224-all
- Repositorio torchxrayvision: https://github.com/mlmed/torchxrayvision
- Paper de TorchXRayVision (Cohen et al.): no disponible en la informacion proporcionada
