# openbmb/MiniCPM5-15B-A2.5B-Q3_gud-LCO-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB, disenado especificamente para agentes que se ejecutan en dispositivo (on-device). El modelo combina un total de 15.000 millones de parametros con solo 2.500 millones de parametros activos por token, lo que permite una inferencia eficiente en telefonos y PC sin sacrificar capacidad. Esta ficha corresponde a la variante GGUF cuantizada en Q3_gud (LCO), un repack optimizado para dispositivos con memoria limitada, como iPhones de hasta 12 GB de RAM.

El modelo destaca por su densidad de capacidad: segun la model card, supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y alcanza el primer puesto en el AA-Index entre modelos de menos de 20.000 millones de parametros. Ademas, incorpora entrenamiento nativo de prefetch-routing (LES 1.0) que mejora la precision de prediccion de expertos en aproximadamente un 11 %, permitiendo velocidades de decodificacion de 30 tokens/s con unos 3 GB de memoria en un iPhone 18 Pro Max.

La relevancia actual del modelo radica en su enfoque en agentes locales con privacidad de datos, compatibilidad con harnesses de agentes como Codex, Claude Code, DeepSeek Harness y WorkBuddy, y capacidades de razonamiento matematico de nivel medalla de oro en olimpiadas (CMO 2026 e IMO 2026). La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, transformer |
| Parametros totales | 15.000 millones (aproximado; 7.269.964.000 en metadatos del Hub para esta variante cuantizada) |
| Parametros activos | 2.500 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_gud (expertos enrutados en Q3_K, resto de pesos segun receta Q4_K_M); existe tambien Q4_K_M y version full-precision |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (requiere llama.cpp-omni; no compatible con llama.cpp estandar) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B es un modelo MoE disperso de la serie MiniCPM5. La arquitectura emplea enrutamiento de expertos con un total de 15.000 millones de parametros y 2.500 millones activos por token, lo que reduce el coste computacional por token a la vez que mantiene una alta capacidad representacional. La variante Q3_gud incluida en este repositorio es un repack GGUF que reordena los pesos cuantizados para inferencia on-device y empaqueta un predictor de expertos entrenado que ayuda a precargar los siguientes expertos.

El entrenamiento se apoya en un conjunto de datasets propietarios de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets especificos de SFT de agentes y de RL sugiere fases de ajuste supervisado orientadas a agentes y refuerzo (RL) para mejorar el razonamiento y el uso de herramientas. Como innovacion tecnica destacable, el modelo introduce entrenamiento nativo de prefetch-routing (LES 1.0), que mejora la precision de prediccion de expertos en aproximadamente un 11 % y habilita modos de inferencia con streaming de expertos desde almacenamiento (memory saver) o mapeo completo en memoria (fastest). No se dispone de datos sobre el numero exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general, con capacidades de agente de proposito general y de codigo.
- Razonamiento matematico de alto nivel: certificacion de medalla de oro en CMO 2026 (123/126) y puntuacion de 32 en autoevaluacion de IMO 2026, por encima del corte de medalla de oro (29).
- Soporte de tool calling y function calling, orientado a harnesses de agentes (Codex, Claude Code, DeepSeek Harness, WorkBuddy).
- Razonamiento multi-paso y ejecucion de agentes en dispositivo.
- Capacidades multilingues limitadas a ingles y chino.
- Inferencia on-device optimizada con predictor de expertos integrado y modos de memoria (memory saver y fastest).
- Compatibilidad con endpoints y pipeline de text-generation en transformers.

## Casos de uso

