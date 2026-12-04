# Tabloop/tabloop-block-sweep-small

## Resumen

Tab-Loop block sweep (small scale, stage 1) es una coleccion de checkpoints de investigacion publicada por Tabloop para estudiar cuantas bloques distintos de in-context learning (ICL) necesita un modelo fundacional tabular con arquitectura de transformer con bucles (looped transformer). No es un modelo listo para produccion, sino un barrido experimental controlado: 14 ejecuciones de entrenamiento que comparten la misma receta de clasificacion TabICLv2 stage-1 (32 tablas por paso, 200 000 pasos) y en las que solo varia la pila ICL, comparando bloques atados (looped) frente a bloques independientes (untied).

La relevancia del artefacto es metodologica. Los resultados muestran que un modelo con bucles y entre 3,96 M y 14,69 M de parametros queda a menos de 0,001 del modelo untied de 12 bloques (27,55 M de parametros) en perdida sobre tablas sinteticas retenidas, con 2-7 veces menos parametros. Los modelos untied con el mismo numero de parametros que un looped se quedan claramente por detras incluso dandoles el mismo presupuesto de computo (3,20 EFLOP).

El repositorio ocupa 19,9 GB e incluye 324 checkpoints, resultados de perdida retenida, figuras y configuraciones resueltas. La libreria de carga es `tabloop`, con checkpoints nativos entrenados en el commit `8830f27` del repositorio de GitHub del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tabular con bucles (looped transformer), basado en TabICLv2: etapa de columnas de 3 bloques (embed 128, 128 inducing points), etapa de filas de 3 bloques (4 tokens CLS), pila ICL de anchura 512, 8 cabezas, MLP ratio 2 |
| Parametros totales | Entre 3,96 M y 53,29 M segun la ejecucion (12 bloques untied: 27,55 M; 24 bloques untied: 53,29 M; looped (1x12): 3,96 M) |
| Parametros activos | No aplica (no es MoE); 2,145 M por bloque ICL y 1,82 M fuera de la pila ICL |
| Longitud de contexto | No disponible (las tablas de entrenamiento tienen 1 024 filas y 2-100 caracteristicas, con 30-90 % en contexto) |
| Tipos de cuantizacion | No disponible (checkpoints en bf16 con atencion de columnas en fp32) |
| Idiomas soportados | No disponible (modelo tabular, no linguistico) |
| Licencia | other (sin detalle de terminos en la informacion disponible) |
| Formato de pesos | Checkpoints nativos `.ckpt` de la libreria `tabloop` (diccionario con `step`, `model`, `config`) |

## Arquitectura y entrenamiento

La arquitectura parte de TabICLv2 a anchura completa: una etapa de columnas con 3 bloques (embedding de 128 y 128 inducing points), una etapa de filas con 3 bloques y 4 tokens CLS, y una pila ICL de anchura 512 con 8 cabezas de atencion y MLP ratio 2. Cada bloque ICL aporta 2,145 M de parametros; el resto de la red suma 1,82 M. En los modelos con bucles, la entrada de la etapa se vuelve a sumar antes de cada aplicacion de bloque a partir de la primera, y la retropropagacion atraviesa todos los bucles. La notacion (n⊗k) indica n bloques distintos aplicados k veces en secuencia; los modelos looped usan n bloques atados con k muestreado durante el entrenamiento, mientras que los untied usan n bloques ordinarios ejecutados una sola vez.

Los datos provienen del prior sintetico `graph_scm` de TabICLv2 stage-1 con filtros de tablas impredecibles: entre 2 y 100 caracteristicas, 2-10 clases, 1 024 filas y entre 30 y 90 % de filas en contexto. Se generan 32 tablas nuevas por paso y todas las ejecuciones leen una cache compartida de pasos generados, de modo que ven las mismas tablas en el mismo orden (salvo `loop_4x6` y `untied_24x1`, entrenados con flujos generados localmente desde el mismo prior). El optimizador es Muon a 8e-4 para matrices y AdamW a 1e-4, con weight decay 0,1, recorte de gradiente 10, calentamiento de 4 000 pasos y decaimiento coseno sobre la longitud de cada ejecucion, en bf16 con atencion de columnas en fp32. El coste por paso se midio con el contador de FLOP de PyTorch: 9,773 + 0,520 x aplicaciones de bloque TFLOP por paso. Los controles untied reciben pasos adicionales para igualar 3,20 EFLOP.

## Capacidades

- Clasificacion tabular mediante in-context learning: recibe una tabla con filas de contexto y etiquetas y predice la clase de filas nuevas, sin ajuste de parametros.
- Manejo de tablas con 2-100 caracteristicas, 2-10 clases y hasta 1 024 filas, segun el prior de entrenamiento.
- Variacion de profundidad en inferencia: los modelos looped permiten leer el checkpoint a distintas profundidades k (de 1 a 10, y de 1 a 16 en `loop_1x12`), con resultados registrados por profundidad.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica (modelo tabular, no linguistico).
- Capacidades especiales: barrido controlado de numero de bloques y de computo (EFLOP) para estudiar el equilibrio entre parametros y profundidad efectiva; figuras de perdida frente a aplicaciones de bloque y frente a profundidad.

## Casos de uso

- Investigacion sobre eficiencia de parametros en modelos fundacionales tabulares: comparar directamente modelos looped y untied con el mismo presupuesto de computo usando los checkpoints y las tablas de resultados incluidas, sin reentrenar.
- Estudio de profundidad efectiva en inferencia: cargar un checkpoint looped y evaluar la perdida retenida a distintas k (por ejemplo, `loop_1x12` a k=16) para analizar como escala el rendimiento con la profundidad aplicada.
- Reproducibilidad de experimentos de ICL tabular: las configuraciones resueltas (`configs/small_base.yaml`, `configs/runs.tsv`) y la cache compartida de tablas permiten replicar exactamente las condiciones de entrenamiento.
- Prototipado de clasificacion tabular de bajo coste: los modelos looped de 3,96-14,69 M de parametros ofrecen perdida retenida cercana a la del untied de 27,55 M, utiles como linea base ligera en experimentos con tablas sinteticas.
- Analisis de estabilidad de entrenamiento: el caso `untied_24x1` documenta un pico de perdida entre los pasos 85 000 y 130 000 por descontrol de escala de atencion en su primer bloque ICL, y su correccion con Muon LR 5,7e-4, AdamW LR 7e-5 y recorte de gradiente 1; material directo para estudiar recetas de estabilizacion.
- Docencia y divulgacion: el conjunto de 14 ejecuciones y 324 checkpoints sirve para ilustrar empiricamente el concepto de weight tying y de computo recurrente en transformers, con metricas concretas de perdida y de Elo en TabArena-Lite.

## Benchmarks y rendimiento

Resultados de perdida logaritmica retenida sobre 1 024 tablas sinteticas fijas del prior de entrenamiento (semilla 4242, checkpoint final) y Elo en TabArena-Lite (38 conjuntos de clasificacion, IC del 95 % aproximado de mas o menos 60-90).

| Ejecucion | Modelo | Parametros | Perdida retenida | Mejor profundidad de test | Lite Elo |
|---|---|---|---|---|---|
| `base_12x1` | (12⊗1) untied 12 | 27,55 M | 0,4711 | — | 1335 |
| `loop_1x12` | (1⊗12) looped | 3,96 M | 0,4718 | k=16: 0,4714 | 1323 |
| `loop_2x6` | (2⊗6) looped | 6,11 M | 0,4709 | k=8: 0,4705 | 1256 |
| `loop_3x4` | (3⊗4) looped | 8,25 M | 0,4704 | k=5: 0,4700 | 1292 |
| `loop_4x3` | (4⊗3) looped | 10,40 M | 0,4709 | k=4: 0,4705 | 1307 |
| `loop_6x2` | (6⊗2) looped | 14,69 M | 0,4722 | k=3: 0,4717 | 1263 |
| `ctrl_1x1` | (1⊗1) untied 1 | 3,96 M | 0,5004 | — | 1182 |
| `ctrl_2x1` | (2⊗1) untied 2 | 6,11 M | 0,4861 | — | 1226 |
| `ctrl_3x1` | (3⊗1) untied 3 | 8,25 M | 0,4801 | — | 1221 |
| `ctrl_4x1` | (4⊗1) untied 4 | 10,40 M | 0,4779 | — | 1265 |
| `ctrl_6x1` | (6⊗1) untied 6 | 14,69 M | 0,4756 | — | 1315 |
| `loop_4x6` | (4⊗6) looped | 10,40 M | 0,4665 | k=7-8: 0,4663 | 1382 |
| `untied_24x1_s` | (24⊗1) untied 24 estabilizado | 53,29 M | 0,4672 | — | 1307 |
| `untied_24x1` | (24⊗1) untied 24 receta compartida | 53,29 M | 0,4756 | — | 1335 |

