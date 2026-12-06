# openbmb/MiniCPM5-15B-A2.5B

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB, dentro de la serie MiniCPM5. Con 15.000 millones de parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, está disenado especificamente para su despliegue como agente en dispositivos locales (telefonos y PC), sin depender de la nube.

El modelo aborda el problema de ejecutar agentes autonomos con capacidades de razonamiento, codigo y tool calling en hardware de consumo. Segun la model card, alcanza 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria y 30 tokens/s con unos 3 GB de uso de memoria, gracias a la formacion nativa en prefetch-routing que mejora la precision de prediccion de expertos en aproximadamente un 11% respecto a LES 1.0.

Su relevancia actual radica en su densidad de capacidad: el autor afirma que supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y que obtiene una puntuacion de 11 en el indice AA-Index, liderando entre modelos de menos de 20B. Ademas, segun la model card, alcanza nivel de medalla de oro en olimpiadas matematicas (IMO/CMO), lo que lo posiciona como el primer modelo on-device en lograr ese hito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, transformer; familia MiniCPM5 |
| Parametros totales | 15.002.556.640 |
| Parametros activos | aproximadamente 2.500 millones (A2.5B) |
| Longitud de contexto | no disponible (etiqueta long-context, sin cifra concreta) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B emplea una arquitectura transformer con capas de mezcla de expertos dispersa (MoE), con 15.000 millones de parametros totales de los que se activan aproximadamente 2.500 millones por token. El modelo incorpora formacion nativa en prefetch-routing, una innovacion que mejora la precision de prediccion de expertos en aproximadamente un 11% de media respecto a la version anterior LES 1.0, lo que permite anticipar que expertos seran necesarios y reducir la latencia en inferencia local.

El entrenamiento utiliza un conjunto de datos propietario de OpenBMB que incluye Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets especificos de SFT para agentes y de RL sugiere un pipeline de ajuste supervisado seguido de aprendizaje por refuerzo orientado a tareas agenticas. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento matematico de alto nivel: segun la model card, certificacion de medalla de oro en la final del CMO 2026 con 123/126 puntos y puntuacion de 32 en autoevaluacion del IMO 2026 (superando el corte de oro de 29).
- Generacion de codigo y capacidades de agente de programacion (coding-agent).
- Tool calling y function calling, con compatibilidad con arneses de agentes como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Razonamiento multi-paso y comportamiento agentico general-purpose.
- Capacidades de contexto largo (etiqueta long-context).
- Inferencia on-device optimizada para telefonos y PC, con soporte de prefetch de expertos.

## Casos de uso

- Agente de programacion local: el modelo puede integrarse en arneses como Claude Code o Codex para asistir en tareas de codigo directamente en el portatil del desarrollador, manteniendo el codigo y los datos privados en el dispositivo gracias a sus aproximadamente 2.500 millones de parametros activos.
- Asistente personal en telefono movil: con 30 tokens/s y unos 3 GB de memoria en un iPhone 18 Pro Max, puede gestionar conversaciones multi-turno y tareas de agente sin conexion a la nube, preservando la privacidad del usuario.
- Razonamiento matematico y tutoring: su rendimiento de nivel olimpico (123/126 en CMO 2026) lo hace adecuado para resolver problemas matematicos complejos y explicar soluciones paso a paso en entornos educativos.
- Automatizacion de flujos de trabajo con tool calling: puede orquestar llamadas a funciones y APIs en pipelines de agentes multi-paso, por ejemplo para gestionar calendarios, correo o consultas a bases de datos locales.
- Atencion al cliente en dispositivos edge: desplegado en terminales de punto de venta o quioscos con hardware limitado, puede gestionar conversaciones multi-turno en ingles y chino sin latencia de red.
- Procesamiento de documentos largos: su soporte de contexto largo permite resumir y extraer informacion de contratos, informes o documentacion tecnica en local, sin enviar datos sensibles a servidores externos.
- Asistente de investigacion offline: investigadores pueden ejecutar el modelo en PC de consumo para tareas de generacion y analisis de texto en entornos sin conectividad o con requisitos estrictos de confidencialidad.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AA-Index | 11 | Primero entre modelos de menos de 20B segun el autor |
| CMO 2026 (final oficial) | 123/126 | Certificacion oficial de medalla de oro |
| IMO 2026 (autoevaluacion) | 32 | Supera el corte de oro de 29 |
| Prefetch-routing accuracy | +11% medio | Respecto a LES 1.0 |
| Decodificacion en iPhone 18 Pro Max | 52 tokens/s | Sin restricciones de memoria |
| Decodificacion en iPhone 18 Pro Max | 30 tokens/s | Con aproximadamente 3 GB de memoria |

