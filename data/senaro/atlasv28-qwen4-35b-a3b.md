# senaro/atlasv28-qwen4-35b-a3b

## Resumen

Atlas v28 — Qwen4-35B-A3B es un checkpoint de investigación publicado por el usuario senaro en Hugging Face. Se trata de un ajuste fino mediante LoRA (r=16 sobre los módulos de atención) del modelo base senaro/atlasv27-trm-qwen4-35b-a3b, que a su vez parte de una arquitectura de tipo Qwen4 MoE (mezcla de expertos) con un total declarado de 35.000 millones de parámetros y aproximadamente 3.000 millones de parámetros activos por token, según la nomenclatura A3B del identificador. El modelo se distribuye en formato BF16 fusionado (merged), con un tamaño de repositorio de 111 GB.

El propósito declarado por el autor es construir un checkpoint para una cohorte concreta de investigación, entrenado sobre el conjunto de datos kintsugicollective/atlas-dataset-v8-final, compuesto por 3.431 conversaciones. El autor advierte explícitamente que el modelo no ha sido evaluado en seguridad y que no está destinado a uso clínico ni a situaciones de crisis, y señala que por diseño no ofrece líneas de ayuda en crisis.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo de nicho, con muy pocas descargas (89) y sin datos publicados de benchmarks, licencia ni idiomas soportados. Resulta útil como referencia para quienes siguen la familia Atlas de senaro o quieran reproducir el pipeline de ajuste LoRA sobre una base MoE Qwen4, pero no constituye una opción recomendable para producción sin una evaluación previa exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tipo qwen4_moe_text) |
| Parametros totales | 35 000 millones (según nomenclatura del identificador; recuento sin verificar) |
| Parametros activos | Aproximadamente 3 000 millones (según nomenclatura A3B; sin verificar) |
| Longitud de contexto | 4 096 tokens (longitud máxima de entrenamiento declarada) |
| Tipos de cuantizacion | No disponible (el repositorio se distribuye en BF16; no se documentan otras) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16 fusionado) |
| Libreria | transformers |
| Modelo base | senaro/atlasv27-trm-qwen4-35b-a3b |
| Tamano del repositorio | 111 GB |
| Formato de chat | Sin plantilla Jinja; requiere encoding_qwen4.py del repositorio |

## Arquitectura y entrenamiento

El modelo se apoya en una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, etiquetada como qwen4_moe_text. Según la nomenclatura del identificador, contaría con unos 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, aunque el propio repositorio advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño en VRAM a partir de él.

El entrenamiento consistió en un ajuste fino con LoRA de rango 16 aplicado exclusivamente a los módulos de atención, en precisión bf16, durante 3 épocas y con una longitud máxima de secuencia de 4.096 tokens. El conjunto de datos empleado es kintsugicollective/atlas-dataset-v8-final, con 3.431 conversaciones. No se documentan fases de RLHF, DPO ni datos de preentrenamiento propios, ni innovaciones técnicas adicionales más allá del ajuste LoRA y la fusión posterior de los pesos en BF16. El modelo no incluye plantilla de chat Jinja; el autor indica que debe usarse el fichero encoding_qwen4.py incluido en el repositorio para formatear las conversaciones.

## Capacidades

- Generación de texto conversacional: el modelo está ajustado sobre un dataset de conversaciones y su pipeline declarado es text-generation.
- Razonamiento y respuesta multi-turno: el formato de entrenamiento por conversaciones sugiere capacidad para diálogos, aunque limitada a una ventana de 4.096 tokens.
- Ajuste orientado a una cohorte específica: el autor indica que el checkpoint está construido para un grupo concreto de investigación, lo que puede traducirse en un comportamiento especializado en ese dominio.
- Sin modo de razonamiento explícito documentado: no se mencionan etiquetas think ni modos de pensamiento extendido en la model card.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Capacidades de agente o razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: no disponible; no se declaran idiomas soportados.
- Capacidades de visión o audio: no disponibles; la etiqueta qwen4_moe_text indica que es un modelo de texto.
- Comportamiento deliberado respecto a crisis: por diseño, según el autor, no ofrece líneas de ayuda en situaciones de crisis.

## Casos de uso

