# reaperdoesntknow/DualMind

## Resumen

DualMind es un modelo de lenguaje de 1,7B parámetros efectivos (2,03B en los pesos del Hub) desarrollado por reaperdoesntknow, publicado bajo la organización Convergent Intelligence LLC. Se trata de un fine-tuning por SFT del modelo base reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored, a su vez derivado de Qwen3-1.7B. Su propuesta central es el «razonamiento de doble modalidad mental»: un único conjunto de pesos que genera tres fases diferenciadas solo por tokens de rol, explore (razonamiento libre), examine (autocrítica adversarial) y response (síntesis final).

El modelo resuelve el problema de la autoverificación en cadenas de razonamiento: en lugar de una única corriente de pensamiento, el modelo estructura la inferencia en un ciclo dialéctico interno. Está orientado a despliegue en el borde («edge») gracias a su tamaño reducido, su contexto de 40.960 tokens y su licencia Apache 2.0. La arquitectura es Qwen3ForCausalLM con 28 capas, dimensión oculta 2048 y atención GQA (16 cabezas de consulta, 8 de clave-valor). En el momento de la consulta acumula 2.070 descargas en el Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA) |
| Parámetros totales | 2.031.739.904 (~2,03B en pesos del Hub; ~1,7B efectivos según la model card) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantización | No disponible (pesos publicados en BF16; compatible con GGUF mediante conversión externa, no documentada por el autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 4,1 GB) |

Detalles arquitectónicos adicionales declarados en la model card: dimensión oculta 2048, 28 capas, 16 cabezas de atención de consulta y 8 de clave-valor (GQA), precisión BF16 de entrenamiento en H100.

## Arquitectura y entrenamiento

DualMind es un transformer decoder-only basado en Qwen3ForCausalLM de 1,7B parámetros efectivos. La innovación no reside en la arquitectura de red, sino en el formato de condicionamiento por rol: los mismos pesos generan tres secuencias delimitadas por etiquetas de rol (explore, examine, response) que operan como tres «voces» internas. La model card describe el mecanismo como un «multi-model collision array colapsado en una sola arquitectura»: el ciclo explore produce una derivación libre, examine la lee de forma adversarial buscando errores y response sintetiza la respuesta final a partir del diálogo interno.

El entrenamiento es un SFT con TRL sobre el modelo base DiStil-Qwen3-1.7B-uncensored, ejecutado en una Colab H100 en BF16, con 512 pasos y tasa de aprendizaje 5e-6. La model card cita como dataset el de KK04/LogicInference_OA (los metadatos del Hub indican zai-org/LongWriter-6k como dataset etiquetado, por lo que existe discrepancia entre metadatos y model card). Cada solución CoT se reestructura en el formato DualMind mediante detección de disparadores léxicos (check, verify, however, but wait) para separar la fase de derivación de la de verificación, con un respaldo posicional 70/30. La model card anuncia una siguiente iteración entrenada sobre Crownelius/Opus-4.6-Reasoning-3300x (2.160 muestras de razonamiento con columnas thinking/solution pre-separadas), sin que haya datos de resultados publicados de esa iteración.

## Capacidades

- Generación de texto y razonamiento paso a paso estructurado en tres fases por tokens de rol: explore, examine y response.
- Autocrítica y verificación adversarial dentro del mismo ciclo de generación, sin necesidad de orquestación multi-modelo.
- Resolución de problemas de inferencia lógica, el dominio declarado de su dataset de entrenamiento (LogicInference).
- Razonamiento matemático elemental y demostraciones (la model card incluye un ejemplo de prueba sobre paridad de sumas).
- Conversación multi-turno (la etiqueta conversational figura entre los tags del Hub).
- Compatibilidad con text-generation-inference y endpoints_compatible.
- Contexto largo de 40.960 tokens, adecuado para razonamiento extenso y documentos medianos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no documentadas de forma explícita; el ciclo explore/examine/response puede usarse como razonamiento multi-paso interno, pero no hay evidencia publicada de soporte de agentes o herramientas.
- Vision, audio u otras modalidades: no disponible.
- Modo de pensamiento: no disponible como etiquetas think estándar; utiliza sus propias etiquetas de rol explore, examine y response.

## Casos de uso

