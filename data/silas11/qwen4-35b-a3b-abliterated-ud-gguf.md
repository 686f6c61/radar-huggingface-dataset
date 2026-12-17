# Silas11/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

`Silas11/Qwen4-35B-A3B-abliterated-UD-GGUF` es una cuantización GGUF de la familia Qwen4-35B-A3B en su variante "abliterated" (sin censura), publicada por el usuario Silas11 y derivada del repositorio base `unsloth/Qwen4-35B-A3B-GGUF`. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, pensado para ejecutarse en llama.cpp con cuantizaciones dinámicas (UD, "Unsloth Dynamic").

El modelo está orientado a casos de uso de red-teaming, generación sin restricciones de contenido y despliegue local, y soporta entrada de imagen y texto (pipeline `image-text-to-text`). Su licencia Apache-2.0 facilita el uso comercial, aunque la naturaleza "abliterated" implica que se han eliminado o atenuado los mecanismos de rechazo del modelo original, lo que afecta a su comportamiento en producción.

La relevancia actual radica en que combina una arquitectura MoE eficiente (3B activos) con cuantizaciones GGUF de alta compresión, lo que permite ejecutar un modelo de 35B en hardware de consumo con calidad razonable, y en que la variante abliterated cubre una demanda específica de la comunidad de investigación en seguridad y red-teaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; etiqueta `moe` / `mixture-of-experts` |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | A3B, aproximadamente 3B activos por token |
| Longitud de contexto | No disponible (etiqueta `long-context`, sin cifra concreta) |
| Tipos de cuantizacion | GGUF dinámico (UD, "Unsloth Dynamic"); 9 niveles ("tiers") de cuantización |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, `llama-cpp`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 35B parámetros totales y unos 3B activos por token, lo que reduce el coste computacional de inferencia frente a un transformer denso de tamaño equivalente. La model card menciona explícitamente las etiquetas `moe`, `mixture-of-experts`, `long-context`, `reasoning` y `image-text-to-text`, lo que indica soporte multimodal (imagen y texto) y capacidad de razonamiento extendido. También se menciona `tensor-transplant` y `lora`, lo que sugiere que la variante abliterated se obtuvo mediante técnicas de edición de pesos y adaptadores LoRA para eliminar o atenuar los mecanismos de rechazo del modelo base.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original. La model card tampoco detalla innovaciones técnicas concretas como decodificación especulativa o atención lineal. La cuantización UD (Unsloth Dynamic) es la innovación destacada en esta publicación, ya que asigna bits de forma adaptativa por capa y tensor para preservar la calidad en compresiones agresivas.

## Capacidades

- Generación de texto y razonamiento multi-paso (etiqueta `reasoning`).
- Procesamiento de imagen y texto (`image-text-to-text`), con soporte de entrada multimodal.
- Capacidad de contexto largo (etiqueta `long-context`; longitud exacta no disponible).
- Generación de código y matemáticas (capacidad esperada en la familia Qwen, aunque no se detalla en la model card).
- Comportamiento "uncensored" / abliterated: menor tendencia a rechazar peticiones, orientado a red-teaming.
- Multilingüe limitado a inglés y chino.
- Compatible con inferencia en llama.cpp (formato GGUF).
- No se menciona soporte explícito de tool calling ni de function calling en la información disponible.
- No se menciona soporte de agentes ni de modo "thinking" con etiquetas think en la información disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo, al estar abliterated, permite generar respuestas que el modelo original rechazaría, lo que resulta útil para probar filtros, clasificadores de contenido y sistemas de moderación en entornos controlados.
- Investigación en alineación y seguridad de IA: sirve como caso de estudio para analizar cómo la edición de pesos (tensor-transplant + LoRA) afecta al comportamiento del modelo y a sus sesgos.
- Despliegue local en hardware de consumo: al ser GGUF con cuantizaciones dinámicas y solo 3B activos, puede ejecutarse en GPU consumer (por ejemplo, RTX 3090/4090) o incluso en CPU con llama.cpp, lo que facilita experimentación sin infraestructura de datacenter.
- Generación de texto creativo sin restricciones: útil para escritura de ficción, guiones o contenido que requiera menor censura editorial, siempre que se cumplan las políticas legales aplicables.
- Procesamiento multimodal de documentos: al soportar imagen-texto, puede usarse para extraer información de capturas, diagramas o documentos escaneados en inglés y chino.
- Experimentación con cuantizaciones: los 9 niveles UD permiten comparar calidad frente a tamaño de archivo, útil para investigadores que estudian el impacto de la cuantización en modelos MoE.
- Prototipado de asistentes en inglés y chino: para aplicaciones bilingües que no requieran las salvaguardas del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El tamaño del repositorio es de 272,4 GB, lo que refleja el conjunto de 9 niveles de cuantización; cada nivel individual tendrá un tamaño mucho menor (no especificado).
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de parámetros activos (3B) y el formato GGUF, es plausible su ejecución en GPU consumer, pero no se confirma en la model card.
- Cabe en GPU consumer: no confirmado explícitamente; la naturaleza GGUF y MoE con 3B activos lo hace viable en GPUs de gama alta consumer, pero sin cifras oficiales.
- Opciones de despliegue: llama.cpp (etiqueta `llama-cpp`), y por extensión cualquier runtime compatible con GGUF (Ollama, LM Studio, etc., aunque no se mencionan explícitamente).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Silas11/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / ~3B activos (MoE) | No disponible (etiqueta long-context) | Apache-2.0 | Hugging Face (GGUF) | Variante abliterated, multimodal imagen-texto |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos (MoE) | No disponible | Apache-2.0 (según base) | Hugging Face (GGUF) | Modelo base cuantizado, con salvaguardas |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / ~3B activos (MoE) | No disponible | Apache-2.0 | Hugging Face (GGUF) | Repositorio referenciado en la model card; variante abliterated alternativa |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La variante abliterated elimina o atenúa los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, sesgado o ilegal; no es adecuada para producción sin filtros adicionales.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que lo evalúen.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- La longitud de contexto exacta no está especificada, aunque se etiqueta como `long-context`.
- Aunque la licencia es Apache-2.0, el uso comercial de una variante abliterated puede conllevar riesgos legales y reputacionales según la jurisdicción y el caso de uso.
- El recuento de parámetros no está verificado (la propia información de Hugging Face lo advierte), por lo que el tamaño real de pesos y los requisitos de VRAM deben confirmarse antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Silas11/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio referenciado en la model card: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