- Agentes de codigo locales: el modelo puede integrarse en harnesses como Claude Code o Codex para asistencia de programacion en dispositivo, manteniendo el codigo y los datos privados en la maquina del usuario gracias a su inferencia local y su soporte de tool calling.
- Asistentes personales en movil: con 2.500 millones de parametros activos y unos 3 GB de memoria, puede ejecutarse en iPhones de hasta 12 GB de RAM para tareas de conversacion multi-turno y automatizacion de acciones del sistema mediante function calling.
- Razonamiento matematico asistido: su nivel de medalla de oro en olimpiadas lo hace adecuado para tutoria matematica avanzada, resolucion de problemas paso a paso y verificacion de demostraciones en entornos educativos o de investigacion.
- Automatizacion de flujos de trabajo con agentes: el modelo puede orquestar llamadas a herramientas y APIs en pipelines multi-paso, con la ventaja de que los datos sensibles no salen del dispositivo.
- Procesamiento de documentos en ingles y chino: su soporte bilingue permite tareas de resumen, extraccion y clasificacion de documentos en ambos idiomas en entornos de escritorio.
- Prototipado y evaluacion de agentes en edge: desarrolladores pueden desplegar el modelo en PC o movil para probar harnesses de agentes y flujos de tool calling antes de escalar a modelos mayores.
- Inferencia con restricciones de memoria: el modo memory saver con streaming de expertos permite ejecutar el modelo en dispositivos con RAM limitada, habilitando casos de uso en hardware de gama media.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AA-Index | 11 | Primer puesto entre modelos de menos de 20.000 millones de parametros |
| CMO 2026 | 123/126 | Certificacion oficial de medalla de oro |
| IMO 2026 (autoevaluacion) | 32 | Por encima del corte de medalla de oro (29) |
| Velocidad de decodificacion (iPhone 18 Pro Max, sin restriccion de memoria) | 52 tokens/s | Inferencia on-device |
| Velocidad de decodificacion (iPhone 18 Pro Max, ~3 GB de memoria) | 30 tokens/s | Modo con restriccion de memoria |
| Mejora de precision de prefetch de expertos | ~11 % | Gracias a entrenamiento nativo de prefetch-routing (LES 1.0) |

La model card indica que el modelo supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales. No se han publicado resultados detallados de benchmarks como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: unos 3 GB de memoria en el modo con restriccion de memoria en iPhone 18 Pro Max; el archivo GGUF Q3_gud ocupa 6,9 GB en disco.
- GPU recomendadas: no se especifican GPU de escritorio en la informacion disponible; el modelo esta orientado a inferencia on-device en telefonos y PC.
- Cabe en consumer GPU: si, en funcion del modo de inferencia; el modo memory saver reduce el uso de memoria a unos 3 GB.
- Opciones de despliegue: llama.cpp-omni (requerido para esta variante Q3_gud; no compatible con llama.cpp estandar). Para llama.cpp estandar debe usarse la variante MiniCPM5-15B-A2.5B-GGUF. Tambien es compatible con transformers y endpoints.
- Latencia y throughput estimados: 52 tokens/s sin restriccion de memoria y 30 tokens/s con unos 3 GB de memoria en iPhone 18 Pro Max.
- Aplicaciones compatibles: MiniCPM-V-Apps descarga automaticamente esta variante para la entrada MiniCPM5-15B-A2.5B.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15.000 M | 2.500 M | no disponible | Apache 2.0 | Primer puesto en AA-Index entre modelos <20B; medalla de oro CMO 2026 |
| Qwen3.6-35B-A3B | 35.000 M | 3.000 M | no disponible | no disponible | Superado en capacidad global por MiniCPM5 segun la model card |
| Qwen3.5-35B-A3B | 35.000 M | 3.000 M | no disponible | no disponible | Incluido en el radar comparativo de la model card |
| Gemma-4-26B-A4B-it | 26.000 M | 4.000 M | no disponible | no disponible | Incluido en el radar comparativo de la model card |
| LFM2.5-24B-A2B | 24.000 M | 2.000 M | no disponible | no disponible | Incluido en el radar comparativo de la model card |
| Nemotron-Lightning-30B-A3B | 30.000 M | 3.000 M | no disponible | no disponible | Incluido en el radar comparativo de la model card |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido incorrecto; no se han publicado tasas de alucinacion.
- Limitaciones de contexto o idioma: solo soporta ingles y chino; la longitud de contexto no esta disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones de copyleft.
- Caveat de despliegue: esta variante Q3_gud requiere llama.cpp-omni y no puede cargarse con llama.cpp estandar; para ello debe usarse MiniCPM5-15B-A2.5B-GGUF.
- Calidad de cuantizacion: la cuantizacion Q3_gud reduce la calidad de salida respecto a Q4_K_M y a la version full-precision; se recomienda Q4_K_M o full-precision cuando la memoria lo permita.
- Parametros en metadatos: el Hub reporta 7.269.964.000 parametros de pesos completos para esta variante cuantizada, lo que difiere de los 15.000 millones totales del modelo base; esto se debe a la cuantizacion y al repack, no a una version reducida.
- Uso en produccion: el modelo esta optimizado para on-device; para cargas de servidor de alta concurrencia puede ser preferible una variante full-precision o un modelo mayor.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Q3_gud-LCO-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante GGUF para llama.cpp estandar: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Variante Q4_K_M: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Q4_K_M-LCO-GGUF
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- llama.cpp-omni: https://github.com/tc-mb/llama.cpp-omni
- MiniCPM-V-Apps: https://github.com/OpenBMB/MiniCPM-V-Apps
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
- Paper adicional referenciado en tags: arxiv:2602.09003
