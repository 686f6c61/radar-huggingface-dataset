# openbmb/MiniCPM5-15B-A2.5B-GPTQ

## Resumen

MiniCPM5-15B-A2.5B-GPTQ es la version cuantizada a 4 bits (GPTQ) del modelo MiniCPM5-15B-A2.5B, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB. Con 15.000 millones de parametros totales y 2.500 millones activos por token, esta disenado especificamente para agentes que se ejecutan en dispositivo (moviles y PC), manteniendo los datos privados del usuario en local.

El modelo destaca por su densidad de capacidad: segun la model card, supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y ocupa el primer puesto entre modelos de menos de 20.000 millones de parametros en el indice AA-Index (puntuacion 11). Ademas, la model card reporta un nivel de razonamiento de medalla de oro en olimpiadas de matematicas: certificacion oficial de oro en el CMO 2026 (123/126) y una autoevaluacion de 32 puntos en el IMO 2026, por encima del corte de medalla de oro (29).

Esta variante GPTQ reduce el peso del repositorio a 8,6 GB, lo que facilita el despliegue en hardware con memoria limitada. El modelo esta licenciado bajo Apache 2.0, soporta tool calling y contexto largo, y esta disponible en ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, familia MiniCPM5 |
| Parametros totales | 15B (15.000 millones) |
| Parametros activos | 2,5B (2.500 millones) |
| Longitud de contexto | Contexto largo (etiqueta long-context); longitud exacta no disponible |
| Tipos de cuantizacion | 4-bit GPTQ (esta variante); tambien existe variante AWQ segun los tags |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B emplea una arquitectura Mixture-of-Experts dispersa con 15.000 millones de parametros totales y 2.500 millones activos por token, lo que permite un coste computacional de inferencia propio de un modelo de ~2,5B. La model card menciona que, partiendo de LES 1.0, el modelo introduce un entrenamiento nativo de prefetch-routing que mejora la precision de prediccion de prefetch de expertos en aproximadamente un 11% de media, una tecnica orientada a acelerar la inferencia en dispositivo.

Los datos de entrenamiento provienen de una coleccion de datasets de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3 (preentrenamiento web), UltraData-Math y UltraData-Code (matematicas y codigo), UltraData-SFT-2605 (supervision fina), UltraData-SFT-Agent-2609 (agentes) y UltraData-RL-2609 (refuerzo). El numero exacto de tokens de entrenamiento no se detalla en la informacion disponible. La presencia de datasets de RL y de agentes sugiere etapas de post-entrenamiento orientadas a razonamiento y uso de herramientas. Se referencian dos articulos en arXiv (2506.07900 y 2602.09003) como informes tecnicos asociados.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento avanzado, con resultados reportados de nivel medalla de oro en olimpiadas de matematicas (CMO 2026 e IMO 2026).
- Generacion de codigo y capacidades de coding-agent.
- Tool calling / function calling, con soporte explicitamente etiquetado.
- Soporte de agentes y razonamiento multi-paso; compatible con harnesses de agentes como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Contexto largo (etiqueta long-context).
- Capacidades de work-agent de proposito general.
- Ejecucion en dispositivo (on-device / edge-ai) con inferencia local en moviles y PC.

## Casos de uso

