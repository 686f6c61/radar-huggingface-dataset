# tlatka/jasper-parakeet

## Resumen

Jasper Parakeet es un derivado de conversión y republicación del modelo NVIDIA Parakeet TDT 0.6b v2, un modelo de reconocimiento automático de voz (ASR) basado en NeMo Conformer-TDT. El modelo original lo desarrolla NVIDIA, y esta variante ha sido exportada a ONNX y cuantizada a int8 por el usuario istupakov, con posterior reorganización de los pesos externos del encoder por parte de tlatka. El tamaño total del repositorio es de 0,7 GB.

El cambio realizado por tlatka es exclusivamente de empaquetado: el encoder se ha vuelto a guardar con ONNX Runtime desactivando la optimización del grafo, de modo que sus pesos quedan en un fichero externo `encoder-model.int8.onnx.data` en lugar de embeberse dentro de `encoder-model.int8.onnx`. No se ha reentrenado ni recuantizado el modelo, y `config.json`, `vocab.txt` y `decoder_joint-model.int8.onnx` permanecen sin cambios respecto a la revisión de referencia de istupakov.

Es relevante porque permite desplegar el reconocedor TDT de 0,6B parámetros en entornos con ONNX Runtime manteniendo los pesos del encoder separados del grafo, lo que facilita la carga con memoria mapeada y la reutilización del encoder entre reconstrucciones del grafo. Ahora bien, este repositorio no resuelve el problema de la generación de texto: es un modelo de transcripción de voz a texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer-TDT (transducer con token-and-duration transducer) |
| Parametros totales | ~0,6B (según el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (int8), con pesos externos del encoder en `.onnx.data` |

## Arquitectura y entrenamiento

La arquitectura es NeMo Conformer-TDT: un encoder Conformer (convolución más autoatención) acoplado a un predictor y un decoder conjunto que predicen simultáneamente el token y su duración, lo que permite emitir varios tokens por paso de decodificación y acelera la inferencia. El modelo procede de NVIDIA (parakeet-tdt-0.6b-v2), pero esta ficha se refiere solo a la versión ONNX int8 republicada; no hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se utilizó RLHF, DPO u otra técnica de alineación en el modelo base.

La única modificación documentada es de empaquetado: el encoder se guarda de nuevo con ONNX Runtime con la optimización de grafo desactivada, de modo que los pesos quedan en `encoder-model.int8.onnx.data`. El decoder conjunto y los ficheros de configuración y vocabulario se mantienen idénticos a los de la revisión `adf8a747f5575a5305f17542fba5c695b2adea18` de `istupakov/parakeet-tdt-0.6b-v2-onnx`. No se ha reentrenado ni requerido el modelo.

## Capacidades

- Reconocimiento automático de voz (voz a texto) mediante un modelo transducer TDT.
- Decodificación con predicción conjunta de token y duración, orientada a mayor eficiencia frente a decodificación autoregresiva clásica.
- Inferencia con ONNX Runtime en CPU y GPU (según las posibilidades de ejecución de ONNX Runtime; no detalladas en la model card).
- No hay soporte documentado de: generación de texto, visión, audio a texto más allá de la transcripción, razonamiento, matemáticas, tool calling, function calling, agentes ni modos de pensamiento con etiquetas think.

## Casos de uso

- Transcripción por lotes de archivos de audio en servidores: el formato ONNX int8 reduce el peso del modelo a 0,7 GB, lo que permite ejecutarlo en máquinas sin GPU dedicada y procesar colas de ficheros mediante ONNX Runtime.
- Despliegue en el borde o en contenedores ligeros: al estar cuantizado a int8 y separar los pesos del encoder en un fichero `.onnx.data`, es adecuado para imágenes Docker pequeñas y para carga con memoria mapeada.
- Integración en pipelines de transcripción de reuniones: sustituyendo el modelo base por la versión ONNX dentro de un servicio de captura de audio y guardado de actas.
- Subtitulado automatizado de vídeo: el modelo puede consumirse desde procesos de extracción de audio y volcado de transcripciones en formato de subtítulos.
- Prototipado en aplicaciones de escritorio con ONNX Runtime: la separación de pesos permite recargar el grafo sin volver a cargar el encoder en memoria.
- Reutilización del encoder en variantes: al mantener los pesos del encoder en un fichero externo, se puede compartir entre diferentes grafos de decoder en experimentos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo int8 ocupa 0,7 GB en disco, por lo que la huella de memoria en inferencia estará en ese orden, pero no se indica la cifra exacta.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño int8 de 0,7 GB, pero no hay confirmación en la model card.
- Opciones de despliegue: ONNX Runtime (la librería declarada es `onnx`); no se indican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tlatka/jasper-parakeet | ~0,6B | No disponible | CC-BY-4.0 | ONNX int8 con pesos externos | Reempaquetado de istupakov/parakeet-tdt-0.6b-v2-onnx |
| nvidia/parakeet-tdt-0.6b-v2 | ~0,6B | No disponible | CC-BY-4.0 | Original (no ONNX) | Modelo base |
| istupakov/parakeet-tdt-0.6b-v2-onnx | ~0,6B | No disponible | CC-BY-4.0 | ONNX int8 | Exportación y cuantización de referencia |

No hay datos de rendimiento en la información proporcionada para comparar numéricamente los tres.

## Limitaciones y advertencias

- Es un modelo de ASR, no de lenguaje: no genera texto libre, no razona ni soporta tool calling.
- No hay datos sobre sesgos, idiomas soportados ni riesgos de alucinación en la model card.
- La cuantización int8 puede degradar ligeramente la precisión frente al modelo original en fp16/fp32; no se aportan métricas al respecto.
- La licencia CC-BY-4.0 exige atribución a NVIDIA y a los autores de la exportación/cuantización; conviene revisar las condiciones del modelo base original antes de uso comercial.
- No se detalla la firma de entrada/salida de los grafos ONNX ni las versiones de ONNX Runtime compatibles; hay que verificar el `config.json` y los ficheros del repositorio.
- Cualquier cambio en el grafo del encoder puede invalidar la carga de los pesos externos; no modificar `encoder-model.int8.onnx` sin conservar el `.onnx.data` asociado.

## Enlaces

- [Hugging Face: tlatka/jasper-parakeet](https://huggingface.co/tlatka/jasper-parakeet)
- [Modelo base: nvidia/parakeet-tdt-0.6b-v2](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2)
- [Exportación ONNX: istupakov/parakeet-tdt-0.6b-v2-onnx](https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx)
- [Licencia CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/)
