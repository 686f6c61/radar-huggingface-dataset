# suryavanshi/InklingMiniCyber-V2

## Resumen

InklingMiniCyber-V2 es un ajuste fino (fine-tuning) de Inkling 2 Mini, el modelo multimodal de la organizacion Thinking Machines, especializado en revision de configuraciones y triaje de alertas de seguridad basado en evidencia. El modelo lo publica el usuario suryavanshi en Hugging Face y se entrena mediante aprendizaje por refuerzo con GRPO sobre el conjunto de datos CWETrain-Harbor y tres tareas adicionales de investigacion (NightWatch y Wazuh HTTP replay).

El checkpoint se distribuye en BF16 con 26.388.641.280 parametros (aproximadamente 26,4 mil millones), un tamano de repositorio de 52,8 GB y licencia Apache 2.0. La arquitectura es de tipo `inkling2_loop` (Inkling2LoopForConditionalGeneration) con soporte nativo en Transformers 5.24.1 y pipeline de image-text-to-text, aunque la model card describe su uso principal como generacion de texto para tareas de ciberseguridad en ingles.

Su relevancia radica en que demuestra una mejora sustancial frente al modelo base en tareas verificables de seguridad: pasa del 0,50 % al 67,50 % en el verificador estricto de CWETrain-Harbor y alcanza el 100 % en los conjuntos de investigacion sintetica NightWatch y Wazuh. No obstante, el propio autor advierte que el triaje de alertas individuales sigue siendo poco fiable y que el modelo debe mantenerse con revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2LoopForConditionalGeneration (transformer de bucle, segun la libreria Transformers) |
| Parametros totales | 26.388.641.280 (aprox. 26,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado esta en BF16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Inkling 2 Mini (thinkingmachines/Inkling-2-Mini) y aplica un adaptador LoRA de rango 32 que se fusiona en el checkpoint final. El entrenamiento se realizo con la API Tinker mediante aprendizaje por refuerzo con GRPO (group-relative reinforcement learning) sobre un unico LoRA compartido. El calendario de entrenamiento extrajo 9.600 prompts de un pool de 7.170 casos, cubriendo 6.870 casos distintos, con particiones de entrenamiento y test separadas por proyecto o escenario padre dentro de cada tarea.

La composicion del entrenamiento fue: 45 % de CWETrain-Harbor (3.200 casos en pool, 4.320 extracciones), 25 % de investigaciones sinteticas NightWatch (2.700 casos, 2.400 extracciones), 20 % de alertas individuales sinteticas (1.200 casos, 1.920 extracciones) y 10 % de investigaciones Wazuh HTTP replay (70 casos, 960 extracciones). Se ejecutaron 150 actualizaciones Adam con 64 prompts por actualizacion y cuatro rollouts por prompt, totalizando 38.400 rollouts, con tasa de aprendizaje 0,00002, recorte de norma de gradiente en 1, temperatura de muestreo 1 y validacion cada 25 actualizaciones. La funcion de perdida `importance_sampling` de Tinker cubrio solo los tokens generados; las recompensas se centraron dentro de cada grupo de prompt y se escalaron por 128 dividido por la longitud media generada del grupo. El pool de Wazuh se muestreo intensivamente, lo que incrementa el riesgo de sobreajuste.

## Capacidades

- Generacion de texto en ingles con salida estructurada en JSON (arrays `findings` y `edits`).
- Revision de configuraciones de seguridad: identifica hallazgos, etiquetas CWE, rutas efectivas de configuracion y propone reparaciones.
- Triaje de alertas basado en evidencia con citas de registros decisivos.
- Investigaciones multi-paso con hasta tres busquedas por episodio (segun la model card, V2 uso las tres busquedas de media en cada conjunto de investigacion).
- Soporte de modo de pensamiento configurable (la plantilla de chat por defecto usa esfuerzo de pensamiento cero; se mencionan etiquetas think en la model card).
- Capacidad multimodal declarada por el pipeline image-text-to-text, aunque la model card se centra en texto.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Revision de configuraciones de infraestructura: el modelo recibe un prompt con la configuracion y devuelve JSON con hallazgos CWE y ediciones propuestas; es adecuado porque el verificador de CWETrain-Harbor valida conjuntamente hallazgos, etiquetas CWE, rutas efectivas y reparaciones, y V2 alcanza un 67,50 % de aprobacion estricta.
- Triaje asistido de alertas de seguridad: puede clasificar alertas individuales a partir de metadatos, pero con la advertencia de que la precision es del 50,63 % y la recall de ataques cae drasticamente, por lo que solo es apto como asistente con revision humana.
- Investigacion de incidentes con evidencia: en conjuntos sinteticos NightWatch y Wazuh alcanza el 100 % de veredicto correcto con evidencia, lo que lo hace util para flujos de investigacion donde se proporcionan registros de soporte al modelo.
- Generacion de propuestas de reparacion de configuraciones: el modelo emite ediciones concretas (archivo, ajuste, valor) que pueden validarse contra una politica antes de aplicarse en pipelines de cumplimiento.
- Automatizacion de revisiones en CI/CD de configuraciones: al devolver JSON compacto y determinista (generacion greedy), puede integrarse en validaciones automatizadas de repositorios de configuracion.
- Analisis de alertas de Wazuh en entornos de replay: el modelo esta entrenado especificamente con fixtures HTTP de Wazuh, por lo que es adecuado para reproducir y analizar incidentes historicos en laboratorio.
- Formacion y evaluacion de analistas SOC: sirve como generador de casos de estudio con citas de evidencia para entrenar a revisores humanos.

## Benchmarks y rendimiento

Resultados en test held-out segun la model card (medidos en Tinker antes de la fusion; el checkpoint BF16 independiente no se ha evaluado por separado):

| Tarea | Metrica | Stock Mini | V2 en Tinker |
|---|---|---|---|
| CWETrain-Harbor | Aprobacion de verificador estricto | 2/400 (0,50 %) | 270/400 (67,50 %) |
| Investigaciones sinteticas NightWatch | Veredicto correcto con evidencia | 22/60 (36,67 %) | 60/60 (100 %) |
| Alertas individuales, solo metadatos | Precision de disposicion | 78/160 (48,75 %) | 81/160 (50,63 %) |
| Investigaciones Wazuh HTTP replay | Veredicto correcto con evidencia | 7/15 (46,67 %) | 15/15 (100 %) |

En la adaptacion balanceada de SecAlertBench con solo metadatos, V2 escalo solo 9 de 80 alertas de ataque y descarto 72 de 80 alertas benignas, frente a 54 de 80 ataques escalados y 24 de 80 benignos descartados por Stock Mini. No se reportan resultados separados de CWE-Bench ni ExCyTIn.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 53 GB para los pesos en BF16 mas memoria adicional para inferencia (segun la model card).
- GPU recomendadas: no se especifican modelos concretos; por el volumen de pesos en BF16 se requiere hardware de clase A100 80 GB, H100 80 GB o similar, o bien cuantizacion a menor precision.
- Cabe en GPU de consumo: no en BF16; con cuantizacion a 8 o 4 bits podria reducirse a rangos de 26-14 GB, pero no se documentan formatos cuantizados publicados.
- Opciones de despliegue: Transformers con `Inkling2LoopForConditionalGeneration`, PyTorch, Accelerate y Pillow; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InklingMiniCyber-V2 | 26,4 B | no disponible | 67,50 % CWETrain-Harbor; 100 % NightWatch/Wazuh | Apache 2.0 | Hugging Face |
| Inkling 2 Mini (base) | no disponible | no disponible | 0,50 % CWETrain-Harbor; 36,67 % NightWatch | no disponible | Hugging Face |
| Modelos comparables de ciberseguridad | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas especificas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El triaje de alertas individuales sigue siendo poco fiable: la precision es del 50,63 % y la recall de ataques cae drasticamente (solo 9 de 80 alertas de ataque escaladas). Debe mantenerse un revisor humano en el bucle y evitarse el descarte automatizado.
- La puntuacion de revision del modelo no esta calibrada.
- Los resultados de benchmarks se midieron en Tinker antes de fusionar el adaptador; el checkpoint BF16 independiente no se ha evaluado por separado, por lo que la precision y el tiempo de inferencia pueden cambiar las salidas.
- Los conjuntos de investigacion (NightWatch y Wazuh) son pequenos, comparten familias de escenarios entre particiones y proporcionan al modelo acceso a registros de soporte; las puntuaciones perfectas no establecen rendimiento en incidentes reales.
- El pool de Wazuh se muestreo intensivamente, lo que aumenta el riesgo de sobreajuste.
- Solo se soporta ingles.
- La longitud de contexto no esta documentada.
- El modelo se centra en tareas de ciberseguridad; su rendimiento en tareas generales no esta documentado.
- Aunque la licencia es Apache 2.0, las restricciones del modelo base (Inkling 2 Mini) no estan disponibles en la informacion proporcionada y podrian aplicar.

## Enlaces

- Hugging Face: https://huggingface.co/suryavanshi/InklingMiniCyber-V2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset CWETrain-Harbor: https://huggingface.co/datasets/suryavanshi/CWETrain-Harbor
- SecAlertBench: https://github.com/Dxsssu/SecAlertBench
