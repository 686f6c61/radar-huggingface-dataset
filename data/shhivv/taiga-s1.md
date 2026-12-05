# shhivv/taiga-s1

## Resumen

Taiga-S1 es un modelo de decisión de próxima acción para agentes de uso de ordenador, desarrollado por Shiv Shanmugam (usuario shhivv) y publicado bajo licencia MIT. Con solo 1.228.163 parámetros, su tarea es controlar FreeCAD: dado un objetivo expresado como una lista ordenada de operaciones de modelado (por ejemplo, "placa de 40×30×10 → agujero de Ø6 en (10, 0) → patrón polar ×6 → redondear aristas superiores"), el modelo selecciona comando a comando la siguiente acción válida leyendo el estado en vivo de la sesión de FreeCAD.

Forma parte de la familia Biome-S1, junto con Mesa-S1, que opera directamente los botones y diálogos de la interfaz. Taiga-S1 representa la capa "Sistema 1" rápida del agente: un planificador de nivel superior decide la estrategia y este modelo minúsculo ejecuta los pasos. No emplea un LLM ni un modelo de visión; trabaja exclusivamente sobre representaciones estructuradas del estado de la aplicación.

Su relevancia reside en demostrar que un modelo de 1,2 M de parámetros, entrenado desde cero y ejecutable en CPU a ~1 ms por decisión, puede generalizar a objetivos mucho más largos que los vistos en entrenamiento (hasta 17 operaciones, ~55 comandos) y recuperarse de errores inyectados. Es un experimento sobre agentes de computer-use sin modelos fundacionales, orientado a aplicaciones con API de scripting antes de abordar interfaces basadas en el árbol de accesibilidad del sistema operativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 3 capas (encoder de estado y objetivo, atención sobre comandos candidatos) |
| Parametros totales | 1.228.163 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre estado estructurado, no sobre texto libre) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no procesa lenguaje natural libre; recibe objetivos estructurados) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

Taiga-S1 es un transformer de 3 capas que codifica por separado el estado de la sesión de FreeCAD (árbol de operaciones, selección actual, restricciones del croquis, banco de trabajo activo) y el objetivo ordenado de operaciones. Los comandos candidatos disponibles en cada paso asisten al estado y al elemento activo del objetivo, y cada uno recibe una puntuación; el modelo devuelve probabilidades calibradas (la temperatura ajustada se guarda en `config.json`). El objetivo incluye además una estimación aproximada del tamaño de la pieza final (caja envolvente, volumen), que puede ser imprecisa.

El entrenamiento se realizó sobre 24.000 sesiones de modelado sintéticas generadas en FreeCAD en modo headless, que suman aproximadamente 590.000 decisiones. Un profesor programado etiqueta el comando correcto en cada paso y se mezclan errores aleatorios para que el modelo aprenda a recuperarse. El proceso combina entrenamiento supervisado con dos rondas de DAgger, en las que el propio modelo conduce FreeCAD y el profesor corrige sus fallos. Cuatro técnicas explican su generalización a objetivos más largos: identificadores de posición aleatorizados durante el entrenamiento (Ruoss et al. 2023), ordinales acoplados entre el elemento k del objetivo y la k-ésima operación del árbol (position coupling, Ruoss et al. 2024), una política modular de "¿está hecho?" que actúa sobre el primer elemento pendiente, y tipos de operación factorizados con embeddings de categoría y dropout de tipo.

## Capacidades

- Selección de la siguiente acción en flujos de PartDesign de FreeCAD: croquis (rectángulo, círculo, hexágono), pad, pocket, hole, revolve, patrones lineal y polar, mirror, fillet, chamfer y shell.
- Lectura del estado en vivo de la aplicación: árbol de operaciones, selección, restricciones del croquis y banco de trabajo activo.
- Generalización de longitud: completa objetivos de hasta 17 operaciones (~55 comandos) pese a entrenarse con un máximo de 5.
- Recuperación de errores: detecta acciones incorrectas, las deshace y termina la pieza (86–100% con un 20% de acciones aleatorias inyectadas).
- Generalización a combinaciones de operaciones no vistas en entrenamiento (90–100%).
- Control de la GUI real de FreeCAD mediante socket local.
- Probabilidades calibradas por comando, útiles para umbrales de confianza.
- No soporta tool calling genérico, agentes multi-paso fuera de FreeCAD, visión, audio ni generación de texto libre.

## Casos de uso

