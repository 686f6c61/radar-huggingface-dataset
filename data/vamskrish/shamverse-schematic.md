# vamskrish/shamverse-schematic

## Resumen

ShamVerse Schematic es un modelo de investigación desarrollado por Vamshi Krishna Adam (investigador independiente) orientado a la generación de ilustraciones científicas vectoriales a partir de grafos científicos ya fundamentados. El sistema combina un Transformer enmascarado de tres capas que predice coordenadas de nodos a partir de la estructura de adyacencia con un compositor SVG restringido que copia etiquetas y aristas desde la fuente, de modo que el componente realmente aprendido se limita a la disposición vectorial condicionada por grafo.

El modelo no procesa lenguaje natural libre ni papers completos: la entrada es un grafo tipado con etiquetas, etapas y aristas, y la salida es un SVG editable con comprobaciones estructurales deterministas. Se trata de una línea de trabajo distinta de AetherCanvas y se presenta explícitamente como un piloto de investigación supervisado desde cero, no como un modelo de base ni como un sistema listo para producción.

Su relevancia actual es metodológica: documenta de forma reproducible (notebook, código, tests y métricas en JSON) que una regla determinista de referencia supera al componente aprendido en todos los splits evaluados, lo que sirve como caso de estudio sobre cuándo no justificar el despliegue neuronal. El repositorio en Hugging Face está vacío (0,0 GB, 0 descargas, 0 likes) y no se han publicado pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer enmascarado de 3 capas condicionado por adyacencia (graph-conditioned vector layout), ancho 96, 4 cabezas, feed-forward de 192 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la entrada es un grafo tipado, no una secuencia de texto) |
| Tipos de cuantizacion | no disponible (no se han publicado pesos) |
| Idiomas soportados | no disponible (sin procesamiento de lenguaje natural; las etiquetas se copian literalmente desde la fuente) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo de 0,0 GB no contiene pesos; se distribuyen notebook, código fuente y tests) |

## Arquitectura y entrenamiento

El componente aprendido es un Transformer enmascarado de tres capas con ancho 96, 4 cabezas de atención y feed-forward de 192 dimensiones, inicializado aleatoriamente. Recibe un grafo científico tipado (etiquetas, etapas, aristas) y aprende las coordenadas de los nodos condicionadas por la matriz de adyacencia. El renderizado se delega en un compositor SVG restringido que copia etiquetas y aristas desde la fuente; sus comprobaciones estructurales no deben confundirse con renderizado aprendido de texto ni con comprensión científica. El sistema previsto incluye además un intérprete de texto y ecuaciones fundamentado en la fuente, un decodificador vectorial editable, un flujo de ilustración raster y un verificador multimodal independiente.

Los datos son grafos originales generados en memoria por un notebook reproducible: 3.072 grafos de ajuste procedentes de cuatro familias, 256 semillas nuevas de esas familias y 256 grafos de dos familias de anchura topológica retenidas. No se emplean imágenes externas, figuras de papers, modelos preentrenados ni datos humanos. El entrenamiento es un piloto supervisado desde cero con AdamW, LR coseno, 384 actualizaciones y lote de 64, ejecutado en Kaggle con GPU T4 x2 (5,702 s reales de entrenamiento en una T4, 40,8 s de ejecución total). El piloto incluye una línea base determinista de reglas porque las etiquetas definen el orden objetivo.

## Capacidades

- Predicción de coordenadas de nodos para grafos científicos tipados, condicionada por la estructura de adyacencia.
- Composición de SVG estático con etiquetas y aristas copiadas literalmente desde el grafo de entrada, con escape de XML y preservación exacta de etiquetas.
- Restricción a etiquetas estáticas: sin URIs remotas ni elementos de script.
- Rechazo de coordenadas inválidas y de aristas automáticas.
- Verificación estructural determinista (pares solapados, aristas hacia atrás, tasa de aprobación de layout, MAE de coordenadas normalizadas).
- R2A: selección de paneles con evidencia y línea base léxica (600/600 en IID y en held-out para ambos).
- R2B: calificación de evidencia y abstención ante evidencia ausente (600/600 por split, incluidas 150/150 abstenciones correctas).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Auditoría metodológica de líneas base: el piloto permite reproducir que una regla determinista (256/256 en ambos conjuntos) supera al modelo aprendido (225/256 IID, 128/256 retenidas), útil para decidir si merece la pena entrenar un componente neuronal frente a un compositor de reglas.
- Generación de diagramas de flujo científicos sintéticos para pruebas: los grafos de cuatro familias y las dos familias retenidas sirven como banco de pruebas para renderizadores SVG y para validar comprobaciones de solapamiento y orden topológico.
- Composición de paneles con gráficos de barras y líneas fundamentados: el compositor R2 genera SVG de dos paneles con enlaces de evidencia y abstención cuando falta una entrada de glosario.
- Control de calidad de pipelines de ilustración: las métricas reportadas (MAE de coordenadas normalizadas, pares solapados, aristas hacia atrás, tasa de aprobación) se pueden reutilizar como criterios automáticos en integración continua para validar figuras vectoriales.
- Investigación en layout condicionado por grafo: el código y los tests (cuatro tests locales, 120 comprobaciones de grafos en seis familias) permiten extender el enfoque a multi-panel, ecuaciones y símbolos científicos.
- Ensayo de seguridad de renderizado: el compositor con etiquetas estáticas y escape de XML sirve para evaluar vectores de inyección en SVG sin exponer ejecución remota.
- Estudio de calibración y abstención: R2B documenta 150/150 abstenciones correctas frente a 150/150 selecciones no soportadas de la línea base léxica, útil como referencia para diseñar mecanismos de abstención.

## Benchmarks y rendimiento

