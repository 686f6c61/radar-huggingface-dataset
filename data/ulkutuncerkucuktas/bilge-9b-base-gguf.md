# UlkuTuncerKucuktas/Bilge-9B-base-GGUF

## Resumen

Bilge-9B-base-GGUF es la versión cuantizada en formato GGUF del modelo Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (Turquía) y convertida de forma no oficial por UlkuTuncerKucuktas. Se trata de un modelo de generación de texto de 9.031 millones de parámetros orientado a los idiomas turco e inglés, pensado como modelo base (no instruct) para tareas de continuación de texto, evaluación y ajuste posterior.

La relevancia de esta publicación radica en que ofrece el modelo en múltiples niveles de cuantización (desde BF16 hasta Q2_K), permitiendo ejecutarlo en GPUs de consumo con tan solo 6 GB de VRAM en configuraciones agresivas, algo imposible con los pesos originales en transformers (19,15 GB de memoria). El autor publica además métricas comparativas de rendimiento y velocidad medidas en una GPU H200, lo que facilita la selección de la cuantización adecuada según el presupuesto de memoria y la calidad requerida.

El modelo se distribuye bajo la licencia Bilge Community 1.0, una licencia propia del proyecto Bilge que no es equivalente a licencias permisivas estándar como Apache 2.0 o MIT, por lo que su uso comercial requiere revisar los términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de tipo decoder, inferido por el pipeline de text-generation; no se detalla en la información proporcionada) |
| Parametros totales | 9.031.693.312 (aproximadamente 9B) |
| Parametros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K (formato GGUF) |
| Idiomas soportados | turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (conversión del modelo base BILGEM-AI/Bilge-9B-base) |
| Tamano del repo | 55,2 GB |
| Modelo base | BILGEM-AI/Bilge-9B-base |
| Cuantizado por | UlkuTuncerKucuktas (no oficial) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la información proporcionada. Los metadatos indican que es un modelo de generación de texto con 9.031 millones de parámetros, derivado de Bilge-9B-base de TÜBİTAK BİLGEM, y que la variante publicada aquí es una cuantización GGUF del original, no un modelo entrenado desde cero.

Tampoco se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. El sufijo "base" en el nombre indica que se trata de un modelo preentrenado sin ajuste instruct, por lo que no está optimizado para seguir instrucciones de forma nativa. La innovación técnica destacable de esta publicación es la propia conversión a GGUF con siete niveles de cuantización y la evaluación comparativa de calidad y velocidad frente al modelo original en transformers, medida en una GPU H200 con 512 tokens de prompt y 128 tokens generados.

## Capacidades

- Generación de texto en turco e inglés (continuación de texto, no instrucciones).
- Razonamiento y conocimiento general evaluado mediante ARC-Challenge-TR, HellaSwag-TR y PIQA-TR.
- Razonamiento matemático evaluado mediante GSM8K-TR (con 5 ejemplos resueltos en el prompt).
- Capacidad multilingüe limitada a turco e inglés según los metadatos del Hub.
- Ejecución en CPU y GPU mediante llama.cpp y llama-cpp-python.
- Compatible con endpoints de inferencia (tag endpoints_compatible en el Hub).
- No se indica soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Evaluación de modelos en turco: el modelo sirve como referencia para medir calidad en benchmarks turcos (ARC-Challenge-TR, GSM8K-TR, HellaSwag-TR, PIQA-TR) y comparar cuantizaciones entre sí, gracias a la tabla de resultados publicada por el autor.
- Ajuste fino posterior (fine-tuning) como modelo base: al ser un modelo "base" sin alineación instruct, es adecuado como punto de partida para SFT o LoRA en tareas específicas en turco, partiendo de la cuantización Q8_0 o BF16 para minimizar pérdida de calidad.
- Despliegue en hardware modesto: la cuantización Q4_K_M (5,53 GB) permite ejecutar el modelo en GPUs de consumo con 8 GB de VRAM, útil para prototipos y pruebas locales con llama.cpp.
- Investigación en eficiencia de cuantización: la tabla comparativa de ARC, GSM8K, HellaSwag y PIQA por nivel de cuantización permite estudiar el impacto de la cuantización en modelos de 9B en idiomas de recursos medios como el turco.
- Generación de texto en entornos sin GPU: las versiones Q2_K (3,57 GB) y Q3_K_M (4,51 GB) permiten inferencia en CPU o en GPUs integradas, a costa de una caída notable en GSM8K-TR (36,09 en Q2_K frente a 61,41 en el original).
- Integración en pipelines de generación con llama-cpp-python: el ejemplo de la model card muestra una integración directa en Python con `Llama.from_pretrained`, adecuada para servicios de continuación de texto o completado en turco.
- Reproducción de resultados en infraestructura HPC: el autor documenta que las versiones se crearon y evaluaron en TRUBA (infraestructura HPC de TÜBİTAK ULAKBİM), lo que facilita la reproducibilidad por parte de investigadores turcos con acceso gratuito a dicha infraestructura.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantización. ARC-Challenge-TR con 25 ejemplos resueltos, GSM8K-TR con 5, HellaSwag-TR con 10 y PIQA-TR sin ejemplos. Memoria y velocidad medidas en una GPU H200 con 512 tokens de lectura y 128 de generación; el original con transformers y los GGUF con llama.cpp.

