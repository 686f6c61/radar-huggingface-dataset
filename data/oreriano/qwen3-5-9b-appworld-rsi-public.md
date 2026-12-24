# oreriano/qwen3.5-9b-appworld-rsi-public

## Resumen

`oreriano/qwen3.5-9b-appworld-rsi-public` es un ajuste fino completo (checkpoint BF16 fusionado) de Qwen/Qwen3.5-9B orientado a tareas de agentes sobre el entorno AppWorld, un benchmark de interacciones con aplicaciones mediante líneas de comandos y llamadas a herramientas. Lo publica el usuario oreriano en Hugging Face bajo licencia Apache 2.0, con el aviso explícito de que es un modelo de entrenamiento ("train-only"): no se han probado tareas de Dev ni de Test.

El modelo incorpora un ajuste mediante LoRA de rango 4 (alpha de entrenamiento 8, alpha de fusión 1) durante dos épocas sobre episodios exitosos del conjunto de entrenamiento. La versión publicada corresponde a la ronda 3, con el arnés de evaluación H3b, que añadió guías de paginación, rutas de ficheros y verificación; con ese arnés resolvió 33 de 90 tareas de Train (36,7 % de TGC) y completó los tres objetivos en 5 de 30 escenarios (16,7 % de SGC).

Su relevancia es acotada y experimental: sirve como referencia reproducible de cómo el guiado del arnés influye en el rendimiento de un agente de 9,4 mil millones de parámetros, más que como modelo listo para producción. El snapshot incluye pesos, tokenizador, procesador, runtime Pi 1.4.0 e infraestructura de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5-9B; el pipeline es image-text-to-text y el tag de librería es qwen3_5) |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | No disponible |
| Longitud de contexto | 131.072 tokens (configuración de servicio indicada en la model card) |
| Tipos de cuantización | No disponible (el snapshot se distribuye en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (checkpoint BF16 fusionado en seis shards); también tokenizador y procesador |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B. La model card no describe la arquitectura interna ni la composición del dataset, pero sí el procedimiento de ajuste: en cada ronda se aplicó una actualización LoRA de rango 4 con alpha de entrenamiento 8 durante dos épocas y fusión con alpha 1. El entrenamiento supervisó llamadas a herramientas públicas extraídas de episodios exitosos. GLM-5.3 proporcionó retroalimentación de práctica y correcciones durante el desarrollo, pero el agente evaluado se ejecutó sin asistencia de profesor.

La innovación principal no está en los pesos sino en el arnés: la ronda 3 reutiliza los mismos pesos M3 con dos extensiones diferentes de Pi. La extensión H3 pasó 12 de 90 tareas, mientras que H3b —que añade guías para paginación, rutas de ficheros y verificación— pasó 33 de 90. La extensión H3 se conserva en `diagnostics/main/`. La selección del arnés se hizo sobre Train, por lo que las cifras son de rendimiento en muestra. Estimaciones de alineación posterior (RLHF, DPO) no se detallan más allá de la mencionada supervisión de llamadas a herramientas.

## Capacidades

- Ejecución de tareas de agente sobre AppWorld mediante llamadas a herramientas en el entorno simulado (aplicaciones de ficheros, correo, música, comercio, etc.).
- Razónamiento multi-paso con modo de pensamiento alto ("high thinking" en la configuración de servicio).
- Generación de texto conversacional en formato compatible con la API de OpenAI y con el parseo de herramienta qwen3_coder.
- Soporte de entradas imagen-texto según el pipeline declarado (image-text-to-text), aunque no hay documentación de tareas de visión evaluadas.
- Capacidades multilingües: no disponibles como dato explícito; el modelo base Qwen3.5-9B no documenta idiomas en este snapshot.
- Habilidad específica de seguir guías procedimentales del arnés (paginación, rutas, verificación) que ha demostrado mejorar sustancialmente el rendimiento en Train.

## Casos de uso

- Reproducción de experimentos de agentes: usar el snapshot con revision `round3` y el arnés incluido para replicar exactamente el 33/90 de Train y comparar variantes de arnés (H3 frente a H3b).
- Estudio del efecto del andamiaje: comparar cómo las instrucciones procedimentales del arnés cambian el rendimiento sin tocar los pesos, útil para investigar "scaffolding" en modelos de 9B.
- Evaluación de implementaciones de inferencia: servir el modelo con SGLang 0.5.9 en modo endpoint compatible OpenAI y medir la fidelidad de parseo de herramienta con qwen3_coder.
- Desarrollo de entornos de agente: usar las extensiones de Pi como plantilla para construir guías de paginación y verificación en dominios nuevos.
- Análisis de trayectorias: examinar `diagnostics/` y `comparisons.json` para identificar patrones de fallo entre arneses.
- Investigación metodológica sobre la distinción entre rendimiento en muestra y fuera de muestra en ajustes RSI (Reinforcement/finetuning auto-referencial).

No se recomienda su uso en producción: el propio autor declara que es un modelo "train-only" y no ha evaluado Dev ni Test.

## Benchmarks y rendimiento

| Arnés | Tareas de Train pasadas | Escenarios con las tres tareas resueltas |
|---|---:|---:|
| H1 (round1) | 12/90 | 3/30 |
| H2 (round2) | 14/90 | 1/30 |
| H3 (round3, diagnostics/main) | 12/90 | No disponible |
| H3b (round3, seleccionado) | 33/90 (TGC 36,7 %) | 5/30 (SGC 16,7 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores corresponden al benchmark AppWorld sobre el subconjunto de Train, con dos evaluaciones por estado final usando el evaluador oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9,41 mil millones de parámetros en BF16 se espera un consumo de al menos ~19 GB solo en pesos, por lo que no cabe íntegro en GPUs consumer de 16-24 GB sin cuantizar.
- El repo ocupa 50,9 GB en disco; se necesita al menos ese espacio más los datos de AppWorld descargados aparte.
- GPU recomendadas: no indicadas en la model card. Por tamaño encaja en A100 40/80 GB, H100 y L40S; en RTX 4090 (24 GB) sería necesario cuantizar a 8 bits o menos.
- Despliegue: la reproducción oficial usa SGLang 0.5.9 con endpoint compatible con OpenAI, parseo qwen3 reasoning y qwen3_coder, temperatura 1,0, top-p 0,95, presencia 1,5 y pensamiento alto. No se detalla soporte con vLLM, llama.cpp, Ollama ni TGI.
- Entorno: Linux x86-64, Python 3.12 en venv dedicado, bubblewrap con user namespaces no privilegiados y APPWORLD_ROOT apuntando al directorio padre de los datos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| `oreriano/qwen3.5-9b-appworld-rsi-public` | 9,4 B | 131.072 | Apache-2.0 | Snapshot experimental train-only; 33/90 en AppWorld Train |
| Qwen/Qwen3.5-9B (base) | 9,4 B | No disponible | No disponible | Modelo base generalista; sin el ajuste AppWorld |
| Otros modelos de agente AppWorld | No disponible | No disponible | No disponible | No se han aportado referencias comparables en la información recibida |

No hay comparativas publicadas frente a modelos de la misma categoría en la documentación del repositorio.

## Limitaciones y advertencias

- Modelo declarado "train-only": las métricas son de rendimiento en muestra; no hay evaluación en Dev ni Test. No debe usarse para afirmar capacidad general del modelo.
- El benchmark se ha ejecutado con arneses (Pi extensions) distintos para cada ronda; las comparaciones entre rondas no aislarán únicamente los pesos.
- No se proporcionan: enunciados de tareas, demostraciones, trayectorias sin elaborar, datos de aplicaciones ni credenciales de servicio. El código de AppWorld y los datos (versión 0.1.0) deben obtenerse aparte.
- El modelo es un ajuste de 9B sobre un entorno muy estrecho (AppWorld); puede degradar capacidades generales no verificadas (especialmente si el ajuste no ha sido probado en dominios abiertos).
- Riesgo de alucinación en llamadas a herramientas fuera de la distribución entrenada; no hay estudio cuantitativo reportado.
- Idiomas soportados no documentados; no se recomienda asumir cobertura multilingüe más allá de la del modelo base.
- El uso comercial está cubierto por Apache-2.0, pero los componentes de terceros mantienen sus licencias; consultar `THIRD_PARTY_NOTICES.md`.
- La configuración de reproducción exige bubblewrap y aislamiento de procesos; ejecutada sin ese aislamiento puede haber problemas de seguridad en el agente.
- El código de AppWorld se referencia en v0.1.3.post1; versiones distintas del código/datos invalidan la reproducibilidad de las cifras.

## Enlaces

- Repositorio: https://huggingface.co/oreriano/qwen3.5-9b-appworld-rsi-public
- Revisión round1: https://huggingface.co/oreriano/qwen3.5-9b-appworld-rsi-public/tree/round1
- Revisión round2: https://huggingface.co/oreriano/qwen3.5-9b-appworld-rsi-public/tree/round2
- Revisión round3: https://huggingface.co/oreriano/qwen3.5-9b-appworld-rsi-public/tree/round3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- AppWorld (setup oficial): https://github.com/StonyBrookNLP/appworld/tree/v0.1.3.post1
