# openbmb/MiniCPM5-15B-A2.5B-SFT

## Resumen

MiniCPM5-15B-A2.5B-SFT es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB, perteneciente a la serie MiniCPM5. Con 15.000 millones de parametros totales y aproximadamente 2.500 millones activos por token, esta disenado especificamente para agentes que se ejecutan en dispositivos (telefonos y ordenadores personales), manteniendo los datos privados del usuario en local. Esta variante SFT corresponde al checkpoint ajustado con datos de instruccion y agentes.

El modelo destaca por su densidad de capacidad: segun la model card, supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y alcanza el primer puesto entre modelos de menos de 20.000 millones de parametros en el indice AA-Index con una puntuacion de 11. Ademas, la model card reporta certificacion de medalla de oro en la Olimpiada Matematica China (CMO 2026) con 123/126 y una autoevaluacion de 32 puntos en la IMO 2026, por encima del corte de medalla de oro (29).

La relevancia actual del modelo radica en su combinacion de eficiencia en inferencia local (52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria, y 30 tokens/s con unos 3 GB de uso de memoria) con capacidades de agente, tool calling y contexto largo, todo bajo licencia Apache 2.0, lo que facilita su adopcion comercial y su integracion en harnesses de agentes como Codex, Claude Code, DeepSeek Harness y WorkBuddy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, tipo transformer (familia MiniCPM5) |
| Parametros totales | 15B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 2.5B (aproximados, segun el nombre del modelo) |
| Longitud de contexto | no disponible (etiquetado como "long-context") |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B emplea una arquitectura Mixture-of-Experts dispersa dentro de la familia MiniCPM5, con 15B parametros totales y 2.5B activos por token. La model card menciona que, partiendo de LES 1.0, el modelo introduce un entrenamiento nativo de prefetch-routing que mejora la precision de prediccion del prefetch de expertos en un 11% de media, lo que permite reducir el uso de memoria (hasta unos 3 GB) manteniendo velocidades de decodificacion de 30 tokens/s en dispositivos moviles. No se detalla el numero exacto de capas, dimensiones ocultas ni el numero de expertos por capa en la informacion disponible.

El entrenamiento utiliza un conjunto de datos propietario de OpenBMB (UltraData) que incluye los datasets Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. Esta variante SFT se ha ajustado con datos de instruccion y agentes (UltraData-SFT-2605 y UltraData-SFT-Agent-2609), y la existencia de un dataset de RL (UltraData-RL-2609) sugiere un pipeline posterior de refuerzo, aunque la model card no detalla los metodos exactos de RLHF o DPO empleados. No se especifica el numero total de tokens de entrenamiento ni la composicion porcentual del dataset.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en CMO 2026 (123/126) y 32 puntos en autoevaluacion IMO 2026.
- Capacidades de codigo y agentes de programacion, compatible con harnesses como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Soporte de tool calling / function calling (etiquetado explicitamente en la model card).
- Capacidades de agente y razonamiento multi-paso para tareas de trabajo general.
- Contexto largo (etiquetado como "long-context", sin longitud concreta especificada).
- Optimizado para inferencia en dispositivo (on-device / edge-ai) con prefetch-routing de expertos.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Agentes locales en movil: el modelo puede ejecutar agentes conversacionales y de tareas directamente en un telefono (30 tokens/s con ~3 GB de memoria en un iPhone 18 Pro Max), manteniendo los datos privados del usuario en el dispositivo sin enviarlos a la nube.
- Asistentes de programacion en el escritorio: integrado en harnesses como Claude Code o Codex, el modelo puede generar y revisar codigo, ejecutar tool calling y resolver tareas de desarrollo multi-paso en local.
- Automatizacion de tareas de trabajo (work agents): con soporte de function calling y razonamiento multi-paso, puede orquestar llamadas a herramientas y flujos de trabajo en PC de sobremesa o portatiles.
- Tutoria y resolucion de problemas matematicos: su rendimiento de nivel olimpiada (medalla de oro CMO) lo hace adecuado para asistencia matematica avanzada y generacion de explicaciones paso a paso.
- Atencion al cliente bilingue (ingles/chino): conversaciones multi-turno en los dos idiomas soportados, con contexto largo para mantener el hilo de la conversacion.
- Procesamiento de documentos largos en local: el etiquetado "long-context" permite resumir o extraer informacion de documentos extensos sin salir del dispositivo.
- Inferencia en edge para entornos con privacidad estricta: despliegue en equipos sin GPU dedicada o con memoria limitada gracias a su bajo uso de memoria (~3 GB) y arquitectura MoE dispersa.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AA-Index | 11 | Primer puesto entre modelos <20B (segun model card) |
| CMO 2026 | 123/126 | Certificacion oficial de medalla de oro |
| IMO 2026 (autoevaluacion) | 32 | Por encima del corte de medalla de oro (29) |
| Velocidad de decodificacion | 52 tokens/s | iPhone 18 Pro Max sin restricciones de memoria |
| Velocidad con ~3 GB de memoria | 30 tokens/s | iPhone 18 Pro Max con prefetch-routing |
| Mejora de precision de prefetch | ~11% | Frente a LES 1.0 |

