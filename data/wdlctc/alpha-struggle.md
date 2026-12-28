# wdlctc/alpha-struggle

## Resumen

AlphaStruggle es un conjunto de pesos preentrenados y un archivo de entrenamiento para agentes de inteligencia artificial especializados en el juego de tablero Twilight Struggle (edición Deluxe, 110 cartas, con handicap competitivo fijo de +2 para Estados Unidos). Lo desarrolla el usuario wdlctc y se publica bajo licencia MIT con código fuente en GitHub. El problema que resuelve es el de entrenar un agente competitivo para un juego de información imperfecta, cartas ocultas y horizonte largo sin recurrir a partidas humanas ni a profesores externos: todo el entrenamiento es self-play puro.

El modelo más avanzado de la familia, `v7 Champion SWA`, usa una arquitectura transformer de 8 capas con dimensión oculta 384 y un diseño "side-split" que separa los parámetros en dos mitades de 20,7 M cada una, para un total de 41,4 M de parámetros. Se entrenó durante 5,06 mil millones de pasos de self-play en GPU NVIDIA H100 y alcanza 1.860,7 Elo en modo greedy puro (sin búsqueda en tiempo de inferencia), lo que según la model card supone +230 Elo y un 79,0 % de victorias frente a DeepStruggle `Ames` (20B pasos) gastando aproximadamente cuatro veces menos pasos.

Es relevante porque demuestra eficiencia de muestra en una tarea de decisión secuencial compleja y publica todo el proceso: pesos en FP32 y FP16, configuraciones de entrenamiento y registros completos de las versiones v1 a v7. Además, el tamaño tan reducido (166 MB en FP32) permite ejecutarlo en hardware muy modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 8 capas, `d=384`, diseño side-split con Bayesian card counting (v7); 6 capas y `d=256` en v3 y v6 |
| Parámetros totales | 41,4 M en v7 (20,7 M × 2); 15,4 M en v6 y v3 (7,7 M × 2) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (el estado del juego es un vector estructurado, no texto) |
| Tipos de cuantización | FP32 y FP16 (no se mencionan GGUF, INT8 ni INT4) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |
| Librería | PyTorch |
| Tamaño del repositorio | 1,4 GB |
| Pipeline | reinforcement-learning |
| Pasos de entrenamiento | 5,06 B (v7, desde cero); 5,26 B (v6); 4,96 B (v3) |
| Hardware de entrenamiento | NVIDIA H100 (clúster de 7 GPUs en v6/v7, 8 en v3) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder que consume una representación estructurada del estado de Twilight Struggle. En v7 la arquitectura es de 8 capas con dimensión 384 y un reparto "side-split" en dos ramas de 20,7 M de parámetros cada una, complementado con conteo bayesiano de cartas. Las versiones v6 y v3 usan 6 capas y dimensión 256, con 15,4 M de parámetros; v6 añade codificación explícita del estado DEFCON y de eventos, mientras que v3 destaca por aplicar SWA (weight averaging) sobre una meseta de 71 checkpoints. La versión v7 también aplica SWA sobre los checkpoints `u36k` y `u40k`.

El entrenamiento es 100 % self-play puro: sin replays humanos ni profesor externo, con PPO como algoritmo de optimización y el optimizador Muon. Según la model card, se ejecutó en clústeres de GPU H100 (7 GPUs en v6 y v7, 8 en v3) y la progresión v3 → v6 → v7 se corrobora con enfrentamientos directos a ciegas de 400 partidas pareadas con `seed_offset=999000`: v6 gana a v3 el 57,75 % de las veces (+54,3 Elo) y v7 gana a v6 el 57,50 % (+52,5 Elo). El motor de simulación empleado es DeepStruggle (`mihaild/DeepStruggle`) y todas las evaluaciones usan observaciones estrictamente públicas (`opp_true_hand=None`), con pruebas unitarias para garantizar ausencia de filtración de información.

## Capacidades

