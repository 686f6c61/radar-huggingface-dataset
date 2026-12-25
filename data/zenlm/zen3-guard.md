# zenlm/zen3-guard

## Resumen

zen3-guard es un modelo de seguridad de contenido y guardarraíles de política publicado por Zen LM, proyecto co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. Se presenta como parte de la suite de seguridad de Zen LM y está orientado a moderación y clasificación de contenido, aunque el pipeline declarado en el Hub es `text-generation` y la arquitectura de pesos subyacente es Granite.

Según la model card, se trata de un checkpoint de utilidad o archivístico ("legacy / archival or utility checkpoint") dentro del catálogo de Zen LM, no certificado como modelo estrella de generación de texto. La ficha del Hub indica etiquetas de `text-classification`, `safety`, `moderation` y `content-classification`, además de `text-generation`, lo que sugiere un uso mixto como generador de veredictos y clasificador.

El modelo tiene 5.779.996.672 parámetros en pesos completos (aproximadamente 5,78 mil millones), licencia Apache-2.0, soporte de idioma inglés y un tamaño de repositorio de 11,6 GB. Su relevancia actual es limitada: apenas registra 18 descargas y 0 "likes", y la propia documentación redirige a los modelos activos `zenlm/zen7-35b-a3b` y `zenlm/zen6-nano`. La longitud de contexto no está indicada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Granite (según etiqueta `granite` del Hub); estructura interna no disponible |
| Parametros totales | 5.779.996.672 (~5,78 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente bf16/fp16 por el tamaño del repo) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (library `transformers`) |

## Arquitectura y entrenamiento

La información disponible solo indica que el modelo pertenece a la familia Granite y que se sirve mediante la librería `transformers` con la clase `AutoModelForCausalLM`, lo que implica una arquitectura transformer autorregresiva. No se documentan en la tarjeta detalles sobre número de capas, dimensión oculta, mecanismo de atención, ni si emplea alguna innovación concreta (atención lineal, decodificación especulativa, etc.).

Tampoco se detallan los datos de entrenamiento: no hay cifras de tokens, composición del dataset, ni referencia a etapas de ajuste como SFT, RLHF o DPO. La model card únicamente describe el propósito funcional (guardarraíles de contenido y políticas de seguridad) y la organización responsable, sin información técnica sobre el proceso de entrenamiento.

## Capacidades

- Evaluación de seguridad de contenido: el modelo está orientado a tareas de moderación y clasificación de contenido dentro de la suite de seguridad de Zen LM.
- Generación de texto: el pipeline declarado en el Hub es `text-generation`, con carga mediante `AutoModelForCausalLM`.
- Clasificación de contenido: las etiquetas del Hub incluyen `text-classification` y `content-classification`, lo que sugiere salida en forma de decisión o categoría de seguridad.
- Soporte de idioma: únicamente inglés.
- Tool calling / function calling: no disponible en la documentación.
- Capacidades de agente y razonamiento multi-paso: no disponibles; el modelo se presenta como checkpoint de utilidad, no como modelo agéntico.
- Capacidades multimodales, de visión o audio: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible en la documentación.

## Casos de uso

