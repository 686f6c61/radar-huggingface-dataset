# openbmb/MiniCPM5-15B-A2.5B-MLX

## Resumen

MiniCPM5-15B-A2.5B-MLX es la variante en formato MLX de MiniCPM5-15B-A2.5B, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB (ModelBest) dentro de la serie MiniCPM5. El modelo está diseñado específicamente para agentes que se ejecutan en dispositivo (on-device), es decir, en teléfonos y ordenadores personales, combinando una huella de memoria reducida con capacidades de razonamiento, código y uso de herramientas propias de modelos mucho más grandes.

Con 15.000 millones de parámetros totales y solo 2.500 millones activos por token, el modelo se posiciona como una alternativa de alta densidad de capacidad: según la model card, supera en capacidad global a Qwen3.6-35B-A3B con menos de la mitad de parámetros totales y obtiene una puntuación de 11 en el índice AA-Index, el primer puesto entre modelos de menos de 20.000 millones de parámetros. La model card también reporta un rendimiento de razonamiento matemático de nivel de medalla de oro en competiciones (certificación oficial en la CMO 2026 con 123/126 y 32 puntos en autoevaluación de la IMO 2026).

La relevancia actual del modelo radica en su enfoque en inferencia local eficiente: la model card reporta 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con unos 3 GB de uso de memoria, gracias a técnicas de prefetch de expertos (LES 1.0) y entrenamiento nativo de enrutamiento con prefetch. La variante MLX está orientada al ecosistema de Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, serie MiniCPM5 (tipo `minicpm5_moe`) |
| Parametros totales | 15B (según el nombre del modelo; el recuento de parámetros de Hugging Face no está verificado) |
| Parametros activos | 2.5B (según el nombre del modelo) |
| Longitud de contexto | no disponible (etiquetado como `long-context`, sin cifra concreta en la información proporcionada) |
| Tipos de cuantizacion | no disponible (formato MLX; no se detallan cuantizaciones concretas) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (variante MLX; tamaño del repositorio: 9,2 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de Mixture-of-Experts (MoE) dispersa, identificada en los metadatos como `minicpm5_moe`, con 15.000 millones de parámetros totales y 2.500 millones activos por token. La model card menciona que, sobre la base de LES 1.0, el modelo introduce entrenamiento nativo de enrutamiento con prefetch (native prefetch-routing training), que mejora la precisión de predicción de prefetch de expertos en torno a un 11 % de media. Esta técnica está orientada a reducir la latencia de carga de expertos en memoria durante la inferencia en dispositivo.

Los datos de entrenamiento provienen de varios conjuntos publicados por OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de conjuntos específicos de SFT para agentes y de RL sugiere fases de ajuste supervisado orientadas a agentes y de aprendizaje por refuerzo, aunque la model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni los algoritmos concretos de RLHF/DPO empleados.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento matemático de alto nivel: la model card reporta certificación de medalla de oro en la CMO 2026 (123/126) y 32 puntos en autoevaluación de la IMO 2026, por encima del corte de medalla de oro (29).
- Capacidades de agente de código y agente de trabajo general (work-agent y coding-agent), con compatibilidad declarada con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Soporte de tool calling / function calling (etiqueta `tool-calling`).
- Contexto largo (etiqueta `long-context`; longitud concreta no disponible).
- Inferencia en dispositivo (etiquetas `on-device` y `edge-ai`), con velocidades reportadas de 52 tokens/s sin restricción de memoria y 30 tokens/s con unos 3 GB de memoria en un iPhone 18 Pro Max.
- Compatible con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Asistente de código local en portátiles Apple Silicon: la variante MLX permite ejecutar el modelo en un Mac con memoria unificada, ofreciendo generación y revisión de código sin enviar el código a servicios en la nube, lo que es adecuado para entornos con requisitos de privacidad.
- Agente de trabajo en dispositivo para teléfonos: con unos 3 GB de memoria y 30 tokens/s reportados en un iPhone 18 Pro Max, el modelo puede ejecutar tareas de agente multi-paso (resúmenes, gestión de correo, planificación) manteniendo los datos privados en el dispositivo.
- Automatización de flujos con tool calling: el soporte de function calling y la compatibilidad con arneses de agente (Codex, Claude Code, DeepSeek Harness, WorkBuddy) permiten integrarlo en pipelines que invocan herramientas externas, APIs o scripts locales.
- Tutoría y resolución de problemas matemáticos: el rendimiento reportado de nivel de medalla de oro en competiciones matemáticas lo hace adecuado para asistencia educativa en matemáticas avanzadas, con explicaciones paso a paso.
- Procesamiento de documentos largos en local: la etiqueta `long-context` indica soporte para entradas extensas, útil para resumen y extracción de información en documentos que no deben salir del dispositivo (la longitud exacta no está disponible).
- Chat multilingüe inglés-chino en entornos de borde: atención al cliente o asistentes internos para organizaciones que operan en inglés y chino, ejecutados en hardware local sin dependencia de la nube.
- Prototipado rápido de agentes en investigación: al ser un modelo pequeño en parámetros activos (2,5B) con licencia Apache 2.0, es viable para experimentación académica en razonamiento y agentes con recursos limitados.

## Benchmarks y rendimiento

| Benchmark | Resultado reportado | Notas |
|---|---|---|
| AA-Index | 11 | Primer puesto entre modelos de menos de 20B según la model card |
| CMO 2026 (finales) | 123/126 | Certificación oficial de medalla de oro |
| IMO 2026 (autoevaluación) | 32 | Por encima del corte de medalla de oro (29) |
| Velocidad de decodificación (iPhone 18 Pro Max, sin restricción de memoria) | 52 tokens/s | Reportado en la model card |
| Velocidad de decodificación (iPhone 18 Pro Max, ~3 GB de memoria) | 30 tokens/s | Reportado en la model card |
| Precisión de predicción de prefetch de expertos | +11 % de media | Mejora respecto a LES 1.0 |

No se han publicado en la información disponible resultados numéricos de benchmarks estándar como MMLU, HumanEval o GSM8K. La model card incluye un gráfico radar comparativo por dimensiones (conocimiento general, matemáticas, código, seguimiento de instrucciones) frente a Qwen3.6-35B-A3B, Qwen3.5-35B-A3B, Gemma-4-26B-A4B-it, LFM2.5-24B-A2B y Nemotron-Lightning-30B-A3B, pero sin valores numéricos extraíbles en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma oficial. El repositorio pesa 9,2 GB en formato MLX; la model card reporta unos 3 GB de uso de memoria en un iPhone 18 Pro Max en el modo de 30 tokens/s.
- GPU recomendadas: hardware Apple Silicon (la variante es MLX, orientada a chips de Apple); no se especifican GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, según el enfoque on-device declarado (teléfonos y PC); no se detallan modelos concretos de GPU de consumo.
- Opciones de despliegue: formato MLX para Apple Silicon; los metadatos indican compatibilidad con `transformers` y `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 52 tokens/s sin restricción de memoria y 30 tokens/s con ~3 GB de memoria en un iPhone 18 Pro Max (datos de la model card).

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-MLX | 15B | 2.5B | no disponible | Apache 2.0 | Primer puesto en AA-Index entre modelos <20B según la model card |
| Qwen3.6-35B-A3B | 35B | 3B | no disponible | no disponible | Superado en capacidad global por MiniCPM5 según la model card |
| Qwen3.5-35B-A3B | 35B | 3B | no disponible | no disponible | Incluido en el radar comparativo de la model card |
| Gemma-4-26B-A4B-it | 26B | 4B | no disponible | no disponible | Incluido en el radar comparativo de la model card |
| LFM2.5-24B-A2B | 24B | 2B | no disponible | no disponible | Incluido en el radar comparativo de la model card |
| Nemotron-Lightning-30B-A3B | 30B | 3B | no disponible | no disponible | Incluido en el radar comparativo de la model card |

La comparación cuantitativa detallada (benchmarks por dimensión) solo está disponible en forma de gráfico radar en la model card, sin valores numéricos en la información proporcionada. Los datos de contexto y licencia de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Longitud de contexto: aunque se etiqueta como `long-context`, no se proporciona la cifra exacta, lo que impide planificar despliegues con requisitos de contexto concretos.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de fiabilidad factual en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento (Ultra-FineWeb, UltraData, etc.) si se requiere trazabilidad completa.
- Variante MLX: está orientada al ecosistema Apple Silicon; para despliegues en GPU NVIDIA u otros entornos será necesario usar otra variante del modelo (no incluida en esta ficha).
- Recuento de parámetros no verificado: los metadatos de Hugging Face advierten de que el recuento de parámetros no está verificado; los tamaños de 15B totales y 2,5B activos provienen del nombre del modelo y de la model card.
- Benchmarks: los resultados de CMO 2026 son oficiales, pero el de IMO 2026 es una autoevaluación del propio autor, lo que reduce su fiabilidad como referencia independiente.
- Compatibilidad con arneses de agente: la lista de arneses compatibles (Codex, Claude Code, DeepSeek Harness, WorkBuddy) proviene de la model card y no se detallan versiones ni requisitos de integración.

## Enlaces

- Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-MLX
- README en chino: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-MLX/blob/main/README-cn.md
- Informe técnico MiniCPM (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Segundo arXiv referenciado (2602.09003): https://arxiv.org/abs/2602.09003
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
