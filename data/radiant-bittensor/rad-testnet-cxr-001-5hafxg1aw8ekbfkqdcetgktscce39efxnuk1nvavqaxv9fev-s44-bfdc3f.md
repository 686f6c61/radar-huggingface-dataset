# radiant-bittensor/rad-testnet-cxr-001-5HafxG1aW8ekBfkqDcEtGKtsCCE39efXNUK1nVAvQaXv9feV-s44-bfdc3f

## Resumen

RADiant testnet CXR 001 es un modelo de clasificación de radiografías de tórax basado en DenseNet-121, publicado por la organización radiant-bittensor en Hugging Face. No es un modelo entrenado desde cero: se trata de una conversión a formato safetensors de los pesos de `torchxrayvision/densenet121-res224-all` (Cohen et al., TorchXRayVision), realizada en el commit `588eadcc6a744da71f8dce768bc974ec629443f5`. El objetivo de la conversión es permitir la carga de los pesos sin ejecutar código arbitrario, ya que el formato original de torchxrayvision se basa en módulos pickle.

El modelo cuenta con 7.049.682 parámetros y produce 18 etiquetas de salida correspondientes a hallazgos radiológicos, junto con los umbrales de operación que aplica torchxrayvision. El `config.json` del repositorio almacena esas 18 etiquetas en orden, los umbrales y el sha256 del fichero original. Según la model card, los pesos no se reentrenaron y las salidas coinciden exactamente con las del loader original de torchxrayvision.

Su relevancia es acotada: se trata de un artefacto de infraestructura para el minero de referencia de RADiant, útil para quien necesite cargar el clasificador DenseNet-121 de torchxrayvision en entornos donde no se permite deserializar pickle. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (CNN densamente conectada) |
| Parametros totales | 7.049.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es DenseNet-121, una red convolucional con conexiones densas entre capas, empleada aquí como clasificador multi-etiqueta sobre radiografías de tórax en proyección frontal. El modelo original de torchxrayvision (`densenet121-res224-all`) fue entrenado por Cohen et al. sobre conjuntos de datos públicos que incluyen NIH, CheXpert, MIMIC-CXR y PadChest, entre otros, según indica la model card.

Esta publicación concreta no introduce entrenamiento nuevo: es una conversión de formato de los pesos originales a safetensors, con el propósito declarado de que la carga no ejecute código. El `config.json` adjunto contiene las 18 etiquetas de salida en orden, los umbrales de operación de torchxrayvision y el sha256 del fichero fuente. No se dispone de información sobre hiperparámetros de entrenamiento, número de tokens o imágenes vistas, funciones de pérdida ni técnicas de aumento de datos en la documentación proporcionada.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax en 18 hallazgos radiológicos (las etiquetas concretas están en el `config.json` del repositorio).
- Aplicación de umbrales de operación predefinidos procedentes de torchxrayvision.
- Carga segura de pesos en formato safetensors, sin deserialización de pickle.
- Compatibilidad con la librería torchxrayvision (`library_name: torchxrayvision`).
- No es un modelo de generación de texto: no soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general (solo radiografía de tórax) ni procesamiento de audio.

## Casos de uso

- Clasificación de radiografías de tórax en pipelines de investigación: el modelo puede cargarse con safetensors y aplicarse sobre imágenes en proyección frontal para obtener las 18 etiquetas con los umbrales de torchxrayvision, útil en estudios de cribado retrospectivo.
- Auditoría de reproducibilidad: al conservar el sha256 del fichero original y las etiquetas en `config.json`, permite verificar que las salidas coinciden con las del loader original de torchxrayvision en entornos de validación.
- Despliegue en entornos con restricciones de seguridad: al evitar pickle, es adecuado para infraestructuras donde no se permite ejecutar código al cargar pesos, como sandboxes de inferencia o servicios con políticas estrictas de suministro de modelos.
- Minero de referencia de RADiant: la model card lo describe como los pesos del minero de referencia de RADiant, por lo que sirve como baseline en la testnet del proyecto.
- Integración en cuadernos de análisis radiológico: con 7 millones de parámetros, cabe en GPU de consumo y permite prototipado rápido sobre lotes de radiografías en entornos de investigación.
- Comparación de formatos de pesos: útil como caso de estudio de conversión de módulos torchxrayvision a safetensors sin pérdida de fidelidad en las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente afirma que las salidas coinciden exactamente con las del loader original de torchxrayvision, sin cifras de AUC, sensibilidad o especificidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 7.049.682 parámetros en fp32 el peso ronda los 28 MB, por lo que la huella es muy reducida.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (7 millones de parámetros) es viable en GPUs de consumo e incluso en CPU.
- Opciones de despliegue: carga mediante la librería torchxrayvision y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador CNN).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| radiant-bittensor/rad-testnet-cxr-001 | 7.049.682 | no disponible | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| torchxrayvision/densenet121-res224-all | no disponible en la información | no disponible | no disponible | apache-2.0 | Hugging Face |
| Otras variantes de torchxrayvision (p. ej. densenet121-res224-nih, -chex, -mimic) | no disponible en la información | no disponible | no disponible | apache-2.0 | Hugging Face |

La comparación directa es con el modelo fuente `torchxrayvision/densenet121-res224-all`: misma arquitectura y mismos pesos, con la diferencia de que esta versión usa safetensors en lugar de pickle. No se dispone de datos de rendimiento para comparar cifras.

## Limitaciones y advertencias

- Los pesos originales se entrenaron sobre conjuntos de datos públicos (NIH, CheXpert, MIMIC-CXR, PadChest y otros), algunos con licencia solo para uso de investigación; la model card advierte de esta restricción aunque la licencia declarada del repositorio sea apache-2.0.
- Es un clasificador de radiografías de tórax, no un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones.
- No se han publicado métricas de rendimiento en la información disponible, por lo que no es posible evaluar su precisión clínica a partir de esta ficha.
- Riesgo de alucinación en el sentido de falsos positivos o falsos negativos en la clasificación: no hay datos publicados que cuantifiquen este riesgo en esta conversión.
- No debe usarse como herramienta de diagnóstico médico sin validación clínica adicional y sin supervisión profesional.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma marca temporal (2026-12-16), lo que sugiere un artefacto recién publicado y sin validación comunitaria.
- El pipeline no está declarado en los metadatos del Hub.
- Los idiomas no están disponibles porque el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5HafxG1aW8ekBfkqDcEtGKtsCCE39efXNUK1nVAvQaXv9feV-s44-bfdc3f
- Modelo fuente: https://huggingface.co/torchxrayvision/densenet121-res224-all
- Repositorio TorchXRayVision (referenciado en la model card): https://github.com/mlmed/torchxrayvision