- Verificación de razonamiento en pipelines de agentes: el modelo puede integrarse como nodo de autocrítica donde explore propone una solución y examine la audita antes de pasar a response, reduciendo errores en cadenas de decisión automatizadas.
- Pruebas unitarias generadas con revisión interna: el ciclo permite que el modelo redacte código y luego lo revise en examine, detectando casos límite antes de la respuesta final.
- Asistentes educativos de lógica y matemáticas: la estructura explore/examine/response produce explicaciones didácticas que incluyen la detección de errores intermedios, útil para mostrar al estudiante cómo se corrige un razonamiento.
- Despliegue en el borde con recursos limitados: con 1,7B parámetros efectivos y licencia Apache 2.0 puede ejecutarse en portátiles o dispositivos con GPU modesta mediante cuantización, cubriendo tareas de razonamiento local sin conexión.
- Generación de documentación técnica con auto-revisión: el modelo puede redactar un apartado y criticarlo en examine para detectar incoherencias antes de la síntesis final, integrándose en flujos de documentación de repositorios.
- Enrutamiento con contexto largo: con 40.960 tokens puede procesar contratos, informes o transcripciones extensas en una sola pasada y producir un resumen razonado con verificación interna.
- Prototipado de investigación en razonamiento dialéctico: el formato de tokens de rol facilita experimentos sobre autoverificación y destilación de cadenas de pensamiento sin necesidad de varios modelos en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas de ningún tipo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,5-5 GB de pesos más overhead de KV cache; con contexto máximo de 40.960 tokens el consumo de KV cache puede superar los 2 GB adicionales, por lo que se recomienda entre 8 y 12 GB de VRAM para contexto largo.
- VRAM estimada en cuantización de 8 bits: ~2,5 GB de pesos; en 4 bits: ~1,3-1,6 GB (cuantizaciones no publicadas por el autor, requieren conversión con herramientas externas).
- GPU recomendadas: H100 o A100 para entrenamiento o inferencia de alta concurrencia; RTX 4090 y RTX 4080 para inferencia en BF16 sin problemas; RTX 3060/4060 Ti de 12 GB para contexto largo.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más en cuantización, y de 12 GB o más en BF16.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiquetado como compatible), vLLM y llama.cpp/Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Razonamiento integrado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind (reaperdoesntknow) | ~2,03B (~1,7B efectivos) | 40.960 tokens | Ciclo explore/examine/response por tokens de rol | Apache 2.0 | Hugging Face, 2.070 descargas |
| Qwen3-1.7B (base original) | ~2B | 32.768 tokens | Modo pensamiento con etiquetas think | Apache 2.0 | Hugging Face |
| DiStil-Qwen3-1.7B-uncensored | ~2B | No disponible | No documentado | Apache 2.0 (según herencia del base) | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | ~1,5B | 32.768 tokens | Razonamiento CoT extenso vía tokens think | MIT | Hugging Face |

La modelos comparables declarados en la información disponible son el propio base de Qwen3 y la variante no censurada DiStil. El punto diferenciador de DualMind frente a un Qwen3-1.7B estándar es el formato de tres roles que separa razonamiento, crítica y respuesta, a cambio de un SFT adicional de solo 512 pasos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; sin datos publicados sobre evaluaciones de sesgo o seguridad.
- Riesgo de alucinación: el mecanismo examine está pensado para reducirlo, pero no hay métricas que lo cuantifiquen; el modelo base procede de un linaje calificado como «uncensored», lo que puede reducir la negativa ante peticiones dañinas.
- Limitaciones de contexto o idioma: la model card no documenta los idiomas soportados y los metadatos del Hub no los listan; cabe esperar el comportamiento multilingüe limitado de Qwen3-1.7B.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución; conviene conservar los avisos de licencia y la atribución al autor.
- Caveat de dataset: los metadatos del Hub etiquetan zai-org/LongWriter-6k, mientras la model card cita KK04/LogicInference_OA; esta discrepancia afecta a la reproducibilidad y conviene verificarla antes del despliegue.
- El entrenamiento de 512 pasos es corto; no hay evidencia publicada de comportamiento estable fuera del dominio de inferencia lógica.
- La model card incluye una sección teórica extensa sobre «Discrepancy Calculus» sin resultados experimentales que respalden las afirmaciones matemáticas.
- La siguiente iteración mencionada en la model card (Crownelius/Opus-4.6-Reasoning-3300x) no estaba publicada en el momento de la consulta; su calidad no puede evaluarse.
- El ciclo explore/examine/response depende de que el prompt termine en la etiqueta de rol explore; un prompt fuera de ese formato puede degradar la estructura de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind
- Modelo base DiStil-Qwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Modelo intermedio Disctil-Qwen3-1.7B: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Dataset citado en la model card: https://huggingface.co/datasets/KK04/LogicInference_OA
- Dataset de la siguiente iteración: https://huggingface.co/datasets/Crownelius/Opus-4.6-Reasoning-3300x
- Datasets etiquetados en los metadatos del Hub: https://huggingface.co/datasets/zai-org/LongWriter-6k
- Perfil del autor y experimentos de colisión de arquitecturas: https://huggingface.co/reaperdoesntknow
- Qwen3-1.7B (modelo base original): https://huggingface.co/Qwen/Qwen3-1.7B
