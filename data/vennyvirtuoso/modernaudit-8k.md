# vennyvirtuoso/modernaudit-8k

## Resumen

modernaudit-8k es un modelo de clasificación de texto derivado de answerdotai/ModernBERT-base, afinado por el usuario vennyvirtuoso para la detección de vulnerabilidades en contratos inteligentes y código fuente. Se presenta como un auditor de seguridad de contexto largo capaz de identificar patrones como reentrancy, bypass de control de acceso, inyección SQL, desbordamientos aritméticos e inyección de comandos en Solidity, Rust, Python y TypeScript. El modelo resuelve el problema del triaje estático de seguridad en pipelines CI/CD, donde se requiere alta velocidad y ventanas de contexto amplias para analizar contratos completos sin truncar funciones auxiliares.

Arquitecturalmente es un transformer encoder bidireccional ModernBERT con 149,6 millones de parámetros y una longitud de contexto nativa de 8192 tokens, configurado como clasificador de secuencias de seis clases. Su relevancia actual radica en la combinación de latencia baja (el autor reporta 62,75 ms por archivo en inferencia individual y 1178,9 archivos por segundo en lote sobre GPU) con una licencia Apache 2.0 permisiva para uso comercial. No obstante, las métricas de evaluación declaradas por el autor (100% de accuracy y Macro-F1 de 1.0000 en el split de test) deben interpretarse con cautela, ya que no se acompañan de detalles sobre la composición del dataset ni de validación independiente.

