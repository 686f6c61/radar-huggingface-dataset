# openbmb/MiniCPM5-15B-A2.5B-Q3_gud-LCO-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje con arquitectura de mezcla de expertos (MoE) dispersa desarrollado por OpenBMB (ModelBest) dentro de la familia MiniCPM5. Está diseñado específicamente para agentes que se ejecutan en dispositivo local (moviles y PCs), priorizando la eficiencia de inferencia y la privacidad de los datos frente a los modelos desplegados en nube. El modelo combina una capacidad de razonamiento de nivel competitivo con un consumo de memoria reducido gracias a su entrenamiento con enrutamiento y prefetch nativo de expertos.

El checkpoint concreto de esta ficha es un GGUF repackado con cuantización Q3_gud, orientado a inferencia en dispositivos con memoria limitada (por ejemplo, iPhone con 12 GB o menos). Incluye un predictor de expertos entrenado que se empaqueta dentro del propio fichero para anticipar qué expertos se necesitarán, lo que permite modos de ejecución con streaming de expertos desde almacenamiento o mapeo completo en memoria.

La relevancia actual del modelo radica en su densidad de capacidad: según el autor, supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parámetros totales, y alcanza certificación de medalla de oro en la Olimpiada China de Matemáticas (CMO 2026) con 123/126 puntos. Es el primer modelo on-device que el autor declara con nivel de medalla de oro en la IMO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) dispersa, familia MiniCPM5 |
| Parametros totales | 7.269.964.000 (dato de safetensors); la nomenclatura del modelo indica 15B-A2.5B (no disponible la discrepancia exacta entre ambas cifras) |
| Parametros activos | 2,5B (según nomenclatura A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_gud (expertos enrutados en Q3_K, resto de pesos con receta Q4_K_M); existe versión Q4_K_M y versión full-precision |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repackado para llama.cpp-omni); safetensors disponible en el modelo base |
| Tamano del repo | 6,8 GB |
| Requisito de runtime | llama.cpp-omni (no carga en llama.cpp estándar) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B emplea una arquitectura de mezcla de expertos dispersa con aproximadamente 2,5B de parámetros activos por token. El modelo introduce entrenamiento nativo de prefetch-routing, que mejora la precisión de predicción de expertos en torno a un 11% de media respecto a la versión anterior basada en LES 1.0. Esta innovación permite anticipar los expertos necesarios y reducir la latencia en inferencia local con memoria limitada.

Los datos de entrenamiento provienen de los conjuntos UltraData de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets específicos de SFT y RL indica un pipeline de ajuste supervisado seguido de aprendizaje por refuerzo, orientado tanto a tareas generales de agente como a código y matemáticas. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento matemático de alto nivel: certificación de medalla de oro en CMO 2026 (123/126) y puntuación de 32 en autoevaluación IMO 2026, por encima del corte de oro de 29.
- Capacidades de agente de propósito general y de agente de programación (coding agent).
- Soporte de tool calling / function calling.
- Compatibilidad con harnesses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Razonamiento multi-paso orientado a tareas de agente.
- Inferencia on-device con predictor de expertos integrado para prefetch.
- Capacidad de ejecución en dos modos: ahorro de memoria (streaming de expertos) y máxima velocidad (mapeo completo en memoria).

## Casos de uso

- Asistente de agente local en movil: el modelo se ejecuta en un iPhone con 12 GB o menos usando el modo de ahorro de memoria, manteniendo los datos privados en el dispositivo y ofreciendo respuestas conversacionales y de tarea sin enviar información a la nube.
- Agente de programación en escritorio: integrado en harnesses como Claude Code o Codex, el modelo puede resolver tareas de código multi-paso localmente, aprovechando su soporte de tool calling para invocar herramientas del entorno de desarrollo.
- Tutor de matemáticas offline: gracias a su rendimiento de nivel olímpico, puede resolver y explicar problemas matemáticos complejos en dispositivos sin conexión, útil en entornos educativos con conectividad limitada.
- Automatización de flujos de trabajo personales: con tool calling y razonamiento multi-paso, el modelo puede orquestar acciones sobre aplicaciones locales (calendario, correo, ficheros) en un PC, manteniendo la privacidad de los datos del usuario.
- Despliegue en dispositivos edge con RAM restringida: el modo memory saver con streaming de expertos desde almacenamiento permite ejecutar el modelo en hardware con memoria muy limitada, habilitando asistentes locales en dispositivos de gama baja.
- Prototipado de agentes en investigación: la licencia Apache 2.0 y el formato GGUF facilitan experimentar con arquitecturas MoE y técnicas de prefetch de expertos en entornos de investigación sin restricciones comerciales.
- Asistencia multilingüe inglés-chino: atención al cliente o generación de contenido en ambos idiomas en entornos locales, con contexto conversacional multi-turno.

