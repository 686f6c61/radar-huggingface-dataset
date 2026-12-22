# samolego/BERNARD

## Resumen

BERNARD es un conjunto de pesos para dos modelos de visión por computador aplicados a la escalada en rocódromo: BERN, un evaluador de rutas que predice dificultad, incertidumbre y calidad a partir de una foto del tablero, y NARD, un generador de rutas basado en flow matching que propone una ruta nueva para una dificultad, ángulo de pared y calidad solicitados. Lo desarrolla Samo Hribar (usuario `samolego`) como material de la tesis doctoral *A neural network for climbing route generation* (2026) y del artículo CVPR 2027 *BERNARD: Boulder Scoring and Generation Beyond Board-Specific Models*.

La propuesta técnica se apoya en características congeladas de DINOv3 ViT-L/16 extraídas de la foto del tablero, de modo que cada presa se representa mediante un vector visual en lugar de una codificación específica del tablero. Esto permite que un único modelo generalista funcione sobre los ocho tableros del dataset BERNOT (MoonBoard 2016/2017/2019/2020/2024, Kilter y Tension 1/2), algo que los modelos anteriores específicos por tablero no cubrían.

El repositorio ocupa 4,8 GB e incluye checkpoints en formato PyTorch (`state_dict`) para BERN, NARD general, versiones fine-tuned y from-scratch por tablero, y ablaciones (sin DINOv3, sin posiciones de presa, modelo XL). Los pesos se publican bajo Apache-2.0, aunque el pipeline depende de DINOv3, cuyos pesos están bajo la licencia de Meta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un LLM: BERN es un modelo de predicción (proyector + grader) y NARD es un generador de flow matching (proyector + setter). Ambos consumen características congeladas de DINOv3 ViT-L/16 |
| Parámetros totales | No disponible (el repo pesa 4,8 GB e incluye múltiples checkpoints; no se detalla el recuento por checkpoint) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada: foto del tablero + conjunto de presas; no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible (checkpoints PyTorch en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo visual, no lingüístico) |
| Licencia | Apache-2.0 para los pesos del repo; DINOv3 ViT-L/16 bajo licencia de Meta (DINOv3 License) |
| Formato de pesos | PyTorch `state_dict` (`.pt`), cargable con `torch.load(..., weights_only=True)` |

## Arquitectura y entrenamiento

BERN y NARD comparten un proyector que transforma las características DINOv3 de cada presa (extraídas de la foto del tablero) en representaciones utilizables por el módulo de tarea. BERN añade un `grader` que produce tres salidas por ruta: dificultad predicha, incertidumbre de esa dificultad y calidad de la ruta. NARD añade un `setter` de flow matching que genera una ruta condicionada por dificultad objetivo, ángulo de pared y calidad, y guarda los pesos EMA en el checkpoint.

El entrenamiento usa el dataset BERNOT (`samolego/BERNOT-climbing`), con rutas de los ocho tableros citados. El artículo reporta ablaciones sistemáticas que aíslan el efecto de las características DINOv3 (`nard_nodino.pt`), de las posiciones de presa (`nard_nopos.pt`), del tamaño del modelo (`nard_xl.pt`) y de la inclusión de los tableros Tension (`bern_no_tension.pt`, `nard_no_tension.pt`). También se publican variantes fine-tuned (`nard_ft_<layout>.pt`) y entrenadas desde cero (`nard_s_<layout>.pt`) para cada tablero. No se documenta en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplican en un modelo de este tipo).

## Capacidades

- Puntuación de rutas de escalada a partir de una foto del tablero: dificultad, incertidumbre y calidad (BERN).
- Generación de rutas nuevas condicionadas por dificultad, ángulo de pared y calidad (NARD, flow matching).
- Generalización entre tableros: un único modelo cubre MoonBoard 2016/2017/2019/2020/2024, Kilter y Tension 1/2.
- Representación visual de presas mediante DINOv3 ViT-L/16 congelado, sin necesidad de codificación manual por tablero.
- Variantes especializadas por tablero (fine-tuned y from-scratch) para escenarios donde se prioriza el rendimiento en un único tablero.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión especializado en escalada.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Evaluación automática de rutas en apps de escalada: BERN puntúa una foto del tablero y devuelve dificultad estimada con su incertidumbre, útil para validar el grado propuesto por el routesetter o por la comunidad.
- Generación asistida de rutas para routesetters: NARD propone rutas nuevas para una dificultad, ángulo y calidad dados, que el routesetter revisa y ajusta antes de fijarlas en el tablero.
- Filtrado de rutas generadas: BERN actúa como juez y pruner de las tablas de generación del artículo, descartando rutas cuya dificultad predicha se aleja de la solicitada.
- Análisis de calidad de rutas existentes: la salida de calidad de BERN permite ordenar o recomendar rutas en un catálogo según su valoración estimada.
- Investigación en generación condicionada: NARD sirve como base para estudiar flow matching en dominios discretos con restricciones geométricas (posiciones de presa, ángulo de pared).
- Benchmark reproducible: el repo incluye scripts (`eval_bern.py`, `scripts/reproduce_generation.sh`) para reproducir las tablas del artículo sobre el split de test de BERNOT.
- Adaptación a nuevos tableros: la combinación de características DINOv3 y posiciones de presa permite plantear fine-tuning sobre tableros no incluidos en el entrenamiento original.

