# openbmb/MiniCPM5-15B-A2.5B

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB dentro de la serie MiniCPM5, diseñado específicamente para agentes que se ejecutan en dispositivo (on-device) en teléfonos y ordenadores personales. El modelo combina 15.000 millones de parámetros totales con aproximadamente 2.500 millones de parámetros activos por token, lo que permite una inferencia eficiente en hardware con recursos limitados manteniendo capacidades de agente generalista y de programación.

El modelo destaca por su eficiencia computacional y su rendimiento en tareas de razonamiento matemático y de agente. Según la model card, alcanza una velocidad de decodificación de 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria y de 30 tokens/s con unos 3 GB de uso de memoria. Incorpora entrenamiento nativo de prefetch-routing sobre LES 1.0, que mejora la precisión de predicción de expertos en torno a un 11 %. Está pensado para integrarse en arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy, manteniendo los datos privados del usuario en el dispositivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, familia MiniCPM5 (tipo `minicpm5_moe`) |
| Parámetros totales | 15B (según denominación del modelo) |
| Parámetros activos | 2,5B (según denominación del modelo) |
| Longitud de contexto | no disponible (etiquetado como `long-context`) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B es un transformer de tipo Mixture-of-Experts disperso con 15B parámetros totales y 2,5B activos. Sobre la base de LES 1.0, el modelo introduce entrenamiento nativo de prefetch-routing, una técnica que anticipa qué expertos serán necesarios para mejorar la precisión de predicción de expertos en aproximadamente un 11 %, lo que contribuye a la eficiencia de inferencia en dispositivo.

Los datos de entrenamiento provienen de varios conjuntos de la familia UltraData de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de conjuntos específicos de SFT de agente y de RL indica etapas de ajuste supervisado orientadas a agentes y de aprendizaje por refuerzo. El número exacto de tokens de entrenamiento y la composición detallada del dataset no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento matemático avanzado: certificación de medalla de oro en la final del CMO 2026 con 123/126 puntos y 32 puntos en autoevaluación del IMO 2026 (por encima del corte de medalla de oro de 29).
- Capacidades de agente generalista y de programación (coding agent).
- Soporte de tool calling / function calling (etiqueta `tool-calling`).
- Compatibilidad con arneses de agente: Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Contexto largo (etiquetado como `long-context`).
- Inferencia en dispositivo (on-device / edge-ai) con bajo uso de memoria.
- Prefetch-routing de expertos para acelerar la decodificación en hardware limitado.

## Casos de uso

- Agentes de programación locales: el modelo puede integrarse en arneses como Claude Code o Codex para asistir en tareas de codificación directamente en el portátil del desarrollador, manteniendo el código y los datos privados en el dispositivo.
- Asistentes personales en teléfono: con 30 tokens/s y unos 3 GB de memoria en un iPhone 18 Pro Max, es viable ejecutar un asistente conversacional multi-turno en el propio móvil sin depender de la nube.
- Automatización de flujos de trabajo con tool calling: el soporte de function calling permite conectar el modelo a APIs y herramientas locales para tareas de agente multi-paso (gestión de archivos, consultas a servicios, automatización de escritorio).
- Resolución de problemas matemáticos: su rendimiento de nivel medalla de oro en olimpiadas lo hace adecuado para tutores matemáticos o sistemas de verificación de problemas en entornos educativos.
- Procesamiento de documentos extensos: el etiquetado de contexto largo permite resumir o consultar documentos largos en local, útil en entornos con requisitos de privacidad.
- Atención al cliente en dispositivo: conversaciones multi-turno en inglés y chino con datos del usuario que no salen del dispositivo, adecuado para aplicaciones con requisitos de soberanía de datos.
- Prototipado de agentes en hardware de consumo: al ser un MoE con 2,5B parámetros activos, permite experimentar con agentes en GPU de consumo o incluso CPU con cuantización.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AA-Index | 11 | Primer puesto entre modelos de menos de 20B según la model card |
| CMO 2026 (final) | 123/126 | Certificación oficial de medalla de oro |
| IMO 2026 (autoevaluación) | 32 | Por encima del corte de medalla de oro (29) |
| Velocidad de decodificación (iPhone 18 Pro Max, sin límite de memoria) | 52 tokens/s | Dato del autor |
| Velocidad de decodificación (iPhone 18 Pro Max, ~3 GB de memoria) | 30 tokens/s | Dato del autor |
| Mejora de precisión de prefetch de expertos | ~11 % | Frente a LES 1.0 |

No se han publicado en la información disponible resultados numéricos de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. La model card indica un uso de memoria de aproximadamente 3 GB en un iPhone 18 Pro Max con cuantización no especificada.
- GPU recomendadas: no disponible. El enfoque del modelo es on-device (teléfonos y PC), no se detallan GPU de datacenter.
- Cabe en GPU de consumo: sí, previsiblemente, dado el reducido número de parámetros activos (2,5B) y el uso de memoria reportado (~3 GB en móvil), aunque no se especifican modelos concretos de GPU.
- Opciones de despliegue: compatible con `transformers` (librería declarada). No se detallan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 52 tokens/s sin restricción de memoria y 30 tokens/s con ~3 GB en iPhone 18 Pro Max.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B / 2,5B | no disponible (long-context) | AA-Index 11; supera a Qwen3.6-35B-A3B en capacidad global según el autor | Apache 2.0 |
| Qwen3.6-35B-A3B | 35B / 3B | no disponible | Referencia de comparación del autor; MiniCPM5 lo supera con menos de la mitad de parámetros totales | no disponible |
| Qwen3.5-35B-A3B | 35B / 3B | no disponible | Incluido en el radar comparativo del autor | no disponible |
| Gemma-4-26B-A4B-it | 26B / 4B | no disponible | Incluido en el radar comparativo del autor | no disponible |
| LFM2.5-24B-A2B | 24B / 2B | no disponible | Incluido en el radar comparativo del autor | no disponible |
| Nemotron-Lightning-30B-A3B | 30B / 3B | no disponible | Incluido en el radar comparativo del autor | no disponible |

Los datos de los modelos comparables provienen únicamente del radar de capacidades publicado por el autor; no se dispone de cifras detalladas independientes en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; no hay soporte declarado para castellano ni otros idiomas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta explícitamente; como todo LLM, es susceptible de generar contenido incorrecto, especialmente en dominios fuera de matemáticas y código.
- Contexto: la longitud exacta de contexto no está disponible, solo la etiqueta `long-context`.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos de los datasets de entrenamiento (UltraData) si se requiere trazabilidad.
- Producción: los benchmarks de matemáticas son en parte autoevaluados (IMO 2026), lo que reduce su fiabilidad como métrica independiente.
- El recuento de parámetros no está verificado según la propia ficha de Hugging Face; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Compatibilidad de arneses de agente (Codex, Claude Code, etc.) declarada por el autor, sin validación independiente disponible.

## Enlaces

- Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Model card en chino: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/main/README-cn.md
- MiniCPM Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- arXiv 2602.09003: https://arxiv.org/abs/2602.09003
- MiniCPM Wiki (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
