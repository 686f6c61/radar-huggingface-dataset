# openbmb/MiniCPM5-15B-A2.5B-Base

## Resumen

MiniCPM5-15B-A2.5B-Base es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB, dentro de la familia MiniCPM5. Con 15.000 millones de parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, está diseñado específicamente para agentes que se ejecutan en dispositivo (on-device), es decir, en teléfonos y ordenadores personales, manteniendo los datos privados del usuario en local. Se distribuye como modelo base (Base), pensado para ajuste fino posterior.

El modelo resuelve el compromiso entre capacidad y eficiencia: ofrece un rendimiento que, según el autor, supera al de Qwen3.6-35B-A3B con menos de la mitad de parámetros totales, y ocupa el primer puesto entre modelos de menos de 20.000 millones de parámetros en el índice AA-Index con una puntuación de 11. Incorpora entrenamiento nativo de prefetch-routing sobre LES 1.0, lo que mejora la precisión de predicción de expertos en torno a un 11 % de media, y permite decodificación de 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria, o 30 tokens/s con unos 3 GB de uso de memoria.

La relevancia actual del modelo radica en su enfoque hacia el edge AI: soporta contexto largo, tool calling y cargas de trabajo de agentes, con licencia Apache 2.0 y pesos en safetensors compatibles con transformers. Está disponible en inglés y chino, y su tamaño de repositorio es de 30 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (familia MiniCPM5, tipo minicpm5_moe) |
| Parametros totales | 15.002.552.320 (15,0 B) |
| Parametros activos | Aproximadamente 2,5 B por token |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B-Base emplea una arquitectura de mezcla de expertos (MoE) dispersa con 15.000 millones de parámetros totales y unos 2.500 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamaño equivalente. La model card menciona que se apoya en LES 1.0 e introduce entrenamiento nativo de prefetch-routing, una técnica orientada a predecir qué expertos se activarán para precargarlos y así acelerar la inferencia en dispositivos con memoria limitada; el autor reporta una mejora media de aproximadamente un 11 % en la precisión de predicción de expertos.

En cuanto a los datos, el modelo se ha entrenado con un conjunto de datasets de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets de SFT y RL sugiere etapas de ajuste supervisado y de refuerzo, aunque la model card no detalla el número exacto de tokens de entrenamiento ni la composición porcentual del corpus. El modelo se distribuye como versión Base, por lo que las capacidades de instrucción y agente descritas en la model card corresponden a las variantes derivadas.

## Capacidades

- Generación de texto conversacional y de propósito general, con soporte para inglés y chino.
- Razonamiento matemático de alto nivel: certificación de medalla de oro en la Olimpiada Matemática China de 2026 (CMO 2026) con 123 de 126 puntos, y 32 puntos en autoevaluación de la Olimpiada Internacional de Matemáticas de 2026 (IMO 2026), por encima del corte de medalla de oro de 29.
- Capacidades de agente de trabajo general y de agente de programación, según el autor.
- Soporte de tool calling / function calling, indicado en las etiquetas del modelo.
- Compatibilidad con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Contexto largo (long-context), según las etiquetas del modelo.
- Orientado a inferencia en dispositivo (on-device) en teléfonos y ordenadores personales.
- No se mencionan capacidades de visión ni de audio en la información disponible.

## Casos de uso