- Selección de acciones en Twilight Struggle (jugar carta, operaciones, realineamientos, golpes de estado, influencia, eventos) mediante política greedy (`argmax`) sin búsqueda.
- Conteo bayesiano de cartas en v7: estimación de la mano y del mazo restante a partir del historial público.
- Razonamiento sobre información imperfecta: el modelo está entrenado para actuar con observaciones públicas únicamente, sin ver la mano real del rival.
- Juego en ambos bandos: las métricas están desglosadas por US y USSR; en v7 frente a `Ames` gana el 72,0 % como EE. UU. y el 86,0 % como URSS.
- Codificación de reglas de estado especiales: DEFCON y estado de eventos en v6 (en v7 la model card destaca el conteo bayesiano de cartas como innovación principal).
- No hay capacidades de generación de lenguaje, visión, audio, tool calling ni diálogo: es un agente de juego numérico.

## Casos de uso

- Benchmark de algoritmos de RL en información imperfecta: el modelo sirve como referencia abierta y reproducible (semillas `seed_offset=888000` y `999000`, 200 partidas por escalón) para comparar nuevas técnicas de PPO, Muon o self-play contra un listón de 1.860,7 Elo.
- Agente de demostración para Twilight Struggle: se puede cargar el checkpoint FP16 (`v7_fp16.pt`, 83 MB) en un motor compatible con DeepStruggle para jugar partidas de exhibición contra humanos o bots sin necesidad de búsqueda en árbol, algo útil por su baja latencia.
- Investigación en eficiencia de muestra: el resultado declarado (79 % de victorias y +230 Elo frente a un modelo entrenado con 20B pasos usando 5,06B) justifica reproducir la curva de escalado en escala logarítmica para estudiar cuánto rinde un presupuesto de cómputo pequeño en juegos de cartas.
- Evaluación de generalización a semillas no vistas: el protocolo excluye las semillas de entrenamiento, por lo que el modelo puede usarse como sujeto de pruebas para medir sobreajuste en políticas de tablero.
- Despliegue en equipos de desarrollo modestos: con 41,4 M de parámetros en FP16 (83 MB), el modelo cabe en cualquier GPU de consumo y en CPU, lo que permite montar torneos locales o entornos de integración continua para comprobar que un cambio en el motor no rompe el rendimiento del agente.
- Estudio del sesgo de bando (EE. UU. vs URSS): el reparto 72 % / 86 % en v7 frente a `Ames` y el desglose 79,8 % / 86,2 % en la media de tres jefes permiten analizar cómo el handicap fijo +2 y la asimetría de carta afectan a la política aprendida.
- Generación de datos sintéticos de partidas: ejecutando checkpoints v3, v6 y v7 en self-play se obtienen trayectorias etiquetadas y con distinto nivel (1.778, 1.826 y 1.860 Elo) que sirven para entrenar o destilar otros agentes.

## Benchmarks y rendimiento

Los datos proceden de la model card. La evaluación oficial son 1.000 partidas pareadas no vistas (`seed_offset=888000`, 200 por escalón, cada semilla jugada como EE. UU. y como URSS), con observaciones públicas y política greedy sin búsqueda, frente a los modelos publicados en `mihaild/deepstruggle`.

| Escalón | Rival externo | Tamaño / pasos del rival | v3 Mega SWA (15,4 M, 4,96 B) | v6 Mega SWA (15,4 M, 5,26 B) | v7 Champion SWA (41,4 M, 5,06 B) |
|---|---|---|---|---|---|
| e8_300m | DeepStruggle E8 @ 300M | 1,5 M / 0,3 B | 99,0 % | 98,0 % | 99,0 % (198/200) |
| e8_1b | DeepStruggle E8 @ 1B | 1,5 M / 1,0 B | 95,0 % | 97,2 % | 96,0 % (192/200) |
| e8_13b_1539 | DeepStruggle Harding (1.539 Elo) | 1,5 M / 13,6 B | 79,0 % (1.769) | 88,5 % (1.894) | 86,2 % (1.858,0) |
| e81_b6_1573 | DeepStruggle Allende (1.573 Elo) | 1,5 M / 11,6 B | 78,0 % (1.793) | 76,0 % (1.773) | 83,8 % (1.857,9) |
| e9_20b_1636 | DeepStruggle Ames (~1.636 Elo) | 3,0 M / 20,0 B | 68,8 % (1.773) | 73,2 % (1.811) | 79,0 % (1.866,2) |
| Media de los tres jefes | 600 partidas no vistas | — | 1.778,3 Elo | 1.825,9 Elo | 83,0 % (498/600) · 1.860,7 Elo |

