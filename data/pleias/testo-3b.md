# PleIAs/testo-3b

## Resumen

Testo-3B es un checkpoint temprano de un modelo de lenguaje de 3B parámetros desarrollado por Pleias, un laboratorio de IA centrado en eficiencia de datos y modelos de razonamiento verticales para empresas. El modelo se presenta como un trabajo en curso (de ahí el nombre "testo", masa en ruso) y está pensado para experimentación, no como un producto final.

La arquitectura es híbrida: combina 36 capas de Gated DeltaNet con 12 capas de atención clásica, lo que reduce drásticamente el coste de memoria en contextos largos (solo 12 de las 48 capas mantienen caché KV). Se entrenó desde cero con 70.000 millones de tokens del dataset sintético SYNTH de Pleias y después se ajustó con datos sintéticos de tool calling y documentos largos.

Su relevancia radica en que ofrece capacidades poco habituales en un modelo de 3B: llamada a herramientas desde esquema JSON, razonamiento configurable por el usuario (bajo, medio, alto), soporte de documentos de hasta 32k tokens y cobertura en nueve idiomas europeos, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 36 capas Gated DeltaNet + 12 capas de atención (48 capas totales) |
| Parametros totales | 2,96B (3,47B en el fichero safetensors por padding de cabezas para vLLM) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF disponible en PleIAs/testo-3b-GGUF (niveles no especificados en la información disponible) |
| Idiomas soportados | Inglés, francés, alemán, español, italiano, portugués, neerlandés, griego y danés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento

Testo-3B emplea una arquitectura híbrida que alterna capas de Gated DeltaNet (una variante de atención lineal con estado recurrente) con capas de atención estándar. De las 48 capas totales, 36 son Gated DeltaNet y solo 12 mantienen caché KV, lo que reduce el consumo de memoria en peticiones largas: una solicitud de 32k tokens requiere aproximadamente 0,9 GB de memoria, unas 4 veces menos que el mismo modelo con atención completa.

El entrenamiento se realizó desde cero sobre 70.000 millones de tokens del dataset sintético SYNTH de Pleias (arXiv:2609.37891), seguido de un ajuste fino con datos sintéticos de tool calling y documentos largos. No se detalla en la información disponible si hubo fases de RLHF o DPO, ni la composición exacta del dataset más allá de su origen sintético. El modelo expone un mecanismo de "fuerza de razonamiento" configurable (bajo, medio, alto) gestionado por la plantilla de chat: por defecto es bajo cuando se proporcionan herramientas y medio en caso contrario.

## Capacidades

- Generación de texto conversacional en nueve idiomas europeos.
- Llamada a herramientas (tool calling / function calling) a partir de esquemas JSON.
- Razonamiento con intensidad configurable (bajo, medio, alto) mediante la plantilla de chat.
- Respuesta a preguntas sobre documentos de hasta 32k tokens.
- Razonamiento multi-paso orientado a agentes.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con los parsers de vLLM para tool calling (`hermes`) y razonamiento (`qwen3`).
- No se mencionan capacidades de visión, audio ni modo thinking explícito más allá del control de fuerza de razonamiento.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32k tokens de contexto y puede invocar herramientas (consultar pedidos, abrir tickets) mediante esquemas JSON, lo que permite integrarlo en flujos de soporte con acciones reales.
- Asistente documental para empresas: responde preguntas sobre documentos largos de hasta 32k tokens con un coste de memoria de ~0,9 GB por petición, adecuado para desplegar en infraestructura modesta con muchos usuarios concurrentes.
- Agentes de automatización de tareas: su soporte de tool calling y razonamiento multi-paso lo hace apto para pipelines donde el modelo decide qué herramienta invocar y encadena varias llamadas.
- Generación de código asistida por herramientas: puede integrarse en entornos de desarrollo que expongan herramientas de búsqueda, ejecución o documentación vía JSON schema.
- Procesamiento multilingüe en Europa: cubre nueve idiomas (incluidos griego y danés) para clasificación, resumen o extracción en entornos con requisitos de soberanía de datos.
- Prototipado de agentes con presupuesto de cómputo reducido: al ser un modelo de 3B con cuantización GGUF, permite experimentar en LM Studio, Ollama o llama.cpp sin GPU de gama alta.
- Búsqueda aumentada (RAG) con contexto largo: la ventana de 32k tokens y el bajo coste de caché KV facilitan incluir varios documentos recuperados en una sola petición.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan Testo-3B con Baguettotron-600M:

