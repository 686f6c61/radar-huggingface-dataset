# slop12/taiga-s1

## Resumen

Taiga-S1 es un modelo de política de próxima acción de 1,2 millones de parámetros desarrollado por Shiv Shanmugam (usuario slop12 en Hugging Face) para construir piezas CAD en FreeCAD de forma automatizada. Forma parte de la familia Biome-S1 junto a Mesa-S1, y representa un experimento sobre si modelos de decisión pequeños y rápidos pueden ser útiles en agentes de uso de ordenador: un planificador decide qué hacer y un modelo minúsculo ejecuta los pasos. No es un LLM ni un modelo de visión: no procesa capturas de pantalla, sino el estado estructurado de la sesión de FreeCAD.

El modelo recibe un objetivo (una lista ordenada de operaciones como "placa 40×30×10 → agujero Ø6 en (10, 0) → patrón polar ×6 → redondear aristas superiores") y el estado en vivo de FreeCAD (árbol de operaciones, selección, restricciones del croquis, banco de trabajo activo), y elige el siguiente comando entre los disponibles. Con 1,2M de parámetros y aproximadamente 1 ms por decisión en CPU, está pensado como capa "Sistema 1" rápida para un agente CAD, sin dependencias de modelos generativos grandes.

Su relevancia reside en dos resultados: generaliza a objetivos más largos que los vistos en entrenamiento (entrenado con hasta 5 operaciones, completó el 100% de objetivos de 11 operaciones y el 95% de 17 operaciones) y se recupera de errores (con un 20% de acciones aleatorias inyectadas, termina entre el 86% y el 100% de las piezas). Está publicado bajo licencia MIT con pesos en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 3 capas (modelo de política de próxima acción sobre estado estructurado) |
| Parámetros totales | 1.228.163 (~1,2M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el estado es un snapshot estructurado, no una secuencia de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

Taiga-S1 es un transformer de 3 capas que codifica conjuntamente el estado de la sesión de FreeCAD y el objetivo. Las acciones candidatas (los comandos disponibles en ese momento) atienden al estado y al elemento activo del objetivo, y cada una recibe una puntuación; la acción con mayor probabilidad es la elegida. Las probabilidades devueltas están calibradas y la temperatura ajustada se almacena en `config.json`.

El entrenamiento se basa en 24.000 sesiones de modelado sintéticas generadas en FreeCAD en modo headless, lo que supone unas 590.000 decisiones. Un profesor programado etiqueta el comando correcto en cada paso y se mezclan errores aleatorios para que el modelo aprenda a recuperarse. El proceso es de aprendizaje supervisado seguido de dos rondas de DAgger, en las que el propio modelo conduce FreeCAD y el profesor corrige sus fallos.

Cuatro innovaciones explican su generalización a objetivos más largos: identificadores de posición aleatorizados durante el entrenamiento (Ruoss et al. 2023), ordinales acoplados entre el elemento k del objetivo y la k-ésima operación del árbol (position coupling, arXiv:2405.20671), una política modular de "¿está hecho?" que actúa sobre el primer elemento no construido, y tipos de operación factorizados con embeddings de categoría y dropout de tipo.

## Capacidades

- Selección de la siguiente acción en flujos de trabajo de FreeCAD PartDesign: croquis (rectángulo, círculo, hexágono), pad, pocket, hole, revolución, patrones lineal y polar, simetría, redondeo, chaflán y vaciado.
- Lectura del estado estructurado de la sesión: árbol de operaciones, selección actual, restricciones del croquis y banco de trabajo activo.
- Generalización a objetivos más largos que los de entrenamiento (hasta 17 operaciones, ~55 comandos).
- Recuperación de errores: detecta acciones erróneas, las deshace y continúa.
- Integración con la aplicación real de FreeCAD mediante un socket local para construir piezas en vivo.
- Puntuación calibrada de comandos candidatos, ordenada por probabilidad.
- No dispone de generación de texto, razonamiento en lenguaje natural, visión, tool calling genérico ni capacidades multilingües; los valores numéricos provienen del objetivo, no los decide el modelo.

## Casos de uso

- Automatización de modelado paramétrico en FreeCAD: dado un objetivo con operaciones y dimensiones, el modelo ejecuta la secuencia completa de comandos sobre la sesión activa, lo que permite generar familias de piezas repetitivas sin intervención manual.
- Capa de ejecución rápida dentro de un agente CAD: un planificador de mayor nivel descompone el requisito del usuario en operaciones y Taiga-S1 actúa como "Sistema 1" que elige cada comando en ~1 ms en CPU, reduciendo la latencia total del agente.
- Generación de bancos de piezas para pruebas de software CAD: al construir variantes de forma fiable y a bajo coste, puede alimentar pipelines de test de FreeCAD o de otros sistemas que consuman geometría.
- Agente tolerante a fallos en entornos con ruido: su capacidad de recuperación (86–100% de piezas completadas con un 20% de acciones aleatorias) lo hace adecuado para entornos donde otras capas del agente pueden emitir comandos erróneos.
- Investigación en generalización de longitud: sirve como banco de pruebas reproducible para estudiar técnicas como position coupling o identificadores de posición aleatorizados en tareas secuenciales.
- Prototipado de agentes de uso de ordenador: el mismo enfoque (estado estructurado + política pequeña) está pensado para extenderse a aplicaciones sin API de scripting usando el árbol de accesibilidad del sistema operativo.
- Ejecución local en hardware modesto: al requerir solo CPU y ~1 ms por decisión, puede desplegarse en estaciones de trabajo sin GPU junto a FreeCAD.

## Benchmarks y rendimiento

| Objetivo | Construidas correctamente | Con 20% de acciones aleatorias inyectadas |
|---|---|---|
| Piezas como las del entrenamiento (1–5 operaciones) | 100% | 93–100% |
| 6–7 operaciones | 100% | 86% |
| 8–9 operaciones | 100% | 87% |
| 11 operaciones (~55 comandos) | 100% | 90% |
| 13 / 15 / 17 operaciones | 100 / 100 / 95% | No disponible |
| Combinaciones de operaciones no vistas en entrenamiento | 90–100% | 94–97% |

"Construida correctamente" significa que el modelo terminó y el sólido final coincide exactamente con el objetivo (IoU volumétrico ≥ 0,99, sin objetos sobrantes). Cada fila corresponde a 100 objetivos sintéticos nuevos en FreeCAD 1.1 (60 por longitud para 13–17 operaciones). La precisión por paso frente a las elecciones del profesor es del 99,8%.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo funciona en CPU. Con 1,2M de parámetros, la huella en memoria es de unos pocos megabytes en precisión completa.
- GPU recomendadas: no se requieren; cualquier GPU sería sobredimensionada para este modelo.
- Cabe en cualquier GPU de consumo y en CPU sin problema.
- Opciones de despliegue: el paquete `freecad_s1` (con `from_pretrained` y `Policy`) sobre PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: aproximadamente 1 ms por decisión en CPU, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Taiga-S1 | 1,2M | No disponible | Política de próxima acción para FreeCAD | MIT | Hugging Face (slop12/taiga-s1) |
| Mesa-S1 | No disponible | No disponible | Agente que opera botones y diálogos de FreeCAD | No disponible | Hugging Face (shhivv/mesa-s1) |
| LLM generalista con tool calling (p. ej. familia Qwen/Llama) | Miles de millones | Decenas de miles de tokens | Razonamiento y generación de código genéricos | Variables | Amplia |

La comparación directa con LLM generalistas no es homogénea: Taiga-S1 no genera texto ni código, sino que elige comandos sobre un estado estructurado. Mesa-S1 es el modelo hermano de la misma familia Biome-S1 y cubre la interacción con la interfaz gráfica de FreeCAD, complementaria a la ejecución por comandos de Taiga-S1.

## Limitaciones y advertencias

- Alcance restringido a flujos de FreeCAD PartDesign con el vocabulario de operaciones indicado; no cubre otros bancos de trabajo ni otras aplicaciones CAD.
- El modelo elige el comando, pero los valores numéricos provienen del objetivo; no inventa dimensiones.
- Los resultados publicados se basan en objetivos sintéticos generados con el mismo vocabulario que el entrenamiento; el rendimiento con objetivos reales de usuarios no está documentado.
- No es un modelo de lenguaje: no comprende instrucciones en texto libre, solo listas estructuradas de operaciones.
- Riesgo de alucinación en el sentido clásico no aplica, pero sí puede seleccionar comandos incorrectos ante estados fuera de distribución; la model card reporta recuperación del 86–100% con ruido inyectado, no del 100%.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, aunque no se documentan cláusulas específicas sobre datos de entrenamiento.
- El repositorio tiene un tamaño de 0,0 GB y 12 descargas en el momento de la consulta; es un proyecto de investigación con soporte comunitario limitado.
- No se dispone de información sobre sesgos, idiomas ni cuantizaciones; no son aplicables o no están documentados.

## Enlaces

- Hugging Face: https://huggingface.co/slop12/taiga-s1
- Modelo hermano Mesa-S1: https://huggingface.co/shhivv/mesa-s1
- Código: https://github.com/shhivv/biome-s1
- Paper sobre identificadores de posición aleatorizados: https://arxiv.org/abs/2305.16843
- Paper sobre position coupling: https://arxiv.org/abs/2405.20671
