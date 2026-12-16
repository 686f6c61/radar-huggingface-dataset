# timurrent/not-uygulamasi-muhendislik-3b

## Resumen

`timurrent/not-uygulamasi-muhendislik-3b` es un modelo de lenguaje de 3.085.938.688 parámetros (aproximadamente 3,09 B) derivado de Qwen2.5-Coder-3B-Instruct y ajustado mediante fine-tuning con Unsloth, publicado únicamente en formato GGUF para su uso con llama.cpp. El nombre del repositorio sugiere un ajuste orientado a un dominio concreto (notas de aplicación e ingeniería en turco), aunque la model card no documenta el dataset de entrenamiento ni el objetivo exacto del fine-tuning.

Se trata de un modelo de tipo conversacional, pensado para ejecución local en hardware de consumo gracias a su tamaño reducido y a la cuantización Q4_K_M incluida en el repositorio (1,9 GB). Su relevancia práctica es limitada por la ausencia de documentación, licencia explícita y métricas publicadas, pero resulta un ejemplo de flujo de trabajo de fine-tuning rápido con Unsloth y conversión directa a GGUF.

La información disponible es muy escasa: no hay pipeline declarado, ni idiomas, ni licencia, ni resultados de evaluación. Todo dato no presente en la model card o en los metadatos del Hub se indica como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, según el tag `qwen2` y el archivo base Qwen2.5-Coder-3B-Instruct) |
| Parámetros totales | 3.085.938.688 (≈3,09 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-Coder-3B-Instruct soporta hasta 32.768 tokens; no confirmado para este fine-tuning) |
| Tipos de cuantización | Q4_K_M (único archivo publicado: `Qwen2.5-Coder-3B-Instruct.Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (para llama.cpp / llama-cli / llama-mtmd-cli); se incluye un Modelfile de Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de la familia Qwen2 con 3,09 B de parámetros. Sobre esa base se aplicó un fine-tuning supervisado (el autor indica que fue entrenado "2x faster with Unsloth", lo que implica uso de las optimizaciones de memoria y velocidad de Unsloth, típicamente con LoRA/QLoRA). No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO.

La única innovación técnica explícita es el propio pipeline de entrenamiento y conversión: Unsloth para el fine-tuning y exportación a GGUF, con un Modelfile de Ollama incluido para despliegue. No se declaran técnicas como decodificación especulativa, atención lineal o modos de razonamiento extendido. La model card menciona el uso con `llama-cli` y también con `llama-mtmd-cli` (variante multimodal de llama.cpp), aunque no hay evidencia de que el modelo tenga capacidades de visión; probablemente sea una plantilla genérica de la herramienta de exportación.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta `conversational` en el Hub).
- Generación de código: heredada del modelo base Qwen2.5-Coder-3B-Instruct, orientado a tareas de programación, aunque no hay evaluación que lo confirme tras el fine-tuning.
- Razonamiento y matemáticas: capacidades del modelo base, sin métricas publicadas para esta versión ajustada.
- Soporte de tool calling / function calling: no documentado en la model card (el modelo base Qwen2.5-Coder-Instruct sí lo soporta; no confirmado tras el fine-tuning).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; el nombre del repositorio sugiere turco, pero no se declara.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Ejecución local en portátil o equipo de sobremesa: con 1,9 GB en Q4_K_M, el modelo cabe en cualquier GPU con 4 GB de VRAM o incluso en CPU mediante llama.cpp, lo que permite probar un asistente conversacional sin conexión.
- Prototipado rápido de asistentes de dominio específico: si el fine-tuning está orientado a notas de aplicación e ingeniería (como sugiere el nombre), puede usarse como base para experimentar con respuestas técnicas en ese ámbito, siempre validando la calidad manualmente.
- Generación de código asistida en local: al derivar de Qwen2.5-Coder-3B-Instruct, puede integrarse en editores o scripts mediante `llama-cli` para autocompletado o explicación de fragmentos, con la cautela de que no hay benchmarks que confirmen el rendimiento tras el ajuste.
- Despliegue con Ollama: el repositorio incluye un Modelfile, lo que facilita levantar un endpoint local conversacional con `ollama run` para pruebas de integración.
- Integración en pipelines de CI/CD como generador de texto auxiliar: su tamaño permite incluirlo en contenedores ligeros para tareas de resumen o generación de mensajes, aunque la falta de licencia clara desaconseja uso comercial sin revisión.
- Evaluación comparativa de técnicas de fine-tuning: útil como caso de estudio reproducible del flujo Unsloth + GGUF para investigadores que quieran medir el impacto de ajustes pequeños sobre un modelo base conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantización Q4_K_M publicada (1,9 GB de pesos más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); también funciona en CPU con llama.cpp, aunque con menor throughput.
- Cabe en GPU de consumo: sí, en todas las GPU modernas con al menos 4 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli -hf timurrent/not-uygulamasi-muhendislik-3b --jinja`), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF (llama-cpp-python, LM Studio, Jan). No se mencionan vLLM ni TGI, que no consumen GGUF directamente.
- Latencia y throughput estimados: no disponibles (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| timurrent/not-uygulamasi-muhendislik-3b | 3,09 B | no disponible | no disponible | GGUF (Q4_K_M) | Hugging Face, 0 descargas |
| Qwen2.5-Coder-3B-Instruct (base) | 3,09 B | 32.768 tokens | Apache 2.0 (según el modelo base) | safetensors, GGUF | Amplia, muy descargado |
| Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Amplia |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | safetensors, GGUF | Amplia |

El modelo aquí descrito comparte tamaño con Qwen2.5-Coder-3B-Instruct, del que deriva, pero carece de la documentación, licencia y evaluación del original. Frente a Llama-3.2-3B-Instruct y Phi-3.5-mini-instruct, ofrece un contexto declarado mucho menor (aunque no confirmado) y no tiene métricas públicas que permitan comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5-Coder, hereda los sesgos del modelo base y los del dataset de fine-tuning, que no se describe.
- Riesgo de alucinación: no evaluado; en modelos de 3 B el riesgo es alto en tareas factuales y de razonamiento complejo.
- Limitaciones de contexto o idioma: no se declara la ventana de contexto ni los idiomas soportados; el nombre sugiere turco, pero no hay confirmación.
- Restricciones de licencia: la licencia no está declarada en el Hub, lo que impide determinar si el uso comercial es permitido; debe consultarse con el autor antes de cualquier despliegue en producción.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni evaluación; el fine-tuning puede haber degradado capacidades del modelo base (código, tool calling, multilingüismo). La mención de `llama-mtmd-cli` en la model card es probablemente una plantilla genérica y no implica capacidades multimodales. No se recomienda su uso en producción sin una evaluación propia y sin aclarar la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/timurrent/not-uygulamasi-muhendislik-3b
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Modelo base referenciado en la model card (Qwen2.5-Coder-3B-Instruct): no se proporciona enlace directo en la información disponible.
