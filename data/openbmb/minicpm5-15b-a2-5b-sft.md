# openbmb/MiniCPM5-15B-A2.5B-SFT

## Resumen

MiniCPM5-15B-A2.5B-SFT es un modelo de lenguaje de tipo mezcla de expertos (MoE) dispersa desarrollado por OpenBMB, dentro de la serie MiniCPM5. Con 15.002.552.320 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, está diseñado específicamente para ejecutar agentes de IA directamente en dispositivos locales como teléfonos y ordenadores personales, manteniendo los datos privados del usuario en el propio dispositivo.

El modelo se distribuye como checkpoint tras un ajuste supervisado (SFT) sobre los conjuntos de datos UltraData del propio autor, e incluye capacidades de contexto largo, llamada a herramientas (tool calling) y razonamiento matemático de nivel competitivo. Según la model card, alcanza 52 tokens/s en decodificación en un iPhone 18 Pro Max sin restricciones de memoria, y 30 tokens/s con un uso aproximado de 3 GB de memoria.

Su relevancia actual radica en la combinación de densidad de capacidad y eficiencia: el autor afirma que supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parámetros totales, y que encabeza el ranking AA-Index entre modelos de menos de 20.000 millones de parámetros. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa (tipo `minicpm5_moe`) |
| Parametros totales | 15.002.552.320 |
| Parametros activos | Aproximadamente 2.500 millones (A2.5B) |
| Longitud de contexto | no disponible en la informacion proporcionada (etiqueta "long-context") |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B emplea una arquitectura de mezcla de expertos dispersa, identificada en los tags como `minicpm5_moe`, con 15.000 millones de parámetros totales de los que se activan aproximadamente 2.500 millones por token. Esta relación de activación permite un coste de inferencia muy inferior al de un modelo denso del mismo tamaño total, lo que resulta clave para su orientación a dispositivos de borde.

El checkpoint publicado es la variante SFT, entrenada sobre los conjuntos de datos propios de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La model card menciona además la introducción de un entrenamiento nativo de prefetch-routing sobre la base de LES 1.0, que mejora la precisión de predicción del prefetch de expertos en torno a un 11 % de media, un mecanismo orientado a acelerar la inferencia en hardware limitado. No se detalla el número exacto de tokens de entrenamiento ni la composición porcentual del dataset.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento matemático avanzado, con certificación de medalla de oro en la Olimpiada Matemática China (CMO 2026) con 123/126 puntos y puntuación de 32 en autoevaluación de la Olimpiada Internacional (IMO 2026), por encima del corte de medalla de oro de 29.
- Generación y razonamiento sobre código, con capacidades de agente de programación.
- Llamada a herramientas (tool calling) y function calling.
- Soporte de agentes multi-paso, compatible con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Capacidades de agente de trabajo general (work-agent).
- Contexto largo (etiqueta `long-context`; longitud exacta no disponible).
- Optimizado para inferencia en dispositivo (edge-ai, on-device).
- No se mencionan capacidades de visión ni de audio en la información disponible.

## Casos de uso

- Asistentes de agente en el propio dispositivo: el modelo puede ejecutar tareas de agente multi-paso en teléfonos y PCs sin enviar datos a la nube, gracias a su activación de solo 2.500 millones de parámetros y su uso de memoria contenido (unos 3 GB según el autor).
- Automatización de programación local: integrado en arneses como Codex o Claude Code, puede generar y revisar código en un flujo de trabajo de agente, manteniendo el código y los secretos del usuario en la máquina local.
- Razonamiento matemático y tutoría: sus resultados en CMO e IMO lo hacen adecuado para resolución de problemas matemáticos complejos, verificación de demostraciones o asistencia educativa en contextos donde no se dispone de conexión.
- Agentes con llamada a herramientas en producción: el soporte de tool calling permite orquestar APIs, consultas a bases de datos o acciones sobre sistemas externos dentro de pipelines automatizados.
- Procesamiento de documentos largos: la ventana de contexto largo permite resumir, extraer información o responder preguntas sobre documentos extensos en una sola pasada.
- Atención al cliente multilingüe (inglés y chino): conversaciones multi-turno con contexto largo en despliegues locales o embebidos en aplicaciones.
- Prototipado e investigación en IA de borde: sirve como base para experimentar con arquitecturas MoE y técnicas de prefetch-routing en hardware de consumo.