El modelo se publica con cero descargas y cero likes en el momento de la ficha, lo que sugiere que es un artefacto reciente o de baja difusión. La información disponible proviene exclusivamente de la model card del autor y de los metadatos del Hub, sin papers, blogs ni evaluaciones de terceros que permitan contrastar las cifras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder bidireccional con FlashAttention-2) |
| Parámetros totales | 149.609.478 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantización | no disponible (el autor menciona bfloat16/fp16 en entrenamiento; no se listan cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, un encoder transformer bidireccional que incorpora atención con FlashAttention-2, rotary positional embeddings y una ventana de contexto nativa de 8192 tokens. Sobre esta base se añade una cabeza de clasificación de secuencias con seis clases, correspondientes a categorías de vulnerabilidad (el autor cita reentrancy, bypass de control de acceso, inyección SQL, desbordamiento aritmético e inyección de comandos, aunque no detalla la sexta clase ni el mapeo exacto de etiquetas). El checkpoint se distribuye en safetensors con un tamaño de repositorio de 0,6 GB.

El autor indica que el ajuste fino se realizó sobre el dataset ModernAudit, descrito como un corpus de 10 000 contratos y servicios con anotaciones de seguridad multi-lenguaje, empleando precisión mixta (bfloat16/fp16). No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, la proporción de cada lenguaje ni si se aplicaron técnicas de RLHF o DPO (poco habituales en un clasificador). Tampoco se documenta la estrategia de partición train/test más allá de la afirmación de que la evaluación se hizo sobre splits "group-disjoint" no vistos, lo que en principio mitiga la fuga de datos pero no permite verificar la independencia real de las muestras.

## Capacidades

- Clasificación de vulnerabilidades en código: asigna una de seis etiquetas de seguridad a fragmentos de código o contratos completos.
- Cobertura multi-lenguaje declarada: Solidity, Rust, Python y TypeScript.
- Detección de patrones concretos: reentrancy, bypass de control de acceso, inyección SQL, desbordamiento aritmético e inyección de comandos.
- Contexto largo: procesa hasta 8192 tokens, suficiente para contratos completos con funciones auxiliares incluidas.
- Inferencia de alta velocidad: el autor reporta 62,75 ms por archivo en modo individual y 1178,9 archivos por segundo en lote sobre GPU.
- Integración con el ecosistema Hugging Face: compatible con transformers, sentence-transformers, peft y pipelines estándar de clasificación de texto.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente; es un clasificador discriminativo, no un modelo generativo.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de seguridad en CI/CD: integrado como paso previo al despliegue, el modelo clasifica cada contrato o archivo de código en busca de patrones de vulnerabilidad antes de fusionar una pull request, aprovechando su throughput de más de 1000 archivos por segundo en lote para no ralentizar el pipeline.
- Auditoría de contratos DeFi en Solidity: con 8192 tokens de contexto, puede analizar un contrato completo incluyendo funciones auxiliares y librerías internas, detectando reentrancy y llamadas externas inseguras sin truncar el código circundante.
- Revisión de servicios backend en Python y TypeScript: el modelo clasifica fragmentos de código en busca de inyección SQL y de comandos, adecuado para un escaneo SAST ligero en microservicios donde no se quiere desplegar un analizador pesado.
- Filtrado previo en plataformas de bug bounty: prioriza los envíos de investigadores clasificando automáticamente los reportes que contienen código vulnerable, reduciendo el tiempo de triaje manual.
- Monitorización de repositorios en producción: desplegado con ONNX Runtime o TensorRT, permite escanear repositorios completos a escala con latencia inferior a 3 ms por archivo según las recomendaciones del autor, útil para auditorías continuas.
- Educación y formación en seguridad: sirve como herramienta de apoyo para etiquetar ejemplos de código vulnerable en materiales docentes o entornos de práctica, gracias a su licencia permisiva y a su integración sencilla con transformers.
- Pre-screening en herramientas de análisis estático comerciales: actúa como primera capa de clasificación que descarta falsos positivos antes de pasar el código a analizadores más costosos.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en la model card, sin validación independiente:

| Métrica | Valor declarado |
|---|---|
| Accuracy en test held-out (fine-tuned) | 100,00% |
| Accuracy baseline zero-shot | 18,10% |
| Ganancia absoluta de accuracy | +81,90% |
| Macro-F1 en test held-out (fine-tuned) | 1,0000 |
| Macro-F1 baseline zero-shot | 0,0728 |
| Ganancia absoluta de Macro-F1 | +0,9272 |
| Longitud de contexto nativa | 8192 tokens |
| Throughput en lote (GPU) | 1178,9 archivos/segundo |
| Latencia por archivo | 62,75 ms |
| Parámetros | 149M |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es esperable al tratarse de un clasificador y no de un modelo generativo. Las cifras de 100% de accuracy y Macro-F1 perfecto deben tratarse con escepticismo: son compatibles con un dataset de test pequeño, con clases muy separables o con una fuga de datos no documentada, y no se acompañan de intervalos de confianza ni de tamaño de muestra.

## Requisitos de hardware

- VRAM estimada para inferencia: con 149M de parámetros, en bfloat16 ocupa aproximadamente 0,3 GB de pesos; en fp32, unos 0,6 GB. La VRAM total necesaria es inferior a 1 GB en cualquier configuración razonable.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 4090, RTX 3090, RTX 4080 o incluso una RTX 3060 de 12 GB pueden ejecutar el modelo con holgura. Para despliegues de alto throughput, el autor sugiere TensorRT o Triton Inference Server sobre A100 o H100, aunque el modelo es demasiado pequeño para aprovechar su capacidad de cómputo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; también puede ejecutarse en CPU con latencias mayores.
- Opciones de despliegue: transformers con pipeline de clasificación de texto, ONNX Runtime, TensorRT, Triton Inference Server, y potencialmente llama.cpp u Ollama si se convierte a GGUF (no se distribuye en ese formato de forma oficial).
- Latencia y throughput: el autor reporta 62,75 ms por archivo en inferencia individual y 1178,9 archivos por segundo en lote sobre GPU, y sugiere latencias inferiores a 3 ms por archivo con ONNX Runtime o TensorRT. No se especifica el hardware exacto utilizado para estas mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernaudit-8k | 149M | 8192 | Clasificación de vulnerabilidades | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | 149M | 8192 | Modelo base (encoder) | Apache 2.0 | Hugging Face |
| CodeBERT (microsoft) | 125M | 512 | Comprensión de código | MIT | Hugging Face |
| GraphCodeBERT | 125M | 512 | Comprensión de código | MIT | Hugging Face |

La comparación directa con CodeBERT y GraphCodeBERT es limitada porque estos son modelos base sin fine-tuning específico para clasificación de vulnerabilidades; requerirían un ajuste propio para la misma tarea. ModernBERT-base es el punto de partida del modelo y sirve como referencia del baseline zero-shot. No se dispone de comparativas con clasificadores de seguridad especializados publicados (por ejemplo, modelos entrenados sobre Big-Vul o SmartBugs) en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento fiable.

## Limitaciones y advertencias

- Las métricas de 100% de accuracy y Macro-F1 de 1,0000 no están verificadas de forma independiente y son sospechosamente altas para una tarea de clasificación de vulnerabilidades, históricamente difícil. Podrían reflejar un dataset de test demasiado sencillo, un solapamiento no detectado o un problema de etiquetado.
- No se documenta la composición del dataset ModernAudit, el número de muestras por clase ni el tamaño del split de test, lo que impide evaluar la robustez de las cifras.
- El modelo es un clasificador de seis clases: no localiza líneas vulnerables ni genera explicaciones, solo asigna una etiqueta al fragmento completo. Un contrato con múltiples vulnerabilidades puede recibir una única etiqueta.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y falsos negativos; el autor no reporta matrices de confusión ni métricas por clase.
- Idiomas soportados no disponibles: aunque el código fuente es en lenguajes de programación, los comentarios y cadenas podrían estar en cualquier idioma y no se especifica su tratamiento.
- Sesgos conocidos: no documentados. Al entrenarse sobre un corpus concreto de contratos y servicios, puede tener sesgos hacia los patrones presentes en ese dataset y fallar en estilos de código o frameworks no representados.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías sobre la idoneidad del modelo para auditorías de seguridad reales.
- El modelo tiene cero descargas y cero likes, sin validación de la comunidad; no debe usarse como única capa de auditoría de seguridad en producción.
- La fecha de creación indicada en el Hub (2026-12-13) es futura respecto a la fecha habitual de consulta, lo que puede indicar un error de metadatos o una publicación programada; conviene verificar la integridad del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vennyvirtuoso/modernaudit-8k
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset declarado: https://huggingface.co/datasets/ModernAudit (referenciado en la model card; no verificado)
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Documentación de pipelines de transformers: https://huggingface.co/docs/transformers/main_classes/pipelines
- ONNX Runtime: https://github.com/microsoft/onnxruntime
- TensorRT: https://developer.nvidia.com/tensorrt
- Triton Inference Server: https://github.com/triton-inference-server/server
