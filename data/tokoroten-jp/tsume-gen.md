# tokoroten-jp/tsume-gen

## Resumen

tsume-gen es un generador de problemas de mates de shogi (tsume shogi) creado por tokoroten-jp. Se trata de un modelo de Transformer bidireccional basado en MaskGIT que, partiendo de una entrada completamente enmascarada, rellena de forma conjunta las 81 casillas del tablero, las piezas en mano del atacante y los primeros movimientos de la solución (los denominados slots de línea) a lo largo de 24 rondas de desenmascarado iterativo. No es un modelo de lenguaje generalista, sino un modelo especializado en un dominio de juego de mesa japonés.

El modelo es la implementación de referencia del artículo "盤面と正解手順を同時に生成する詰将棋の自動作問：MaskGIT と厳密ソルバによる強化学習" presentado en el 68th Programming Symposium de la IPSJ. La generación M18, utilizada en el artículo, se preentrenó con 34,9 millones de diagramas y pide longitudes de mate de hasta 15 medios movimientos (plies). Existen tres tamaños: small (4 capas × 384, 7,4–7,5 M de parámetros), medium (8 × 512, 25,7–25,9 M) y large (12 × 768, 85,9 M).

Su relevancia radica en el enfoque híbrido: el modelo propone candidatos de forma rápida y un solucionador exacto externo determina si la posición es realmente un mate y si constituye un problema completo y válido, descartando los candidatos defectuosos. Existe una demo interactiva en navegador (WebGPU para el modelo y WebAssembly para el solucionador) en tsume.quest.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional basado en MaskGIT (desenmascarado iterativo en 24 rondas) |
| Parametros totales | Segun tamano: 7,4–7,5 M (small), 25,7–25,9 M (medium), 85,9 M (large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generacion de tableros, no de texto) |
| Tipos de cuantizacion | No disponible (pesos safetensors; el demo usa WebGPU) |
| Idiomas soportados | Japones (ja), ingles (en) segun la model card; etiqueta de idiomas: ja |
| Licencia | CC-BY-4.0 (el codigo `generate_min.py` es MIT) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El generador es un Transformer bidireccional de tipo MaskGIT. Parte de un tablero completamente enmascarado y predice conjuntamente las 81 casillas del tablero, las piezas en mano del atacante y los primeros k movimientos de la solución, representados como 3k slots adicionales (k = 5 en el generador large del artículo; M17 usaba k = 3). El número de capas y anchura depende del tamaño: small tiene 4 capas × 384, medium 8 × 512 y large 12 × 768.

La generación M18 se preentrenó con 34,9 millones de diagramas procedentes de datasets propios (tokoroten-jp/generated-tsume-shogi, tsume-gen-m18-pretraining y tsume-gen-m17-pretraining). Según la model card, no se usaron composiciones de tsume shogi creadas por humanos para el entrenamiento. El entrenamiento incluye variantes supervisadas (SFT) con distintos esquemas de tasa de aprendizaje (`d2a`, constante hasta el paso 80 000; `d2b`, constante hasta el paso 120 000 en el tamaño large) y medias móviles exponenciales de pesos (EMA, 0,9995). Sobre la base SFT se aplicó aprendizaje por refuerzo (RL) con los métodos A y B, con tres semillas cada uno (`m18-rl-a1` a `m18-rl-a3` y `m18-rl-b1` a `m18-rl-b3`).

Un detalle técnico destacable es la validación: el modelo no decide si un problema es válido. Un solucionador exacto en el repositorio de código determina si la posición es mate y si es un problema completo y minimal, con una regla estricta añadida en M18 (cualquier mate alternativo de cualquier longitud invalida el problema). Existen cabeceras auxiliares (`judge_heads.safetensors`) en algunas variantes small para estimar el veredicto del solucionador.

## Capacidades

- Generacion de posiciones de tsume shogi completas en formato SFEN, incluyendo tablero, piezas en mano y primeros movimientos.
- Prediccion conjunta de tablero y linea de solucion mediante desenmascarado iterativo MaskGIT.
- Control de condiciones de generacion: longitud de mate hasta 15 plies, restricciones de "sound" y numero de piezas del defensor.
- Generacion condicionada por parametros como `ply`, `band` y `defenders`.
- Generacion con semilla reproducible.
- Estimacion del veredicto del solucionador en variantes con cabeceras auxiliares (`judge_guess`).
- Ejecucion en navegador (demo WebGPU) y en CPU/CUDA mediante PyTorch.
- Textos y documentacion en japones e ingles (no es un modelo de generacion de lenguaje natural).

## Casos de uso

