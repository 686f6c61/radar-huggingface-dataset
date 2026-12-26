# tablinum/Moon-Beam-8B-A1B-NPU

## Resumen

Moon-Beam 1 8B-A1B Hexagon NPU es una variante del modelo tablinum/Moon-Beam-8B-A1B empaquetada en un unico archivo GGUF de 4,71 GB para ejecutarse en la NPU Qualcomm Hexagon de portatiles con Snapdragon X bajo Windows 11. El modelo es un transformer de tipo mezcla de expertos (MoE) con 8B parametros totales y aproximadamente 1B activos por token, pensado para responder a partir de pasajes recuperados de una biblioteca consultable.

Lo desarrolla tablinum y se distribuye con licencia MIT. Su relevancia actual radica en que desbloquea inferencia local en NPU con un ahorro energetico sustancial: en modo balanced la NPU procesa 3,7 veces mas tokens que la CPU con el mismo presupuesto de bateria, lo que abre la puerta a asistentes locales de bajo consumo en portatiles ARM.

El modelo soporta inglatera como unico idioma declarado, thinking mode activado por defecto y tool calling. Requiere el runner GenieX de Qualcomm para el acceso a NPU; en cualquier otro equipo el autor remite a una build GGUF aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parametros totales | 8B (7.893.392.800 pesos en metadatos) |
| Parametros activos | Aproximadamente 1B por token |
| Longitud de contexto | 4096 tokens (segun el comando de ejemplo `--nctx 4096`) |
| Tipos de cuantizacion | Q4_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (build optimizada para NPU Hexagon) |

## Arquitectura y entrenamiento

Moon-Beam 1 emplea una arquitectura de mezcla de expertos con 8B parametros totales y circa 1B activos por token, disenada para responder a partir de pasajes recuperados que una biblioteca consultable le entrega en cada solicitud. Incorpora un modo de razonamiento (etiquetas think) activado por defecto y soporte de tool calling.

El entrenamiento incluye objetivos especificos de respuesta sobre pasajes recuperados: el autor reporta que con la biblioteca abierta el modelo respondio 601 de 1000 preguntas SimpleQA, frente a 30 con la biblioteca cerrada. No se publican en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset; la model card etiqueta como "unsloth" el proceso, lo que sugiere que se empleo la libreria de Unsloth, pero no se detalla el procedimiento. Existe una biblioteca asociada (dataset tablinum-3) y una herramienta de recuperacion denominada terrabeam que inyecta pasajes en las peticiones. La build NPU esta derivada del modelo base tablinum/Moon-Beam-8B-A1B mediante cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo pensamiento activable o desactivable (`enable_thinking` o `--think=false`).
- Tool calling y function calling.
- Respuesta aumentada con recuperacion (RAG) when se dispone de la herramienta biblioteca; fue entrenado especificamente para este flujo.
- Ejecucion en NPU Qualcomm Hexagon via GenieX, con modos de potencia configurables.
- Endpoint compatible con API de estilo OpenAI (`http://127.0.0.1:18181/v1`).
- No se declaran capacidades de vision, audio ni multilingues: el idioma soportado es unicamente ingles.

## Casos de uso

- Asistente local en portatil Snapdragon X: ejecucion en NPU con GenieX y modo balanced durante trabajo sin enchufe; apropiado porque el autor estima 589 millones de tokens al ano frente a 158 millones en CPU con el mismo consumo de bateria.
- Busqueda de respuestas factuales con biblioteca: uso de terrabeam como proxy delante de GenieX para inyectar pasajes y mejorar la precision en preguntas de conocimiento, dado que SimpleQA pasa de 30 a 601 aciertos con la biblioteca abierta.
- Automatizacion de cliente con tool calling: conexion desde Open WebUI, Cline o Claude Code a un endpoint compatible OpenAI para conversaciones asistidas con llamadas a funciones.
- Prototipado de agentes local para desarrolladores: el modelo puede encadenar pensamiento y herramienta en entornos con baja conectividad, evitando costes de API.
- Escenarios de sensibilidad de datos: al ejecutarse localmente en el dispositivo, los datos no salen del portatil, lo que encaja en contextos donde no se permite enviar prompts a la nube.
- Generacion asistida en editores: integracion con Continue para autocompletado y edicion local en ARM, usando el endpoint local.
- Evaluacion de eficiencia energetica: comparar CPU frente a NPU con un mismo modelo MoE y presupuesto de bateria, util para estudios de inferencia sostenible.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| SimpleQA (biblioteca abierta) | 601 de 1000 |
| SimpleQA (biblioteca cerrada) | 30 de 1000 |
| Throughput NPU balanced vs CPU | 3,74x (589M vs 158M tokens/ano con 30 Wh/dia) |
| Throughput NPU burst vs CPU | 2,60x (410M vs 158M tokens/ano) |
| Energia para 589M tokens | 7,50 kWh en NPU balanced frente a 28,03 kWh en CPU (-73,2%) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Requiere un portatil con Snapdragon X y Windows 11 para ejecutar esta build en NPU via GenieX.
- Tamano del archivo: 4,71 GB (Q4_0), aproximadamente 4,7 GB de repositorio.
- Para el flujo RAG con terrabeam, la biblioteca por defecto descarga 6,6 GB adicionales.
- En cualquier otro equipo el autor indica usar la build GGUF generica: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- No se detalla VRAM ni GPU recomendada para esta build; el despliegue es en NPU integrada, no en GPU dedicada.
- Despliegue: `geniex pull` y `geniex serve`, con modos `power_saver`, `balanced`, `high_performance`, `sustained_high_performance` y `burst`.
- Parametros de muestreo recomendados: temperature 1.0, top-p 0.95, top-k 20.
- Throughput relativo conocido: NPU balanced 3,74x frente a CPU; NPU burst 2,60x. No se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / ejecucion |
|---|---|---|---|---|
| Moon-Beam-8B-A1B-NPU | 8B (≈1B activos) | 4096 | MIT | GGUF para NPU Qualcomm Hexagon (GenieX) |
| Moon-Beam-8B-A1B-GGUF | 8B (≈1B activos) | No disponible | MIT | GGUF generico para CPU/GPU |
| Moon-Beam-8B-A1B (pesos completos) | 8B (≈1B activos) | No disponible | MIT | Safetensors/hub, sin build NPU |

No se han aportado datos de otros modelos comparables de otros autores en la informacion disponible; la comparativa se limita a las tres variantes del mismo modelo.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara capacitacion multilingue.
- El modelo ha sido entrenado para responder con pasajes de una biblioteca; sin ella la precision en SimpleQA cae drasticamente (30/1000), por lo que el uso fuera del flujo RAG puede degradar mucho la calidad y aumentar alucinaciones.
- La build NPU solo funciona en portatiles Snapdragon X con Windows 11 y GenieX; no es portable a otras plataformas.
- El contexto de ejemplo es de 4096 tokens; no se documenta una ventana mayor, lo que limita conversaciones largas y documentos extensos.
- El proyecto depende de herrramientas de terceros (GenieX, terrabeam, puente para Unsloth Studio) con versiones muy recientes (v0.7.5 de terrabeam el 25-12-2026) que pueden cambiar.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas, pero no se explicitan terminos sobre el dataset de la biblioteca (tablinum-3) que podrian afectar a la redistribucion de datos.
- No hay reflejo en la informacion de auditorias de sesgo ni de seguridad; los sesgos del modelo base no se documentan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-NPU
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Build GGUF generica: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Biblioteca (dataset): https://huggingface.co/datasets/tablinum/tablinum-3
- Puente NPU para Unsloth Studio: https://github.com/chadstthomas-svg/unsloth-qualcomm-npu-bridge
- terrabeam (retrieval/proxy): https://github.com/chadstthomas-svg/terrabeam
- Version de terrabeam citada: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
