# urktv/urktv-pitch

## Resumen

`urktv/urktv-pitch` es un conjunto de dos modelos ONNX para estimación de tono fundamental (F0) en voz cantada, desarrollado por URKTV para la barra de afinación de su sitio de karaoke. Los modelos se ejecutan íntegramente en el navegador del usuario mediante `onnxruntime-web`, por lo que el objetivo es una inferencia ligera y de baja latencia sobre audio de 16 kHz mono, sin depender de servidores externos.

El repositorio incluye una variante rápida (`urktv-pitch-fast-v2.onnx`), un fine-tune de FCPE sobre etiquetas consensuadas entre FCPE y pYIN, y una variante de mayor calidad (`urktv-pitch-best-v2.fp16.onnx`) basada en la red RMVPE (U-Net profundo con BiGRU, 90,4 millones de parámetros) entrenada desde inicialización aleatoria. Ambas comparten interfaz: entrada de forma `[1, N]` y salida de saliencia `[1, N // 160 + 1, 360]` con resolución de 10 ms por trama y 360 bins en cents.

La relevancia actual radica en que cubre un nicho concreto —seguimiento de melodía cantada en mandarín, orientado a karaoke— con licencia MIT, pesos abiertos y un pipeline de evaluación explícito sobre 50 canciones retenidas. No es un modelo de propósito general: es una herramienta especializada de análisis de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos variantes: FCPE fine-tuneado (fast) y RMVPE, U-Net profundo + BiGRU (best) |
| Parametros totales | 90,4 M en la variante best (RMVPE); no disponible para la variante fast |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio por tramas de 10 ms) |
| Tipos de cuantizacion | float32 en fast; float16 en pesos con cómputo float32 en best |
| Idiomas soportados | no disponible como idioma de texto; entrenado principalmente con canciones en mandarín |
| Licencia | MIT |
| Formato de pesos | ONNX (`urktv-pitch-fast-v2.onnx`, 47.798.721 bytes; `urktv-pitch-best-v2.fp16.onnx`, 183.282.249 bytes) |

## Arquitectura y entrenamiento

La variante `fast` parte de `Scicom-intl/fcpe-onnx` y mantiene su formato de fichero, bins y temporización de tramas. La variante `best` implementa una red RMVPE con U-Net profundo y BiGRU de 90,4 millones de parámetros, con bins de 20 cents y la trama i centrada en i × 10 ms. La interfaz es común: audio float32 de 16 kHz mono como entrada y una matriz de saliencia de 360 bins (de 32,7 a 1975,5 Hz, en cents sobre 10 Hz) con valores entre 0 y 1.

El entrenamiento se realizó sobre canciones en mandarín generadas por IA con ACE-Step 1.5 (MIT), cada una con pista vocal separada. De 503 canciones, 453 se reservaron para entrenamiento y 50 para test; de las 453, 433 se usaron para entrenar y 20 para seleccionar checkpoint y configuración de decodificación. Las entradas fueron recortes aleatorios de 2,56 s de ocho remixes por canción, convertidos a 16 kHz (44,1 kHz estéreo → 22,05 kHz mono → interpolación lineal a 16 kHz), con un 20 % de recortes usando la vocal separada por Mel-Band RoFormer de Kim. Se ejecutaron 8000 pasos de 32 recortes con la pérdida propia de FCPE más un término de voicing, con el front-end mel congelado y una única semilla (seed 0).

Las etiquetas se generaron sin RMVPE: se combinaron FCPE (MIT) y pYIN de librosa (ISC) sobre la pista vocal limpia, etiquetando una trama de 10 ms como voiced solo si ambos estimadores coincidían en voicing y en tono dentro de 50 cents, como unvoiced si ambos coincidían en unvoiced o la pista era silenciosa, y descartando el resto. Los umbrales de voicing (FCPE peak > 0,7; pYIN probability > 0,05) se eligieron solo sobre canciones de entrenamiento, con kappa de Cohen de 0,78. Sobre las 503 canciones, este esquema etiqueta el 59,7 % de tramas como voiced, el 28,6 % como unvoiced y descarta el 11,7 %. No se usaron grabaciones comerciales en el fine-tune.

