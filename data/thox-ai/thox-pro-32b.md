# Thox-ai/thox-pro-32b

## Resumen

thox-pro-32b es una configuración y distribución del modelo Qwen3-32B de Alibaba Cloud, publicada por Thox-ai bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero ni de un fine-tuning: el autor declara explícitamente que no ha entrenado los pesos, sino que su trabajo consiste en la configuración de despliegue, una capa de clustering (MeshStack) y la documentación. Los pesos de la distribución Ollama son, según la model card, byte-idénticos a los de la distribución oficial de Qwen3-32B.

El modelo se orienta a trabajo profesional local en un único dispositivo: análisis de documentos complejos, flujos de trabajo multi-paso y síntesis entre dominios, con toda la inferencia ejecutándose en local. Hereda por tanto las capacidades del Qwen3-32B base, un transformer denso de 32 000 millones de parámetros con ventana de contexto de 128 000 tokens y modo de razonamiento.

Su relevancia actual es limitada desde el punto de vista técnico, ya que no aporta pesos nuevos ni mejoras medibles sobre el modelo base. Resulta útil únicamente como empaquetado listo para Ollama en cuantización Q4_K_M (unos 20 GB) para entornos aislados, y como ejemplo de distribución que conviene evaluar con cautela: la propia model card corrige afirmaciones previas sobre precisión completa, certificaciones de cumplimiento y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-32B) |
| Parametros totales | 32B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128 000 tokens (num_ctx configurado en Ollama; la etiqueta latest muestra 40K como artefacto de visualización) |
| Tipos de cuantizacion | Q4_K_M (GGUF) en la build servida; otras cuantizaciones no disponibles en esta distribución |
| Idiomas soportados | en (declarado); el modelo base Qwen3 soporta multilingüismo, pero esta ficha solo declara inglés |
| Licencia | Apache 2.0 (pesos, sujetos a los términos upstream de Qwen3-32B) |
| Formato de pesos | GGUF (build Ollama); el repositorio de Hugging Face solo contiene la model card y una imagen, sin pesos |
| Tamano de la build | 20 GB (listado de Ollama) |
| Fecha de corte de conocimiento | 2024 (según la model card original) |
| Despliegue | Ollama en local; orquestación distribuida vía MeshStack (producto separado) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-32B original: un transformer denso de 32 000 millones de parámetros con atención estándar y ventana de contexto de 128 000 tokens. Thox-ai no aporta detalles adicionales sobre capas, cabezas de atención ni configuración interna, y no publica información sobre el dataset de entrenamiento, el número de tokens vistos ni las etapas de alineación (RLHF, DPO u otras) más allá de lo que declare el modelo base.

La contribución declarada de Thox-ai se limita a tres elementos: la configuración de runtime para Ollama (con num_ctx fijado en 128 000), una capa de clustering denominada MeshStack orientada a distribuir modelos y compartir recursos entre dispositivos, y la documentación. No hay innovaciones técnicas propias en el modelo: no se describe decodificación especulativa, atención lineal ni modos de razonamiento adicionales a los del Qwen3-32B. La model card incluye una nota de corrección que retira afirmaciones anteriores sobre precisión FP16/BF16, certificaciones (HIPAA, SOC 2, FERPA, FISMA, ITAR) y cifras de ahorro, y aclara que no se reclama ninguna métrica de rendimiento para esta release.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del Qwen3-32B base, incluyendo modo de razonamiento con etiquetas think.
- Análisis de documentos largos gracias a la ventana de 128 000 tokens configurada en el runtime.
- Síntesis de información entre dominios y flujos de trabajo profesionales secuenciales.
- Soporte de tool calling y function calling en la medida en que lo ofrece el modelo base Qwen3 (no documentado de forma específica en esta distribución).
- Capacidades multilingües del modelo base, aunque esta ficha solo declara inglés como idioma soportado.
- Inferencia completamente local, sin dependencia de servicios en la nube.
- Integración con Ollama mediante `ollama run Thox-ai/thox-pro-32b`.
- Orquestación entre dispositivos mediante MeshStack, disponible como producto separado y no incluida en esta descarga.

## Casos de uso