| Metrica | Baguettotron-600M | Testo-3B |
|---|---|---|
| Tokens de entrenamiento | 158B | 70B |
| Opción múltiple (22 tareas) | 42,2 | 44,2 |
| Preguntas abiertas (8 conjuntos) | 24,3 | 26,5 |
| Respuestas cara a cara, porcentaje preferido (15% empates) | 38% | 48% |
| Llamadas a herramientas (BFCL non-live) | 0 | 61 |
| Preguntas sobre documento de 32k tokens | demasiado largo | 37 |

No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (bf16/fp16) el modelo de ~3B parámetros requiere aproximadamente 6-7 GB de VRAM; con cuantización GGUF de 4 bits se reduce a unos 2-3 GB.
- Memoria por petición en contexto largo: ~0,9 GB para 32k tokens gracias a las solo 12 capas con caché KV.
- GPU recomendadas: cualquier GPU con 8 GB o más para bf16 (RTX 3070/4060 en adelante); para cuantización 4-bit basta con 4 GB (RTX 3050, GTX 1660 con 6 GB). En servidor, A100, H100 o L40S para alto throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; en cuantización 4-bit también en GPUs de 4-6 GB.
- Opciones de despliegue: vLLM 0.35 o superior (recomendado, con `--enable-auto-tool-choice --tool-call-parser hermes --reasoning-parser qwen3`), LM Studio, Ollama y llama.cpp mediante los ficheros GGUF de PleIAs/testo-3b-GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Parámetros de generación recomendados: temperatura 0.1 y sin penalización de repetición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Testo-3B | 2,96B (híbrido DeltaNet/atención) | 32k | Apache 2.0 | Tool calling, 9 idiomas, razonamiento configurable |
| Baguettotron-600M | 600M | no disponible | no disponible | Mismo laboratorio; peor en tool calling (0 vs 61 en BFCL non-live) y en documentos de 32k |
| Alternativas de ~3B de otros laboratorios | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La única comparativa con datos concretos disponible es frente a Baguettotron-600M del propio Pleias. No hay información suficiente para comparar con modelos de otros laboratorios de tamaño similar.

## Limitaciones y advertencias

- Es un checkpoint temprano y en desarrollo ("la masa aún tiene que subir"), no un modelo final listo para producción crítica.
- Puede inventar hechos sobre temas que no conoce bien; el autor recomienda darle una herramienta de búsqueda para que responda desde la fuente.
- No conoce su propio nombre; si es relevante, debe indicarse en el prompt de sistema.
- El fichero safetensors muestra 3,47B parámetros por padding de cabezas para vLLM, aunque el modelo real tiene 2,96B; hay que tenerlo en cuenta al planificar memoria.
- El control de fuerza de razonamiento se gestiona mediante la plantilla de chat; cambios manuales en el prompt pueden alterar el comportamiento esperado.
- Licencia Apache 2.0: permite uso comercial, pero el dataset SYNTH debe citarse (arXiv:2609.37891).
- Cobertura lingüística limitada a nueve idiomas europeos; no se documenta rendimiento fuera de ese conjunto.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan evaluar su rendimiento frente a modelos de referencia del sector.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PleIAs/testo-3b
- GGUF: https://huggingface.co/PleIAs/testo-3b-GGUF
- Blog post: https://pleias.ai/blog/testo
- Dataset SYNTH: https://huggingface.co/datasets/PleIAs/SYNTH
- Paper SYNTH: https://arxiv.org/abs/2609.37891
- Web de Pleias: https://pleias.ai/
- Sobre Pleias: https://pleias.ai/about
- Perfil de PleIAs en Hugging Face: https://huggingface.co/PleIAs
- Artículo sobre Pleias y Common Corpus: https://www.leptidigital.fr/actualites/common-corpus-pleias-54783/
- LinkedIn de Pleias: https://www.linkedin.com/company/pleias