No se han publicado resultados detallados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye un radar de capacidades por dimension (conocimiento general, matematicas, codigo, seguimiento de instrucciones) comparando con Qwen3.6-35B-A3B, Qwen3.5-35B-A3B, Gemma-4-26B-A4B-it, LFM2.5-24B-A2B y Nemotron-Lightning-30B-A3B, pero los valores numericos concretos de ese radar no estan disponibles en el texto extraido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 15B parametros totales en safetensors, el repo ocupa 30 GB; en cuantizacion de 4 bits el modelo rondaria los 7-8 GB, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no especificadas en la model card. Por su diseno on-device, esta pensado para ejecutarse en telefonos (iPhone 18 Pro Max) y PC, no necesariamente en GPU de datacenter.
- Cabe en consumer GPU: no confirmado, pero el enfoque edge-ai y el uso de ~3 GB de memoria en movil sugieren que si es viable en GPUs de consumo con cuantizacion adecuada.
- Opciones de despliegue: compatible con transformers (libreria declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, aunque el tag "endpoints_compatible" sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max sin restricciones de memoria; 30 tokens/s con ~3 GB de memoria.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-SFT | 15B | 2.5B | no disponible | Apache 2.0 | Primer puesto <20B en AA-Index (11) |
| Qwen3.6-35B-A3B | 35B | 3B (segun nombre) | no disponible | no disponible | Superado por MiniCPM5 en capacidad global segun model card |
| Qwen3.5-35B-A3B | 35B | 3B (segun nombre) | no disponible | no disponible | Incluido en radar comparativo |
| Gemma-4-26B-A4B-it | 26B | 4B (segun nombre) | no disponible | no disponible | Incluido en radar comparativo |
| LFM2.5-24B-A2B | 24B | 2B (segun nombre) | no disponible | no disponible | Incluido en radar comparativo |
| Nemotron-Lightning-30B-A3B | 30B | 3B (segun nombre) | no disponible | no disponible | Incluido en radar comparativo |

La comparativa detallada de rendimiento por dimension solo esta disponible en forma de grafico radar en la model card, sin valores numericos extraidos. La afirmacion principal es que MiniCPM5-15B-A2.5B supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte declarado para espanol ni otros idiomas.
- La longitud exacta de contexto no esta especificada, aunque se etiqueta como "long-context".
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion: no se reportan metricas de fidelidad ni tasas de alucinacion; como todo LLM, es susceptible de generar contenido incorrecto, especialmente en tareas fuera de sus dominios entrenados.
- Es un checkpoint SFT (no RL final), por lo que su comportamiento en tareas de agente puede ser inferior al de una version posterior con RL; la existencia de UltraData-RL-2609 sugiere que puede haber una variante RL mas avanzada.
- El recuento de parametros (15B totales, 2.5B activos) proviene del nombre del modelo y no esta verificado oficialmente.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos de los datasets de entrenamiento (UltraData) por si imponen restricciones adicionales.
- El rendimiento reportado en movil (52 tokens/s) se ha medido en un iPhone 18 Pro Max sin restricciones de memoria; en dispositivos con menos RAM el rendimiento puede degradarse.
- No se especifican requisitos de VRAM ni opciones de cuantizacion oficiales, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-SFT
- Version en chino del README: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-SFT/blob/main/README-cn.md
- MiniCPM Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- MiniCPM Wiki (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- arXiv adicional (2602.09003): https://arxiv.org/abs/2602.09003
