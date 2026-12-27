# vpermilp/spellman

## Resumen

spellman es un detector de idioma multilingüe desarrollado por vpermilp que cubre 42 idiomas, con un sesgo explícito hacia lenguas de escritura cirílica poco representadas (yakuto, tuvano, udmurto, komi, mari, osetio, checheno, entre otras). El modelo se distribuye como un runtime en Rust (`spellman` / `spellman-detector`) y un artefacto de pesos en Hugging Face de solo 8,39 MB, empaquetado como una única tabla de consulta en int8.

Su relevancia radica en dos factores. Primero, la cobertura: la mayoría de detectores comerciales desconocen más de veinte lenguas cirílicas, y spellman las modela de forma explícita junto con detección sensible a la escritura (`kaz_Cyrl` frente a `kaz_Latn`, `srp_Cyrl` frente a `srp_Latn`, etc.). Segundo, la eficiencia: la red entrenada se pliega algebraicamente en una tabla `[262145 × 32]` de int8 con una escala f32 por columna, de modo que la inferencia consiste en búsquedas en tabla sin multiplicaciones de matrices, con 0,38 µs por documento en un núcleo de Apple M4 Max.

La versión actual es la v17 (24 de diciembre de 2026), que amplía la v16 de 30 a 42 idiomas: 32 columnas entrenadas y 10 idiomas enrutados por escritura sin columnas propias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificador lineal de n-gramas plegado en tabla de consulta (estilo fastText), sin matmul en inferencia |
| Parámetros totales | 8.388.704 (según metadatos del Hub; tabla `P` de 262145×32 en int8 más 32 escalas f32 y 32 sesgos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada por documento con características de n-gramas de caracteres 1-5, palabras completas y bigramas de palabras |
| Tipos de cuantización | int8 (tabla plegada con una escala f32 por columna de idioma); el resto de variantes (f16, int8-row, fp8) fueron eliminadas del repositorio el 2026-10-01 |
| Idiomas soportados | 42: 21 de escritura cirílica, 11 latinos y 10 enrutados por escritura (ver detalle abajo) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) más contrato de runtime `model.json` |

Idiomas entrenados en cirílico (21): ruso, ucraniano, bielorruso, búlgaro, macedonio, serbio (cirílico y latino), kazajo (cirílico y latino), kirguís, tayiko, uzbeko (cirílico y latino), tártaro, bashkir, chuvasio, yakuto, tuvano, mongol, osetio, checheno, udmurto, mari de pradera y komi-zyrian.

Idiomas entrenados en latino (11): inglés, español, francés, portugués, alemán, azerbaiyano (latino y cirílico), turco, italiano, polaco, turcomano (latino y cirílico) y rumano.

Idiomas enrutados por escritura sin columna de modelo (10): mandarín, japonés, hindi, árabe, armenio, georgiano, coreano, griego, hebreo y tailandés.

## Arquitectura y entrenamiento

El modelo sigue el esquema de un clasificador lineal sobre características dispersas de n-gramas, al estilo de fastText, pero con un paso de plegado posterior: la matriz de pesos entrenada se contrae algebraicamente en una tabla de búsqueda indexada por el hash de la característica y almacenada en int8 con una escala f32 por columna de idioma. Las características son n-gramas de caracteres del 1 al 5 con canonicalización, claves de palabra completa y bigramas de palabras, con hash con signo (`fmix32`) sobre 2^18 cubetas. La salida produce idioma, escritura, confianza e indicador `is_uncertain` (umbral `theta = 0.679`, ajustado por F1 de detección de errores). `Detector::detect` devuelve `None` cuando la entrada no contiene letras de una escritura soportada. La fila de la tabla es de 32 bytes, y las 6 clases latinas adicionales más las 3 escrituras latinas digráficas ocuparon las ranuras restantes sin penalización de velocidad respecto a la v16.

El entrenamiento se realizó íntegramente en Rust sobre una mezcla de 5,65 millones de filas y 32 idiomas, publicada con su receta y tabla de licencias upstream en el repositorio de datos `vpermilp/spellman`. Las fuentes combinan la base comercialmente limpia de la v16 con FineWeb-2, Wikipedia, CLASSLA-web.sr 2.0, corpus de Telegram y foros, y corpus de reseñas para los idiomas nuevos y digráficos. El kazajo en latino se deriva de forma determinista desde kazajo cirílico limpio en tres ortografías, sin fuga entre escrituras. Todos los conjuntos de evaluación, incluido FLORES-200 `devtest`, quedan excluidos del entrenamiento por construcción. Hiperparámetros documentados: 10 épocas, `lexical_dropout = 0.2`, `short_augment_frac = 0.15`. No se documenta RLHF ni DPO, dado que no es un modelo generativo.