## Benchmarks y rendimiento

| Benchmark | MiniCPM5-15B-A2.5B | Referencia |
|---|---|---|
| AA-Index | 11 (primero entre modelos <20B) | no disponible el resto de la tabla |
| CMO 2026 | 123/126 (medalla de oro) | no disponible |
| IMO 2026 (autoevaluación) | 32 (corte de oro: 29) | no disponible |
| Comparativa global | Supera a Qwen3.6-35B-A3B en capacidad global | Qwen3.6-35B-A3B |
| Velocidad de decodificación | 52 tokens/s (iPhone 18 Pro Max, sin restricción de memoria) | no disponible |
| Velocidad con ~3 GB de memoria | 30 tokens/s (iPhone 18 Pro Max) | no disponible |

No se han publicado en la información disponible resultados detallados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q3_gud ocupa 6,8 GB en disco; el modo memory saver requiere aproximadamente 3 GB de memoria según el dato de velocidad del autor; el modo fastest requiere RAM suficiente para mapear el fichero completo.
- Dispositivos objetivo: iPhone con 12 GB de memoria o menos, PCs y dispositivos edge.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible confirmación explícita; el enfoque del modelo es on-device (CPU/NPU de movil y PC).
- Opciones de despliegue: llama.cpp-omni (runtime específico); no es compatible con llama.cpp estándar. Existe versión GGUF alternativa (MiniCPM5-15B-A2.5B-GGUF) para otros runtimes.
- Latencia y throughput: 52 tokens/s en iPhone 18 Pro Max sin restricción de memoria; 30 tokens/s con ~3 GB de uso de memoria en el mismo dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B (nomenclatura) / 7,27B (safetensors) | 2,5B | no disponible | Apache 2.0 | Primero on-device con nivel oro IMO según el autor |
| Qwen3.6-35B-A3B | 35B | 3B | no disponible | no disponible | Superado en capacidad global por MiniCPM5 según el autor |
| Qwen3.5-35B-A3B | 35B | 3B | no disponible | no disponible | Incluido en el radar de capacidades del autor |
| Gemma-4-26B-A4B-it | 26B | 4B | no disponible | no disponible | Incluido en el radar de capacidades del autor |
| LFM2.5-24B-A2B | 24B | 2B | no disponible | no disponible | Incluido en el radar de capacidades del autor |
| Nemotron-Lightning-30B-A3B | 30B | 3B | no disponible | no disponible | Incluido en el radar de capacidades del autor |

No se dispone de datos de benchmarks comparativos detallados (MMLU, HumanEval, GSM8K) para el resto de modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay soporte declarado de castellano ni de otros idiomas.
- La cuantización Q3_gud prioriza el tamaño reducido sobre la calidad de salida; el propio autor recomienda Q4_K_M o full-precision para mejor calidad.
- Requiere un runtime específico (llama.cpp-omni) y no carga en llama.cpp estándar, lo que limita la portabilidad.
- Existe una discrepancia entre la nomenclatura del modelo (15B) y los parámetros reales en safetensors (7,27B); conviene verificar las especificaciones exactas antes de dimensionar el hardware.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan tasas específicas.
- No se documentan sesgos conocidos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datasets de entrenamiento.
- El rendimiento de 52 tokens/s está medido en un iPhone 18 Pro Max; en hardware inferior la latencia será mayor.
- No se especifica la longitud de contexto soportada, dato crítico para aplicaciones de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Q3_gud-LCO-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Versión GGUF estándar: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Versión Q4_K_M: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Q4_K_M-LCO-GGUF
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Paper adicional: https://arxiv.org/abs/2602.09003
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- Runtime llama.cpp-omni: https://github.com/tc-mb/llama.cpp-omni
- MiniCPM-V-Apps: https://github.com/OpenBMB/MiniCPM-V-Apps
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