## Benchmarks y rendimiento

BERN sobre el split de test de BERNOT (Tabla 2 del artículo):

| Tablero | MB16 | MB17 | MB19 | MB20 | MB24 | KB | TB1 | TB2 |
|---|---|---|---|---|---|---|---|---|
| MAE | 0,977 | 1,189 | 1,168 | 0,876 | 1,090 | 1,503 | 1,583 | 1,322 |
| Acc±1 | 0,775 | 0,688 | 0,705 | 0,805 | 0,730 | 0,599 | 0,563 | 0,644 |
| QWK | 0,800 | 0,816 | 0,838 | 0,775 | 0,837 | 0,862 | 0,861 | 0,905 |

NARD_G (Tabla 3), promediado sobre tableros ponderado por su peso en el test:

| Métrica | Valor |
|---|---|
| MAE (pasos de grado entre grado solicitado y grado asignado por BERN) | 1,139 |
| Acc | 29,0 % |
| Acc±1 | 71,8 % |
| Memorized | 1,0 % |
| Diversity | 0,974 |

No se han publicado en la información disponible resultados comparativos frente a modelos externos de escalada; las comparaciones del artículo son internas (variantes G, FT, S y ablaciones).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo pesa 4,8 GB e incluye múltiples checkpoints; cada checkpoint individual es sustancialmente menor, pero no se detalla su tamaño.
- GPU recomendadas: no disponible. El pipeline requiere ejecutar DINOv3 ViT-L/16 (modelo de visión de tamaño grande) para extraer características, lo que suele requerir GPU con al menos 16 GB de VRAM en FP16; no obstante, el autor no publica requisitos concretos.
- GPU de consumo: probablemente viable en RTX 3090/4090 para inferencia, pero no confirmado en la documentación.
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI (no es un LLM). El despliegue se realiza con PyTorch y el paquete `bernard` del repositorio de GitHub (`pip install -e .`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables públicos de puntuación o generación de rutas de escalada sobre tableros. El propio artículo se presenta como superación de modelos específicos por tablero, pero no se detallan sus nombres ni métricas en la información proporcionada.

| Modelo | Tipo | Cobertura de tableros | Licencia | Disponibilidad |
|---|---|---|---|---|
| BERNARD (BERN + NARD) | Puntuación + generación (flow matching) | 8 tableros BERNOT | Apache-2.0 (pesos); DINOv3 con licencia Meta | Hugging Face + GitHub |
| Modelos específicos por tablero (previos, sin detallar) | Puntuación / generación | Un tablero por modelo | No disponible | No disponible |

## Limitaciones y advertencias

- Dependencia de DINOv3: el pipeline exige los pesos `facebook/dinov3-vitl16-pretrain-lvd1689m`, sujetos a la licencia de Meta, que puede restringir el uso comercial aunque los pesos de BERNARD sean Apache-2.0.
- Dominio muy restringido: solo cubre los ocho tableros de BERNOT; el comportamiento en tableros nuevos o en escalada en roca natural no está documentado.
- Riesgo de alucinación en generación: NARD puede producir rutas cuya dificultad real difiera de la solicitada (MAE de 1,139 pasos de grado y Acc del 29,0 % en el modelo general); se recomienda validar con BERN o con un routesetter humano.
- Memorización baja pero no nula: el 1,0 % de rutas memorizadas reportado indica que una fracción pequeña de las generaciones puede reproducir rutas del conjunto de entrenamiento.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no debe emplearse para tareas de NLP.
- Documentación de hardware y latencia ausente: no se publican requisitos de VRAM ni tiempos de inferencia, lo que dificulta planificar despliegues en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios muy reducido, con soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/samolego/BERNARD
- Dataset BERNOT: https://huggingface.co/datasets/samolego/BERNOT-climbing
- Código: https://github.com/samolego/BERNARD
- Tesis doctoral: https://hdl.handle.net/20.500.12556/RUL-190741
- DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
