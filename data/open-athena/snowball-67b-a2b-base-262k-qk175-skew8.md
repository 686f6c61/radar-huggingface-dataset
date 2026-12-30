# open-athena/snowball-67b-a2b-base-262k-qk175-skew8

## Resumen

Snowball 67B-A2B es un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado por open-athena dentro del proyecto Marin. Es la exportación en BF16 del paso 157.000 de un experimento de comparación de contexto largo, en el que la ventana de contexto se extendió hasta 262.144 tokens con `qk_mult=1.75` y un sobremuestreo de 8× de documentos de contexto largo. El modelo tiene 67.078.882.816 parámetros totales y aproximadamente 2.000 millones de parámetros activos por token.

Se trata de un modelo base, no ajustado para instrucciones, por lo que su uso previsto es la generación de texto por completación y no el diálogo conversacional. Su relevancia radica en que demuestra técnicas de extensión de contexto (ajuste de la escala QK de la atención y sobremuestreo de documentos largos) sobre una arquitectura MoE de 256 expertos, con un checkpoint intermedio publicado como artefacto de investigación reproducible. Requiere el fork de vLLM de Marin para servirse, ya que implementa la clase `GrugMoeForCausalLM` (`grug_moe`).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GrugMoeForCausalLM / grug_moe), 26 capas, 256 expertos con 4 seleccionados por token |
| Parametros totales | 67.078.882.816 (~67,1 B) |
| Parametros activos | ~2 B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16 (exportación en bfloat16); no se han publicado otros formatos |
| Idiomas soportados | inglés (en) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (tamaño del repo: 134,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 26 capas, 256 expertos y enrutamiento de 4 expertos por token. El vocabulario es de 128.256 tokens y la atención usa 5 cabezas KV. El checkpoint corresponde al paso 157.000 de un run de extensión de contexto que amplió la ventana hasta 262.144 tokens entre los pasos 156.000 y 157.000, aplicando `qk_mult=1.75` (escala de la atención QK) y un sobremuestreo de 8× de documentos de contexto largo durante la fase de extensión.

La exportación en BF16 se realizó con un manifiesto (`export-manifest.json`) que registra tamaño y suma SHA-256 de cada fichero, la revisión del exportador y la revisión verificada de pesos en el Hub. El exportador aplica los sesgos de enrutador QB pendientes antes de la conversión y excluye el estado del optimizador. No se ha ejecutado ninguna prueba nueva de generación ni de paridad numérica para esta subida; la validación se limitó a nombres de tensores, dtype BF16, configuración, tamaños y checksums SHA-256. No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto por completación, al ser un modelo base sin ajuste de instrucciones.
- Razonamiento y generación de código de forma implícita como modelo de lenguaje generalista, sin datos de evaluación publicados.
- Contexto largo nativo de 262.144 tokens, útil para documentos extensos y recuperación en ventana amplia.
- Arquitectura MoE con ~2 B de parámetros activos, lo que reduce el coste de cómputo por token frente a un denso de 67 B.
- Solo inglés como idioma declarado.
- No soporta tool calling, agentes ni modo de razonamiento explícito según la información disponible (es un modelo base).
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Procesamiento de documentos largos: la ventana de 262.144 tokens permite ingerir informes, contratos o libros completos en una única pasada sin fragmentación, aprovechando el sobremuestreo de 8× en documentos largos con el que se entrenó la extensión.
- Investigación sobre extensión de contexto: el checkpoint intermedio (paso 157.000) y el registro de evaluación permiten reproducir y comparar las configuraciones `qk_mult=1.57` frente a `qk_mult=1.75` en la misma familia de modelos.
- Completación de código en entornos de investigación: como modelo base puede usarse para autocompletado de código o texto técnico, siempre que se valide su calidad, ya que no hay benchmarks publicados.
- Generación aumentada por recuperación (RAG) con contexto masivo: la ventana de 262.144 tokens permite incluir decenas de pasajes recuperados en un solo prompt, reduciendo la necesidad de reordenación fina.
- Experimentación con arquitecturas MoE: el modelo sirve como banco de pruebas para estudiar enrutamiento de 256 expertos con 4 activos y el impacto de los sesgos de enrutador QB en la inferencia.
- Servido de referencia con vLLM: puede desplegarse en un nodo de 8 H100 con paralelismo de datos 8 y paralelismo de expertos, sirviendo de base para medir throughput y latencia en contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que no se han ejecutado pruebas nuevas de generación ni de paridad numérica para esta subida, y remite al registro de servido y evaluación del proyecto Marin.

## Requisitos de hardware

- VRAM estimada: el repo en BF16 ocupa 134,2 GB, por lo que la inferencia en BF16 sin cuantizar requiere del orden de 134 GB de memoria de pesos más la caché KV de 5 cabezas para 262.144 tokens.
- Configuración de servido publicada: 8 GPU H100, con tensor parallelism 1, data parallelism 8 y paralelismo de exponentes (expert parallelism), necesario porque el modelo tiene 5 cabezas KV.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16; no se han publicado cuantizaciones GGUF o de 4/8 bits.
- Opciones de despliegue: requiere el fork de vLLM de Marin (que registra `GrugMoeForCausalLM` / `grug_moe`). No se indica soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Snowball 67B-A2B (este) | ~67,1 B | ~2 B | 262.144 | OpenMDW 1.1 | Hub (66 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: la plantilla de chat incluida en el tokenizador no indica instrucción, por lo que debe usarse para completaciones y no como asistente conversacional.
- Solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- Artefacto de investigación: la model card advierte explícitamente de que no ha sido probado ni evaluado adecuadamente y no es necesariamente seguro; uso en producción bajo responsabilidad propia.
- No se han ejecutado pruebas nuevas de generación ni de paridad numérica para esta exportación; la validación se limitó a estructura, dtype y checksums.
- Riesgo de alucinación y sesgos desconocido por ausencia de benchmarks y de documentación sobre el dataset de entrenamiento.
- La licencia OpenMDW 1.1 debe revisarse para uso comercial; la model card pide uso seguro, ético y responsable y el cumplimiento de la legislación aplicable.
- El servido requiere un fork específico de vLLM y hardware de 8 H100; no hay cuantizaciones publicadas que faciliten despliegues menores.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/snowball-67b-a2b-base-262k-qk175-skew8
- Manifiesto de exportación: export-manifest.json (en el repo del modelo)
- Licencia: LICENSE (OpenMDW 1.1, en el repo del modelo)
- Fork de vLLM de Marin: https://github.com/marin-community/vllm
- Issue de comparación de contexto largo: https://github.com/marin-community/marin/issues/8977
- Registro de servido y evaluación: https://github.com/marin-community/marin/issues/8702
