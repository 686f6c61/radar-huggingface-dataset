# PromptforceAI/niti-safety-9b

## Resumen

niti-safety-9b es un adaptador PEFT (LoRA) publicado por PromptforceAI sobre el modelo base empero-ai/Qwen3.8-9B-Distill. Su propósito declarado, según las etiquetas del repositorio, es el de clasificador de seguridad y moderación de contenido (safety, content-moderation, guardrail, classifier). Se trata, por tanto, de un modelo especializado en evaluar y filtrar texto, no de un modelo generativo de propósito general.

El repositorio es muy reciente (creado el 21 de noviembre de 2026 y actualizado un día después), acumula 38 descargas y ningún "like", y su acceso está restringido: requiere aceptar condiciones en Hugging Face. El tamaño del repo es de 0,2 GB, coherente con un adaptador LoRA y no con un modelo completo de 9 000 millones de parámetros.

La información pública disponible es muy limitada: no se detallan idiomas soportados, pipeline, datos de entrenamiento ni resultados de benchmarks. La licencia figura como "other", con la cadena "niti-safety-9b-evaluation" como identificador, lo que obliga a revisar los términos exactos antes de cualquier uso comercial. Todo lo que sigue se basa exclusivamente en los metadatos del repositorio; los campos no documentados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only (base: empero-ai/Qwen3.8-9B-Distill) |
| Parametros totales | No disponible (modelo base de 9B según nomenclatura; el adaptador ocupa 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, sin confirmar) |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | "other" (identificador: niti-safety-9b-evaluation); acceso restringido con aceptación de condiciones |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador PEFT en formato safetensors, pensado para cargarse junto al modelo base empero-ai/Qwen3.8-9B-Distill. El nombre del base sugiere una destilación de la familia Qwen3 con aproximadamente 9 000 millones de parámetros, pero no se confirma en la información disponible ni la arquitectura exacta (número de capas, dimensiones, atención) ni la configuración del adaptador (rango LoRA, alpha, módulos objetivo).

No se han publicado detalles sobre el dataset de entrenamiento, el número de tokens, la composición de las muestras de moderación, ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado específico para clasificación de seguridad. Tampoco se documentan innovaciones técnicas asociadas al adaptador. Toda la información sobre el proceso de entrenamiento debe considerarse no disponible.

## Capacidades

- Clasificación de seguridad y moderación de contenido, según las etiquetas del repositorio (safety, content-moderation, guardrail, classifier).
- Uso previsto como guardrail en pipelines de generación: filtrado de entradas y salidas de otros modelos.
- Capacidad generativa heredada del modelo base Qwen3.8-9B-Distill, aunque no está documentada ni validada para esta variante.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Moderación de entradas en un chatbot: el adaptador se interpone entre el usuario y el modelo generativo para clasificar el prompt como seguro o inseguro antes de procesarlo, aprovechando su naturaleza de clasificador especializado.
- Filtrado de salidas en producción: se evalúa la respuesta generada antes de mostrarla al usuario, bloqueando contenido dañino en aplicaciones de atención al cliente o asistentes internos.
- Guardrail en pipelines RAG: se clasifican los documentos recuperados y las respuestas sintetizadas para evitar que contenido tóxico o prohibido llegue al usuario final.
- Etiquetado y auditoría de datasets: uso del clasificador para revisar corpus de entrenamiento y detectar muestras problemáticas antes de reentrenar otros modelos.
- Moderación en comunidades y foros: integración en un servicio de backend que puntúa comentarios de usuarios en tiempo casi real y escala los casos dudosos a revisión humana.
- Cumplimiento normativo: registro de clasificaciones de seguridad para trazabilidad en despliegues sujetos a requisitos regulatorios de contenido, siempre que la licencia lo permita.
- Evaluación comparativa de modelos: uso como juez de seguridad en la comparación de salidas de distintos LLM durante la fase de selección de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB, pero requiere cargar el modelo base de 9B para funcionar; la VRAM necesaria la determina el base, no el adaptador.
- Estimación orientativa para el base de 9B en precisión completa (BF16): en torno a 18 GB de VRAM solo para pesos, más caché KV y overhead del runtime.
- En cuantización de 8 bits: aproximadamente 9-10 GB de VRAM; en 4 bits: aproximadamente 5-6 GB, dependiendo del backend.
- GPU de datacenter recomendadas: A100 (40/80 GB), H100, L40S; para servir con concurrencia alta se recomienda al menos 24 GB.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar el base en BF16 con margen limitado; RTX 3090 (24 GB) similar; tarjetas de 12-16 GB solo con cuantización de 4-8 bits.
- Despliegue: el adaptador es compatible con el ecosistema PEFT/Hugging Face Transformers; para servir se puede usar vLLM o TGI con soporte LoRA, o llama.cpp/Ollama si se fusiona y convierte el adaptador a GGUF.
- Latencia y throughput: no disponibles; dependen del base, del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PromptforceAI/niti-safety-9b | Base 9B + adaptador LoRA | No disponible | Clasificador de seguridad (guardrail) | "other", acceso restringido | Hugging Face (gated) |
| Llama Guard (Meta) | 8B (familia) | No disponible en esta ficha | Clasificador de seguridad | Licencia comunitaria Llama | Hugging Face |
| ShieldGemma (Google) | 2B y 9B | No disponible en esta ficha | Clasificador de seguridad | Términos de uso de Gemma | Hugging Face |
| WildGuard (Allen AI) | 7B | No disponible en esta ficha | Moderación y clasificación de seguridad | Licencia abierta (revisar) | Hugging Face |

La comparación cuantitativa con estas alternativas no es posible porque niti-safety-9b no publica benchmarks ni detalles de entrenamiento. Los tres modelos citados son referencias habituales en moderación de contenido y cuentan con documentación y evaluaciones públicas, a diferencia de esta variante.

## Limitaciones y advertencias

- Ausencia total de documentación sobre datos de entrenamiento, evaluación y sesgos: no es posible estimar su fiabilidad en producción.
- Riesgo de falsos positivos y falsos negativos desconocido; un clasificador de seguridad sin benchmarks publicados no debería desplegarse como único mecanismo de filtrado.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe aunque el base la tenga.
- Licencia "other" con identificador "niti-safety-9b-evaluation": es imprescindible leer los términos exactos; el uso comercial no está garantizado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la integración automatizada en CI/CD.
- Dependencia del modelo base empero-ai/Qwen3.8-9B-Distill: hereda sus sesgos, su ventana de contexto y sus limitaciones, además de requerir su descarga y aceptación de licencia.
- Madurez muy baja: 38 descargas, cero "like" y menos de dos días entre creación y última actualización; no hay evidencia de uso en producción.
- No se debe interpretar como sustituto de revisión humana en casos de alto riesgo (contenido legal, sanitario o de seguridad física).

## Enlaces

- Hugging Face: https://huggingface.co/PromptforceAI/niti-safety-9b
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