- Investigación sobre ajuste LoRA en arquitecturas MoE: el modelo sirve como referencia reproducible para estudiar cómo un LoRA de rango 16 sobre módulos de atención afecta a una base MoE Qwen4 de 35B totales y 3B activos.
- Experimentos de conversación especializada en una cohorte concreta: al estar entrenado sobre 3.431 conversaciones de un dataset específico, puede emplearse para analizar el comportamiento del modelo en ese dominio acotado y compararlo con el modelo base.
- Evaluación comparativa de checkpoints de la familia Atlas: útil para medir la deriva entre atlasv27 y atlasv28 en tareas controladas de generación de texto.
- Prototipado de asistentes conversacionales de contexto corto: con 4.096 tokens de ventana, encaja en diálogos breves donde no se requiere memoria extensa.
- Reproducción de pipelines de fusión de pesos: el repositorio en BF16 fusionado permite estudiar el proceso de merge de adaptadores LoRA en modelos MoE de gran tamaño.
- Estudio de seguridad y alineación: dado que el autor declara que no ha sido evaluado en seguridad y que no ofrece líneas de crisis por diseño, puede usarse como caso de estudio en análisis de riesgos de modelos de nicho.
- Generación de texto en entornos de investigación con GPU de gran memoria: el tamaño de 111 GB en BF16 exige hardware de centro de datos, lo que lo hace apto para experimentos en clúster más que para despliegues ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 111 GB, por lo que la inferencia en BF16 requiere del orden de 111 GB o más de memoria, sin contar caché KV ni overhead del runtime.
- Cuantización: no se documentan versiones GGUF, AWQ ni GPTQ; no es posible estimar con fiabilidad requisitos en 4 u 8 bits a partir de la información disponible.
- GPU recomendadas: para BF16, se necesitan GPUs de centro de datos con 80 GB o más por unidad (A100 80GB, H100 80GB) y, probablemente, configuración multi-GPU para cubrir los 111 GB de pesos.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090 con 24 GB, RTX 3090 con 24 GB) en BF16 sin cuantización, y no se ofrecen pesos cuantizados.
- Opciones de despliegue: la librería declarada es transformers; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. Dado que no hay plantilla Jinja y se requiere encoding_qwen4.py, la integración en servidores de inferencia estándar puede requerir trabajo adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| senaro/atlasv28-qwen4-35b-a3b | ~35B (sin verificar) | ~3B (sin verificar) | 4.096 | No disponible | Hugging Face, 89 descargas |
| senaro/atlasv27-trm-qwen4-35b-a3b | ~35B (sin verificar) | ~3B (sin verificar) | No disponible | No disponible | Hugging Face (modelo base) |
| Alternativas MoE de ~30-40B de la familia Qwen | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Sin evaluación de seguridad: el autor declara explícitamente que el modelo no ha sido evaluado en seguridad y que no debe usarse en contextos clínicos ni de crisis.
- Comportamiento deliberado en crisis: por diseño, no ofrece líneas de ayuda en situaciones de crisis, lo que lo inhabilita para aplicaciones de salud mental o atención a personas vulnerables.
- Licencia no disponible: la ausencia de licencia declarada impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados: no se especifican idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- Ventana de contexto corta: 4.096 tokens limita el uso en tareas que requieran documentos largos o conversaciones extensas.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual; al ser un ajuste sobre 3.431 conversaciones de un dataset específico, el riesgo de sobreajuste a esa cohorte es plausible.
- Recuento de parámetros sin verificar: el propio repositorio advierte que no debe inferirse el tamaño en VRAM a partir del recuento declarado.
- Formato de chat no estándar: la ausencia de plantilla Jinja y la dependencia de encoding_qwen4.py complican la integración con frameworks y servidores de inferencia habituales.
- Madurez y adopción limitadas: 89 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Fecha de creación futura en el registro: el repositorio figura creado el 2026-12-11, lo que conviene verificar antes de tratarlo como un checkpoint estable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/senaro/atlasv28-qwen4-35b-a3b
- Modelo base: https://huggingface.co/senaro/atlasv27-trm-qwen4-35b-a3b
- Dataset de entrenamiento: kintsugicollective/atlas-dataset-v8-final (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada
