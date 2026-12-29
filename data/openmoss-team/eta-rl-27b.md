# OpenMOSS-Team/ETA-RL-27B

## Resumen

ETA-RL-27B es un modelo multimodal de 27.356.728.560 parámetros (aproximadamente 27,4 mil millones) desarrollado por OpenMOSS-Team, diseñado como agente encarnado (embodied agent) para robótica manipulativa. Se trata de un ajuste fino de Qwen3.8-27B entrenado con aprendizaje por refuerzo verificable de extremo a extremo (RLVR) sobre el checkpoint RL Step 436, distribuido en BF16 sin cuantizar. El modelo percibe observaciones RGB/RGB-D multivista y propiocepción cruda del robot, razona sobre tareas de manipulación de horizonte largo e interactúa con entornos de simulación y robots reales mediante una interfaz de control llamada Clean MCP.

La relevancia del modelo reside en que combina capacidades de visión-lenguaje con tool calling multimodal y un entrenamiento de refuerzo con verificadores offline deterministas, lo que permite convertir instrucciones de manipulación en secuencias de acciones ejecutables en distintos harness de código abierto (pi, codex, kimi_code, opencode y deepseek_harness). Su arquitectura utiliza 48 capas de atención lineal GDN más 16 capas de atención completa, con una ventana de contexto máxima de 262.144 tokens, lo que lo hace especialmente adecuado para episodios largos con historial multimodal extenso.

El modelo se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de robótica, y viene acompañado de un modelo borrador (DSpine) alineado para decodificación especulativa sin pérdida. Las evaluaciones publicadas en simulación reportan una tasa de éxito global del 79,27 % sobre 438 tareas y un 76,00 % en la suite oficial VLABench de 5 pistas en régimen completamente fuera de distribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal: 48 capas de atención lineal GDN + 16 capas de atención completa; clase Qwen3_5ForConditionalGeneration |
| Parámetros totales | 27.356.728.560 (aproximadamente 27,4 mil millones) |
| Parámetros activos | No disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | BF16 sin cuantizar en el checkpoint oficial; no se detallan otros formatos cuantizados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (8 shards numerados + model.safetensors.index.json), BF16 |

## Arquitectura y entrenamiento

ETA-RL-27B parte de Qwen3.8-27B y utiliza una arquitectura híbrida de atención: 48 capas de atención lineal GDN (atención lineal con transformación de estado) combinadas con 16 capas de atención completa, lo que permite manejar ventanas de contexto de 262.144 tokens con un coste computacional reducido en las capas lineales. El modelo es multimodal de extremo a extremo: procesa texto, imágenes RGB/RGB-D multivista y propiocepción cruda del robot como entradas, y genera tanto razonamiento como acciones de control.

El entrenamiento se basa en RLVR (Reinforcement Learning with Verifiable Rewards) de extremo a extremo, evaluado con verificadores offline deterministas en simulación. El checkpoint publicado corresponde al paso de RL 436. El repositorio incluye un modelo borrador companion, ETA-RL-27B-DSpine, alineado para decodificación especulativa sin pérdida, que acelera la inferencia. La interfaz de control empleada es Clean MCP, compatible con harness de programación de código abierto, y el paquete incluye un robot_sdk/ opcional. No se detalla en la información disponible el volumen total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Percepción visual multivista: procesa observaciones RGB y RGB-D de varias cámaras simultáneamente.
- Percepción propioceptiva: consume señales crudas de propiocepción del robot como parte del estado de entrada.
- Razonamiento sobre tareas de manipulación de horizonte largo: encadena pasos multi-etapa para completar tareas complejas.
- Tool calling multimodal: formatea llamadas a herramientas con plantilla de chat y procesador incluidos.
- Interacción con entornos de simulación y robots reales a través de la interfaz Clean MCP y el SDK robot_sdk/.
- Compatibilidad con harness de programación open source: pi, codex, kimi_code, opencode y deepseek_harness.
- Generación de texto y razonamiento conversacional multi-turno.
- Decodificación especulativa sin pérdida mediante el modelo borrador DSpine (opcional).
- Capacidades multilingues: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas de manipulación en simulación: el modelo puede ejecutar políticas en LIBERO, RoboSuite, RoboTwin 2.0 y RoboCasa aprovechando su entrenamiento RLVR y su contexto de 262.144 tokens para mantener el historial completo del episodio.
- Generación de código de control robótico: gracias al soporte de tool calling multimodal y a la compatibilidad con harness como codex o opencode, puede generar y ejecutar scripts que invocan el robot_sdk/ para secuencias de agarre y colocación.
- Validación previa al despliegue físico: el modelo puede operar en un bucle de simulación donde se verifican acciones antes de enviarlas a hardware, cumpliendo la recomendación de la propia model card de validar en simulación antes del despliegue.
- Investigación en aprendizaje por refuerzo verificable: los verificadores offline deterministas y las métricas por benchmark lo convierten en una base reproducible para experimentos RLVR con 438 tareas estandarizadas.
- Integración como agente en pipelines de robótica colaborativa: la interfaz Clean MCP permite conectar el modelo a un orquestador que gestione múltiples robots o cámaras, usando la ventana de contexto extensa para mantener estado compartido entre episodios.
- Desarrollo de asistentes de programación para robótica: el modelo puede responder consultas sobre APIs de control, interpretar observaciones visuales de una escena y proponer el siguiente paso en un flujo de depuración.
- Evaluación comparativa de políticas de manipulación: sirve como línea base RLVR sobre suites abiertas (LIBERO-Std, LIBERO-Pro, LIBERO-Pro2, RoboSuite, RoboTwin 2.0, RoboCasa, VLABench) para contrastar nuevas políticas.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados en BF16 puro con verificadores offline deterministas sobre 5 harness de programación open source.