## Capacidades

- Clasificación de idioma a nivel de documento y por líneas (`--lines`) o salida JSON (`--json`).
- Cobertura de 42 idiomas, con 21 lenguas cirílicas entre ellas, incluidas yakuto, tuvano, udmurto, komi-zyrian, mari de pradera, osetio y checheno.
- Detección sensible a la escritura: devuelve variantes como `kaz_Cyrl`/`kaz_Latn`, `uzn_Cyrl`/`uzn_Latn`, `srp_Cyrl`/`srp_Latn`, `azj_Latn`/`azj_Cyrl`, `tuk_Latn`/`tuk_Cyrl`.
- Salida con etiquetas NLLB (`res.nllb()`, p. ej. `rus_Cyrl`) y BCP 47 (`res.bcp47()`, p. ej. `ru-Cyrl`).
- Puntuación de confianza por detección y marca `is_uncertain` bajo el umbral `theta = 0.679`.
- Manejo explícito de entradas sin escritura soportada: `detect` devuelve `None`.
- Consumo mediante biblioteca Rust (`spellman_detector::Detector`) y CLI (`spellman --model hf:vpermilp/spellman detect`).
- No es un modelo generativo: no soporta tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Enrutado de idioma en pipelines de traducción: antes de invocar un modelo NLLB o similar, spellman etiqueta el idioma y la escritura por línea (`--lines`) con latencias de submicrosegundo por documento, lo que permite elegir el par de traducción correcto incluso en corpus mezclados.
- Moderación de contenido multilingüe: clasificación por idioma de comentarios y mensajes para aplicar políticas por región; la utilidad en lenguas cirílicas menores evita que el contenido en yakuto o tuvano caiga en un cubo genérico «ruso» y sea moderado con reglas incorrectas.
- Limpieza y deduplicación de corpus de entrenamiento: filtrado de conjuntos con mezcla de idiomas para separar docker de idiomas de escrituras latina y cirílica, con la confianza y `is_uncertain` como criterio de descarte para documentos ambiguos.
- Análisis de redes sociales: detección de idioma en publicaciones cortas (tuberas, foros, Telegram), con precisión reportada del 96,93 % en tuits rusos y del 97,19 % en Tatoeba de 20 caracteres o menos; el umbral de incertidumbre permite descartar mensajes demasiado cortos para decidir.
- Procesamiento de documentos digitalizados en Europa del Este y Asia Central: clasificación de expedientes, correos y formularios por idioma y escritura, útil en sistemas de archivo y búsqueda documental multilingüe.
- Integración en motores de búsqueda y sistemas de recomendación: asignación de idioma a nivel de documento para filtrar resultados, aplicar boosts por idioma del usuario o seleccionar analizadores y stopwords específicos.
- Análisis lingüístico y de patrimonio cultural: identificaciones de lenguas cirílicas minoritarias para proyectos de digitalización de corpus, con la salida en etiquetas NLLB y BCP 47 que encajan con las convenciones de bases de datos lingüísticas.

## Benchmarks y rendimiento

Precisión reportada por el autor (v17, 2026-12-24):

| Evaluación | Precisión |
|---|---|
| Mezcla de prueba retenida (974.743 filas, todos los registros) | 97,88 % |
| FLORES-200 `devtest` (19 cortes, 19.228 filas) | 99,90 % |
| Escalera palabra / par / triplete de FLORES-200 | 70,81 % / 88,19 % / 94,24 % |
| Tatoeba (37.051 filas, fuera de dominio) | 99,01 % |
| Tatoeba ≤20 caracteres (1.567 filas) | 97,19 % |
| Escalera palabra / par / triplete de Tatoeba | 70,49 % / 89,22 % / 95,17 % |
| Tuits rusos reales (2.606, etiquetas auditadas) | 96,93 % |
| Ruso real con etiquetas de oro COSMUS (2.713, no visto) | 99,45 % |
| Emisiones cortas reales (574, ≤19 caracteres) | 96,17 % (67,28 % en una sola palabra) |
| Ruso literario (2.000 frases, novela retenida) | 98,90 % |

Rendimiento medido en Apple M4 Max:

| Benchmark | Resultado |
|---|---|
| Tatoeba, un núcleo | 0,38 µs/documento |
| Tatoeba, todos los núcleos (14) | 0,04 µs/documento |
| Documento corto individual | ~331 ns/documento |
| Carga del modelo | ~1,9 ms |

No se proporcionan comparativas con otros detectores de idioma en la información disponible.

