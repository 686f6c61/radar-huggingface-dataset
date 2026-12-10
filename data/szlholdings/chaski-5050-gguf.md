# SZLHOLDINGS/chaski-5050-GGUF

## Resumen
chaski-5050-GGUF es un artefacto de cuantización en formato GGUF (Q4_K_M) derivado del adaptador de origen SZLHOLDINGS/chaski-5050, publicado por SZLHOLDINGS. El modelo cuenta con 752.393.024 parámetros totales y está orientado a generación de texto conversacional, empaquetado para ejecutarse directamente en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm). La cuantización se produjo el 2 de diciembre de 2026 en el clúster Massed A6000 dentro de la "estate acceleration campaign 1".

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue, no de un modelo entrenado desde cero: la model card es explícita al señalar que no se ha publicado ninguna evaluación por cuantización ("no per-quant eval receipt") y que las afirmaciones de calidad deben validarse contra el adaptador de origen antes de usarlo en producción. La licencia Apache 2.0 se hereda del banner original.

El repositorio ocupa 0,5 GB y acumula 556 descargas, sin likes. La información pública disponible es escasa: no se documentan idiomas soportados, composición del dataset de entrenamiento ni resultados de benchmarks, por lo que esta ficha marca esos campos como "no disponible" de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje para generación de texto; arquitectura base no documentada en la model card) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de arranque de llama.cpp de la model card) |
| Tipos de cuantizacion | Q4_K_M (4-bit K-quant medium); el repo contiene el artefacto GGUF en esta cuantización |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto cuantizado); el adaptador de origen SZLHOLDINGS/chaski-5050 se distribuye por separado |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo de origen (transformer, MoE, SSM u otra), ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo fases de RLHF o DPO. El artefacto publicado es una cuantización Q4_K_M del adaptador SZLHOLDINGS/chaski-5050, generada el 2 de diciembre de 2026 en el clúster Massed A6000 dentro de la "estate acceleration campaign 1". Q4_K_M es un esquema de cuantización de 4 bits con escala K-quant de tipo medium, que la propia card describe como el punto estándar de equilibrio entre calidad y tamaño, con una reducción de tamaño de aproximadamente 4x frente a fp16 a cambio de un margen pequeño de precisión.

No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, modos de razonamiento, etc.). La card incluye un bloque de "receipts and provenance" que enlaza a un ledger de wave-logs y a un directorio de receipts del estate, pero no aporta detalles sobre el proceso de entrenamiento del modelo base.

## Capacidades
- Generación de texto conversacional: el pipeline declarado es text-generation y la card etiqueta el artefacto como "conversational".
- Ejecución en llama.cpp y runtimes compatibles con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm).
- Servido mediante API compatible con OpenAI a través de `llama-server` en el puerto 8080, lo que permite integrarlo con clientes OpenAI-compatible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso
- Despliegue local en estaciones de trabajo: al ocupar 0,5 GB en Q4_K_M y ejecutarse en llama.cpp, el modelo puede levantarse con `llama-server -m ./chaski-5050-GGUF-Q4_K_M.gguf -c 8192` en equipos de consumo sin necesidad de GPU de datacenter, lo que lo hace adecuado para prototipado rápido en local.
- Integración con clientes OpenAI-compatible: al exponer un endpoint `/v1` compatible con OpenAI, puede conectarse a herramientas que ya hablan ese protocolo (por ejemplo, frameworks de orquestación o interfaces de chat) sin adaptadores adicionales.
- Chat conversacional de contexto medio: con 8192 tokens de ventana configurados en el ejemplo de arranque, sirve para conversaciones multi-turno de extensión moderada en aplicaciones de asistente.
- Evaluación comparativa de cuantizaciones: el artefacto es útil como referencia para medir la degradación de Q4_K_M frente al adaptador de origen en las propias puertas de calidad del equipo, tal como recomienda la propia card.
- Pruebas de integración en pipelines de CI: al ser un GGUF pequeño, puede incorporarse a tests automatizados que verifiquen el comportamiento de runtimes GGUF (Ollama, LM Studio) sin coste elevado de infraestructura.
- Despliegue en entornos con recursos limitados: la reducción de tamaño de aproximadamente 4x frente a fp16 permite servirlo en dispositivos con poca VRAM o incluso en CPU, siempre que el caso de uso no sea crítico en precisión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no existe un "per-quant eval receipt" para este artefacto y que debe evaluarse contra el adaptador de origen antes de hacer afirmaciones de calidad en despliegue.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 0,5 GB en Q4_K_M; con 752 millones de parámetros, la inferencia en esta cuantización cabe holgadamente en GPUs de consumo. No se publican cifras oficiales de VRAM pico.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante) debería poder alojarlo; el clúster de cuantización fue Massed A6000, pero eso se refiere al proceso de cuantización, no a un requisito de inferencia.
- Cabe en GPU de consumo: sí, por el tamaño del artefacto (0,5 GB) y el número de parámetros.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama, text-generation-webui, mlc-llm, y cualquier cliente OpenAI-compatible contra el endpoint `/v1`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias
- No se ha publicado ninguna evaluación por cuantización de este artefacto; la propia card advierte de que hay que evaluarlo contra el adaptador de origen antes de usarlo en producción.
- Q4_K_M sacrifica un margen pequeño de precisión frente a fp16; para casos críticos en exactitud, la card recomienda usar el adaptador de origen en lugar de esta cuantización.
- No se documentan sesgos conocidos, pero tampoco se documenta el dataset de entrenamiento, por lo que no es posible evaluar sesgos de forma informada.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: el valor de 8192 aparece en el ejemplo de arranque de llama.cpp, no como especificación formal del modelo; conviene verificar el contexto nativo del adaptador de origen.
- Licencia Apache 2.0: permite uso comercial, pero se hereda del banner original y no se acompaña de documentación adicional sobre restricciones.
- La model card contiene referencias a un "estate" y a un "Vibe CTO seat" que añaden contexto organizativo pero no datos técnicos verificables sobre el modelo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-5050-GGUF
- Adaptador de origen: https://huggingface.co/SZLHOLDINGS/chaski-5050
- Ledger de receipts (wave-logs mesh): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Directorio de receipts del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