- Generacion masiva de candidatos a problemas de tsume shogi para un corpus de entrenamiento o un site de puzzles: el modelo ejecuta en CPU o CUDA y produce SFENs y lineas de forma rapida; despues el solucionador exacto filtra los validos.
- Creacion de contenido para una web o aplicacion de puzzles: el modelo genera posiciones con longitud y numero de defensores controlados, listas para revision humana o filtrado automatico.
- Demo interactiva en navegador de generacion de tsume shogi sin instalacion (WebGPU + WebAssembly), por ejemplo para un sitio educativo sobre shogi.
- Investigacion sobre generacion de problemas de juegos de mesa con modelos generativos y aprendizaje por refuerzo, usando las distintas variantes RL como puntos de comparacion.
- Estudio del desenmascarado iterativo de MaskGIT aplicado a una estructura discreta combinatoria (tablero + piezas en mano + linea de movimientos).
- Generacion condicionada por numero de piezas del defensor para calibrar la dificultad de problemas en una aplicacion de entrenamiento de jugadores.
- Evaluacion de tecnicas de verificacion externa (solucionador exacto) frente a salidas de modelos generativos en problemas de mate.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe los datasets de evaluacion y la regla de validacion estricta introducida en M18 (un mate alternativo de cualquier longitud hace que el problema no sea valido), pero no incluye tablas cifradas de tasas de exito o comparativas.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 10,5 GB en total, pero incluye muchas variantes de pesos; el modelo mas grande (large) tiene 85,9 M de parametros, por lo que la inferencia cabe con holgura en GPU de consumo.
- GPU recomendadas: no se especifican en la informacion disponible; el codigo permite ejecucion en CPU y CUDA.
- Hardware de consumo: la model card indica que para pruebas ligeras en CPU existe la variante `m18-sft-small-k3-d2a-ema` (30 MB). La demo en navegador usa WebGPU, lo que indica que el modelo puede ejecutarse en dispositivos sin GPU dedicada.
- Despliegue: PyTorch con `safetensors` y `huggingface_hub`; script `generate_min.py` para linea de comandos y Python; version web con WebGPU + WebAssembly en tsume.quest. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables en la misma categoria (generacion de tsume shogi con MaskGIT). Se puede comparar con la generacion previa del proprio autor:

| Modelo | Parametros | Longitud de mate | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsume-gen M18 | 7,4–85,9 M | Hasta 15 plies | MaskGIT + RL + solucionador | CC-BY-4.0 | Hugging Face + demo web |
| tsume-gen M17 | No disponible | No disponible | MaskGIT + SFT + RL | CC-BY-4.0 | Hugging Face (mismos archivos) |
| Generadores de puzzles de ajedrez basados en transformer | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las salidas son candidatos, no problemas terminados: la model card advierte explicitamente de que el modelo no decide si un diagrama es mate ni si es un problema minimal; eso lo hace el solucionador exacto del repositorio.
- Riesgo de invalidacion: las etiquetas de entrenamiento siguen una regla mas laxa que la evaluacion M18 en parte de los datos; el propio solucionador puede rechazar una proporcion significativa de candidatos.
- No es un modelo de lenguaje general: no genera texto, unicamente estructuras de tablero y movimientos en notacion SFEN.
- Sesgos: no se documentan sesgos en la informacion disponible, aunque la model card aclara que no se usaron composiciones humanas en el entrenamiento.
- Lenguas: segun la model card, japones e ingles para documentacion; la etiqueta de la ficha de Hugging Face solo registra japones (ja).
- Licencia CC-BY-4.0: permite uso comercial y modificacion con atribucion; el script `generate_min.py` tiene licencia MIT independiente.
- Contexto y uso en produccion: no hay informacion publicada sobre latencia, throughput ni requisitos detallados de despliegue; hay que probar el pipeline completo (generacion + solucionador) antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tokoroten-jp/tsume-gen
- Demo interactiva en navegador: https://tsume.quest/generate
- Repositorio de codigo: https://github.com/tokoroten/tsume-gen
- Dataset de tsume shogi generado: https://huggingface.co/datasets/tokoroten-jp/generated-tsume-shogi
- Dataset de preentrenamiento M18: https://huggingface.co/datasets/tokoroten-jp/tsume-gen-m18-pretraining
- Dataset de preentrenamiento M17: https://huggingface.co/datasets/tokoroten-jp/tsume-gen-m17-pretraining
- Documentacion sobre la evaluacion de filas M18: https://huggingface.co/datasets/tokoroten-jp/tsume-gen-m18-pretraining#who-judged-the-rows