Lecturas con los mismos datos: cada control untied dispone tambien de su checkpoint a 200 000 pasos (las mismas 6,4 M de tablas que las ejecuciones looped, a mitad de calendario), con perdida retenida de 0,5146 / 0,5035 / 0,4954 / 0,4897 / 0,4841 y Lite Elo de 1137 / 1161 / 1153 / 1228 / 1293 para 1 / 2 / 3 / 4 / 6 bloques.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los checkpoints (entre 3,96 M y 53,29 M de parametros en bf16, es decir, del orden de decenas a centenares de MB), cualquier GPU consumer reciente deberia poder cargarlos.
- GPU recomendadas: no disponible; por tamano, una GPU consumer con suficiente memoria para la tabla de entrada y los estados intermedios bastaria, aunque el repositorio no publica requisitos.
- Cabe en GPU consumer: previsiblemente si, dado el rango de parametros; sin confirmacion en la informacion disponible.
- Opciones de despliegue: la unica via documentada es la libreria `tabloop` con checkpoints nativos `.ckpt` (ejemplo `example.py` para descargar un checkpoint y clasificar una tabla). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perdida retenida (12 aplicaciones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tab-Loop `loop_3x4` (3⊗4) | 8,25 M | no disponible | 0,4704 | other | Hugging Face |
| Tab-Loop `base_12x1` (12⊗1) | 27,55 M | no disponible | 0,4711 | other | Hugging Face |
| Tab-Loop `ctrl_3x1` (3⊗1) | 8,25 M | no disponible | 0,4801 | other | Hugging Face |

No se dispone de datos de modelos externos comparables (por ejemplo, TabICL o TabPFN) en la informacion proporcionada; la comparativa se limita a las variantes internas del propio barrido.

## Limitaciones y advertencias

- Modelo de investigacion, no de produccion: son checkpoints de un barrido experimental con receta reducida (32 tablas por paso, 200 000 pasos), no un modelo afinado para uso real.
- Dominio restringido al prior sintetico `graph_scm`: tablas de 2-100 caracteristicas, 2-10 clases y 1 024 filas; el comportamiento fuera de ese rango no esta caracterizado.
- Una sola semilla por ejecucion (semilla 43), por lo que no hay estimacion de varianza entre semillas.
- El caso `untied_24x1` presenta un pico de perdida entre los pasos 85 000 y 130 000 por descontrol de escala de atencion; solo la variante `untied_24x1_s` lo corrige con hiperparametros distintos.
- Dos ejecuciones (`loop_4x6` y `untied_24x1`) se entrenaron con flujos de tablas generados localmente, no con la cache compartida, lo que rompe la comparacion exacta con el resto.
- Licencia `other` sin terminos detallados en la informacion disponible: verificar las condiciones de uso comercial antes de cualquier aplicacion.
- Riesgo de alucinacion y sesgos: no aplica en el sentido linguistico, pero el modelo puede producir predicciones poco calibradas en tablas alejadas del prior de entrenamiento.
- Sin soporte documentado de cuantizacion ni de formatos de despliegue estandar (GGUF, safetensors), lo que limita su integracion en pipelines convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/Tabloop/tabloop-block-sweep-small
- Repositorio TabLoop en GitHub: https://github.com/tejasvaidhyadev/Tabloop
- Figura del barrido de bloques: `figures/fig_tierb_blocks_paper.png` (dentro del repositorio)
- Figura de perdida frente a aplicaciones de bloque: `figures/fig_tierc_appl.png` (dentro del repositorio)
- Resultados de perdida retenida: `results/heldout_loss.tsv` (dentro del repositorio)
- Tabla del barrido con fuentes: `results/block_sweep_table.csv` (dentro del repositorio)
- Configuraciones: `configs/small_base.yaml` y `configs/runs.tsv` (dentro del repositorio)
- Ejemplo de uso: `example.py` (dentro del repositorio)