| Archivo | Tamano (GB) | ARC-Challenge-TR | GSM8K-TR | HellaSwag-TR | PIQA-TR | VRAM (GB) | Prompt tokens/s | Generacion tokens/s |
|---|---|---|---|---|---|---|---|---|
| original, con transformers | 18,06 | 52,47 | 61,41 | 68,15 | 73,18 | 19,15 | 11098 | 26 |
| Bilge-9B-base-BF16.gguf | 18,07 | 52,65 | 61,64 | 67,50 | 73,23 | 19,45 | 13582 | 166 |
| Bilge-9B-base-Q8_0.gguf | 9,60 | 52,56 | 60,96 | 67,05 | 72,96 | 11,54 | 8405 | 194 |
| Bilge-9B-base-Q6_K.gguf | 7,42 | 52,99 | 58,61 | 67,63 | 73,45 | 9,49 | 6898 | 204 |
| Bilge-9B-base-Q5_K_M.gguf | 6,44 | 53,16 | 58,53 | 67,31 | 73,39 | 8,60 | 7390 | 206 |
| Bilge-9B-base-Q4_K_M.gguf | 5,53 | 51,71 | 56,48 | 67,05 | 73,56 | 7,76 | 7776 | 215 |
| Bilge-9B-base-Q3_K_M.gguf | 4,51 | 50,94 | 54,21 | 66,99 | 72,85 | 6,82 | 6816 | 224 |
| Bilge-9B-base-Q2_K.gguf | 3,57 | 48,04 | 36,09 | 62,36 | 71,27 | 5,94 | 5213 | 254 |

Observaciones destacables: la generación con llama.cpp es entre 6 y 10 veces más rápida que con transformers (166-254 tokens/s frente a 26 tokens/s) en la misma GPU. La cuantización Q2_K degrada gravemente GSM8K-TR (36,09 frente a 61,41 del original), mientras que hasta Q4_K_M la pérdida en GSM8K es de unos 5 puntos. En ARC-Challenge-TR, HellaSwag-TR y PIQA-TR la degradación es mucho menor incluso en Q2_K.

## Requisitos de hardware

- VRAM estimada para inferencia (medida en H200 con 512 tokens de prompt y 128 generados): 19,45 GB en BF16, 11,54 GB en Q8_0, 9,49 GB en Q6_K, 8,60 GB en Q5_K_M, 7,76 GB en Q4_K_M, 6,82 GB en Q3_K_M y 5,94 GB en Q2_K.
- GPU recomendadas para BF16: A100 40GB, H100, H200 o GPUs con 24 GB o más (RTX 3090, RTX 4090) para Q8_0 y cuantizaciones inferiores.
- Cabe en GPU de consumo: sí, desde Q4_K_M (7,76 GB, cabe en RTX 3060 12GB, RTX 4070, RTX 3080 10GB con margen ajustado) hasta Q2_K (5,94 GB, cabe en GPUs de 6-8 GB como RTX 2060 6GB o RTX 3060 8GB).
- Opciones de despliegue: llama.cpp y llama-cpp-python (documentado en la model card), Ollama y cualquier runtime compatible con GGUF. El modelo original en transformers requiere alrededor de 19 GB de VRAM.
- Latencia y throughput estimados (H200, 512 tokens de prompt, 128 generados): prompt entre 5.213 y 13.582 tokens/s según cuantización; generación entre 166 y 254 tokens/s con llama.cpp, frente a 26 tokens/s con transformers. No hay datos para GPUs de consumo.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de la misma categoría en la información proporcionada. La model card solo compara las distintas cuantizaciones del propio Bilge-9B-base entre sí y frente al original en transformers. No hay información sobre modelos alternativos de 9B orientados al turco ni sobre comparaciones con modelos multilingües de tamaño similar.

## Limitaciones y advertencias

- Es un modelo "base" sin ajuste instruct: no sigue instrucciones de forma fiable y no está pensado para uso conversacional directo sin fine-tuning o prompting adecuado.
- La cuantización Q2_K degrada gravemente el razonamiento matemático (GSM8K-TR cae de 61,41 a 36,09), por lo que no se recomienda para tareas que requieran precisión aritmética.
- La cuantización es no oficial: el autor (UlkuTuncerKucuktas) no pertenece a TÜBİTAK BİLGEM y la model card indica explícitamente que no es una publicación oficial de Bilge.
- Licencia bilge-community-1.0: no es una licencia permisiva estándar; su uso comercial está sujeto a los términos del proyecto Bilge (https://bilge.gov.tr/license), que deben revisarse antes de cualquier despliegue en producción.
- Idiomas limitados a turco e inglés: no hay evidencia de soporte para castellano ni otros idiomas.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en secuencias largas sin consultar la documentación del modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje de 9B sin alineación; no se han publicado evaluaciones de seguridad ni de sesgo.
- Los benchmarks publicados usan pocos ejemplos resueltos (5 en GSM8K-TR, 25 en ARC-Challenge-TR), lo que reduce la fiabilidad estadística de las comparaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UlkuTuncerKucuktas/Bilge-9B-base-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Portal TRUBA (infraestructura HPC de TÜBİTAK ULAKBİM): https://portal.truba.gov.tr
- Convocatoria de acceso a MareNostrum 5: https://indico.truba.gov.tr/e/marenostrum5
- BSC AI Factory: https://bsc-aifactory.eu
