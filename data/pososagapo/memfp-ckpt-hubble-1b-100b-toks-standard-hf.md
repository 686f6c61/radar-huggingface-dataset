# PososAgapo/memfp-ckpt-hubble-1b-100b-toks-standard-hf

## Resumen

`PososAgapo/memfp-ckpt-hubble-1b-100b-toks-standard-hf` es un repositorio de checkpoints de investigación publicados por el usuario PososAgapo. No se trata de un modelo entrenado de forma independiente, sino de una colección de instantáneas intermedias (unos pocos cientos de pasos cada una) obtenidas al continuar el preentrenamiento del modelo base `allegrolab/hubble-1b-100b_toks-standard-hf`. El autor lo etiqueta explícitamente como `research-checkpoint` y advierte de que no está pensado como modelo utilizable en producción.

El modelo base, Hubble 1B, es un transformer decoder-only de aproximadamente 1.000 millones de parámetros entrenado sobre unos 100.000 millones de tokens (de ahí el sufijo `1b-100b_toks`). El repositorio derivado conserva la licencia Apache 2.0 del modelo original y se distribuye únicamente en formato safetensors, con un tamaño total de 21,2 GB, coherente con varios checkpoints en precisión completa o media.

Su relevancia es, por tanto, metodológica y de investigación: sirve para estudiar dinámicas de entrenamiento, comparar estados intermedios o reproducir experimentos de continued pretraining sobre un modelo base pequeño y abierto. No hay información pública sobre benchmarks, idiomas soportados ni pipeline de inferencia asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Hubble 1B; detalles no disponibles) |
| Parametros totales | Aproximadamente 1.000 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio; al ser safetensors, admite cuantizacion posterior con herramientas externas (GGUF, GPTQ, AWQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (la del modelo base) |
| Formato de pesos | safetensors (un subdirectorio por checkpoint) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base `allegrolab/hubble-1b-100b_toks-standard-hf`, un transformer decoder-only de aproximadamente 1.000 millones de parámetros. La model card del repositorio derivado no aporta detalles sobre número de capas, dimensión oculta, cabezas de atención ni tipo de positional encoding, por lo que esos datos deben consultarse en la ficha del modelo original.

El entrenamiento documentado en este repositorio consiste en ejecuciones cortas de continued pretraining sobre el modelo base, de unos pocos cientos de pasos cada una, organizadas en carpetas separadas por ejecución y step. No se especifican el dataset utilizado, el número de tokens adicionales, la composición de los datos ni si hubo fases de RLHF o DPO. El autor indica que se publican solo los pesos y que no están pensados como modelos usables.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Hubble 1B.
- Capacidad de razonamiento y código: no documentada en la información disponible.
- Soporte de tool calling o function calling: no documentado.
- Soporte de agentes o razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.
- Uso previsto: análisis de checkpoints intermedios y experimentación en investigación, no inferencia en producción.

## Casos de uso

- Estudio de dinámicas de entrenamiento: cargar checkpoints de distintos steps con `AutoModelForCausalLM.from_pretrained(..., subfolder="<folder>")` y comparar la evolución de la pérdida o de las representaciones internas a lo largo del continued pretraining.
- Reproducción de experimentos: servir como referencia para replicar ejecuciones cortas de continued pretraining sobre el mismo modelo base y contrastar resultados.
- Análisis de olvido catastrófico: evaluar cómo cambian las capacidades del modelo base tras unos cientos de pasos de entrenamiento adicional con datos nuevos.
- Investigación en interpretabilidad: extraer activaciones y pesos de checkpoints intermedios para estudiar circuitos o features en un modelo de 1B parámetros.
- Desarrollo de metodologías de evaluación: usar los checkpoints como conjunto de modelos de distintas etapas para calibrar técnicas de evaluación comparativa.
- Docencia y formación: ilustrar en cursos o talleres cómo se estructura un repositorio de checkpoints de investigación y cómo se cargan subcarpetas concretas con la API de Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 GB en fp16/bf16 para un checkpoint de 1B parámetros; en torno a 0,7-1 GB con cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 sobran para este tamaño y permiten cargar varios checkpoints en paralelo.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM.from_pretrained` especificando `subfolder`; también vLLM, llama.cpp u Ollama tras convertir los pesos a los formatos correspondientes.
- Latencia y throughput: no disponibles; al ser checkpoints de investigación no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PososAgapo/memfp-ckpt-hubble-1b-100b-toks-standard-hf | ~1B | No disponible | Apache 2.0 | Hugging Face, solo pesos |
| allegrolab/hubble-1b-100b_toks-standard-hf (modelo base) | ~1B | No disponible | Apache 2.0 | Hugging Face |
| Otros modelos abiertos de ~1B (p. ej. TinyLlama, Qwen2.5-1.5B) | 1-1,5B | 2K-32K | Apache 2.0 o similar | Hugging Face y ecosistema amplio |

La comparación con modelos de propósito general no es directa: este repositorio contiene checkpoints de investigación sin ajuste final, por lo que su rendimiento en tareas downstream no es equiparable al de modelos publicados para uso práctico.

## Limitaciones y advertencias

- El propio autor advierte de que no son modelos usables: son checkpoints intermedios de ejecuciones cortas de continued pretraining.
- No se documentan sesgos conocidos, pero al derivar de un modelo base preentrenado sin ajuste, es probable que reproduzca sesgos presentes en los datos originales.
- Riesgo de alucinación: alto en cualquier uso generativo, al no haber pasado por fases de alineación documentadas.
- Limitaciones de contexto e idioma: no documentadas; deben consultarse en la ficha del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser checkpoints de investigación no se recomienda su uso en producción sin validación previa.
- El repositorio ocupa 21,2 GB, lo que implica que contiene múltiples checkpoints; hay que seleccionar explícitamente la subcarpeta deseada al cargar.
- No hay información sobre el dataset de continued pretraining, lo que dificulta evaluar la calidad o idoneidad de los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PososAgapo/memfp-ckpt-hubble-1b-100b-toks-standard-hf
- Modelo base: https://huggingface.co/allegrolab/hubble-1b-100b_toks-standard-hf