## Requisitos de hardware

- La inferencia no requiere GPU: la tabla completa ocupa 8,39 MB en int8 y la carga del modelo ronda 1,9 ms, por lo que cabe en caché L2/L3 de cualquier CPU moderno.
- Memoria necesaria: del orden de la decena de MB de RAM, sin necesidad de VRAM dedicada. Ejecutable en cualquier máquina, contenedor o entorno de funciones serverless con Rust.
- CPU objetivo observada: Apple M4 Max (0,38 µs/documento en un núcleo, 0,04 µs/documento con 14 núcleos). No se publican mediciones en x86-64 ni en ARM para servidores.
- Opciones de despliegue: biblioteca y CLI en Rust (`spellman` / `spellman-detector`), con descarga del artefacto desde el Hub mediante `--model hf:vpermilp/spellman`. No hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia, porque no es un modelo generativo y el featurizador vive en el runtime Rust.
- Latencia y throughput: ~331 ns por documento corto, 0,38 µs por documento en el conjunto Tatoeba en un solo núcleo; el rendimiento escala de forma casi lineal con los núcleos en la medición de 14 núcleos (0,04 µs/documento).

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| spellman v17 | Detector de idioma (tabla de n-gramas en int8) | 42 (21 cirílicos + 11 latinos + 10 enrutados) | No aplica | MIT | Hub de Hugging Face + runtime Rust | 97,88 % en mezcla interna; 99,90 % en FLORES-200; ~0,38 µs/doc |
| fastText lid.176 | Detector de idioma (n-gramas + softmax) | 176 | No aplica | MIT | Distribución oficial de fastText | No disponible en la información proporcionada |
| CLD3 (cld3) | Detector de idioma basado en red neuronal sobre n-gramas | ~100 | No aplica | Apache 2.0 | Biblioteca de Chromium | No disponible en la información proporcionada |
| langdetect (naive Bayes sobre n-gramas) | Detector de idioma estadístico | 55 | No aplica | Apache 2.0 | Python (Paquete PyPI) | No disponible en la información proporcionada |

No hay métricas compatibles de los modelos citados en la información disponible, por lo que la comparación cuantitativa de precisión no puede realizarse con rigor.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no admite tool calling, ni puedes usarse para tareas de razonamiento o código.
- El rendimiento cae drásticamente en entradas de una sola palabra: 70,49 % en la escalera de Tatoeba y 67,28 % en emisiones cortas reales, frente al 99,01 % del conjunto Tatoeba completo. Para texto muy corto hay que tratar la salida como distribuida, no como etiqueta absoluta.
- Los 10 idiomas enrutados por escritura (mandarín, japonés, hindi, árabe, armenio, georgiano, coreano, griego, hebreo, tailandés) no tienen columnas de modelo propias: la decisión se toma por la escritura detectada, no por discriminación estadística entre idiomas que comparten alfabeto.
- La confianza debe filtrarse con el umbral `theta = 0.679`; por debajo, `is_uncertain` marca la predicción, y el consumidor debería tratar el caso como indeterminado en lugar de forzar la etiqueta.
- El featurizador está implementado en el runtime Rust, por lo que no es trivial consumir los pesos desde otros ecosistemas (Python, Java) sin replicar la canonicalización de n-gramas y el esquema de hash `fmix32` sobre 2^18 cubetas.
- No se publican evaluaciones en x86-64 ni en GPU; las cifras de latencia son de Apple M4 Max y pueden diferir en otros procesadores.
- El autor reconoce haberse encontrado problemas de ruido de etiquetas en iteraciones previas (versión v16), con un conjunto de tuits mayoritariamente en ucraniano etiquetado como ruso que fue retirado; conviene validar calidad en el dominio propio antes de usar el modelo en producción.
- No se documentan sesgos específicos por idioma o registro, ni el impacto en variedades diatópicas dentro de cada código de idioma.
- Licencia MIT: el uso comercial está permitido, pero el entrenamiento se apoyó en fuentes con condiciones propias (FineWeb-2, Wikipedia, CLASSLA-web.sr 2.0, Telegram, foros) cuya tabla de licencias upstream se publica en el repositorio de datos; conviene revisarla si el uso comercial es crítico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vpermilp/spellman
- Repositorio de datos y receta de entrenamiento: https://huggingface.co/datasets/vpermilp/spellman
- Runtime y CLI en Rust: https://github.com/vpermilp/spellman
- Versión anterior (v16, 30 idiomas): etiqueta `v16` en el repositorio de GitHub
- Paper, blog o demo: no disponible en la información proporcionada