- Agentes de codigo en local: el modelo puede actuar como coding-agent integrado en editores o harnesses (Codex, Claude Code) ejecutandose en el propio portatil, sin enviar codigo propietario a la nube, gracias a sus 2,5B parametros activos y al soporte de tool calling.
- Asistentes personales en movil: con unos 3 GB de memoria y 30 tokens/s en un iPhone 18 Pro Max segun la model card, es adecuado para asistentes conversacionales que mantienen los datos privados en el dispositivo.
- Atencion al cliente multilingue (ingles/chino): conversaciones multi-turno con contexto largo para gestionar historiales extensos de cliente.
- Automatizacion de tareas de oficina (work-agent): ejecucion de flujos multi-paso con llamadas a herramientas para tareas de productividad en PC.
- Tutoria y resolucion de problemas matematicos: su rendimiento reportado en competiciones de matematicas lo hace apto para asistencia educativa en algebra, geometria y problemas olimpicos.
- Procesamiento de documentos largos: el soporte de contexto largo permite resumir, extraer informacion y responder preguntas sobre documentos extensos en ingles o chino.
- Despliegue en edge con memoria restringida: la cuantizacion GPTQ de 4 bits (repositorio de 8,6 GB) permite servir el modelo en equipos con GPU consumer o incluso en dispositivos con memoria unificada.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AA-Index | 11 | Primer puesto entre modelos <20B segun la model card |
| CMO 2026 (finales) | 123/126 | Certificacion oficial de medalla de oro |
| IMO 2026 (autoevaluacion) | 32 | Por encima del corte de medalla de oro (29) |
| Velocidad de decodificacion | 52 tokens/s | iPhone 18 Pro Max sin restricciones de memoria |
| Velocidad con ~3 GB de memoria | 30 tokens/s | iPhone 18 Pro Max |
| Precision de prefetch de expertos | +~11% | Mejora media frente a LES 1.0 |

La model card indica que el modelo supera a Qwen3.6-35B-A3B en capacidad global, pero no se proporcionan tablas numericas detalladas de MMLU, HumanEval o GSM8K en la informacion disponible. La comparativa visual (radar) incluye a Qwen3.6-35B-A3B, Qwen3.5-35B-A3B, Gemma-4-26B-A4B-it, LFM2.5-24B-A2B y Nemotron-Lightning-30B-A3B, sin valores numericos por dimension.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GPTQ ocupa 8,6 GB, por lo que se necesita aproximadamente esa cantidad de memoria para cargar los pesos en 4 bits, mas overhead de contexto y KV cache.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabria en GPU consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) y en GPU de datacenter (A100, H100).
- Cabe en GPU consumer: si, previsiblemente en GPU con 12 GB o mas de VRAM en cuantizacion 4 bits, aunque no se confirma en la documentacion.
- Dispositivos moviles: la model card reporta ejecucion en iPhone 18 Pro Max con unos 3 GB de memoria (variante optimizada con prefetch-routing).
- Opciones de despliegue: transformers (libreria indicada), endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 52 tokens/s sin restricciones de memoria y 30 tokens/s con ~3 GB en iPhone 18 Pro Max; no hay datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-GPTQ | 15B / 2,5B | Largo (no especificado) | AA-Index 11; oro CMO 2026; supera a Qwen3.6-35B-A3B en capacidad global | Apache 2.0 | Hugging Face (openbmb) |
| Qwen3.6-35B-A3B | 35B / 3B | No disponible | Referencia de comparacion en la model card | No disponible | No disponible |
| Gemma-4-26B-A4B-it | 26B / 4B | No disponible | Incluido en radar comparativo | No disponible | No disponible |
| LFM2.5-24B-A2B | 24B / 2B | No disponible | Incluido en radar comparativo | No disponible | No disponible |
| Nemotron-Lightning-30B-A3B | 30B / 3B | No disponible | Incluido en radar comparativo | No disponible | No disponible |

Los datos de los modelos comparables provienen unicamente del radar de la model card; no se dispone de especificaciones detalladas de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo LLM, puede generar contenido incorrecto; no se documentan tasas de alucinacion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Contexto: la longitud exacta de la ventana de contexto no se especifica; solo la etiqueta long-context.
- Cuantizacion: esta variante GPTQ de 4 bits puede degradar ligeramente la calidad respecto al modelo en precision completa; no se reportan metricas comparativas entre variantes.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos de los datasets de entrenamiento si se requiere trazabilidad.
- Hardware movil: las cifras de 30-52 tokens/s corresponden a un dispositivo concreto (iPhone 18 Pro Max); el rendimiento en otros dispositivos puede variar.
- Compatibilidad de despliegue: no se documentan integraciones con motores de inferencia como vLLM o llama.cpp en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GPTQ
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- GitHub: https://github.com/OpenBMB/MiniCPM
- MiniCPM Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Segundo articulo referenciado (arXiv 2602.09003): https://arxiv.org/abs/2602.09003
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- README en chino: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GPTQ/blob/main/README-cn.md