- Agentes locales en teléfono: el modelo puede ejecutar tareas de agente directamente en el dispositivo con unos 3 GB de memoria y 30 tokens/s en un iPhone 18 Pro Max, lo que permite asistentes personales que no envían datos privados a la nube.
- Asistencia de programación en el escritorio: por su soporte de tool calling y su compatibilidad con arneses como Codex o Claude Code, puede integrarse en entornos de desarrollo locales para autocompletar, refactorizar y ejecutar acciones sobre el repositorio sin conexión.
- Automatización de flujos de trabajo de oficina: como agente de trabajo general, puede gestionar tareas multi-paso (consulta de documentos, extracción de datos, generación de resúmenes) en un PC, manteniendo la información en local.
- Tutoría y resolución de problemas matemáticos: su nivel de razonamiento matemático (oro en CMO 2026) lo hace adecuado para aplicaciones educativas que explican pasos intermedios y verifican soluciones.
- Procesamiento de documentos largos: con contexto largo, puede resumir o extraer información de contratos, informes o expedientes extensos en inglés o chino.
- Base para ajuste fino especializado: al ser un modelo Base con licencia Apache 2.0, sirve como punto de partida para entrenar asistentes de dominio (legal, médico, atención al cliente) con datos propios y desplegarlos en edge.
- Atención al cliente multilingüe (inglés/chino): puede gestionar conversaciones multi-turno en local en quioscos o dispositivos de punto de venta, reduciendo la dependencia de servicios en la nube.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AA-Index | 11 | Primer puesto entre modelos de menos de 20 B según el autor |
| CMO 2026 (Olimpiada Matemática China) | 123 / 126 | Certificación oficial de medalla de oro |
| IMO 2026 (autoevaluación) | 32 | Por encima del corte de medalla de oro (29) |
| Comparación global | Supera a Qwen3.6-35B-A3B en capacidad global | Con menos de la mitad de parámetros totales |

El radar de capacidades de la model card incluye comparaciones con Qwen3.6-35B-A3B, Qwen3.5-35B-A3B, Gemma-4-26B-A4B-it, LFM2.5-24B-A2B y Nemotron-Lightning-30B-A3B, pero no se proporcionan los valores numéricos por dimensión (conocimiento general, matemáticas, código, seguimiento de instrucciones), por lo que no se incluyen aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor indica unos 3 GB de uso de memoria en un iPhone 18 Pro Max con decodificación a 30 tokens/s, lo que sugiere que la variante cuantizada para dispositivo es muy ligera.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; el enfoque del modelo es on-device (teléfonos y PCs), y el tamaño del repositorio es de 30 GB en precisión completa, por lo que la inferencia en GPU de consumo requeriría cuantización.
- Opciones de despliegue: transformers (librería indicada); compatible con endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max sin restricciones de memoria; 30 tokens/s con unos 3 GB de memoria. No se proporcionan datos para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Base | 15,0 B | ~2,5 B | no disponible | Apache 2.0 | Primer puesto en AA-Index entre modelos < 20 B según el autor |
| Qwen3.6-35B-A3B | 35 B | ~3 B | no disponible | no disponible | Referencia de comparación del autor; MiniCPM5 lo supera en capacidad global con menos de la mitad de parámetros |
| Qwen3.5-35B-A3B | 35 B | ~3 B | no disponible | no disponible | Incluido en el radar de capacidades de la model card |
| Gemma-4-26B-A4B-it | 26 B | ~4 B | no disponible | no disponible | Incluido en el radar de capacidades de la model card |
| LFM2.5-24B-A2B | 24 B | ~2 B | no disponible | no disponible | Incluido en el radar de capacidades de la model card |
| Nemotron-Lightning-30B-A3B | 30 B | ~3 B | no disponible | no disponible | Incluido en el radar de capacidades de la model card |

Los datos de parámetros de los modelos comparables provienen de la nomenclatura de sus nombres y de la información de la model card; no se dispone de sus especificaciones completas ni de sus resultados numéricos de benchmarks en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo Base: no está ajustado para instrucciones ni para conversación directa; las capacidades de agente y de instrucción descritas corresponden a variantes derivadas.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de error específicas.
- Sesgos conocidos: no documentados en la información disponible.
- Longitud de contexto: la etiqueta indica long-context, pero no se especifica el número exacto de tokens.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece compromisos de soporte.
- Los resultados de benchmark (CMO 2026, IMO 2026, AA-Index) provienen del propio autor y no se han verificado de forma independiente en la información disponible.
- El rendimiento en dispositivo depende de técnicas de prefetch-routing y cuantización específicas; los 30 tokens/s con 3 GB de memoria corresponden a un dispositivo concreto (iPhone 18 Pro Max) y pueden no reproducirse en otros.

## Enlaces

- Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Base
- Model card en chino: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Base/blob/main/README-cn.md
- Informe técnico MiniCPM (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Referencia arXiv 2602.09003 (según etiquetas del modelo)
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
