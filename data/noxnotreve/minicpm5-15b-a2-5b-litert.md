# NoxNotreve/MiniCPM5-15B-A2.5B-LiteRT

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) dispersa perteneciente a la serie MiniCPM5, desarrollado por OpenBMB (ModelBest). Con 15 mil millones de parametros totales y solo 2,5 mil millones activos por token, esta disenado especificamente para agentes que se ejecutan en dispositivos (on-device), como telefonos moviles y PCs, manteniendo la privacidad de los datos del usuario en local. El modelo se distribuye en formato LiteRT/TFLite, lo que facilita su despliegue en entornos de borde.

La propuesta de valor del modelo se centra en la densidad de capacidad: segun la model card, supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y alcanza el primer puesto entre modelos de menos de 20B en el indice AA-Index con una puntuacion de 11. Ademas, declara capacidades de razonamiento matematico de nivel medalla de oro en competiciones como CMO 2026 (123/126) e IMO 2026 (32 puntos, por encima del corte de oro de 29).

El modelo soporta contextos largos, tool calling y despliegue en entornos de agentes como Codex, Claude Code, DeepSeek Harness y WorkBuddy. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas, y esta disponible en ingles y chino. La velocidad de decodificacion declarada alcanza 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria, o 30 tokens/s con unos 3 GB de uso de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) dispersa, transformer |
| Parametros totales | 15B |
| Parametros activos | 2,5B |
| Longitud de contexto | no disponible (etiquetado como "long-context") |
| Tipos de cuantizacion | no disponible (distribucion en LiteRT/TFLite) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (libreria transformers) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B emplea una arquitectura Mixture-of-Experts dispersa con 15B parametros totales y 2,5B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 2,5B manteniendo la capacidad de representacion de un modelo mucho mayor. La model card menciona que, partiendo de LES 1.0, el modelo introduce un entrenamiento nativo de prefetch-routing que mejora la precision de prediccion de expertos en aproximadamente un 11% de media, una innovacion orientada a la eficiencia en inferencia en dispositivo.

El entrenamiento utiliza un conjunto de datos compuesto por openbmb/Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets de SFT y RL especificos para agentes indica un ajuste orientado a tareas de agente y razonamiento. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento general en ingles y chino.
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en CMO 2026 (123/126) y puntuacion de 32 en IMO 2026 (corte de oro: 29).
- Capacidades de agente de codigo y de trabajo general, compatible con arneses como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Soporte de tool calling / function calling.
- Razonamiento multi-paso y ejecucion de tareas de agente.
- Inferencia en dispositivo (on-device) con huella de memoria reducida (unos 3 GB).
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Agentes de codigo en local: el modelo puede integrarse en arneses como Claude Code o Codex para asistir en tareas de programacion directamente en el portatil del desarrollador, manteniendo el codigo y los datos privados en el dispositivo gracias a su licencia Apache 2.0 y su formato LiteRT.
- Asistentes personales en movil: con 2,5B parametros activos y unos 3 GB de memoria, puede ejecutarse en telefonos de gama alta (se cita iPhone 18 Pro Max a 30-52 tokens/s) para tareas de asistencia, resumen y respuesta a consultas sin enviar datos a la nube.
- Automatizacion de flujos de trabajo con tool calling: su soporte de function calling permite orquestar llamadas a APIs locales y herramientas del sistema en pipelines de agentes multi-paso.
- Tutoria y resolucion de problemas matematicos: su rendimiento declarado a nivel de olimpiada lo hace adecuado para asistencia educativa en matematicas, verificacion de demostraciones y generacion de problemas resueltos.
- Procesamiento de documentos largos: la etiqueta "long-context" sugiere su uso para resumir y extraer informacion de documentos extensos en ingles y chino, aunque la longitud exacta de contexto no esta disponible.
- Prototipado de agentes en borde: investigadores pueden desplegar el modelo en dispositivos con recursos limitados para experimentar con arquitecturas MoE y tecnicas de prefetch-routing sin necesidad de GPUs de datacenter.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AA-Index | 11 | Primer puesto entre modelos de menos de 20B |
| CMO 2026 | 123/126 | Certificacion oficial de medalla de oro |
| IMO 2026 (autoevaluacion) | 32 | Por encima del corte de oro (29) |
| Precision de prefetch de expertos | +11% de media | Respecto a LES 1.0 |
| Velocidad de decodificacion (iPhone 18 Pro Max) | 52 tokens/s | Sin restricciones de memoria |
| Velocidad de decodificacion (iPhone 18 Pro Max, ~3 GB) | 30 tokens/s | Con restriccion de memoria |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; en el escenario movil citado se usan unos 3 GB de memoria.
- GPU recomendadas: no disponible. El modelo esta orientado a inferencia en dispositivo (telefonos y PCs) mas que a GPUs de datacenter.
- Cabe en GPU de consumo: previsiblemente si, dado el bajo numero de parametros activos (2,5B) y la distribucion en LiteRT, aunque no se especifican requisitos formales.
- Opciones de despliegue: LiteRT/TFLite (formato principal), libreria transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max sin restricciones; 30 tokens/s con unos 3 GB de memoria.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B | 2,5B | no disponible | Apache 2.0 | AA-Index 11, primero en <20B |
| Qwen3.6-35B-A3B | 35B | 3B | no disponible | no disponible | Superado por MiniCPM5 segun la model card |
| Qwen3.5-35B-A3B | 35B | 3B | no disponible | no disponible | Citado en el radar comparativo |
| Gemma-4-26B-A4B-it | 26B | 4B | no disponible | no disponible | Citado en el radar comparativo |
| LFM2.5-24B-A2B | 24B | 2B | no disponible | no disponible | Citado en el radar comparativo |
| Nemotron-Lightning-30B-A3B | 30B | 3B | no disponible | no disponible | Citado en el radar comparativo |

Los datos de los modelos comparables provienen unicamente de la model card y no se han verificado de forma independiente.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- La longitud exacta de contexto no esta especificada, solo la etiqueta "long-context".
- Los resultados de IMO 2026 son una autoevaluacion del autor, no una evaluacion oficial.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), lo que dificulta la comparacion objetiva.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion disponible.
- El modelo se distribuye en formato LiteRT/TFLite, lo que puede limitar la compatibilidad con herramientas de inferencia habituales (vLLM, llama.cpp).
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los datasets de entrenamiento para uso comercial.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que es una publicacion reciente o poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/NoxNotreve/MiniCPM5-15B-A2.5B-LiteRT
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- MiniCPM Wiki (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- GitHub Repo: https://github.com/OpenBMB/MiniCPM
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- README en chino: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-LiteRT/blob/main/README-cn.md
- Paper adicional citado (arxiv:2602.09003): https://arxiv.org/abs/2602.09003
