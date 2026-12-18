# radiant-bittensor/rad-testnet-cxr-001-5HafxG1aW8ekBfkqDcEtGKtsCCE39efXNUK1nVAvQaXv9feV-s40-dad042

## Resumen

`radiant-bittensor/rad-testnet-cxr-001-...` es una conversión a formato safetensors de los pesos de DenseNet-121 de TorchXRayVision (`densenet121-res224-all`, commit `588eadcc6a744da71f8dce768bc974ec629443f5`). El autor, `radiant-bittensor`, lo publica como referencia para su "RADiant reference miner" dentro de un testnet de Bittensor. No es un modelo nuevo: no se ha reentrenado nada y las salidas coinciden exactamente con las del loader original de TorchXRayVision.

El modelo resuelve clasificación multi-etiqueta sobre radiografías de tórax (CXR), con 18 patologías de salida y umbrales de operating point definidos por TorchXRayVision. La conversión a safetensors evita el `pickle` del módulo original, de modo que la carga no puede ejecutar código arbitrario, lo que reduce la superficie de riesgo en pipelines de inferencia.

Su relevancia es acotada: es un artefacto de infraestructura para un testnet, con 0 descargas y 0 likes en el momento de la consulta, y con un tamaño de repo de 0.0 GB (los pesos se sirven vía LFS). La ficha se redacta a partir de los metadatos del Hub y de la model card, que es muy breve, por lo que muchos campos quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN convolucional densa) para clasificación multi-etiqueta |
| Parametros totales | 7.049.682 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32; no confirmado) |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | torchxrayvision |
| Etiquetas de salida | 18 (orden y umbrales en `config.json`) |
| Tamano del repo | 0.0 GB (pesos vía LFS) |
| Fecha de creacion | 2026-12-16 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es DenseNet-121, una red convolucional con conexiones densas entre bloques, adaptada en TorchXRayVision a clasificación multi-etiqueta sobre radiografía de tórax. El modelo original `densenet121-res224-all` fue entrenado por Cohen et al. (TorchXRayVision, Apache-2.0) sobre conjuntos públicos que incluyen NIH, CheXpert, MIMIC-CXR y PadChest, entre otros.

Esta versión concreta no añade entrenamiento: es una conversión de un módulo `pickle` de torchxrayvision a safetensors, y la model card afirma que las salidas coinciden exactamente con las del loader original. El `config.json` incluye los 18 nombres de etiqueta en orden, los umbrales de operating point que aplica TorchXRayVision y el sha256 del fichero fuente. No se documentan detalles de preprocesado, resolución de entrada, aumento de datos ni función de pérdida en la información disponible.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax en 18 patologías (el listado exacto está en `config.json`, no reproducido en la model card).
- Salida con umbrales de operating point predefinidos por TorchXRayVision, lo que facilita convertir logits en decisiones binarias por etiqueta.
- Carga segura de pesos vía safetensors, sin ejecución de código al deserializar.
- Compatible con el ecosistema torchxrayvision para preprocesado e inferencia.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generalista, tool calling, agentes ni capacidades multilingües: es un clasificador de imagen especializado.
- No dispone de modo "thinking", audio ni otras modalidades.

## Casos de uso

- Triaje de radiografías en un testnet de minería: el modelo actúa como "reference miner" de RADiant para producir etiquetas de referencia frente a las que se evalúan las respuestas de los mineros en la red Bittensor.
- Validación de pipelines de minería: al coincidir exactamente con el loader de TorchXRayVision, sirve para verificar que una implementación de minero reproduce las salidas esperadas sobre un dataset de radiografías.
- Clasificación multi-etiqueta en investigación con datasets públicos: permite obtener las 18 etiquetas sobre NIH, CheXpert o PadChest usando los umbrales ya calibrados por TorchXRayVision.
- Prototipado de sistemas de ayuda al diagnóstico en entornos de investigación: como baseline reproducible y de bajo coste (7 M de parámetros) para comparar con modelos propios.
- Inferencia en hardware modesto: con 7 M de parámetros, cabe en una GPU consumer e incluso en CPU para lotes pequeños, lo que lo hace útil en entornos de desarrollo sin acelerador.
- Auditoría de seguridad de cadenas de suministro de modelos: al ser una conversión de pickle a safetensors con sha256 del origen en el config, sirve como ejemplo de migración segura de pesos.
- Integración en servicios de análisis de imagen médica con requisitos de licencia permisiva (Apache-2.0), siempre que se respeten las restricciones de los datasets de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información; con 7.049.682 parámetros, en fp32 serían aproximadamente 28 MB de pesos, más activaciones de la imagen de entrada (estimación propia, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos cientos de MB de VRAM libres (estimación, no dato del autor).
- Opciones de despliegue: carga mediante la librería `torchxrayvision` y pesos safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| radiant-bittensor/rad-testnet-cxr-001-... (este) | 7.049.682 | no aplica | Clasificación CXR, 18 etiquetas | apache-2.0 | Hugging Face, 0 descargas |
| torchxrayvision/densenet121-res224-all | DenseNet-121 (mismo origen) | no aplica | Clasificación CXR, 18 etiquetas | apache-2.0 | Hugging Face (origen de la conversión) |
| Otras variantes de TorchXRayVision (p. ej. DenseNet-121 entrenadas en subconjuntos) | DenseNet-121 | no aplica | Clasificación CXR | apache-2.0 | Hugging Face |

La comparativa se limita al propio origen: este artefacto es funcionalmente idéntico a `torchxrayvision/densenet121-res224-all`, con la única diferencia del formato de serialización (safetensors frente a pickle). No se dispone de datos de rendimiento para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo nuevo ni reentrenado: cualquier limitación del `densenet121-res224-all` original aplica íntegramente.
- Los datasets de entrenamiento (NIH, CheXpert, MIMIC-CXR, PadChest y otros) incluyen algunos con licencia solo para investigación; la licencia Apache-2.0 del artefacto no elimina esas restricciones sobre los datos de origen.
- Riesgo de sesgo por dominio: el rendimiento puede degradarse fuera de la distribución de los datasets de entrenamiento (distintos equipos, poblaciones o protocolos de adquisición).
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos en las 18 etiquetas; los umbrales de operating point son los de TorchXRayVision y no están recalibrados para este artefacto.
- No es un dispositivo médico ni está validado clínicamente: no debe usarse para diagnóstico sin supervisión profesional.
- Artefacto de testnet con 0 descargas y 0 likes; no hay evidencia de uso en producción ni mantenimiento continuado.
- La model card no documenta resolución de entrada, preprocesado ni cuantizaciones disponibles, lo que complica la reproducibilidad sin consultar el código de TorchXRayVision.
- El tamaño del repo figura como 0.0 GB, lo que sugiere que los pesos se resuelven por LFS; conviene verificar la integridad del sha256 incluido en `config.json` antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5HafxG1aW8ekBfkqDcEtGKtsCCE39efXNUK1nVAvQaXv9feV-s40-dad042
- Modelo de origen: https://huggingface.co/torchxrayvision/densenet121-res224-all
- Commit de origen citado en la model card: `588eadcc6a744da71f8dce768bc974ec629443f5`
- TorchXRayVision (Cohen et al., Apache-2.0): repositorio y paper no enlazados en la información proporcionada; no disponible como URL en la búsqueda.