No se han publicado en la informacion disponible resultados detallados de MMLU, HumanEval, GSM8K u otros benchmarks estandar con cifras numericas concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 15.000 millones de parametros totales, en precision completa (BF16) requeriria aproximadamente 30 GB, y en cuantizaciones de 4 bits podria reducirse a alrededor de 8-10 GB, aunque el autor no publica cifras oficiales.
- El autor reporta un uso de aproximadamente 3 GB de memoria en iPhone 18 Pro Max con 30 tokens/s, lo que sugiere un modo de despliegue altamente optimizado para edge.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria esperar soporte en A100, H100 y RTX 4090, pero no se confirma.
- Cabe en GPU de consumo: previsiblemente si en modelos con 16-24 GB de VRAM en cuantizacion, aunque no se confirma oficialmente.
- Opciones de despliegue: transformers (libreria declarada); compatibilidad con endpoints. No se confirman vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 52 tokens/s sin restriccion de memoria y 30 tokens/s con 3 GB en iPhone 18 Pro Max.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B | aproximadamente 2.5B | no disponible | Apache 2.0 | AA-Index 11, primero sub-20B segun autor |
| Qwen3.6-35B-A3B | 35B | aproximadamente 3B | no disponible | no disponible | Superado en capacidad global por MiniCPM5 segun el autor |
| Qwen3.5-35B-A3B | 35B | aproximadamente 3B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| Gemma-4-26B-A4B-it | 26B | aproximadamente 4B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| LFM2.5-24B-A2B | 24B | aproximadamente 2B | no disponible | no disponible | Incluido en el radar comparativo del autor |
| Nemotron-Lightning-30B-A3B | 30B | aproximadamente 3B | no disponible | no disponible | Incluido en el radar comparativo del autor |

Los datos de rendimiento comparativo proceden exclusivamente de la model card del autor; no se dispone de evaluaciones independientes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; como todo modelo entrenado con datos web, es previsible que herede sesgos de sus fuentes.
- Riesgo de alucinacion: no cuantificado en la model card; debe asumirse el riesgo habitual en modelos generativos, especialmente en dominios fuera de matematicas y codigo.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto: la etiqueta long-context no viene acompanada de una cifra concreta, lo que impide planificar despliegues con requisitos especificos de ventana.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben revisarse las condiciones de los datasets de entrenamiento si se redistribuye el modelo.
- Caveats para produccion: las cifras de rendimiento (AA-Index, IMO, velocidad en iPhone) proceden del propio autor y no han sido verificadas de forma independiente; la cuantizacion y el soporte en frameworks de inferencia distintos de transformers no estan confirmados.
- El rendimiento en hardware distinto al reportado (iPhone 18 Pro Max) puede variar significativamente.

## Enlaces

- Hugging Face: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Model card en chino: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/main/README-cn.md
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- GitHub: https://github.com/OpenBMB/MiniCPM
- MiniCPM Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- arXiv 2602.09003: no disponible como enlace directo en la informacion proporcionada
- MiniCPM Wiki (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- UltraData: https://openbmb.cn/ultradata/
