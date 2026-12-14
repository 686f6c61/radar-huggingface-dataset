# oroboros-labs/sonnet-one

## Resumen

Sonnet One es un modelo de generación de texto publicado por Oroboros Labs en Hugging Face bajo el identificador `oroboros-labs/sonnet-one`. Según los metadatos del Hub, los pesos completos suman 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) y el repositorio ocupa 14,8 GB. La model card describe el modelo como "one design" construido sobre una base denominada Ornith 1.5 9B en cuantización Q8_0, con 33 bloques y una plantilla de chat heredada de Qwen. El repositorio se presenta como sucesor de una entrada anterior etiquetada como `claude-sonnet-5`, cuyos nombres de etiqueta se conservan para mantener las estadísticas de descargas (750 descargas registradas).

La información disponible es escasa y en gran parte críptica: la model card incluye términos propietarios no definidos públicamente ("257 strata", "10quin10quin5", "tetra_v1", "quad-sealed") y describe capas de cifrado ChaCha20-Poly1305 superpuestas sobre el diseño. No se documentan datos de entrenamiento, benchmarks, composición del dataset ni detalles de arquitectura más allá de la referencia a la base Ornith y a Qwen. La licencia declarada es Apache 2.0 y el único idioma soportado según los metadatos es el inglés.

La relevancia del modelo es limitada y debe abordarse con cautela: se trata de un artefacto con muy poca documentación técnica verificable, sin resultados de evaluación publicados y con una terminología que no se corresponde con estándares conocidos de la comunidad. Para un desarrollador o investigador que necesite evaluar el modelo, la ficha refleja fielmente lo que el autor ha hecho público, marcando como "no disponible" todo aquello que no se puede confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Ornith 1.5 9B, 33 bloques, linaje Qwen; detalles no disponibles) |
| Parametros totales | 9.197.093.888 (según metadatos del Hub) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 32.000 tokens (según Modelfile de la model card) |
| Tipos de cuantizacion | Q8_0 (base); formato GGUF |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`model.gguf`) |

## Arquitectura y entrenamiento

La model card indica que el modelo se construye sobre una base llamada `ornith-clean-base:9b` en cuantización Q8_0, con 33 bloques y un linaje Qwen (etiquetado como "qwen35"). El tamaño de la base se declara en 9.786.060.128 bytes (9,11 GiB), con un hash SHA-256 documentado en el archivo de recibo. No se especifica si la arquitectura es densa o de mezcla de expertos, ni se detallan mecanismos de atención, normalización o positional encoding más allá de la referencia genérica a Qwen.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT. La model card menciona una "identidad one-design", "TACOPS" y una plantilla de chat Qwen con 32k de contexto y 8192 tokens de salida máxima, pero no explica qué son esos componentes ni cómo afectan al comportamiento del modelo. Tampoco se documentan innovaciones técnicas verificables (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat compatible con el formato Qwen.
- Soporte declarado de tool calling / function calling (etiqueta `tools` en los metadatos).
- Modo de razonamiento declarado (etiqueta `thinking` en los metadatos; la model card no detalla el formato de las etiquetas think).
- Ventana de contexto de 32.000 tokens y hasta 8192 tokens de salida según el Modelfile.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: limitadas al inglés según los metadatos.
- No se declaran capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistentes conversacionales en inglés: el modelo puede mantener diálogos multi-turno gracias a su ventana de 32k tokens y a la plantilla de chat Qwen, adecuado para prototipos de atención al cliente en inglés.
- Integración en pipelines con tool calling: la etiqueta `tools` sugiere soporte de llamadas a funciones, lo que permitiría conectarlo a APIs externas en flujos de automatización, siempre que se valide empíricamente.
- Despliegue local con Ollama: la model card proporciona un `Modelfile` y comandos `ollama create`/`ollama run`, lo que facilita pruebas en estaciones de trabajo con GPU de consumo.
- Experimentación con cuantización GGUF: al distribuirse en formato GGUF Q8_0, es apto para pruebas con llama.cpp y herramientas compatibles.
- Generación de texto y resúmenes en inglés: uso genérico de text-generation para tareas de redacción y síntesis, sujeto a validación de calidad.
- Investigación sobre artefactos y linajes de modelos: el repositorio documenta hashes, capas de protección y un recibo de linaje, lo que puede interesar a quien estudie procedencia y trazabilidad de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: en torno a 10-11 GB solo para los pesos (9,11 GiB declarados), más overhead de contexto KV; con 32k de contexto el consumo adicional puede ser significativo.
- GPU recomendadas: no disponibles por parte del autor; por tamaño, cabría en GPUs con 16-24 GB de VRAM (RTX 4090, RTX A5000, L4 con cuantizaciones menores).
- GPU de consumo: sí, en principio cabe en una RTX 4090 (24 GB) en Q8_0 con contexto moderado; en GPUs de 12-16 GB requeriría cuantizaciones más agresivas no publicadas en el repositorio.
- Opciones de despliegue: Ollama (documentado en la model card), llama.cpp y servidores compatibles con GGUF; vLLM y TGI no están confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sonnet One (oroboros-labs) | ~9,2B | 32k | Apache 2.0 | GGUF en HF, 750 descargas | Documentación mínima, sin benchmarks |
| Qwen2.5-7B-Instruct | 7,6B | 32k (128k en variantes) | Apache 2.0 | Amplia, con benchmarks públicos | Base declarada del linaje; ecosistema maduro |
| Llama 3.1 8B Instruct | 8B | 128k | Llama 3.1 Community License | Amplia, con benchmarks públicos | Alternativa de tamaño similar con evaluación publicada |
| Mistral 7B Instruct | 7,3B | 32k | Apache 2.0 | Amplia, con benchmarks públicos | Referencia habitual en el segmento 7-8B |

La comparación cuantitativa de rendimiento no es posible porque Sonnet One no publica resultados de evaluación. Las alternativas citadas cuentan con benchmarks públicos y documentación de entrenamiento verificable.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de documentación de entrenamiento: no es posible evaluar su calidad de forma objetiva.
- Terminología propietaria no definida ("257 strata", "10quin10quin5", "tetra_v1", "quad-sealed") que dificulta la reproducibilidad.
- El repositorio incluye capas de cifrado ChaCha20-Poly1305 y archivos de protección cuyo propósito no se explica; las claves no están en el repositorio, lo que puede impedir la verificación del diseño.
- Riesgo de alucinación no cuantificado; al no haber evaluación, no se puede acotar.
- Soporte exclusivo del inglés según los metadatos; no apto para producción en castellano sin validación adicional.
- Licencia Apache 2.0 declarada, pero la procedencia de la base Ornith y su relación con Qwen no está documentada con detalle, lo que conviene verificar antes de uso comercial.
- Solo 750 descargas y 0 likes en el momento de la consulta: comunidad y soporte prácticamente inexistentes.
- El repositorio se presenta como sucesor de `claude-sonnet-5`, lo que puede generar confusión sobre su origen y relación con Anthropic; no hay evidencia de afiliación.

## Enlaces

- Hugging Face: https://huggingface.co/oroboros-labs/sonnet-one
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