- Análisis de documentación legal o contractual en redes aisladas: el modelo procesa expedientes de hasta 128 000 tokens en local, sin que los documentos salgan del dispositivo, lo que encaja en entornos con requisitos estrictos de confidencialidad.
- Revisión de literatura científica y síntesis entre disciplinas: con 32B de parámetros y contexto largo puede resumir varios artículos y cruzar hallazgos, siempre con revisión humana dado el riesgo de alucinación.
- Asistencia a flujos de trabajo profesionales multi-paso: borradores de informes, extracción de datos de documentos extensos y generación de resúmenes ejecutivos en una estación de trabajo con una GPU de 24 GB o más.
- Procesamiento de documentación financiera o clínica bajo supervisión cualificada: la model card lo contempla para trabajo documental en industrias reguladas, con la advertencia de que el operador asume sus propias obligaciones de cumplimiento.
- Prototipado de agentes locales: al heredar el soporte de tool calling de Qwen3, puede integrarse en pipelines de agentes que ejecuten herramientas en la propia máquina sin llamadas externas.
- Evaluación de IA local en organizaciones reguladas: sirve como banco de pruebas para medir si un modelo de 32B cuantizado a Q4_K_M cubre las necesidades documentales antes de invertir en infraestructura mayor.
- Despliegue en estaciones de trabajo sin conectividad: la build GGUF de 20 GB se ejecuta con Ollama en portátiles o sobremesas de gama alta, útil en field work o entornos air-gapped.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ninguna cifra de benchmark, throughput, latencia, concurrencia, uptime ni ahorro de costes para esta release, y que la evaluación independiente por parte de THOX está pendiente.

## Requisitos de hardware

- VRAM estimada: la build Q4_K_M ocupa 20 GB, por lo que se recomienda un mínimo de 22-24 GB de VRAM para cargar el modelo completo con contexto reducido; con los 128 000 tokens de contexto configurados, la caché KV eleva el requisito muy por encima y exige GPUs de 40-80 GB o descarga parcial a RAM.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para contexto moderado.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 con cuantización Q4_K_M y contexto recortado; en GPUs de 16 GB o menos requiere offload a RAM del sistema y la latencia se degrada de forma notable.
- Opciones de despliegue: Ollama es la vía oficial (`ollama pull Thox-ai/thox-pro-32b`); al ser GGUF, también puede servirse con llama.cpp. vLLM y TGI no están documentados para esta distribución, aunque podrían usarse con los pesos originales de Qwen3-32B en safetensors.
- Latencia y throughput: no disponible; no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion servida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thox-pro-32b | 32B | 128K | Q4_K_M (GGUF) | Apache 2.0 | Ollama; HF solo con model card |
| Qwen/Qwen3-32B | 32B | 128K | safetensors (FP16/BF16) y GGUF | Apache 2.0 | Hugging Face, Ollama |
| Mistral Small 3 (24B) | 24B | 32K-128K según version | GGUF y safetensors | Apache 2.0 | Hugging Face, Ollama |
| Gemma 3 27B | 27B | 128K | GGUF y safetensors | Gemma license | Hugging Face, Ollama |

Frente a Qwen3-32B, la única diferencia es el empaquetado y la configuración de Ollama; los pesos son los mismos. Mistral Small 3 y Gemma 3 27B ofrecen tamaños comparables con licencias distintas (Gemma no es Apache 2.0) y están disponibles directamente con pesos en Hugging Face, a diferencia de esta distribución.

## Limitaciones y advertencias

- No es un modelo entrenado ni ajustado: los pesos son idénticos a Qwen3-32B, por lo que no cabe esperar mejoras de calidad respecto al original.
- La model card corrige afirmaciones previas: la build no es FP16/BF16 sino Q4_K_M, no hay certificaciones de cumplimiento (HIPAA, SOC 2, FERPA, FISMA, ITAR) y la licencia no es MIT sino Apache 2.0.
- El repositorio de Hugging Face no contiene pesos: solo la model card y una imagen. Los pesos deben obtenerse desde Ollama.
- Riesgo de alucinación inherente al modelo base, especialmente en tareas documentales con contexto muy largo y en modo de razonamiento.
- Solo se declara inglés como idioma soportado en esta ficha, aunque el modelo base sea multilingüe.
- No hay benchmarks ni evaluación independiente publicada; cualquier decisión de producción debe basarse en una evaluación propia.
- La ventana de 128 000 tokens configurada en Ollama no es viable en GPUs de consumo sin offload, lo que afecta a latencia y memoria.
- El uso comercial está permitido por Apache 2.0, pero los pesos siguen sujetos a los términos upstream de Qwen3-32B, que el operador debe verificar.
- La capa MeshStack y las capacidades de clustering no están incluidas en esta descarga; son un producto separado.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin historial de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/thox-pro-32b
- Build en Ollama: https://ollama.com/Thox-ai/thox-pro-32b
- Modelo base Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Sitio del autor: https://thox.ai