## Capacidades

- Estimación de F0 en voz cantada con resolución de 10 ms por trama y 360 bins en cents.
- Detección de voiced/unvoiced mediante umbral sobre el pico de saliencia.
- Decodificación de pitch: pico de saliencia, promedio ponderado de los 9 bins circundantes y conversión a Hz mediante `f0 = 10 × 2^(cents/1200)`.
- Ejecución en navegador con `onnxruntime-web`, sin backend servidor.
- Procesamiento de audio a 16 kHz mono con front-end mel integrado en el grafo.
- Funcionamiento sobre mezcla completa y sobre vocal separada (entrenado con un 20 % de recortes de vocal separada).
- No incluye generación de texto, tool calling, agentes, visión ni capacidades multilingües de texto.

## Casos de uso

- Barra de afinación en karaoke web: el modelo se ejecuta en el navegador del cantante y alimenta una barra de pitch en tiempo real; la variante `fast` reduce el coste de cómputo y la `best` mejora la precisión cuando el dispositivo lo permite.
- Evaluación de afinación en aplicaciones de práctica vocal: se compara el F0 estimado con la melodía de referencia para puntuar desviaciones en cents, aprovechando la resolución de 10 ms y el rango de 32,7 a 1975,5 Hz.
- Transcripción de melodía en herramientas de karaoke: la salida de saliencia por trama permite extraer la curva de F0 y segmentar notas cantadas en mandarín.
- Control de pitch en efectos de audio en vivo: la estimación de F0 por trama sirve para alimentar corrección de tono o síntesis en el navegador, con latencia acotada por la ventana de 2,56 s de entrenamiento.
- Análisis de calidad de separación vocal: al comparar el F0 estimado sobre la mezcla y sobre la vocal separada se detectan fugas de acompañamiento en el separador, usando la lógica de leak gate descrita en la model card.
- Filtrado de tramas no cantadas en pipelines de karaoke: la salida voiced/unvoiced con umbral 0,6 permite descartar silencios y ruido antes de calcular puntuaciones o mostrar la barra.
- Investigación en estimación de F0: el repositorio documenta el esquema de etiquetado consensuado FCPE+pYIN y los resultados sobre 50 canciones retenidas, lo que sirve como referencia reproducible para comparar estimadores.

## Benchmarks y rendimiento

Resultados sobre 50 canciones retenidas, con audio preparado como en el sitio (44,1 kHz estéreo → 22,05 kHz mono → 16 kHz, piezas de 2 s con 0,3 s de contexto). La métrica es la precisión global: proporción de tramas de 10 ms con voicing correcto y, si es voiced, pitch dentro de 50 cents. Se muestran dos referencias porque ninguna es neutral: `clean` (etiquetas FCPE+pYIN, favorece a modelos basados en FCPE y a v2) y `RMVPE` (favorece a `urktv-pitch-fast-v1`, entrenado con etiquetas RMVPE). "site decode" = umbral 0,33 con leak gate; "v2 decode" = umbral 0,6 sin leak gate.

| Entrada | Modelo | clean, site decode | clean, v2 decode | RMVPE, site decode | RMVPE, v2 decode |
|---|---|---|---|---|---|
| Vocal separada por UVR-MDX-NET 9703 | FCPE (original) | 0.9205 | 0.9502 | 0.9221 | 0.9164 |
| | urktv-pitch-fast-v1 | 0.9157 | 0.9421 | 0.9389 | 0.9692 |
| | **urktv-pitch-fast-v2** | **0.9353** | **0.9683** | **0.9298** | **0.9456** |
| Vocal separada por urktv-sep-fast-v2 | FCPE (original) | 0.9237 | 0.9632 | 0.9236 | 0.9320 |
| | urktv-pitch-fast-v1 | 0.9171 | 0.9465 | 0.9396 | 0.9723 |
| | **urktv-pitch-fast-v2** | **0.9373** | **0.9743** | **0.9309** | **0.9507** |