- Automatización de modelado paramétrico en FreeCAD: el modelo recibe un objetivo estructurado y ejecuta la secuencia completa de comandos sobre la GUI, reduciendo la interacción manual en tareas repetitivas de piezas mecánicas.
- Capa de ejecución de un agente CAD jerárquico: un planificador de mayor tamaño descompone una especificación de diseño en operaciones y Taiga-S1 las materializa paso a paso, con la ventaja de que la capa de ejecución corre en CPU a ~1 ms por decisión.
- Validación de pipelines de fabricación: dado un objetivo y una estimación de caja envolvente y volumen, el modelo construye la pieza y permite comparar el sólido resultante (IoU volumétrico ≥ 0,99) contra la especificación antes de exportar.
- Investigación en agentes de computer-use: sirve como banco de pruebas reproducible para estudiar generalización de longitud, recuperación de errores y calibración en modelos de decisión minúsculos entrenados desde cero.
- Generación de datos sintéticos de modelado CAD: el modelo puede ejecutar variaciones de objetivos para producir sesiones etiquetadas que alimenten otros entrenamientos o pruebas de regresión de la aplicación.
- Prototipado de asistentes de escritorio para aplicaciones con API de scripting: el enfoque (estado estructurado + selección de comando) es trasladable a otras herramientas con API antes de abordar interfaces sin ella mediante el árbol de accesibilidad.
- Docencia y demostración de imitación con DAgger: el código público y el modelo pequeño permiten reproducir el ciclo profesor-alumno en un entorno CAD real.

## Benchmarks y rendimiento

| Objetivo | Construidas correctamente | Con 20% de acciones aleatorias |
|---|---|---|
| Piezas como el conjunto de entrenamiento (1–5 operaciones) | 100% | 93–100% |
| 6–7 operaciones | 100% | 86% |
| 8–9 operaciones | 100% | 87% |
| 11 operaciones (~55 comandos) | 100% | 90% |
| 13 / 15 / 17 operaciones | 100 / 100 / 95% | No disponible |
| Combinaciones de operaciones no vistas en entrenamiento | 90–100% | 94–97% |

"Construida correctamente" significa que el modelo termina y el sólido final coincide exactamente con el objetivo (IoU volumétrico ≥ 0,99, sin objetos sobrantes). Cada fila corresponde a 100 objetivos sintéticos nuevos en FreeCAD 1.1 (60 por longitud para 13–17 operaciones). La precisión por paso frente a las elecciones del profesor es del 99,8%.

## Requisitos de hardware

- VRAM estimada: prácticamente nula; con 1,2 M de parámetros el modelo ocupa unos pocos megabytes en memoria.
- GPU recomendadas: no requiere GPU; el autor indica ejecución en CPU a ~1 ms por decisión.
- Compatible con cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso con CPU de un portátil.
- Opciones de despliegue: inferencia directa con PyTorch mediante `from_pretrained` y la clase `Policy` del paquete `freecad_s1`; el runtime `freecad_s1.runtime` gestiona la conexión con FreeCAD por socket local. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~1 ms por decisión en CPU según la model card; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Taiga-S1 | 1,23 M | Próxima acción en FreeCAD | Estado estructurado | MIT | Hugging Face |
| Mesa-S1 | No disponible | Control de botones y diálogos de FreeCAD | No disponible | No disponible | Hugging Face |
| LLM de propósito general con tool calling | Miles de millones | Agentes genéricos | Decenas de miles de tokens | Variable | Amplia |

No se dispone de datos de benchmarks comparativos con Mesa-S1 ni con modelos de decisión equivalentes en la información proporcionada. La comparación con LLM genéricos no es directa: Taiga-S1 no procesa lenguaje natural ni visión y está especializado en un único dominio.

## Limitaciones y advertencias

- Ámbito restringido a flujos de PartDesign de FreeCAD; no cubre otros bancos de trabajo ni otras aplicaciones CAD.
- No procesa lenguaje natural libre: el objetivo debe llegar como lista ordenada de operaciones más una estimación de tamaño.
- Los valores numéricos de las operaciones provienen del objetivo; el modelo solo elige el comando.
- Generalización más allá de 17 operaciones no evaluada; el rendimiento cae al 95% en ese límite.
- Sensibilidad a errores: aunque se recupera de un 20% de acciones aleatorias, no se documenta su comportamiento con tasas mayores o errores sistemáticos.
- No se han publicado análisis de sesgos; al operar sobre estados estructurados el riesgo de sesgo lingüístico es bajo, pero el modelo puede heredar sesgos del profesor programado.
- Riesgo de alucinación limitado al espacio de comandos válidos, pero puede seleccionar comandos incorrectos en estados poco representados.
- Licencia MIT permite uso comercial, modificación y redistribución; conviene conservar el aviso de copyright.
- Para producción en FreeCAD real, la estabilidad depende del runtime de socket incluido y de la versión de FreeCAD (evaluado en 1.1).
- No disponible información sobre idiomas, cuantizaciones ni rendimiento fuera de CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shhivv/taiga-s1
- Modelo hermano Mesa-S1: https://huggingface.co/shhivv/mesa-s1
- Código: https://github.com/shhivv/biome-s1
- Paper sobre identificadores de posición aleatorizados: https://arxiv.org/abs/2305.16843
- Paper sobre position coupling: https://arxiv.org/abs/2405.20671
