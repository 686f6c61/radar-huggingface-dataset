# openbmb/MiniCPM5-15B-A2.5B-MLX

## Resumen

MiniCPM5-15B-A2.5B-MLX es un modelo de lenguaje disperso de tipo Mixture-of-Experts (MoE) desarrollado por OpenBMB, dentro de la quinta generación de la familia MiniCPM. Con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, está diseñado especificamente para agentes que se ejecutan en dispositivos locales (moviles y PC), manteniendo los datos privados del usuario en el propio dispositivo. La variante MLX esta empaquetada para ejecucion eficiente en hardware Apple Silicon.

El modelo se posiciona como una base eficiente para agentes de proposito general y agentes de programacion, compatible con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy. Segun el autor, es el primer modelo on-device que alcanza nivel de medalla de oro en la Olimpiada Internacional de Matematicas (IMO), y obtuvo certificacion oficial de medalla de oro en la Olimpiada China de Matematicas (CMO 2026) con 123 puntos sobre 126.

Su relevancia actual radica en la densidad de capacidad: con menos de la mitad de parametros totales que Qwen3.6-35B-A3B, el autor afirma que supera a este en capacidad global, y lidera el ranking de modelos por debajo de 20B en el indice AA-Index con una puntuacion de 11. La licencia Apache 2.0 y el soporte de tool calling y contexto largo lo hacen atractivo para despliegues en produccion y entornos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, familia MiniCPM5 (tipo `minicpm5_moe`) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | ~2.500 millones (2.5B) por token |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | no disponible (repo en safetensors; formato MLX) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (variante MLX para Apple Silicon) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B emplea una arquitectura transformer de tipo Mixture-of-Experts disperso, con 15B parametros totales y 2.5B activos por token. La model card menciona que, partiendo de LES 1.0, el modelo introduce un entrenamiento nativo de prefetch-routing que mejora la precision de prediccion de expertos en aproximadamente un 11% de media, una innovacion orientada a la eficiencia de inferencia en dispositivos con memoria limitada.

El entrenamiento se apoya en un conjunto de datasets propios de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets de SFT y RL especificos para agentes y razonamiento indica fases de ajuste supervisado y aprendizaje por refuerzo orientadas a capacidades agenticas y matematicas. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en CMO 2026 (123/126) y puntuacion de 32 en autoevaluacion de IMO 2026, por encima del corte de oro de 29.
- Capacidades de agente de proposito general y de programacion (coding agent).
- Soporte de tool calling / function calling, segun las etiquetas del modelo.
- Compatibilidad con arneses de agente: Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Razonamiento multi-paso para tareas agenticas.
- Contexto largo (etiquetado como long-context).
- Inferencia on-device optimizada para moviles y PC.

## Casos de uso

- Agente de programacion local: integrado en arneses como Claude Code o Codex, el modelo puede asistir en tareas de generacion y refactorizacion de codigo manteniendo el codigo fuente del usuario en el dispositivo, sin enviar datos a la nube.
- Asistente personal en movil: con unos 3 GB de memoria y 30 tokens/s en un iPhone 18 Pro Max, puede gestionar conversaciones multi-turno y tareas agenticas directamente en el telefono, preservando la privacidad.
- Automatizacion de tareas ofimaticas con WorkBuddy: el modelo actua como agente de trabajo general que ejecuta flujos multi-paso con tool calling sobre aplicaciones locales.
- Tutoria y resolucion de problemas matematicos: su nivel de razonamiento matematico (oro en CMO 2026) lo hace adecuado para asistencia educativa en resolucion de problemas complejos paso a paso.
- Procesamiento de documentos largos: gracias al contexto largo, puede resumir y responder preguntas sobre documentos extensos en local.
- Despliegue en PC de sobremesa con Apple Silicon: la variante MLX permite ejecutar inferencia eficiente en Macs, habilitando asistentes de desarrollo y agentes locales sin GPU dedicada de datacenter.
- Atencion al cliente en dispositivos de borde: conversaciones multi-turno en ingles y chino con datos del cliente procesados localmente, reduciendo el riesgo de filtracion.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AA-Index | 11 | Primero entre modelos por debajo de 20B |
| CMO 2026 | 123/126 | Certificacion oficial de medalla de oro |
| IMO 2026 (autoevaluacion) | 32 | Por encima del corte de oro (29) |
| Decodificacion en iPhone 18 Pro Max | 52 tokens/s | Sin restricciones de memoria |
| Decodificacion en iPhone 18 Pro Max | 30 tokens/s | Con ~3 GB de memoria |
| Precision de prefetch de expertos | +11% medio | Frente a LES 1.0 |

El autor afirma que el modelo supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales. No se han publicado en la informacion disponible resultados detallados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 3 GB de memoria en el escenario de 30 tokens/s en iPhone 18 Pro Max; el repo en safetensors ocupa 9.2 GB (pesos sin cuantizar).
- GPU recomendadas: hardware Apple Silicon para la variante MLX; no se especifican GPU NVIDIA en la informacion disponible.
- Cabe en GPU de consumo: si, el diseno on-device apunta a moviles y PC; en Apple Silicon se ejecuta de forma nativa via MLX.
- Opciones de despliegue: MLX (variante especifica), transformers (libreria declarada), endpoints compatibles (etiqueta `endpoints_compatible`). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 52 tokens/s sin restriccion de memoria y 30 tokens/s con ~3 GB en iPhone 18 Pro Max.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B | 2.5B | no disponible (long-context) | Apache 2.0 | AA-Index 11, oro CMO 2026 |
| Qwen3.6-35B-A3B | 35B | 3B | no disponible | no disponible | Superado por MiniCPM5 en capacidad global segun el autor |
| Qwen3.5-35B-A3B | 35B | 3B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| Gemma-4-26B-A4B-it | 26B | 4B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| LFM2.5-24B-A2B | 24B | 2B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| Nemotron-Lightning-30B-A3B | 30B | 3B | no disponible | no disponible | Incluido en el radar comparativo del autor |

Los datos de los modelos comparables provienen unicamente del radar de capacidades publicado por el autor; no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo soporta oficialmente ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: no se documentan medidas especificas de mitigacion en la informacion disponible.
- Sesgos: no se detallan sesgos conocidos en la model card proporcionada.
- Contexto: aunque se etiqueta como long-context, no se especifica la longitud exacta de la ventana.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos de los datasets de entrenamiento si se redistribuye.
- Variante MLX: optimizada para Apple Silicon; el rendimiento en otras plataformas puede diferir y no esta documentado.
- Datos de benchmarks: parte de los resultados (IMO 2026) son autoevaluaciones del autor, no evaluaciones independientes.
- Compatibilidad de despliegue: no se confirma soporte de frameworks de servidor como vLLM o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-MLX
- MiniCPM Tech Report (arXiv): https://arxiv.org/pdf/2506.07900
- arXiv adicional referenciado: https://arxiv.org/abs/2602.09003
- MiniCPM Wiki (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- README en chino: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-MLX/blob/main/README-cn.md
