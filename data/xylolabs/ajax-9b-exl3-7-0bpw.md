# Xylolabs/Ajax-9B-EXL3-7.0bpw

## Resumen

Ajax-9B-EXL3-7.0bpw es una cuantización de 7 bits en formato EXL3 (ExLlamaV3) del modelo base pewdsiepie/Ajax-9B, publicada por Xylolabs. Se distribuye como un repositorio de 9,9 GB con pesos en safetensors y está pensada para su carga en inferencia y despliegue con la librería exllamav3. La arquitectura etiquetada corresponde a la familia qwen3_5, y el pipeline declarado es text-generation con un enfoque conversacional.

La publicación no incluye model card técnica más allá de las etiquetas de la propia plataforma, por lo que la mayoría de especificaciones detalladas (longitud de contexto, composición del dataset, número de parámetros activos) no están disponibles en la información proporcionada. El interés de esta ficha reside en documentar los datos verificables de la cuantización: tamaño del repo, formato, nivel de bit y librería requerida.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es Apache 2.0, lo que permite uso comercial siempre que se cumplan los términos del repositorio base del que deriva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag del repositorio); detalles no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3, 7.0 bits por peso (bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería exllamav3) |
| Tamaño del repositorio | 9,9 GB |
| Modelo base | pewdsiepie/Ajax-9B |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El repositorio es una cuantización del modelo pewdsiepie/Ajax-9B realizada con EXL3, el formato de cuantización de ExLlamaV3, a 7,0 bits por peso. La etiqueta qwen3_5 indica que el modelo base pertenece a la familia Qwen 3.5, una arquitectura transformer con soporte conversacional, aunque la model card no proporciona detalles sobre el número de capas, atención lineal, memoria o innovaciones específicas del modelo base.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base recibió RLHF, DPO o fases de razonamiento. Tampoco se documenta ninguna innovación técnica más allá del formato de cuantización EXL3, diseñado para ejecución de alto rendimiento en GPUs NVIDIA mediante kernels específicos.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline declarado: text-generation, conversacional).
- Razonamiento y generación de código: presumible de la familia Qwen 3.5, pero no confirmado en la model card.
- Tool calling y uso en agentes: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).
- Modo de razonamiento con etiquetas think: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Chatbot conversacional con cuantización de bajo coste: el formato EXL3 a 7,0 bpw permite cargar el modelo en GPUs con menos VRAM que la versión en precisión completa, manteniendo una calidad intermedia entre 4 y 8 bits para asistencia de texto en producción.
- Prototipado de aplicaciones conversacionales: al derivar de un modelo de 9B, el coste computacional en inferencia es reducido, adecuado para pruebas de flujos multi-turno antes de escalar a modelos mayores.
- Despliegue en GPU de consumo o en nodos edge: el tamaño del repo (9,9 GB) lo hace viable en GPUs con 12-16 GB de VRAM, permitiendo ejecución local con exllamav3.
- Generación de texto con latencia ajustada: los kernels de ExLlamaV3 están orientados a throughput alto, por lo que el modelo es adecuado para tareas de generación con exigencia de baja latencia.
- Evaluación de cuantizaciones EXL3: dado que es una cuantización de un modelo publicado, sirve para comparar la degradación de calidad frente a otras cuantizaciones (4, 6 u 8 bpw) del mismo base.
- Aplicaciones con requisitos de licencia permisiva: la licencia Apache 2.0 declarada facilita la integración en productos comerciales sin obligaciones de atribución específicas más allá de las del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 9,9 GB de pesos más el overhead de EXL3 (caché KV según contexto). Se recomienda al menos 12 GB de VRAM para una ventana de contexto moderada; con contexto largo, 16 GB o más.
- GPUs recomendadas: NVIDIA RTX 3090/4090 (24 GB), A10G, L4, A100 o H100 como opciones de servidor.
- Cabe en GPU de consumo: sí, en modelos con 12-16 GB de VRAM o superiores (RTX 3060 12 GB, RTX 4070 Ti Super, RTX 4090, etc.), dependiendo de la longitud de contexto configurada.
- Opciones de despliegue: ExLlamaV3 (librería declarada), y a través de servidores compatibles como TabbyAPI u otros que integren exllamav3. No hay indicación de soporte GGUF/llama.cpp ni vLLM/TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ajax-9B-EXL3-7.0bpw | no disponible | no disponible | EXL3 7.0 bpw | Apache 2.0 | Gated (Hugging Face) |
| pewdsiepie/Ajax-9B (base) | 9B (según nombre) | no disponible | Precisión completa u otras | no disponible | no disponible |
| Otras cuantizaciones de Ajax-9B | 9B (según nombre) | no disponible | no disponibles | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede dificultar la automatización de pipelines de CI/CD.
- Model card incompleta: no documenta idiomas, contexto, parámetros exactos, dataset ni proceso de entrenamiento; se recomienda consultar el repo base pewdsiepie/Ajax-9B para obtener esa información.
- Degradación por cuantización: al ser una cuantización de 7,0 bpw, puede existir pérdida de calidad frente a la versión original, especialmente en tareas de razonamiento y código; la magnitud no está documentada.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni mitigaciones específicas.
- Licencia: Apache 2.0 declarada en el repo, pero conviene verificar que el modelo base no imponga restricciones adicionales (por ejemplo, Qwen 3.5 puede tener términos propios) antes de uso comercial.
- Formato limitado: solo compatible con exllamav3, lo que restringe las opciones de despliegue en comparación con formatos como GGUF o FP16.
- Idioma: al no declararse idiomas soportados, el rendimiento en castellano no está garantizado.
- Uso de parámetros: el recuento de parámetros no está verificado; no se debe inferir el tamaño ni la VRAM a partir de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Ajax-9B-EXL3-7.0bpw
- Modelo base: https://huggingface.co/pewdsiepie/Ajax-9B (no verificado en la búsqueda)
- Librería exllamav3: https://github.com/turboderp-org/exllamav3 (no verificado en la búsqueda)
- Otros enlaces, papers o demos: no disponibles en la información proporcionada.