## Benchmarks y rendimiento

La model card no presenta una tabla numérica de benchmarks estándar (MMLU, HumanEval, GSM8K), sino resultados agregados y comparativos:

| Evaluacion | Resultado |
|---|---|
| AA-Index | 11, primer puesto entre modelos de menos de 20.000 millones de parametros |
| CMO 2026 (certificacion oficial) | 123/126, medalla de oro |
| IMO 2026 (autoevaluacion) | 32, por encima del corte de oro de 29 |
| Comparacion global con Qwen3.6-35B-A3B | Supera en capacidad global con menos de la mitad de parametros totales |
| Decodificacion en iPhone 18 Pro Max (sin limite de memoria) | 52 tokens/s |
| Decodificacion en iPhone 18 Pro Max (unos 3 GB de memoria) | 30 tokens/s |
| Mejora de precision de prefetch de expertos | Aproximadamente +11 % de media |

No se han publicado resultados numericos detallados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el autor reporta un uso de unos 3 GB de memoria en un iPhone 18 Pro Max en modo optimizado. El repositorio ocupa 30 GB en safetensors (pesos en precision completa o alta).
- GPU recomendadas: no especificadas por el autor. Por tamaño total (15.000 millones de parámetros) y activación (2.500 millones), es viable en GPUs de consumo con cuantización, y en GPUs profesionales (A100, H100) para despliegues de mayor throughput.
- Cabe en GPU de consumo: previsiblemente sí con cuantización adecuada, aunque no se detallan los formatos de cuantización soportados.
- Opciones de despliegue: transformers (librería indicada); compatible con endpoints. No se confirman vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 52 tokens/s y 30 tokens/s en iPhone 18 Pro Max según las condiciones descritas; sin datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-SFT | 15.002.552.320 | Aprox. 2.500 millones | no disponible | Apache 2.0 | Primer puesto en AA-Index entre modelos de menos de 20B segun el autor |
| Qwen3.6-35B-A3B | 35.000 millones (aprox.) | 3.000 millones (aprox.) | no disponible | no disponible | Referencia de comparacion del autor; MiniCPM lo supera en capacidad global segun la model card |
| Qwen3.5-35B-A3B | 35.000 millones (aprox.) | 3.000 millones (aprox.) | no disponible | no disponible | Incluido en el radar comparativo del autor |
| Gemma-4-26B-A4B-it | 26.000 millones (aprox.) | 4.000 millones (aprox.) | no disponible | no disponible | Incluido en el radar comparativo del autor |
| LFM2.5-24B-A2B | 24.000 millones (aprox.) | 2.000 millones (aprox.) | no disponible | no disponible | Incluido en el radar comparativo del autor |
| Nemotron-Lightning-30B-A3B | 30.000 millones (aprox.) | 3.000 millones (aprox.) | no disponible | no disponible | Incluido en el radar comparativo del autor |

Los datos de los modelos comparados provienen de la propia model card y no han sido verificados de forma independiente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre corpus web (Ultra-FineWeb) es esperable heredar sesgos presentes en esos datos.
- Riesgo de alucinacion: no cuantificado en la model card; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente fuera de dominios bien representados.
- Limitaciones de idioma: solo se declaran inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto: la etiqueta indica contexto largo, pero no se especifica la cifra exacta, lo que dificulta planificar despliegues que dependan de ella.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento y de los arneses de agente de terceros citados.
- Caveats para producción: no se detallan formatos de cuantización ni soporte confirmado en motores de inferencia populares (vLLM, llama.cpp, Ollama); los datos de rendimiento en dispositivos provienen del propio autor y no de evaluaciones independientes.
- El checkpoint es una variante SFT; puede requerir ajuste adicional o preferencias alineadas para casos de uso sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-SFT
- Version en chino de la model card: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-SFT/blob/main/README-cn.md
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- MiniCPM Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Paper adicional referenciado (arXiv 2602.09003): https://arxiv.org/abs/2602.09003
