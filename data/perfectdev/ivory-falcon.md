# perfectdev/ivory-falcon

## Resumen

Ivory-falcon es un modelo de lenguaje publicado en Hugging Face por el usuario perfectdev bajo licencia Apache 2.0. El repositorio contiene pesos en formato safetensors con un total de 31.273.088.876 parámetros (aproximadamente 31,3 mil millones), lo que sitúa al modelo en la categoría de modelos densos de gran tamaño, comparable en escala a familias como Gemma 2 27B o Qwen 2.5 32B. La etiqueta `gemma4` en el repositorio sugiere que el modelo deriva de la arquitectura o de los pesos de la familia Gemma, aunque no se dispone de documentación oficial que lo confirme.

El modelo se distribuye con acceso restringido (gated), lo que obliga a aceptar condiciones adicionales en Hugging Face antes de poder descargar los pesos. El tamaño del repositorio es de 62,6 GB, coherente con pesos en precisión bf16/fp16 para 31,3 mil millones de parámetros. No se ha publicado información sobre el pipeline de inferencia, los idiomas soportados, la longitud de contexto ni los datos de entrenamiento.

La relevancia de este modelo es limitada por la ausencia de documentación técnica, benchmarks y model card sustantiva. Se trata, a fecha de la información disponible, de un checkpoint sin validación pública, con cero descargas y cero likes, por lo que cualquier evaluación de sus capacidades debe considerarse provisional hasta que el autor publique detalles o la comunidad genere informes independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `gemma4` sugiere base de la familia Gemma) |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no aplica (no hay indicios de ser MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors; cuantizaciones GGUF/AWQ no publicadas en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo más allá de la etiqueta `gemma4` incluida en el repositorio, que apunta a una posible derivación de la familia Gemma de Google. El recuento de parámetros (31,3 B) es consistente con un transformer denso de escala media-grande, pero no se confirma si se trata de un modelo denso, un MoE o una variante híbrida.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento extendido. Toda esta información debe considerarse no disponible hasta que el autor publique una model card detallada.

## Capacidades

- Generación de texto: capacidad esperable por el tamaño del modelo, pero no verificada con benchmarks públicos.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas en el repositorio).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación experimental en investigación: el modelo puede utilizarse como checkpoint de referencia en estudios comparativos de modelos de ~30 B, siempre que se documente que carece de benchmarks públicos y que los resultados deben validarse de forma independiente.
- Fine-tuning supervisado sobre dominios verticales: con 31,3 B de parámetros y licencia Apache 2.0, es candidato a ajuste fino con LoRA o QLoRA para tareas específicas (clasificación, extracción de información, resumen), aunque la ausencia de model card obliga a validar previamente la calidad base.
- Generación de texto en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integración en productos comerciales sin las restricciones de uso de otras familias (por ejemplo, licencias con cláusulas de uso aceptable adicionales), siempre que se verifique el origen de los pesos.
- Despliegue en infraestructura propia con GPUs de 80 GB: los pesos en bf16 ocupan aproximadamente 62,6 GB, por lo que caben en una A100 80 GB o H100 80 GB para inferencia en precisión completa.
- Cuantización y despliegue en GPUs de consumo: al no publicarse cuantizaciones oficiales, el usuario puede generar versiones GGUF (Q4_K_M, Q5_K_M) con llama.cpp para ejecución en RTX 4090 (24 GB) o superiores, a costa de una pérdida de calidad no medida.
- Base para experimentos de alineación: útil en investigación sobre RLHF/DPO al partir de un checkpoint de tamaño medio-grande con licencia permisiva, aunque sin garantías sobre la calidad del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: ~62,6 GB solo para pesos, más overhead de KV cache y activaciones; se recomienda un mínimo de 80 GB.
- VRAM estimada con cuantización Q8: ~33 GB; requiere A100 80 GB, H100 80 GB o dos GPUs de 24 GB en paralelo.
- VRAM estimada con cuantización Q4_K_M: ~18-20 GB; cabe en una RTX 4090 (24 GB) o RTX 3090 (24 GB).
- GPUs recomendadas: A100 80 GB, H100 80 GB, H200 para precisión completa; RTX 4090/3090 para cuantizaciones de 4-5 bits.
- Despliegue: vLLM o TGI para serving en fp16/bf16; llama.cpp u Ollama para cuantizaciones GGUF; no se dispone de integración oficial publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| perfectdev/ivory-falcon | ~31,3 B | no disponible | Apache 2.0 | Gated en HF, sin benchmarks |
| Gemma 2 27B (Google) | 27 B | 8K | Gemma license | Público, benchmarks publicados |
| Qwen 2.5 32B (Alibaba) | 32,5 B | 128K | Apache 2.0 (variantes) | Público, benchmarks publicados |
| Mistral Small 24B | 24 B | 32K | Apache 2.0 | Público, benchmarks publicados |

La comparativa se limita a parámetros y licencia, ya que no existen datos de rendimiento publicados para ivory-falcon. Frente a las alternativas citadas, la principal desventaja es la ausencia de documentación, benchmarks y comunidad; la ventaja potencial es la licencia Apache 2.0 combinada con un tamaño que permite despliegue en una sola GPU de 80 GB.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, idiomas, contexto ni alineación, lo que impide evaluar sesgos y riesgos.
- Riesgo elevado de alucinación no cuantificado: sin benchmarks ni evaluaciones independientes, no hay evidencia de fiabilidad en tareas de razonamiento o factualidad.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; el proceso de aprobación puede ser manual y no garantizado.
- Origen de los pesos no verificado: la etiqueta `gemma4` sugiere derivación de la familia Gemma, pero no se confirma ni se detalla si se respetan las condiciones de la licencia original de Gemma en caso de ser un modelo derivado.
- Sin cuantizaciones oficiales: el usuario debe generarlas por su cuenta, con el consiguiente riesgo de degradación de calidad no medida.
- Cero adopción comunitaria (0 descargas, 0 likes): no existen informes de terceros, issues ni discusiones que permitan anticipar problemas de uso.
- No apto para producción sin validación previa: cualquier despliegue comercial debería ir precedido de una evaluación propia en el dominio objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/perfectdev/ivory-falcon