Notas de la model card: donde ambas referencias confían en una trama, coinciden en voicing en el 97,4 % de los casos y en pitch (dentro de 50 cents) en el 99,7 % de las tramas voiced. Solo se puntúan las tramas en las que la referencia confía. `urktv-pitch-fast-v1` es un fine-tune anterior sobre etiquetas RMVPE y no está publicado; se incluye solo como comparación.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de los ficheros ONNX es de 47,8 MB (fast, float32) y 183,3 MB (best, float16 con cómputo float32), lo que permite inferencia en CPU y en dispositivos con poca memoria.
- GPU recomendadas: no se especifican; el diseño apunta a ejecución en navegador con `onnxruntime-web`, por lo que el objetivo es CPU y aceleración web (WebGPU/WebAssembly) más que GPU de datacenter.
- Cabe en GPU de consumo: sí, por tamaño de pesos; no hay requisitos publicados por modelo concreto.
- Opciones de despliegue: `onnxruntime-web` en navegador (caso de uso principal); también sería desplegable con ONNX Runtime en servidor, aunque no está documentado en la model card.
- Latencia y throughput: no disponibles. La model card solo documenta la temporización de salida (una fila cada 10 ms) y la ventana de entrenamiento de 2,56 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Rendimiento (clean, v2 decode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| urktv-pitch-fast-v2 | no disponible (FCPE fine-tune) | 10 ms/trama, 360 bins | 0.9683 (UVR-MDX-NET 9703) / 0.9743 (urktv-sep-fast-v2) | MIT | Publicado en Hugging Face |
| FCPE (original, `Scicom-intl/fcpe-onnx`) | no disponible | 10 ms/trama, 360 bins | 0.9502 / 0.9632 | MIT | Publicado |
| urktv-pitch-fast-v1 | no disponible | 10 ms/trama | 0.9421 / 0.9465 | no disponible | No publicado |
| RMVPE (referencia de etiquetado) | no disponible | trama de 10 ms | no disponible como precisión global | no disponible | Usado como referencia, no como modelo publicado en este repo |

La variante `best` (RMVPE, 90,4 M) no tiene resultados de precisión global en la información disponible; la model card solo describe su arquitectura y formato.

## Limitaciones y advertencias

- El dominio de entrenamiento son canciones en mandarín generadas por IA con ACE-Step 1.5; el rendimiento fuera de ese dominio (otros idiomas, grabaciones reales, otros géneros) no está evaluado.
- Las etiquetas de entrenamiento se construyeron con FCPE y pYIN, lo que introduce sesgo hacia esos estimadores; la propia model card advierte que la referencia `clean` favorece a FCPE y a v2.
- La referencia `RMVPE` favorece a `urktv-pitch-fast-v1`; ninguna de las dos referencias es neutral, por lo que las cifras deben leerse con cautela.
- El 11,7 % de las tramas queda fuera del etiquetado por desacuerdo entre estimadores o por runs inestables; la cobertura de la referencia `clean` es del 88,7 % y la de `RMVPE` del 94,8 %.
- Riesgo de errores en voicing y saltos de octava en pasajes con acompañamiento fuerte o voces no limpias; la model card recomienda umbral 0,6 sin leak gate para vocal separada.
- El rango de bins cubre 32,7 a 1975,5 Hz; el sitio restringe además a 80 < f0 < 1050 Hz y redondea a 0,1 semitono, lo que limita la salida útil.
- La temporización de salida tiene un desfase de milisegundos (0,78 ms temprano a 0,51 ms tarde en la variante fast según la model card); relevante en aplicaciones de tiempo real.
- Licencia MIT: permite uso comercial, pero no hay garantías ni soporte del autor; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- No hay información sobre sesgos demográficos, robustez ante ruido o comportamiento con voces infantiles o masculinas frente a femeninas.

## Enlaces

- Hugging Face: https://huggingface.co/urktv/urktv-pitch
- Modelo base: https://huggingface.co/Scicom-intl/fcpe-onnx
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
