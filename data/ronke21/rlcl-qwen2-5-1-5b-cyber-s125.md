# ronke21/rlcl-Qwen2.5-1.5B-cyber-s125

## Resumen

`ronke21/rlcl-Qwen2.5-1.5B-cyber-s125` es un fine-tuning del modelo Qwen2.5-1.5B publicado por el usuario ronke21 en Hugging Face. La nomenclatura del repositorio sugiere un experimento de *reinforcement learning with catastrophic forgetting mitigation* (RLCL) aplicado a un dominio "cyber", con un checkpoint identificado como `s125`. Los tags confirman que se trata de un modelo de generación de texto basado en la arquitectura Qwen2, con adaptadores LoRA fusionados en los pesos finales (`lora-merged`).

El modelo cuenta con 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) en precisión completa y un repositorio de 3,1 GB en formato safetensors. Es un modelo conversacional orientado a generación de texto, compatible con text-generation-inference y endpoints de Hugging Face. Su relevancia es limitada: se trata de un experimento académico o de investigación con cero descargas y cero likes en el momento de la consulta, sin model card pública detallada y con acceso restringido (gated).

No se dispone de información sobre el dataset de entrenamiento, la composición del corpus "cyber", la metodología RLCL concreta ni los resultados obtenidos. La ficha se limita a los metadatos verificables del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), según tag `qwen2` |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B, no confirmada en el repo) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-1.5B |
| Metodo de ajuste | LoRA fusionado (`lora-merged`) |
| Acceso | Restringido (gated) |
| Tamano del repo | 3,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-1.5B: un transformer decoder-only con atención por grupos de consultas (GQA) y las innovaciones estándar de la familia Qwen2.5. El tag `lora-merged` indica que se aplicó un ajuste fino con LoRA (Low-Rank Adaptation) y posteriormente se fusionaron los adaptadores en los pesos base, produciendo un checkpoint de pesos completos.

El nombre del repositorio (`rlcl-Qwen2.5-1.5B-cyber-s125`) sugiere un experimento de mitigación de olvido catastrófico mediante refuerzo (RLCL) sobre un dominio "cyber", con un checkpoint en el paso 125. No hay información pública sobre el dataset utilizado, el número de tokens de entrenamiento, la composición del corpus, si se aplicó RLHF o DPO, ni sobre hiperparámetros de LoRA (rango, alpha, capas objetivo). Tampoco se documenta ninguna innovación técnica específica más allá del propio método RLCL, que no está descrito en la información disponible.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Razonamiento y generación de código heredados de Qwen2.5-1.5B (capacidades del modelo base, no verificadas tras el ajuste).
- Soporte de tool calling / function calling: no confirmado en este checkpoint (el modelo base Qwen2.5 lo soporta, pero el ajuste LoRA puede haber alterado este comportamiento).
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingües: no confirmadas; el modelo base Qwen2.5 soporta múltiples idiomas, pero el ajuste específico puede haber degradado el rendimiento fuera del dominio "cyber".
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Dominio específico "cyber": presumiblemente reforzado por el ajuste, sin documentación pública de qué tareas concretas cubre.

## Casos de uso

- Investigación sobre olvido catastrófico: el checkpoint es útil como punto de comparación en estudios que evalúen cuánto conocimiento general de Qwen2.5-1.5B se retiene tras un ajuste LoRA en un dominio específico. Adecuado por su tamaño reducido y por la nomenclatura explícita del experimento.
- Evaluación de mitigación mediante RLCL: sirve para reproducir o contrastar resultados de métodos de refuerzo contra el olvido, comparando el checkpoint `s125` con otros pasos del mismo experimento.
- Prototipado de asistentes de ciberseguridad en entornos controlados: el ajuste "cyber" podría orientarse a consultas técnicas de seguridad, aunque no hay documentación que confirme la calidad en esta tarea.
- Fine-tuning adicional como base experimental: al ser un modelo de 1,5B con LoRA ya fusionado, puede servir como punto de partida para nuevos ajustes en dominios relacionados, siempre que se acepten las condiciones de acceso.
- Análisis de comportamiento conversacional en modelos pequeños: útil para estudiar cómo cambian los patrones de respuesta tras un ajuste de dominio en un modelo de 1,5B.
- Despliegue en entornos con recursos limitados: con 1,5B de parámetros, es viable en GPU de consumo (por ejemplo, RTX 3060 o superiores) para inferencia de texto, aunque la falta de cuantizaciones publicadas obliga a generarlas localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,1 GB de pesos más overhead de activaciones y KV cache, en torno a 4-5 GB en total.
- VRAM estimada en cuantización 8 bits: ~1,6-2 GB de pesos, ~2,5-3 GB totales.
- VRAM estimada en cuantización 4 bits (GGUF Q4): ~1 GB de pesos, ~1,5-2 GB totales.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). En cuantización 4 bits cabe en GPUs de 4 GB.
- Cabe en GPU de consumo: sí, en RTX 3060 6 GB o superiores en FP16; en GPUs de 4 GB con cuantización.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp y Ollama tras conversión a GGUF (no hay GGUF publicado, habría que generarlo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-1.5B-cyber-s125 | 1,5B | no disponible | no disponible | Gated, 0 descargas |
| Qwen/Qwen2.5-1.5B | 1,5B | 32.768 tokens (según model card oficial) | Apache 2.0 (según model card oficial) | Público, ampliamente usado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (según model card oficial) | Apache 2.0 (según model card oficial) | Público, ampliamente usado |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens (según model card oficial) | Llama 3.2 Community License | Público con aceptación de licencia |

El checkpoint de ronke21 no ofrece ventajas verificables frente al modelo base Qwen2.5-1.5B ni frente a Qwen2.5-1.5B-Instruct, que son públicos, están ampliamente evaluados y tienen licencia Apache 2.0. La única diferencia es el ajuste de dominio "cyber" y el método RLCL, sin documentación de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar de Qwen2.5-1.5B, arrastra los sesgos del modelo base, potencialmente amplificados por el ajuste de dominio.
- Riesgo de alucinación: no evaluado; los modelos de 1,5B tienen mayor tendencia a la alucinación que modelos de mayor tamaño, y el ajuste específico puede incrementarla en dominios fuera del entrenamiento.
- Limitaciones de contexto o idioma: no documentadas; el contexto y el multilingüismo pueden haberse degradado tras el ajuste LoRA.
- Restricciones de licencia: la licencia no está disponible en el repositorio, lo que impide determinar si el uso comercial está permitido. El acceso está restringido (gated) y requiere aceptar condiciones.
- Caveats para producción: cero descargas y cero likes indican que el modelo no ha sido validado por la comunidad. No hay model card detallada, ni benchmarks, ni cuantizaciones publicadas. No se recomienda su uso en producción sin una evaluación exhaustiva previa.
- El método RLCL y el significado de `s125` no están documentados; cualquier interpretación es especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-cyber-s125
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
