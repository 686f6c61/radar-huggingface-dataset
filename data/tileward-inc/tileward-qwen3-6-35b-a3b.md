# Tileward-Inc/Tileward-Qwen3.6-35B-A3B

## Resumen

Tileward-Qwen3.6-35B-A3B es un modelo de generacion de texto de arquitectura Mixture-of-Experts (MoE) desarrollado por Tileward-Inc, derivado del modelo base Qwen/Qwen3.6-35B-A3B. Con 35.000 millones de parametros totales y un regimen de activacion dispersa, esta pensado para cargas de generacion de texto en produccion donde el coste por token activo importa tanto como la calidad de salida. La ficha del repositorio lo clasifica como modelo base cuantizado sobre Qwen, lo que indica un proceso de adaptacion o reempaquetado sobre los pesos originales.

El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones de atribucion mas alla de las habituales de la licencia, y esta disponible en Hugging Face con acceso restringido (gated): es necesario aceptar las condiciones del repositorio antes de descargar los pesos. El repositorio figura con 0 GB de tamano declarado y sin descargas ni valoraciones en el momento de la consulta, por lo que se trata de una publicacion reciente y practicamente sin adopcion registrada.

La relevancia de esta ficha es doble: por un lado, documenta una variante MoE de 35B con contexto presumiblemente amplio (heredado de la familia Qwen3.6) y licencia permisiva; por otro, advierte de que la informacion publica es muy limitada y de que los unicos datos de rendimiento disponibles son los declarados por el autor, no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles de capas no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio se describe como base_model:quantized) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (tamano del repo declarado: 0.0 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts, segun la etiqueta `moe` del repositorio y la nomenclatura del identificador (35B-A3B), que en la convencion de la familia Qwen indica 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. Esta configuracion permite un coste de computo por token comparable a un modelo denso de ~3B mientras se mantiene la capacidad de representacion de un modelo de 35B, lo que reduce el coste de inferencia y el consumo de VRAM en comparacion con un denso equivalente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF, DPO o ajuste supervisado adicionales sobre el modelo base Qwen/Qwen3.6-35B-A3B. Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, modos de razonamiento) mas alla de lo que herede del modelo base original. Cualquier afirmacion sobre el proceso de entrenamiento de Tileward-Inc seria especulativa y no se incluye aqui.

## Capacidades

- Generacion de texto autoregresiva en modo `text-generation`, segun el pipeline declarado.
- Razonamiento y respuesta a preguntas de conocimiento general, con un 82,8% de accuracy declarado en MMLU en configuracion de 5 ejemplos (few-shot).
- Capacidad multilingue: no documentada en la informacion disponible; no debe asumirse soporte de idiomas distintos del ingles sin verificacion.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multimodales (vision, audio): no documentadas; el pipeline es exclusivamente de texto.
- Modo de razonamiento explicito (etiquetas think): no documentado para esta variante.

## Casos de uso

- Generacion de texto a gran escala con coste controlado: gracias a la activacion dispersa (~3B activos sobre 35B totales), el modelo puede servir volumen alto de peticiones con un coste por token inferior al de un denso de 35B, adecuado para resumenes, redaccion y reescritura en batch.
- Respuesta a preguntas sobre documentacion tecnica: el rendimiento declarado en MMLU (82,8%) sugiere competencia en conocimiento general; puede integrarse en un pipeline RAG que inyecte contexto recuperado y use el modelo como generador final.
- Clasificacion y etiquetado de contenido a escala: tareas de extraccion de entidades, categorizacion y moderacion asistida donde el throughput importa mas que la latencia interactiva.
- Generacion asistida en herramientas internas: autocompletado de textos, borradores de correos y plantillas, siempre que se valide la calidad en el idioma objetivo antes de desplegar.
- Base para fine-tuning especifico de dominio: al publicarse con licencia Apache 2.0 y pesos abiertos (acceso gated), es viable ajustarlo sobre datos propios para sectores regulados o vocabulario especializado.
- Experimentacion e investigacion en arquitecturas MoE: util como punto de partida para estudiar tecnicas de cuantizacion y despliegue de modelos dispersos de 35B en infraestructura limitada.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card; no verificados de forma independiente.

| Benchmark | Configuracion | Metrica | Valor |
|---|---|---|---|
| MMLU | 5-shot | accuracy | 82,8 |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K, MMLU-Pro, MATH ni de evaluaciones multilingues. No se incluyen comparaciones numericas con otros modelos porque no hay datos verificables que las sustenten.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision al no conocerse el formato de pesos publicado. Como referencia orientativa para un MoE de 35B totales: en FP16 los pesos ocuparian del orden de 70 GB; en cuantizacion de 8 bits, unos 35 GB; en 4 bits, unos 18-20 GB, mas overhead de cache KV y buffers.
- GPU recomendadas: para FP16, un nodo con 2x A100 80 GB o 1x H100 80 GB; para cuantizacion de 4-8 bits, una unica A100 40 GB o L40S 48 GB resulta suficiente en la mayoria de configuraciones.
- GPU de consumo: en cuantizacion agresiva (4 bits) podria caber en una RTX 4090 de 24 GB, aunque con margen ajustado para contexto largo; no confirmado por el autor.
- Opciones de despliegue: vLLM y TGI para servido de alto throughput con soporte MoE; llama.cpp y Ollama para cuantizaciones GGUF en entornos locales, condicionado a que el autor publique dichos formatos (no confirmado).
- Latencia y throughput: no disponibles. La activacion de ~3B parametros por token deberia situar el throughput por encima de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| Tileward-Qwen3.6-35B-A3B | 35B (MoE) | no disponible (~3B por nomenclatura) | no disponible | Apache 2.0 | Gated en HF |
| Qwen3.6-35B-A3B (modelo base) | 35B (MoE) | no disponible | no disponible | segun model card original | Abierto en HF |
| Alternativas densas de ~30-35B | ~30-35B | 30-35B | variable | variable | variable |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se establece comparacion numerica. La comparacion mas directa es con el modelo base Qwen/Qwen3.6-35B-A3B, del que esta variante deriva y cuyas capacidades y contexto deberian heredar, aunque Tileward-Inc no documenta diferencias explicitas.

## Limitaciones y advertencias

- Informacion publica muy escasa: sin model card detallada, sin idiomas declarados, sin formato de pesos confirmado y con un tamano de repositorio declarado de 0.0 GB, lo que impide verificar el contenido real de la publicacion.
- Acceso restringido: requiere aceptar condiciones en Hugging Face; la disponibilidad puede cambiar o retirarse sin previo aviso.
- Benchmarks no verificados: el unico resultado (MMLU 82,8%) es declarado por el autor con `verified: false`; no debe citarse como dato independiente.
- Riesgo de alucinacion: inherente a los modelos generativos; sin evaluaciones de fidelidad publicadas no puede acotarse su magnitud.
- Sesgos: no documentados. Al desconocerse la composicion del dataset de entrenamiento y del ajuste, no es posible evaluar sesgos de genero, idioma o dominio.
- Cobertura idiomatica incierta: no se declaran idiomas soportados; el uso en castellano requiere evaluacion previa propia.
- Sin garantias de soporte: publicacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de mantenimiento activo ni de comunidad.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar las condiciones del gate y los terminos del modelo base Qwen para confirmar que la cadena de licencias es compatible con el despliegue previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Qwen3.6-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset MMLU referenciado: https://huggingface.co/datasets/cais/mmlu
