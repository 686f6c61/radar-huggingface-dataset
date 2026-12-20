# Veltn/VELTN-K3-2.8T-W2Lloyd

## Resumen

VELTN-K3-2.8T-W2Lloyd es una cuantización extrema del modelo Kimi-K3 de Moonshot AI, un transformer de mezcla dispersa de expertos (Sparse MoE) con 2,8 billones de parámetros totales y 104.000 millones activos por token, y una ventana de contexto de 1 millón de tokens. El autor, Veltn, aplica su motor propietario "VELTN W2-Lloyd ULTRA" de precisión mixta adaptativa para reducir el peso de los pesos originales en BF16 (5,60 TB) hasta 753,95 GB, lo que supone una reducción del 86,5 % y un factor de compresión de 7,43x, manteniendo según el autor una fidelidad de pesos del 94,1 % en similitud coseno.

La relevancia de esta ficha radica en que permite evaluar un modelo frontera de 2,8 T en un formato que, aun siendo enorme, es entre 2 y 7 veces más pequeño que sus equivalentes en BF16 o 4 bits, lo que abre la puerta a su despliegue en infraestructuras multi-GPU más asequibles. El repositorio está publicado en formato `.npz` con un cargador mínimo (`veltn_loader.py`) y 96 shards, no en safetensors estándar, y el runtime completo VELTN-BioMind permanece en acceso privado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE (transformer de mezcla dispersa de expertos) |
| Parametros totales | 2,8 T (2,8 billones) |
| Parametros activos | 104 B |
| Longitud de contexto | 1 M tokens (1.000.000) |
| Tipos de cuantizacion | VELTN W2-Lloyd ULTRA (precisión mixta adaptativa propietaria); pesos distribuidos en `.npz`; exportable a safetensors en FP16 mediante el cargador |
| Idiomas soportados | en, zh, fa (según la model card); el campo de idiomas de Hugging Face figura como "no disponible" |
| Licencia | other (Kimi K3 License; ver `LICENSE` en el repositorio) |
| Formato de pesos | `.npz` (96 shards) + manifiesto + `veltn_loader.py`; exportación a `.safetensors` |

## Arquitectura y entrenamiento

El modelo base es `moonshotai/Kimi-K3`, un transformer con arquitectura Sparse MoE de 2,8 T de parámetros totales y 104 B activos por token, con una ventana de contexto de 1 M tokens. Veltn no entrena el modelo: aplica un proceso de cuantización post-entrenamiento con su motor W2-Lloyd ULTRA, descrito como "Adaptive Mixed-Precision" y "Data-Free", es decir, sin conjunto de calibración, lo que según el autor evita el sobreajuste a datos de calibración. El motor incorpora protección adaptativa de valores atípicos y sensibilidad por tensor, recuperación de error residual y guardarraíles automáticos de calidad por tensor.

El repositorio se distribuye como 96 shards en formato `.npz` con un manifiesto y un cargador público (`veltn_loader.py`) que permite reconstruir cualquier shard bajo demanda en PyTorch FP16 o exportarlo a `.safetensors`. El núcleo propietario de compresión W2-Lloyd ULTRA y el runtime VELTN-BioMind no se publican: están en "Private Preview / Coming Soon". La integridad criptográfica del conjunto se declara con un hash SHA3-256 (`d511865ea111d3bb4261e78efc2d2559a9435ab00c26e5e4fe1fe128ae3fa3ad`).

## Capacidades

- Generación de texto en inglés, chino y persa (según la model card).
- Razonamiento de largo alcance gracias a la ventana de 1 M tokens del modelo base.
- Procesamiento de contexto extenso (documentos, repositorios de código, conversaciones multi-turno largas).
- Capacidades de código y matemáticas heredadas del modelo base Kimi-K3 (no se detallan benchmarks específicos en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales: no; la model card indica "Modalities: Text".
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentación técnica extensa: con 1 M de tokens de contexto, el modelo puede ingerir manuales completos, especificaciones o bases de código y responder preguntas sobre ellos sin fragmentación, algo útil en auditorías y revisiones de cumplimiento.
- Asistentes de código a gran escala: el modelo puede trabajar sobre repositorios enteros en una sola pasada de contexto, lo que facilita tareas de refactorización, revisión de PRs y generación de pruebas siempre que se disponga de la infraestructura multi-GPU necesaria.
- Investigación en razonamiento de largo alcance: la combinación de MoE disperso (104 B activos) y 1 M de contexto lo hace adecuado para experimentos de razonamiento multi-paso y cadenas de pensamiento largas en entornos de investigación con clústeres GPU.
- Evaluación de técnicas de cuantización extrema: este repositorio sirve como caso de estudio para medir el impacto de la cuantización W2-Lloyd ULTRA frente a BF16 y 4 bits en tareas de generación de texto, comparando fidelidad declarada (94,1 %) con calidad percibida.
- Procesamiento multilingüe en inglés, chino y persa: útil para pipelines de traducción, resumen o atención al cliente en esos tres idiomas, aunque la cobertura real de cada idioma no está cuantificada en la información disponible.
- Despliegue en infraestructuras con presupuesto de almacenamiento limitado: al ocupar 753,95 GB frente a 5,60 TB en BF16, permite servir un modelo de 2,8 T en clústeres con menos nodos de almacenamiento y menos ancho de banda de carga de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo declara métricas internas de compresión y fidelidad de pesos:

| Metrica | Valor |
|---|---|
| Huella en disco | 753,95 GB (702,17 GiB) |
| Reduccion vs. BF16 | 86,5 % (factor 7,43x) |
| Reduccion vs. FP8 | 73,1 % (factor 3,71x) |
| Reduccion vs. 4-bit (INT4/MXFP4) | 51,7 % (factor 2,07x) |
| Fidelidad de pesos (coseno) | 94,10 % |

No hay datos de MMLU, HumanEval, GSM8K ni de comparativas de calidad de generación frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, los pesos ocupan 753,95 GB en el formato cuantizado; en FP16 tras exportación serían aproximadamente 5,60 TB.
- GPU recomendadas: no disponible. Por el tamaño de los pesos, se requiere un clúster multi-GPU; no cabe en una GPU individual de consumo.
- Cabe en GPU de consumo: no. Ni siquiera en una RTX 4090 (24 GB) ni en una A100 (80 GB) de forma individual.
- Opciones de despliegue: el cargador público `veltn_loader.py` permite reconstruir shards en PyTorch FP16 y exportarlos a safetensors. El runtime VELTN-BioMind no está disponible públicamente. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Huella | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VELTN-K3-2.8T-W2Lloyd | 2,8 T total / 104 B activos | 1 M | 753,95 GB | Kimi K3 License | Publico en HF |
| moonshotai/Kimi-K3 (BF16) | 2,8 T total / 104 B activos | 1 M | 5,60 TB | Kimi K3 License | Base upstream |
| VELTN-K3.1-Pro-2.8T-W2Lloyd | 2,8 T total / 104 B activos | no disponible | ~760 GB | Kimi K3 License | Publico en HF |
| VELTN-Qwen3.8-2.4T-A95B-W2Lloyd | 2,4 T total / 95 B activos | no disponible | ~680 GB | no disponible | Publico en HF |

La comparativa se limita a las variantes de la propia familia VELTN y al modelo base, ya que no se dispone de datos de benchmarks que permitan comparar calidad frente a otros modelos frontera de tamaño similar.

## Limitaciones y advertencias

- La fidelidad de pesos del 94,1 % es una métrica de similitud coseno declarada por el autor; no equivale a una evaluación de calidad de generación y no se acompaña de benchmarks de tareas.
- El motor de cuantización W2-Lloyd ULTRA y el runtime VELTN-BioMind son propietarios y no están publicados: el núcleo de compresión y la inferencia de alto rendimiento están en acceso privado, lo que limita la reproducibilidad y el despliegue en producción.
- Los pesos se distribuyen en `.npz` con un cargador propio (`veltn_loader.py`), no en safetensors estándar; la exportación a safetensors requiere reconstruir shard a shard en FP16, lo que multiplica el espacio en disco necesario.
- La licencia es "other" (Kimi K3 License): las condiciones de uso comercial dependen del texto de `LICENSE` del repositorio y no se detallan en la información disponible.
- El campo de idiomas de Hugging Face figura como "no disponible"; los idiomas declarados (en, zh, fa) proceden de la model card y no están cuantificados.
- No hay información sobre sesgos, tasas de alucinación ni evaluaciones de seguridad.
- Riesgo de alucinación: no evaluado en la información disponible.
- El tamaño de 753,95 GB implica que el despliegue en producción exige infraestructura multi-GPU y no es viable en hardware de consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Veltn/VELTN-K3-2.8T-W2Lloyd
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3
- VELTN-GLM-5.3-753B-W2Lloyd: https://huggingface.co/Veltn/VELTN-GLM-5.3-753B-W2Lloyd
- VELTN-Qwen4-35B-A3B-W2Lloyd: https://huggingface.co/Veltn/VELTN-Qwen4-35B-A3B-W2Lloyd
- VELTN-Qwen3.5-397B-A17B-W2Lloyd: https://huggingface.co/Veltn/VELTN-Qwen3.5-397B-A17B-W2Lloyd
- VELTN-Qwen3.8-2.4T-A95B-W2Lloyd: https://huggingface.co/Veltn/VELTN-Qwen3.8-2.4T-A95B-W2Lloyd
- VELTN-K3.1-Pro-2.8T-W2Lloyd: https://huggingface.co/Veltn/VELTN-K3.1-Pro-2.8T-W2Lloyd