Desglose por bando de v7 en la evaluación oficial: 79,8 % como EE. UU. y 86,2 % como URSS en la media de los tres jefes; 98,0 % / 100,0 % frente a E8 @ 300M, 94,0 % / 98,0 % frente a E8 @ 1B, 83,0 % / 89,5 % frente a Harding, 84,5 % / 83,0 % frente a Allende y 72,0 % / 86,0 % frente a Ames.

Enfrentamientos generacionales directos (400 partidas pareadas a ciegas, `seed_offset=999000`, política greedy sin búsqueda):

| Enfrentamiento | Tasa de victoria global | Como EE. UU. | Como URSS | Ganancia directa |
|---|---|---|---|---|
| v6 Mega SWA (15,4 M) vs v3 Mega SWA (15,4 M) | 57,75 % (231/400) | No disponible | No disponible | +54,3 Elo |
| v7 Champion SWA (41,4 M) vs v6 Mega SWA (15,4 M) | 57,50 % (230/400) | 49,0 % (98-102) | 66,0 % (132-68) | +52,5 Elo |

No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje: el modelo no es un modelo de lenguaje generalista.

## Requisitos de hardware

- VRAM en FP16: aproximadamente 83 MB de pesos para v7 y 31 MB para v6 v3; en FP32, 166 MB y 62 MB respectivamente. La memoria total depende de los datos del motor de juego, no de los pesos.
- GPUs recomendadas: no se especifican requisitos de inferencia en la model card; el entrenamiento se hizo en H100. Por tamaño, cualquier GPU de consumo (RTX 3060 y superiores) o incluso una CPU moderna son suficientes para inferencia, dado que el modelo es de 41,4 M de parámetros.
- Cabe en GPU de consumo: sí, con amplio margen; también en portátil con GPU integrada.
- Opciones de despliegue: inferencia en PyTorch (`.pt`) integrada en el motor `mihaild/DeepStruggle`; no se mencionan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI, que serían inadecuadas para un agente de juego numérico.
- Latencia y throughput: no disponibles. La evaluación se hizo en modo greedy (`argmax`), sin búsqueda, lo que evita el coste de árbol; por arquitectura (8 capas, `d=384`) se espera una pasada directa entre milisegundos y sub-milisegundos en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

Todos los comparables proceden de la misma familia y del ecosistema DeepStruggle citado en la model card.