Full-Bench 438t (2.190 episodios en 6 benchmarks):

| Benchmark | Split / régimen | Episodios exitosos / válidos | Tasa de éxito |
|---|---|---:|---:|
| LIBERO-Std (130 tareas) | In-domain (LIBERO-40 + libero_90) | 565 / 650 | 86,92 % |
| LIBERO-Pro (160 tareas) | OOD (4 perturbaciones) | 650 / 800 | 81,25 % |
| LIBERO-Pro2 (40 tareas) | OOD | 172 / 200 | 86,00 % |
| RoboSuite (11 tareas) | Mixto (6 vistas / 5 no vistas) | 41 / 55 | 74,55 % |
| RoboTwin 2.0 (50 tareas bimanuales) | Mixto (33 vistas / 17 no vistas) | 165 / 250 | 66,00 % |
| RoboCasa (47 tareas de cocina) | Mixto (34 vistas / 13 no vistas) | 143 / 235 | 60,85 % |
| Global (438 tareas) | — | 1.736 / 2.190 | 79,27 % |

Ablaciones pareadas con misma semilla sobre las 438 tareas: eliminar los criterios verificadores del espacio de trabajo (no_criteria) da 79,73 % (+0,46 pp); revertir a los prompts originales del benchmark (raw_prompt, sin criterios) da 68,24 % (incluido un 84,50 % en LIBERO-40).

Generalización entre benchmarks no vistos (VLABench Official 5-Track, 100 % OOD):

| Modelo | Episodios exitosos / válidos | Tasa de éxito |
|---|---:|---:|
| Modelo base (Step 0) | 59 / 247 | 23,89 % |
| ETA-RL-27B (Step 436) | 190 / 250 | 76,00 % |

La model card advierte de que estos resultados reflejan el checkpoint BF16 bajo su configuración estandarizada de evaluación Clean MCP y no garantizan un rendimiento equivalente en robots físicos ni en exportaciones cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54,7 GB de pesos (tamaño del repositorio), por lo que se requiere al menos una GPU con 80 GB para cargar los pesos en memoria junto con overhead de activaciones y KV cache; no se dispone de datos específicos de VRAM para cuantizaciones alternativas.
- GPU recomendadas: A100 80 GB, H100 80 GB o similares; no se detallan requisitos mínimos alternativos en la información proporcionada.
- Cabida en GPU de consumo: no disponible en la información proporcionada; el tamaño del checkpoint BF16 (54,7 GB) supera la VRAM de las GPU de consumo más habituales.
- Opciones de despliegue: el modelo se publica para transformers (clase Qwen3_5ForConditionalGeneration) con safetensors; no se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Decodificación acelerada: emparejando con ETA-RL-27B-DSpine (modelo borrador companion) se obtiene decodificación especulativa sin pérdida.
- Latencia y throughput: no se publican datos numéricos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA-RL-27B | 27.356.728.560 | 262.144 tokens | 79,27 % en Full-Bench 438t; 76,00 % en VLABench OOD | Apache 2.0 | Hugging Face (OpenMOSS-Team/ETA-RL-27B) |
| Modelo base Qwen3.8-27B | No disponible | No disponible | Step 0 en VLABench: 23,89 % | No disponible | No disponible |
| ETA-RL-27B-DSpine | No disponible | No disponible | Modelo borrador para decodificación especulativa sin pérdida | No disponible | Hugging Face (OpenMOSS-Team/ETA-RL-27B-DSpine) |

No se dispone en la información proporcionada de resultados de benchmarks ni de especificaciones completas de otros modelos comparables en la misma categoría de agentes encarnados multimodales de alrededor de 27 mil millones de parámetros.

## Limitaciones y advertencias

- Las tareas de manipulación de horizonte largo, con mucho contacto físico y de tolerancia estrecha siguen siendo difíciles para el modelo.
- Los resultados de benchmark se obtuvieron en simulación bajo Clean MCP y no garantizan un comportamiento equivalente en robots físicos ni en versiones cuantizadas.
- Se recomienda validar siempre las acciones del agente en simulación antes del despliegue físico y mantener envoltorios de seguridad de hardware independientes y supervisión humana en robots reales.
- Riesgo de alucinación: no se dispone de datos específicos en la información proporcionada.
- Sesgos conocidos: no se dispone de datos específicos en la información proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones estándar de la licencia (atribución y distribución del aviso).
- Compatibilidad de cuantizaciones: la model card no ofrece resultados de rendimiento para exportaciones cuantizadas, por lo que su comportamiento no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/OpenMOSS-Team/ETA-RL-27B
- Proyecto y demos: https://openmoss.ai/OpenETA-RL/
- Colección de modelos OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Modelo borrador DSpine: https://huggingface.co/OpenMOSS-Team/ETA-RL-27B-DSpine
