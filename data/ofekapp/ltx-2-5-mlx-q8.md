# OFEKAPP/LTX-2.5-MLX-q8

## Resumen

LTX-2.5-MLX-q8 es una conversión a formato MLX de Apple y cuantización a int8 del modelo LTX-2.5 de Lightricks, realizada por el usuario dgrauet (mlx-forge) y rehospedada por OFEKAPP como copia sin modificar para que el proyecto OFEKIDS pueda instalarla sin cuenta de Hugging Face. El modelo base LTX-2.5 es un generador de vídeo de Lightricks, y esta variante está orientada a ejecución en Apple Silicon (chips M-series de Apple) mediante el framework MLX.

El repositorio ocupa 45,2 GB en disco y se distribuye en safetensors cuantizados a int8. El codificador de texto interno (`text_encoder.safetensors`) deriva de Gemma 4 de Google, bajo licencia Apache 2.0. La licencia del modelo es la LTX-2.x Community License Agreement, que restringe el uso comercial a entidades con ingresos anuales inferiores a 10 millones de dólares.

Su relevancia es limitada y de nicho: se trata de una copia de conveniencia con 0 descargas y 0 likes, sin model card técnica propia más allá de la declaración de procedencia. No hay información pública sobre arquitectura interna, número de parámetros, longitud de contexto ni benchmarks en los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LTX-2.5 de Lightricks; generación de vídeo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | ltx-2-community-license-agreement |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base LTX-2.5 en los datos proporcionados. La model card de esta copia únicamente indica que el modelo fue convertido al formato MLX de Apple y cuantizado a int8 por dgrauet (mlx-forge), y que el codificador de texto interno deriva de Gemma 4 de Google bajo licencia Apache 2.0.

No hay datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas del modelo base. El repositorio es una copia sin modificar de `dgrauet/ltx-2.5-mlx-q8`, por lo que cualquier detalle arquitectónico debe consultarse en la ficha del modelo base `Lightricks/LTX-2.5`.

## Capacidades

- Generación de vídeo: el modelo base LTX-2.5 de Lightricks es un modelo de generación de vídeo; esta variante permite ejecutarlo en Apple Silicon mediante MLX.
- Ejecución local en Apple Silicon: optimizado para chips M-series de Apple mediante el framework MLX.
- Cuantización int8: reduce el peso en disco y memoria respecto al modelo en precisión completa.
- Codificación de texto: incluye un codificador de texto derivado de Gemma 4.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos especiales (thinking, visión, audio) en los datos proporcionados.

## Casos de uso

- Generación de vídeo local en Mac: el modelo puede ejecutarse en equipos Apple Silicon sin depender de servicios en la nube, usando el framework MLX para aprovechar la GPU integrada del chip.
- Prototipado de pipelines de vídeo generativo: desarrolladores que quieran experimentar con LTX-2.5 en un entorno macOS pueden usar esta conversión int8 para reducir requisitos de memoria respecto al modelo original.
- Integración en la aplicación OFEKIDS: según la model card, el propósito declarado de esta copia es permitir que OFEKIDS instale el modelo sin necesidad de cuenta en Hugging Face.
- Evaluación comparativa de cuantización: útil para medir la pérdida de calidad de la cuantización int8 frente al modelo base en tareas de generación de vídeo.
- Despliegue offline en entornos sin conectividad: al ser una copia local en safetensors, puede distribuirse en entornos aislados con las restricciones de licencia aplicables.
- Investigación sobre eficiencia en Apple Silicon: como referencia para estudiar el rendimiento de modelos de vídeo cuantizados a int8 en MLX.
- No se dispone de información suficiente para proponer casos de uso adicionales con garantías técnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible. El repositorio ocupa 45,2 GB en disco en int8, por lo que se requiere al menos esa cantidad de memoria unificada para cargar los pesos, más overhead de inferencia.
- GPU recomendadas: no disponible. El modelo está orientado a Apple Silicon (chips M-series) mediante MLX.
- Compatibilidad con GPU consumer: no disponible para GPUs NVIDIA/AMD; el formato MLX es específico de Apple Silicon.
- Opciones de despliegue: framework MLX de Apple. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OFEKAPP/LTX-2.5-MLX-q8 | no disponible | no disponible | safetensors (MLX, int8) | LTX-2 Community License | Hugging Face (0 descargas) |
| dgrauet/ltx-2.5-mlx-q8 | no disponible | no disponible | safetensors (MLX, int8) | LTX-2 Community License | Hugging Face (origen de esta copia) |
| Lightricks/LTX-2.5 | no disponible | no disponible | no disponible | LTX-2 Community License | Hugging Face (modelo base) |

No se dispone de datos de rendimiento ni de especificaciones detalladas para establecer una comparativa técnica con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia restrictiva: la LTX-2.x Community License Agreement exige obtener una licencia comercial de pago a Lightricks (ltxv-licensing@lightricks.com) para entidades con ingresos anuales de al menos 10 millones de dólares antes de cualquier uso no comercial.
- Cualquier derivado debe distribuirse bajo el mismo acuerdo e incluir una copia completa de la licencia.
- El repositorio es una copia sin modificar de otro repositorio (`dgrauet/ltx-2.5-mlx-q8`); no añade mejoras técnicas ni correcciones.
- Sin model card técnica propia: no hay información sobre arquitectura, parámetros, contexto ni benchmarks en los datos disponibles.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta.
- Restricción de plataforma: el formato MLX es específico de Apple Silicon, por lo que no es portable a GPUs NVIDIA/AMD sin reconversión.
- El codificador de texto derivado de Gemma 4 está bajo Apache 2.0, con su propia licencia incluida en el repositorio (`LICENSE-Gemma-4-Apache-2.0.txt`).
- No afiliado a Lightricks, Google ni dgrauet según la propia model card.
- Riesgo de alucinación y sesgos: no disponible para este modelo en los datos proporcionados.

## Enlaces

- Hugging Face: https://huggingface.co/OFEKAPP/LTX-2.5-MLX-q8
- Repositorio origen: https://huggingface.co/dgrauet/ltx-2.5-mlx-q8
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Licencia LTX-2.x: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- Proyecto OFEKIDS: https://huggingface.co/OFEKAPP/OFEK-Kids