| Modelo | Parámetros | Pasos de entrenamiento | Elo greedy (media de 3 jefes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlphaStruggle v7 Champion SWA | 41,4 M | 5,06 B | 1.860,7 | MIT | Hugging Face (wdlctc/alpha-struggle) |
| AlphaStruggle v6 Mega SWA | 15,4 M | 5,26 B | 1.825,9 | MIT | Hugging Face (wdlctc/alpha-struggle) |
| AlphaStruggle v3 Mega SWA | 15,4 M | 4,96 B | 1.778,3 | MIT | Hugging Face (wdlctc/alpha-struggle) |
| DeepStruggle Ames | 3,0 M | 20,0 B | ~1.636 Elo (referencia, no calculado con el mismo protocolo de 3 jefes) | No disponible en la información proporcionada | Hugging Face (mihaild/deepstruggle) |
| DeepStruggle Harding | 1,5 M | 13,6 B | 1.539 Elo (referencia) | No disponible en la información proporcionada | Hugging Face (mihaild/deepstruggle) |
| DeepStruggle Allende | 1,5 M | 11,6 B | 1.573 Elo (referencia) | No disponible en la información proporcionada | Hugging Face (mihaild/deepstruggle) |

La comparación de igual a igual entre v7 y los modelos DeepStruggle se midió en la tabla de la sección de benchmarks: 79,0 % frente a Ames con ~4 veces menos pasos de entrenamiento.

## Limitaciones y advertencias

- Dominio cerrado: el modelo solo actúa en Twilight Struggle (110 cartas, handicap fijo +2 para EE. UU.). No es transferible a otros juegos ni tareas sin reentrenamiento.
- Sesgo de bando: en v7 frente a Ames el rendimiento es 72,0 % como EE. UU. y 86,0 % como URSS; sin el handicap fijo +2 la política no está validada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero existe riesgo de decisiones incorrectas sobre el estado oculto; v7 mitiga con conteo bayesiano de cartas, mientras que v3 y v6 usan codificación explícita de DEFCON y eventos sin ese módulo.
- Conteo de descargas y likes: 0 y 0 en la fecha de esta ficha (27 de diciembre de 2026); el proyecto es muy reciente (creado el 11 de diciembre de 2026) y no tiene comunidad que lo respalde todavía.
- Sin idiomas declarados: el pipeline es reinforcement-learning, no text-generation; no tiene capacidades lingüísticas.
- Dependencia del motor: la integración exige el formato de observación de `mihaild/DeepStruggle`; un cambio en el motor o en el mazo rompería la política.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero no hay garantía de idoneidad; el uso en producción competitiva debería validarse con partidas contra rivales no vistos en el entrenamiento.
- Datos incompletos: no se publican resultados de latencia, ni de contexto, ni un cuadro de errores por tipo de acción; las cifras de Elo proceden de la model card del propio autor, que también es el evaluador.
- El checkpoint v7 ocupa 166 MB en FP32 pero el repositorio completo pesa 1,4 GB por incluir versiones antiguas, configuraciones y registros; para despliegue conviene descargar solo el archivo necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wdlctc/alpha-struggle
- Código fuente, arquitectura y stack de entrenamiento: https://github.com/wdlctc/alpha-struggle
- Licencia en GitHub: https://github.com/wdlctc/alpha-struggle/blob/main/LICENSE
- Motor de simulación DeepStruggle: https://github.com/mihaild/DeepStruggle
- Peso DeepStruggle en Hugging Face: https://huggingface.co/mihaild/deepstruggle
- Pesos v7 FP32: https://huggingface.co/wdlctc/alpha-struggle/resolve/main/v7/v7_champion_swa_u36k_u40k_fp32.pt
- Pesos v7 FP16: https://huggingface.co/wdlctc/alpha-struggle/resolve/main/v7/v7_champion_swa_u36k_u40k_fp16.pt
- Configuración de entrenamiento v7: https://huggingface.co/wdlctc/alpha-struggle/blob/main/configs/cluster_7gpu_v7_scaled.yaml
- Pesos v6 FP32: https://huggingface.co/wdlctc/alpha-struggle/resolve/main/v6/v6_mega_swa_u16k_u40k_fp32.pt
- Pesos v6 FP16: https://huggingface.co/wdlctc/alpha-struggle/resolve/main/v6/v6_mega_swa_u16k_u40k_fp16.pt
- Configuración de entrenamiento v6: https://huggingface.co/wdlctc/alpha-struggle/blob/main/configs/cluster_7gpu_v6.yaml
- Pesos v3 FP32: https://huggingface.co/wdlctc/alpha-struggle/resolve/main/models/alpha_struggle_v3_mega_swa_u24000_u38000_fp32.pt
- Pesos v3 FP16: https://huggingface.co/wdlctc/alpha-struggle/resolve/main/models/alpha_struggle_v3_mega_swa_u24000_u38000_fp16.pt
- Configuración de entrenamiento v3: https://huggingface.co/wdlctc/alpha-struggle/blob/main/configs/cluster_8gpu_v3.yaml
