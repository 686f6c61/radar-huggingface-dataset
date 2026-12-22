# NomadTechLab/Qwen4-35B-A3B-TH-Uncensored-GGUF

## Resumen

NomadTechLab/Qwen4-35B-A3B-TH-Uncensored-GGUF es una cuantización en formato GGUF de un modelo de la familia Qwen4, publicada por el usuario NomadTechLab. Por la nomenclatura del identificador (35B-A3B) se trata presumiblemente de un modelo de arquitectura MoE (mixture of experts) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, aunque la model card no aporta ninguna confirmación explícita de estos datos. El sufijo "Uncensored" indica que se ha realizado algún tipo de ajuste o fine-tuning para reducir los rechazos del modelo base, y "TH" es una abreviatura no documentada en la información disponible.

El modelo se distribuye exclusivamente en formato GGUF con cuantización asistida por imatrix, lo que lo orienta a inferencia local con llama.cpp, Ollama u otros motores compatibles con GGUF. El repositorio ocupa 37,0 GB y los metadatos del Hub reportan 55.518.065.792 parámetros en los pesos completos, un dato que no coincide con la nomenclatura "35B" del nombre y que no se puede reconciliar con la información proporcionada.

La relevancia de esta ficha es limitada: el modelo tiene 0 descargas y 0 likes, la model card pública no contiene más que la línea de licencia y no se han publicado benchmarks, datos de entrenamiento ni especificaciones de contexto. Toda evaluación debe considerarse provisional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la nomenclatura "A3B" sugiere MoE, sin confirmar) |
| Parametros totales | 55.518.065.792 segun metadatos del Hub (nombre del repo indica 35B; discrepancia sin resolver) |
| Parametros activos | No disponible (presumiblemente ~3B por el sufijo A3B, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix; niveles concretos no disponibles |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card. El identificador del repositorio sigue el patrón habitual de Qwen para modelos MoE ("35B-A3B" indicaría 35B totales y 3B activos), pero no hay documentación que lo confirme. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste posterior.

El único dato técnico verificable es el uso de cuantización GGUF con imatrix (matriz de importancia), técnica que reduce la pérdida de calidad al cuantizar pesos de forma no uniforme. El sufijo "Uncensored" sugiere un proceso de fine-tuning para eliminar rechazos, pero el autor no describe la metodología, el dataset utilizado ni el impacto sobre las capacidades del modelo base.

## Capacidades

- Generación de texto conversacional: el tag "conversational" indica que el modelo está orientado a diálogo.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse mediante APIs compatibles con el formato de Hugging Face.
- Razonamiento, código, matemáticas y capacidades multilingües: no hay información disponible que las confirme o descarte.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Inferencia local en estación de trabajo: el formato GGUF permite ejecutar el modelo con llama.cpp u Ollama en equipos con GPU de consumo o incluso solo CPU, aunque el tamaño de 37 GB exige cuantizaciones agresivas para caber en VRAM limitada.
- Despliegue en servidor con vLLM o TGI mediante conversión previa: el repositorio es compatible con endpoints, por lo que puede integrarse en una API interna, siempre que se valide primero la calidad del modelo.
- Prototipado de asistentes conversacionales sin restricciones de contenido: el ajuste "Uncensored" lo hace adecuado para entornos de investigación donde se necesita estudiar el comportamiento del modelo sin filtros de rechazo, con las advertencias de seguridad correspondientes.
- Evaluación comparativa de cuantizaciones: al estar distribuido en GGUF con imatrix, sirve para medir la degradación de calidad frente al modelo base en tareas de generación y razonamiento.
- Experimentación académica con modelos MoE: si se confirma la arquitectura MoE, permite estudiar el comportamiento de expertos activos en un entorno local.
- Base para fine-tuning posterior: la licencia Apache 2.0 permite derivados comerciales, aunque la falta de documentación sobre el modelo base limita la trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 37,0 GB, por lo que la cuantización publicada requiere al menos ~40 GB de VRAM para cargarse completa en GPU. Con cuantizaciones más agresivas (Q4_K_M o inferiores) el requisito podría bajar a 20-25 GB, aunque no se especifican los niveles incluidos.
- GPU recomendadas: A100 80 GB, H100 80 GB o dos RTX 4090 (48 GB combinados) para la versión publicada sin cuantizar más.
- GPU de consumo: una RTX 4090 de 24 GB no puede cargar la versión de 37 GB completa; sería necesario usar cuantizaciones más pequeñas o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros motores GGUF; vLLM y TGI requerirían conversión previa a safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NomadTechLab/Qwen4-35B-A3B-TH-Uncensored-GGUF | 55,5B (metadatos) / 35B (nombre) | No disponible | Apache 2.0 | GGUF | 0 descargas, sin benchmarks |
| Qwen3-30B-A3B (referencia de la familia Qwen MoE) | 30,5B totales / 3,3B activos | 32K-128K segun variante | Apache 2.0 | safetensors, GGUF | Modelo oficial con documentación completa |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | safetensors, GGUF | Referencia MoE open source |
| DeepSeek-V2-Lite | 15,7B totales / 2,4B activos | 32K | MIT | safetensors | MoE más pequeño |

La comparación es aproximada: no hay datos de rendimiento del modelo de NomadTechLab que permitan situarlo frente a estas alternativas.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card no describe arquitectura, entrenamiento, contexto ni idiomas, lo que impide evaluar su idoneidad para producción.
- Discrepancia en el número de parámetros: los metadatos del Hub (55,5B) no coinciden con el nombre del repositorio (35B); es necesario verificar el modelo real antes de usarlo.
- Riesgo de alucinación: no hay evaluación publicada; los modelos "Uncensored" suelen presentar mayor tendencia a generar contenido no verificado al eliminar mecanismos de rechazo.
- Sesgos desconocidos: el proceso de "uncensoring" puede amplificar sesgos del modelo base y eliminar salvaguardas de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el autor no documenta la procedencia del modelo base ni posibles restricciones heredadas.
- Sin soporte comunitario: 0 descargas y 0 likes indican que el repositorio no ha sido validado por terceros.
- Fecha de creación futura (2026-12-22): dato anómalo en los metadatos que conviene verificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NomadTechLab/Qwen4-35B-A3B-TH-Uncensored-GGUF
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
