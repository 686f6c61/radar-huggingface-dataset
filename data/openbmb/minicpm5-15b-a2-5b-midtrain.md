# openbmb/MiniCPM5-15B-A2.5B-Midtrain

## Resumen

MiniCPM5-15B-A2.5B-Midtrain es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB, perteneciente a la serie MiniCPM5 y concebido específicamente para agentes que se ejecutan en dispositivo (on-device). Con 15.000 millones de parámetros totales y aproximadamente 2.500 millones activos por token, el modelo busca ofrecer capacidades de agente generalista y de programación en teléfonos y ordenadores personales sin depender de la nube, manteniendo los datos privados del usuario en local.

El modelo destaca por su eficiencia computacional: según la model card, alcanza 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con un consumo de unos 3 GB, gracias a técnicas de prefetch de expertos (LES 1.0 y entrenamiento nativo de prefetch-routing). OpenBMB lo posiciona como el mejor LLM por debajo de 20.000 millones de parámetros en el índice AA-Index (puntuación 11) y reporta un nivel de razonamiento matemático de medalla de oro en competiciones como CMO 2026 e IMO 2026.

La ficha corresponde a la variante "Midtrain" del checkpoint, publicada bajo licencia Apache 2.0, con soporte para inglés y chino, contexto largo y tool calling, y pesos en formato safetensors compatibles con la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (minicpm5_moe) |
| Parametros totales | 15B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | 2.5B (según el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible (etiquetado como "long-context", sin cifra publicada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B emplea una arquitectura de transformer con capas de mezcla de expertos dispersa (MoE), con 15.000 millones de parámetros totales y unos 2.500 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. La model card menciona que el modelo se apoya en LES 1.0 e incorpora entrenamiento nativo de prefetch-routing, una técnica que mejora la precisión de predicción de expertos en aproximadamente un 11 % de media y que está orientada a acelerar la inferencia en hardware con memoria limitada.

Los datos de entrenamiento provienen de varios conjuntos publicados por OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets específicos de SFT de agentes y de RL sugiere fases de ajuste supervisado y refuerzo orientadas a comportamiento agéntico y uso de herramientas, aunque la model card no detalla el número de tokens, la composición exacta ni los algoritmos concretos de alineamiento. El sufijo "Midtrain" indica que se trata de un checkpoint intermedio de la fase de preentrenamiento o midtraining, no necesariamente el modelo final ajustado para instrucciones.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento matemático avanzado: la model card reporta medalla de oro en CMO 2026 (123/126) y puntuación 32 en IMO 2026, por encima del corte de oro de 29.
- Capacidades de programación y de agente de código, con compatibilidad declarada con arneses como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Soporte de tool calling / function calling, según las etiquetas del repositorio.
- Soporte de agentes y razonamiento multi-paso, orientado a tareas de "work agent" y "coding agent".
- Contexto largo (etiqueta "long-context", sin longitud concreta publicada).
- Inferencia en dispositivo (edge-ai / on-device), con velocidades reportadas de 52 tokens/s en iPhone 18 Pro Max y 30 tokens/s con unos 3 GB de memoria.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- No se mencionan capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Agente de código en local: el modelo puede integrarse en arneses tipo Claude Code o Codex para asistir en edición de código, generación de parches y ejecución de tareas multi-paso directamente en el portátil del desarrollador, sin enviar código propietario a servicios externos.
- Asistente personal en móvil: gracias a su perfil on-device y a los 30 tokens/s con 3 GB de memoria, puede gestionar conversaciones multi-turno y automatizar tareas cotidianas (calendario, correo, notas) manteniendo los datos privados en el dispositivo.
- Atención al cliente con contexto largo: la ventana de contexto extendida y el soporte de tool calling permiten mantener historiales largos de conversación y consultar sistemas internos mediante funciones, aunque la longitud exacta de contexto no está publicada.
- Resolución de problemas matemáticos y tutoría: el rendimiento reportado a nivel de medalla de oro en olimpiadas lo hace adecuado para asistencia educativa en matemáticas avanzadas, con explicaciones paso a paso en inglés o chino.
- Automatización de flujos de trabajo de oficina ("work agent"): el modelo puede orquestar llamadas a herramientas para redactar documentos, resumir correos o rellenar formularios en un entorno de escritorio.
- Prototipado de agentes en investigación: al ser un checkpoint "Midtrain" con licencia Apache 2.0, es útil como base para experimentos de ajuste fino, evaluación de técnicas de routing de expertos o estudios de eficiencia en edge.
- Despliegue en entornos con requisitos de privacidad: sectores como sanidad o banca pueden ejecutar el modelo en hardware local para tareas de clasificación, resumen o asistencia sin salida de datos a la nube.

## Benchmarks y rendimiento

| Benchmark | Resultado reportado | Notas |
|---|---|---|
| AA-Index | 11 | Primer puesto entre modelos de menos de 20B según la model card |
| CMO 2026 (finales) | 123 / 126 | Certificación oficial de medalla de oro |
| IMO 2026 (autoevaluación) | 32 | Por encima del corte de oro (29) |
| Decodificación en iPhone 18 Pro Max | 52 tokens/s | Sin restricciones de memoria |
| Decodificación en iPhone 18 Pro Max | 30 tokens/s | Con unos 3 GB de memoria |
| Precisión de prefetch de expertos | +11 % de media | Frente a la versión anterior (LES 1.0) |

La model card incluye además un radar de capacidades que compara el modelo con Qwen3.6-35B-A3B, Qwen3.5-35B-A3B, Gemma-4-26B-A4B-it, LFM2.5-24B-A2B y Nemotron-Lightning-30B-A3B en las dimensiones de conocimiento general, matemáticas, código y seguimiento de instrucciones, pero no se publican los valores numéricos de esas comparaciones en el texto disponible. No hay resultados publicados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 15B parámetros totales y pesos en safetensors (repositorio de 30 GB), la inferencia en precisión completa requeriría del orden de 30 GB de memoria; con cuantización a 8 bits rondaría los 15 GB y a 4 bits unos 8 GB, aunque estas cifras son estimaciones generales y no aparecen en la model card.
- GPU recomendadas: no disponible. El enfoque declarado es on-device (teléfonos y PC), no servidores con GPU de datacenter.
- Cabe en GPU de consumo: no confirmado. Por tamaño, una GPU con 24 GB (RTX 4090) podría alojar el modelo cuantizado a 8 bits o menos, pero no hay datos oficiales.
- Opciones de despliegue: compatible con transformers y con endpoints (etiqueta endpoints_compatible). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con unos 3 GB de memoria, según la model card.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B / 2.5B | no disponible | Apache 2.0 | Primer puesto en AA-Index entre modelos <20B según la model card |
| Qwen3.6-35B-A3B | 35B / 3B | no disponible | no disponible | Superado por MiniCPM5 en capacidad global según la model card, con más del doble de parámetros totales |
| Qwen3.5-35B-A3B | 35B / 3B | no disponible | no disponible | Incluido en el radar comparativo de la model card |
| Gemma-4-26B-A4B-it | 26B / 4B | no disponible | no disponible | Incluido en el radar comparativo de la model card |
| LFM2.5-24B-A2B | 24B / 2B | no disponible | no disponible | Incluido en el radar comparativo de la model card |
| Nemotron-Lightning-30B-A3B | 30B / 3B | no disponible | no disponible | Incluido en el radar comparativo de la model card |

Los datos de parámetros de los modelos comparables provienen de sus nombres y de la información de la model card; no se dispone de cifras de contexto, licencia ni benchmarks detallados para ellos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint "Midtrain": puede no estar completamente ajustado para instrucciones ni para uso conversacional en producción, y su comportamiento puede diferir del modelo final de la serie.
- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano ni otros idiomas.
- La longitud exacta de contexto no está publicada, por lo que no se puede garantizar el rendimiento en ventanas muy largas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de error ni evaluaciones de fidelidad.
- Los resultados de CMO 2026 e IMO 2026 son autoevaluaciones o certificaciones reportadas por el autor; conviene verificarlos de forma independiente antes de usarlos como referencia en producción.
- El recuento de parámetros (15B totales, 2.5B activos) proviene del nombre del modelo y no ha sido verificado según la propia plataforma.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo se distribuye como checkpoint intermedio sin garantías de calidad para tareas críticas.
- No se dispone de información sobre sesgos conocidos, datos de evaluación de seguridad ni filtros de contenido.
- El tamaño del repositorio (30 GB) implica requisitos de almacenamiento y memoria considerables para un modelo etiquetado como on-device, lo que puede limitar su despliegue en dispositivos con poca RAM sin cuantización adicional.

## Enlaces

- Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Midtrain
- Versión en chino del README: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Midtrain/blob/main/README-cn.md
- MiniCPM Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Segundo paper referenciado (arXiv 2602.09003): https://arxiv.org/abs/2602.09003
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
