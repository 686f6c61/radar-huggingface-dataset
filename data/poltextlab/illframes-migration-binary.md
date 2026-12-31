# poltextlab/illframes-migration-binary

## Resumen

`poltextlab/illframes-migration-binary` es un modelo de clasificación de texto basado en XLM-RoBERTa, publicado por el grupo de investigación PolTextLab. El nombre del repositorio indica que está diseñado para una tarea de clasificación binaria en el ámbito del encuadre mediático (framing) de la inmigración, probablemente dentro del proyecto ILLFRAMES. Con 559,89 millones de parámetros, se trata de un encoder transformer multilingüe ajustado para una tarea concreta de análisis político-comunicativo.

El modelo es relevante para investigadores en comunicación política, sociología y análisis de medios que necesiten automatizar la detección de encuadres binarios sobre inmigración en corpus textuales, potencialmente en varios idiomas gracias a la base XLM-RoBERTa. Su acceso está restringido (gated), lo que implica que los usuarios deben aceptar condiciones en Hugging Face antes de descargarlo.

La información pública disponible es muy limitada: no se especifican la licencia, los idiomas soportados ni el pipeline exacto. Los datos que siguen se basan exclusivamente en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) |
| Parametros totales | 559.892.482 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (base XLM-RoBERTa, potencialmente multilingüe) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en XLM-RoBERTa, un encoder transformer multilingüe preentrenado con masking de tokens sobre grandes corpus en más de cien idiomas. Sobre esa base, PolTextLab ha realizado un ajuste fino para una tarea de clasificación binaria relacionada con encuadres de inmigración, según se deduce del identificador `illframes-migration-binary`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste fino, ni sobre si se emplearon técnicas como RLHF, DPO o aprendizaje contrastivo. Tampoco se documentan innovaciones técnicas específicas más allá del ajuste fino estándar de un encoder para clasificación.

## Capacidades

- Clasificación binaria de textos, presumiblemente para detectar la presencia o ausencia de un encuadre concreto sobre inmigración.
- Procesamiento de texto multilingüe potencial, heredado de la base XLM-RoBERTa (no confirmado en la model card).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No se documenta modo de razonamiento ni etiquetas think.
- No se documentan capacidades de audio.

## Casos de uso

- Análisis de encuadres en prensa: el modelo puede clasificar automáticamente titulares o párrafos de artículos periodísticos para identificar si presentan un encuadre binario sobre inmigración, facilitando estudios longitudinales de medios a gran escala.
- Monitorización de redes sociales: aplicado a publicaciones y comentarios políticos, permite cuantificar la prevalencia de un encuadre concreto en un periodo o evento determinado.
- Investigación académica en comunicación política: sirve como anotador automático para validar o ampliar codificaciones manuales en corpus multilingües, reduciendo el coste de anotación.
- Análisis comparado entre países: si el ajuste fino cubre varios idiomas (no confirmado), podría emplearse para comparar la presencia del encuadre en medios de distintas regiones.
- Sistemas de alerta temprana en discurso público: integrado en un pipeline de scraping y clasificación, permitiría detectar aumentos anómalos de un encuadre binario sobre inmigración en un intervalo de tiempo.
- Etiquetado de datasets para entrenamiento posterior: el modelo puede preetiquetar grandes volúmenes de texto que luego se revisan manualmente para entrenar clasificadores más específicos o modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos (559,89 M de parámetros), más overhead de activaciones y tokenizador; en la práctica, entre 3 y 4 GB para lotes pequeños.
- En fp16 o bf16: alrededor de 1,1 GB de pesos, con un total estimado de 2 a 3 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en precisión reducida; tarjetas como RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para esta carga.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer con 4 GB o más (por ejemplo, GTX 1650, RTX 3050, RTX 3060, RTX 4090).
- Opciones de despliegue: al ser un modelo de clasificación basado en transformers, puede servirse con la librería `transformers` de Hugging Face, con `text-embeddings-inference` o con un servidor FastAPI propio; no se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles; para un encoder de 560 M de parámetros en GPU moderna se espera un throughput alto (cientos o miles de textos por segundo en batch), pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poltextlab/illframes-migration-binary | 559,89 M | no disponible | Clasificación binaria de encuadre sobre inmigración | no disponible | Gated en Hugging Face |
| xlm-roberta-base | 278 M | 512 tokens (estándar) | Representaciones multilingües base | MIT (según model card original) | Pública |
| xlm-roberta-large | 560 M | 512 tokens (estándar) | Representaciones multilingües base | MIT (según model card original) | Pública |
| roberta-large | 355 M | 512 tokens | Representaciones en inglés | MIT | Pública |

La comparación con `xlm-roberta-large` es la más directa por tamaño (560 M de parámetros), ya que el modelo de PolTextLab parece derivar de esa arquitectura. La diferencia principal es que `illframes-migration-binary` está ajustado para una tarea concreta y tiene acceso restringido, mientras que los modelos base son de propósito general y de acceso abierto.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al tratarse de un ajuste fino sobre un corpus concreto de medios o discurso político, es probable que herede sesgos del dataset de anotación (sesgo de selección de fuentes, sesgo geográfico o ideológico), aunque no hay información oficial al respecto.
- Riesgo de alucinación: bajo en sentido estricto, al ser un clasificador y no un modelo generativo; sin embargo, puede producir falsos positivos o negativos sistemáticos si el dominio de aplicación difiere del corpus de entrenamiento.
- Limitaciones de contexto o idioma: no se especifica la longitud máxima de contexto; como encoder XLM-RoBERTa, es probable que esté limitado a 512 tokens, pero no está confirmado. Los idiomas soportados no están documentados.
- Restricciones de licencia: la licencia no está disponible, lo que impide conocer si se permite uso comercial; además, el acceso es gated y requiere aceptar condiciones en Hugging Face.
- Caveats para producción: al ser un modelo de investigación con muy pocas descargas (29) y sin documentación pública, no se recomienda su uso en producción sin una validación exhaustiva en el dominio objetivo. La ausencia de model card detallada dificulta la reproducibilidad y la evaluación de su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/poltextlab/illframes-migration-binary
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
