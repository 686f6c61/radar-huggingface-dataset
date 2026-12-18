# richardyoung/Qwen3.8-27B-MPOA-heretic

## Resumen

Qwen3.8-27B-MPOA-heretic es un fine-tune del modelo Qwen/Qwen3.8-27B publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "abliterated" o "decensored", es decir, un ajuste cuyo objetivo declarado es eliminar o reducir los mecanismos de rechazo y censura del modelo base, manteniendo el resto de capacidades. El pipeline declarado es image-text-to-text, lo que indica que conserva la torre de visión del modelo original y admite entradas multimodales (imagen y texto).

El modelo tiene 27.356.728.560 parámetros según los metadatos del Hub (unos 27,4 mil millones), se distribuye en formato safetensors con un tamaño de repositorio de 54,8 GB y se etiqueta con la arquitectura qwen3_5 dentro de la librería transformers. La ficha incluye referencias a dos artículos (arXiv:2611.17846 y arXiv:2612.06673) y etiquetas que destacan su carácter reproducible, conversacional y compatible con endpoints.

Su relevancia es acotada pero específica: cubre la demanda de variantes sin filtros de seguridad de un modelo multimodal de ~27B, útil para investigación sobre alineación, evaluación de sesgos y experimentación con modelos abliterated. El acceso está restringido (gated) y el repositorio registra 5 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal, image-text-to-text) |
| Parametros totales | 27.356.728.560 (~27,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo deriva de Qwen/Qwen3.8-27B mediante un fine-tune de tipo abliteration ("heretic", "uncensored", "decensored"). La arquitectura base se etiqueta como qwen3_5 y el pipeline es image-text-to-text, por lo que se trata de un transformer multimodal con codificador de visión y decodificador de lenguaje. No se especifican en la información proporcionada el número de capas, la dimensión oculta, el mecanismo de atención ni si emplea atención lineal o decodificación especulativa.

Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se aplicaron técnicas de RLHF, DPO u otras. Las etiquetas "reproducible" y los dos identificadores de arXiv sugieren que el autor documenta el procedimiento de abliteration en publicaciones asociadas, pero el contenido de esos artículos no está incluido en la información disponible. La innovación técnica declarada es, por tanto, la modificación de los pesos para atenuar las respuestas de rechazo del modelo base, no un cambio arquitectónico.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta "conversational").
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text): descripción de imágenes, preguntas sobre contenido visual y conversación con imágenes.
- Razonamiento y generación de código heredados del modelo base Qwen3.8-27B, aunque no se documentan evaluaciones específicas.
- Comportamiento "uncensored" / "abliterated": respuestas con menor tasa de rechazo ante solicitudes que el modelo base filtraría.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que facilita su despliegue en infraestructura de inferencia gestionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Idiomas: no disponible (la ficha del Hub no lista idiomas).
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo cambia la tasa de rechazo y la calidad de respuesta tras un proceso de abliteration, comparándolo con el Qwen3.8-27B original en un mismo conjunto de prompts.
- Evaluación de sesgos y robustez: al disponer de una variante sin filtros, se puede medir la propagación de contenido sensible y diseñar contramedidas o clasificadores de salida en pipelines de moderación.
- Experimentación académica reproducible: las etiquetas "reproducible" y las referencias arXiv apuntan a un uso como artefacto de replicación para validar el método de abliteration sobre un modelo multimodal de ~27B.
- Análisis de imágenes en entornos de investigación: el pipeline image-text-to-text permite extraer descripciones y responder preguntas sobre imágenes en conjuntos de datos propios, sin las restricciones de rechazo del modelo base.
- Generación de datos sintéticos para fine-tuning: se puede emplear para producir respuestas sobre temas que el modelo base rechazaría, siempre que el uso final cumpla con la licencia y la normativa aplicable.
- Pruebas de red teaming en pipelines de IA: sirve como modelo "adversario" controlado para validar filtros de entrada y salida antes de desplegar sistemas en producción.
- Desarrollo de asistentes conversacionales de nicho: su naturaleza conversacional y multimodal lo hace apto para prototipos donde se requiera conversación con imágenes, aunque con las cautelas de la sección de limitaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 55 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 64-80 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 28-30 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 15-17 GB, más overhead.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para BF16; A6000/RTX 6000 Ada (48 GB) para 8 bits; RTX 4090 (24 GB) solo viable con cuantización de 4 bits y contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantización de 4 bits; en GPUs de 16 GB es ajustado y depende del contexto y del codificador de visión.
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con endpoints; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible, aunque el formato safetensors es compatible con vLLM y TGI tras conversión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-MPOA-heretic | ~27,4B | no disponible | Si (image-text-to-text) | apache-2.0 | Gated en Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27,4B | no disponible | Si | no disponible en esta ficha | Publico en Hugging Face |
| Otras variantes abliterated de Qwen de ~27B | no disponible | no disponible | no disponible | variable | no disponible |

La comparación más directa es con el modelo base Qwen/Qwen3.8-27B, del que este fine-tune hereda arquitectura, tamaño y capacidades multimodales; la diferencia declarada es la atenuación de los mecanismos de rechazo. No se dispone de datos de rendimiento comparativo ni de otras variantes abliterated equivalentes en la información proporcionada.

## Limitaciones y advertencias

- El ajuste abliterated reduce los filtros de seguridad del modelo base, por lo que puede generar contenido dañino, ilegal o sesgado; no es adecuado para aplicaciones de cara al usuario sin moderación adicional.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan cuantificarlo; al ser un fine-tune sobre un modelo de ~27B, el riesgo es comparable al del base, pero no está medido.
- La abliteration puede degradar capacidades generales (razonamiento, código, matemáticas) respecto al modelo base; no hay datos que confirmen o descarten esta pérdida.
- Longitud de contexto e idiomas soportados no están documentados en la ficha del Hub.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar; esto puede impedir el uso automatizado en pipelines de CI/CD sin gestión de tokens.
- Licencia apache-2.0 declarada, pero el modelo base y las condiciones del acceso gated pueden imponer restricciones adicionales; conviene revisar los términos del repositorio antes de uso comercial.
- Adopción muy baja (5 descargas, 0 likes) y autor individual sin trayectoria verificada en la información disponible: no hay garantía de mantenimiento, soporte ni actualizaciones.
- El tamaño del repositorio (54,8 GB) implica un coste de almacenamiento y descarga considerable.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que obliga a generarlas por cuenta propia para despliegues en GPU de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen3.8-27B-MPOA-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Artículo arXiv:2611.17846: https://arxiv.org/abs/2611.17846
- Artículo arXiv:2612.06673: https://arxiv.org/abs/2612.06673
