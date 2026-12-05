# orcarouter/GLM-5.3-Flash-Uncensored-MLX

## Resumen

GLM-5.3-Flash-Uncensored-MLX es una versión "abliterated" (sin censura) y cuantizada a 4 bits para Apple Silicon del modelo zai-org/GLM-5.3-Flash, publicada por el usuario orcarouter. Se distribuye en formato MLX, la librería de Apple para ejecutar modelos de aprendizaje automático de forma nativa en chips M-series, lo que la orienta a inferencia local en Mac. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de visión y lenguaje, function calling y razonamiento, según las etiquetas del repositorio.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de gran escala (341.119.860.542 parámetros totales según los safetensors) adaptado a hardware de consumo de Apple; por otro, su carácter "uncensored" y su orientación declarada a red teaming lo convierten en una herramienta de investigación en seguridad y evaluación de riesgos, no en un modelo para despliegues de producción convencionales. El repositorio está restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.

La información pública disponible es limitada: no se han publicado detalles sobre la composición del dataset de entrenamiento, el proceso de abliteración ni resultados de benchmarks. Los datos de arquitectura, contexto y cuantización que se recogen a continuación proceden de las etiquetas y metadatos del repositorio, y se indica explícitamente "no disponible" cuando no hay información verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), vision-language, con multi-token prediction (etiqueta "mtp") |
| Parametros totales | 341.119.860.542 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); no se documentan otras variantes |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (librería mlx); no se distribuye GGUF |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer de mezcla de expertos (MoE) con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text), según los metadatos del repositorio. Las etiquetas indican también soporte de "mtp" (multi-token prediction), una técnica de decodificación que predice varios tokens por paso para aumentar el throughput, y de function calling y razonamiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras etapas de alineación.

Sobre la variante publicada por orcarouter: se trata de una versión "abliterated" (ablación de las direcciones de rechazo en el espacio de activaciones, técnica habitual para eliminar la censura de un modelo alineado) y cuantizada a 4 bits con la librería MLX de Apple. No se documenta el procedimiento exacto de abliteración, el número de capas afectadas ni el impacto medido sobre las capacidades del modelo base. El tamaño del repositorio (780,7 GB) es coherente con pesos de gran escala en precisión mixta, aunque la etiqueta indica cuantización de 4 bits; no se especifica la distribución exacta de bits por tensor.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Procesamiento de imagen y texto (image-text-to-text): entrada de imágenes junto con instrucciones textuales.
- Razonamiento y resolución de problemas de varios pasos (etiqueta "reasoning").
- Function calling / tool calling para integración en pipelines con herramientas externas.
- Capacidades de agente y razonamiento multi-paso, según las etiquetas del repositorio.
- Decodificación con multi-token prediction (MTP) para mejorar el throughput.
- Modo sin censura ("uncensored"): el modelo no aplica los rechazos típicos del modelo base, lo que lo hace adecuado para investigación en seguridad y red teaming.
- Ejecución local en Apple Silicon mediante MLX.

## Casos de uso

- Red teaming y evaluación de seguridad: el modelo, al carecer de los filtros de rechazo del base, permite generar respuestas que un modelo alineado bloquearía, lo que resulta útil para construir conjuntos de pruebas adversarias y medir la robustez de clasificadores y guardarraíles.
- Investigación sobre alineación y abliteración: comparar las respuestas del modelo base y de esta variante sobre el mismo conjunto de prompts permite estudiar qué capacidades se degradan o se preservan tras la ablación.
- Prototipado local en Mac: desarrolladores con Apple Silicon pueden probar un modelo de gran escala cuantizado a 4 bits sin depender de la nube, útil para experimentos de razonamiento y visión en local.
- Análisis de documentos con imágenes: al aceptar entrada image-text-to-text, puede emplearse para extraer información de capturas, diagramas o documentos escaneados en flujos de investigación internos.
- Generación de código y automatización con herramientas: el soporte de function calling permite integrarlo en prototipos de agentes que invocan APIs o scripts, siempre en entornos controlados.
- Generación de datos sintéticos para entrenamiento: en investigación, puede producir corpus en inglés y chino para tareas de destilación o aumento de datos, con revisión humana posterior.
- Experimentos de throughput con MTP: evaluar en hardware Apple la ganancia de la predicción multi-token frente a la decodificación autoregresiva estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: con 341.119.860.542 parámetros y cuantización de 4 bits, el peso teórico ronda los 170 GB, a los que hay que sumar caché KV y overhead de ejecución; el repositorio ocupa 780,7 GB, por lo que se recomienda verificar el tamaño real de los shards antes de descargar.
- Hardware objetivo: Apple Silicon con memoria unificada. Un Mac Studio con 192 GB o superior es el escenario realista; los equipos con 64-128 GB probablemente no puedan cargar el modelo completo.
- GPU NVIDIA: no es el objetivo de esta variante (formato MLX); para CUDA habría que recurrir a otras cuantizaciones del modelo base, no disponibles en este repositorio.
- Cabe en GPU de consumo: no con la información disponible; el tamaño excede la memoria de una RTX 4090 (24 GB) por un amplio margen.
- Opciones de despliegue: MLX (librería mlx) y mlx-lm para inferencia local en macOS; no se distribuyen pesos GGUF para llama.cpp u Ollama, ni se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput: no disponibles; dependerán del chip M-series concreto y del ancho de banda de memoria unificado.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-MLX (esta ficha) | 341,1 B | no disponible | MIT | MLX safetensors 4 bits | Gated en Hugging Face |
| zai-org/GLM-5.3-Flash (base) | no disponible en la información | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables sobre modelos comparables de la misma categoría (MoE vision-language de gran escala en formato MLX) en la información proporcionada, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Modelo sin censura: la abliteración elimina los rechazos del modelo base, por lo que puede generar contenido dañino, ilegal o inexacto sin filtros; no debe exponerse a usuarios finales sin guardarraíles externos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como todo modelo generativo de gran escala, puede inventar hechos, citas o código.
- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Licencia MIT: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden estar sujetos a condiciones adicionales no reflejadas en la etiqueta; conviene revisar la licencia del modelo base antes de un despliegue comercial.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; la descarga de 780,7 GB exige almacenamiento y ancho de banda considerables.
- Formato específico: los pesos MLX no son portables a CUDA ni a otras herramientas de inferencia sin conversión, y no se documenta el proceso de conversión.
- Sin benchmarks: no hay datos publicados que permitan estimar la degradación de capacidades causada por la cuantización a 4 bits ni por la abliteración.
- Uso previsto: las etiquetas lo orientan a red teaming e investigación en seguridad; no está validado para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orcarouter/GLM-5.3-Flash-Uncensored-MLX
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- OrcaRouter (sitio principal): https://www.orcarouter.ai/
- Documentación de OrcaRouter: https://docs.orcarouter.ai/introduction
- Playground de OrcaRouter: https://www.orcarouter.ai/playground