- Filtrado de salida en pipeline de generación: usar zen3-guard como segunda etapa que evalúe las respuestas de un modelo generativo antes de mostrarlas al usuario, bloqueando o marcando contenido que viole política. Es adecuado por su enfoque explícito en seguridad y su licencia permisiva.
- Moderación de comentarios en plataformas UGC: clasificar entradas de usuarios en foros, chats o secciones de comentarios para detectar contenido dañino, con API de `transformers` y despliegue sencillo.
- Guardarraíl de entrada en aplicaciones de atención al cliente: revisar los mensajes del usuario antes de pasarlos al sistema de respuesta, reduciendo la superficie de ataques de prompt injection o solicitudes abusivas.
- Pre-filtrado en sistemas de revisión humana: priorizar la cola de moderadores etiquetando casos de riesgo alto y bajo, de modo que los humanos solo revisen los dudosos.
- Cumplimiento de políticas en plataformas educativas: detectar contenido inapropiado en herramientas de tutoría o foros académicos en inglés.
- Investigación en evaluación de seguridad: servir como baseline de guardarraíl en estudios comparativos de moderación, al ser un checkpoint abierto con licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos completos en bf16/fp16 (5,78 B de parámetros) se requieren aproximadamente 11,6 GB de VRAM solo para los pesos; en cuantización de 8 bits alrededor de 6 GB y en 4 bits alrededor de 3-3,5 GB, más overhead de activaciones y KV cache (valores estimados, no confirmados por el autor).
- GPU recomendadas: A100, H100 o L40S para servicio con concurrencia y bf16; en el ámbito de consumo, tarjetas con 24 GB como RTX 3090 o RTX 4090 pueden cargar el modelo en bf16 con margen ajustado.
- Cabe en GPU de consumo: sí, con cuantización (8 o 4 bits) cabe en tarjetas de 8-12 GB como RTX 3060/4060; en bf16 completo requiere al menos 16 GB de VRAM reales.
- Opciones de despliegue: `transformers` es el camino documentado en la tarjeta; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Al ser un checkpoint safetensors de Granite, en la práctica podría exportarse a GGUF o servirse con vLLM/TGI, pero no está soportado oficialmente en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento / disponibilidad |
|---|---|---|---|---|
| zen3-guard | ~5,78 B | No disponible | Apache-2.0 | Sin benchmarks; 18 descargas, 0 likes |
| Llama Guard 3 (1B / 8B) | 1 B / 8 B | No disponible en la ficha | Licencia community de Meta (no Apache) | Referente estándar en guardarraíles, ampliamente utilizado |
| Granite Guardian (IBM) | ~2 B / ~8 B | No disponible en la ficha | Apache-2.0 | Modelo de moderación de la misma familia Granite que zen3-guard |

La comparación se limita a categoría, tamaño y licencia; no hay datos de rendimiento de zen3-guard que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Estado legacy: la model card lo declara explícitamente como checkpoint archivístico o de utilidad, no certificado para generación de texto de referencia. Para producción conviene evaluar alternativas activas de la misma serie.
- Solo inglés: el soporte de idiomas se limita a `en`, por lo que en castellano no hay garantías de calidad.
- Riesgo de alucinación y falsos positivos/negativos: como clasificador de seguridad no se han publicado métricas de precisión, recall ni tasas de error; no debe unirse como único filtro en entornos sensibles.
- Sesgos: no hay documentación sobre sesgos de contenido, tratamiento de grupos demográficos o sesgo lingüístico/cultural; al estar entrenado en inglés, puede degradar en variedades dialectales o contenido mixto.
- Restricciones de licencia: Apache-2.0 permite uso comercial y derivados, pero conviene revisar `LICENSE` y `NOTICE` del repositorio por requisitos de atribución.
- Uso dual: al ser un modelo abierto de moderación, los adversarios pueden inspeccionar sus criterios para diseñar evasiones; no confiar en él como medida de seguridad robusta frente a atacantes adaptativos.
- Advertencia de contexto: al no estar documentada la ventana de contexto, no es seguro usarlo con entradas largas (conversaciones extensas o documentos largos) sin validación empírica.
- Adopción baja: las cifras del Hub (18 descargas) indican poca validación comunitaria en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen3-guard
- Zen LM: https://zenlm.org
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Modelo estrella de texto y código agéntico citado en la tarjeta: https://huggingface.co/zenlm/zen7-35b-a3b
- Modelo estrella nano citado en la tarjeta: https://huggingface.co/zenlm/zen6-nano
- Perfiles de liderazgo citados: https://www.linkedin.com/in/antje-worring/ y https://www.linkedin.com/in/zeekay/