| Experimento | Modelo aprendido | Regla determinista | Línea base léxica |
|---|---|---|---|
| R1 IID (256 grafos) | 225/256 | 256/256 | no aplica |
| R1 retenido (256 grafos, nuevas semillas) | 128/256 | 256/256 | no aplica |
| R1 retenido (256 grafos, familias de anchura no vistas) | 128/256 | 256/256 | no aplica |
| R2A selección de paneles IID | 600/600 | no aplica | 600/600 |
| R2A selección de paneles held-out | 600/600 | no aplica | 600/600 |
| R2B calificación de evidencia IID | 600/600 | 600/600 | 600/600 (selección no soportada en 150/150 casos ausentes) |
| R2B calificación de evidencia held-out | 600/600 | 600/600 | 600/600 (selección no soportada en 150/150 casos ausentes) |

Métricas R1 adicionales reportadas pero sin valores numéricos en la información disponible: MAE de coordenadas normalizadas, pares solapados, aristas hacia atrás, tasa de aprobación de layout, latencia por lote en GPU y memoria asignada máxima. No se han publicado resultados de MMLU, HumanEval ni GSM8K, y no procede compararlos dado que el modelo no realiza tareas de texto.

## Requisitos de hardware

- Entrenamiento R1: ejecutado en Kaggle con GPU T4 x2 (cuota gratuita), 5,702 s reales de entrenamiento en una sola T4 y 40,8 s de ejecución completa.
- Inferencia: no se han publicado pesos ni requisitos de VRAM; el modelo tiene anchura 96, 4 cabezas y feed-forward de 192 con 3 capas, por lo que se ejecuta en CPU para las pruebas estructurales realizadas.
- GPU recomendadas: no disponibles; cualquier GPU con PyTorch sería suficiente para el tamaño descrito, pero no hay datos medidos de latencia por lote ni de memoria máxima asignada.
- Cabe en GPU de consumo: sí, por la escala del componente (3 capas, ancho 96), aunque no hay medidas publicadas.
- Opciones de despliegue: no hay endpoints publicados (el autor indica expresamente que no existe release de producción ni endpoint RunPod). El flujo reproducible es el notebook y el código en Python con PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|---|
| ShamVerse Schematic (R1) | Transformer de layout condicionado por grafo + compositor SVG | no disponible | no disponible | 225/256 IID, 128/256 retenido; regla 256/256 | no disponible | No (repo de 0,0 GB sin pesos) |
| Qwen-Image (arXiv:2508.02324) | Modelo de imagen citado como contexto | no disponible | no disponible | no disponible | no disponible | no disponible en la información |
| AnyText (arXiv:2310.03054) | Generación de texto en imagen citado como contexto | no disponible | no disponible | no disponible | no disponible | no disponible en la información |
| StarVector (arXiv:2312.11556) | Generación de SVG citado como contexto | no disponible | no disponible | no disponible | no disponible | no disponible en la información |
| PaperBanana (arXiv:2601.23265) | Ilustración científica citado como contexto | no disponible | no disponible | no disponible | no disponible | no disponible en la información |

El autor indica que estas referencias son solo contexto de investigación y que no se copiaron métodos, pesos ni activos de figuras. No hay datos suficientes para una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo no está listo para producción; el autor lo declara de forma explícita y el repositorio no contiene pesos.
- El componente aprendido pierde frente a una regla determinista en todos los conjuntos evaluados (128/256 frente a 256/256 en retenido), por lo que superar una línea base desordenada no justifica servir el modelo.
- No procesa lenguaje natural ni papers: la entrada debe ser un grafo tipado ya fundamentado. No hay comprensión científica ni renderizado aprendido de texto.
- Las comprobaciones estructurales del compositor no equivalen a calidad visual, veracidad factual ni estética evaluada por expertos.
- Los resultados R2 son estudios sintéticos en CPU; no establecen razonamiento científico arbitrario, generación de imágenes aprendida ni calidad comercial.
- Sin licencia declarada: no consta autorización para uso comercial ni para redistribución.
- Sin idiomas declarados: las etiquetas se copian literalmente de la fuente, por lo que la calidad idiomática depende del grafo de entrada.
- Riesgo de sobreajuste a las familias de grafos entrenadas: la caída de 225/256 a 128/256 en grafos retenidos así lo indica.
- Pendientes explícitos antes de cualquier uso real: ejemplos científicos independientes, evaluación factual y estética por expertos, derechos de las fuentes, fundamentación de la entrada, exactitud visual, renderizado robusto y revisión de seguridad.
- El renderizador admite solo etiquetas estáticas y escape de XML, pero no se ha realizado una revisión de seguridad independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vamskrish/shamverse-schematic
- Experimento en Kaggle (versión 388370066): https://www.kaggle.com/code/vams2krish/shamverse-schematic-r1
- Referencias citadas en la model card: arXiv:2508.02324 (Qwen-Image), arXiv:2310.03054 (AnyText), arXiv:2312.11556 (StarVector), arXiv:2601.23265 (PaperBanana)
- Artefactos mencionados en la model card, sin URL pública en la información disponible: SCHEMATIC-R1.tex, architecture.svg, ShamVerse_Schematic_R1.ipynb, schematic.py, test_schematic.py, SCHEMATIC-R1-GPU-RESULTS.md, SCHEMATIC-R1-GPU-RESULTS.json, SCHEMATIC-R2-EVIDENCE-QUALIFICATION.md, SCHEMATIC-R2A-RESULTS.json, SCHEMATIC-R2B-RESULTS.json, SCHEMATIC-R2-REPRODUCIBILITY.zip, SCHEMATIC-R2-OOD-OUTPUT.svg, SCHEMATIC-R2-OOD-OUTPUT.json, SCHEMATIC-R2-MISSING-EVIDENCE.json
