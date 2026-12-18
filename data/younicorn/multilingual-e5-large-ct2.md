# Younicorn/multilingual-e5-large-CT2

## Resumen

multilingual-e5-large-CT2 es una conversión a CTranslate2 del modelo de embeddings intfloat/multilingual-e5-large, publicada por el usuario Younicorn. No es un modelo generativo, sino un encoder XLM-RoBERTa orientado a feature-extraction y similitud semántica entre frases, con soporte para más de 90 idiomas según la lista de etiquetas de la model card. Su propósito es servir de base para búsqueda semántica, recuperación de información (RAG) y clustering multilingüe en entornos de producción con requisitos de latencia y memoria ajustados.

La conversión ofrece dos carpetas con precisión fija: `float16/` (1.147 MB) e `int8_float16/` (591 MB), lo que permite elegir entre máxima fidelidad y menor huella de memoria sin cambiar de modelo base. El repositorio ocupa 1,7 GB y la licencia es MIT, lo que facilita su integración comercial.

Su relevancia actual radica en que CTranslate2 es un runtime optimizado para inferencia en CPU y GPU con cuantización INT8, y esta conversión permite desplegar un encoder multilingüe de calidad MTEB en hardware modesto (por ejemplo, una RTX 4070 Ti de 12 GB) con throughput medido de más de 2.000 consultas por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | no disponible (modelo base multilingual-e5-large; cifra exacta no indicada en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPU) |
| Idiomas soportados | más de 90 idiomas (af, am, ar, as, az, be, bg, bn, br, bs, ca, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fr, fy, ga, gd, gl, gu, ha, he, hi, hr, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lo, lt, lv, mg, mk, ml, mn, mr, ms, my, ne, nl, no, om, or, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, th, tl, tr, ug, uk, ur, uz, vi, xh, yi, zh) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo base intfloat/multilingual-e5-large es un encoder XLM-RoBERTa entrenado con objetivos de similitud de frases (Sentence Transformers) y evaluado en MTEB. Esta publicación no reentrena el modelo: es una conversión de formato a CTranslate2 que preserva los pesos y ofrece dos variantes de precisión almacenadas, con selección de tipo de cómputo en tiempo de carga.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste con datos sintéticos o RLHF (en un encoder de embeddings no aplica RLHF en sentido estricto). La innovación técnica de esta publicación es exclusivamente de despliegue: la cuantización INT8 con CTranslate2 reduce el tamaño a la mitad (591 MB frente a 1.147 MB) y el consumo de memoria del proceso a 857 MB frente a 1.369 MB, con una pérdida mínima de calidad medida en tareas de retrieval.

## Capacidades

- Generación de embeddings de frases multilingües para similitud semántica y recuperación.
- Feature-extraction a nivel de frase y documento, compatible con el pipeline `feature-extraction` de Hugging Face.
- Búsqueda semántica y retrieval cross-lingual en más de 90 idiomas.
- Clustering y deduplicación de textos por similitud vectorial.
- Evaluación MTEB (etiqueta `mteb` en la model card).
- Ejecución en CPU y GPU mediante CTranslate2 con selección de tipo de cómputo al cargar.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Búsqueda semántica multilingüe en producción: indexar documentos en distintos idiomas y recuperar por similitud vectorial; la variante `int8_float16/` reduce memoria a 857 MB por proceso con una caída de nDCG10 inferior al 0,2 % en los benchmarks medidos.
- RAG (retrieval-augmented generation): usar el modelo como retriever de chunks antes de pasar el contexto a un LLM generativo; su throughput de más de 2.000 consultas/s en GPU permite servir consultas concurrentes sin cuello de botella.
- Deduplicación de corpus: calcular embeddings de grandes volúmenes de texto y agrupar por similitud para eliminar duplicados o casi duplicados en pipelines de curación de datos.
- Clasificación zero-shot por prototipos: comparar la embedding de un texto con embeddings de etiquetas descriptivas para clasificar sin entrenamiento supervisado.
- Moderación y agrupación de tickets de soporte: agrupar incidencias por similitud semántica en un sistema de atención al cliente multilingüe.
- Sistemas de recomendación basados en contenido: representar ítems y consultas de usuario como vectores para recuperación por similitud en catálogos multilingües.
- Detección de paráfrasis y similitud entre frases: comparar pares de frases para tareas de evaluación o control de calidad de traducciones.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA:

| Carpeta | Tamano | Calidad | Velocidad | Memoria del proceso |
|---|---|---|---|---|
| `float16/` | 1.147 MB | retrieval bitext-fr-en: nDCG10 99,88 %; retrieval squad-en: nDCG10 92,03 % | 2.250,3 queries/s (GPU) | 1.369 MB |
| `int8_float16/` | 591 MB | retrieval bitext-fr-en: nDCG10 99,67 %; retrieval squad-en: nDCG10 91,87 % | 2.161,2 queries/s (GPU) | 857 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo no es generativo y esas métricas no aplican.

## Requisitos de hardware

- VRAM estimada: 857 MB de memoria de proceso con `int8_float16/` y 1.369 MB con `float16/` en carga ligera (un batch mayor incrementa el consumo).
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB de VRAM libre; el autor midió en una RTX 4070 Ti de 12 GB.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con CUDA (por ejemplo, GTX 1060 en adelante) y también en CPU.
- Opciones de despliegue: CTranslate2 (runtime nativo), con soporte de CPU y GPU; el modelo base también puede ejecutarse con Sentence Transformers o Transformers, aunque esta publicación está empaquetada para CTranslate2.
- Latencia y throughput: 2.250,3 queries/s en GPU con `float16/` y 2.161,2 queries/s con `int8_float16/` (medido en RTX 4070 Ti, carga ligera).
- Nota sobre tipos de cómputo: `float16/` admite carga como float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (este último para CPU Intel); `int8_float16/` solo admite los tipos int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de retrieval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multilingual-e5-large-CT2 (esta ficha) | no disponible | no disponible | nDCG10 99,88 % (bitext-fr-en) / 92,03 % (squad-en) en float16 | MIT | Hugging Face, formato CTranslate2 |
| intfloat/multilingual-e5-large (base) | no disponible | no disponible | referencia del modelo base; esta conversión reporta nDCG10 99,88 % / 92,03 % | MIT | Hugging Face, formato Transformers/Sentence Transformers |
| multilingual-e5-base | no disponible | no disponible | no disponible en la informacion proporcionada | MIT | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta instrucciones, tool calling ni razonamiento; solo genera embeddings.
- La longitud máxima de contexto no está indicada en la información disponible; conviene consultar la model card del modelo base intfloat/multilingual-e5-large antes de procesar documentos largos.
- La cuantización INT8 introduce una ligera pérdida de calidad (nDCG10 de 99,67 % frente a 99,88 % en bitext-fr-en), aceptable en la mayoría de casos pero a tener en cuenta en tareas sensibles.
- Los benchmarks reportados son mediciones del autor en un único hardware y con cargas ligeras; el throughput real variará con el batch, la longitud de las entradas y la GPU.
- Sesgos conocidos: no se documentan en la información proporcionada; al heredar los pesos de multilingual-e5-large, arrastra los sesgos del modelo base.
- Riesgo de alucinación: no aplica en sentido generativo, pero la similitud semántica puede producir falsos positivos en retrieval; se recomienda validar umbrales en el dominio de uso.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas, siempre que se conserve el aviso de copyright.
- El repositorio tiene muy pocas descargas (58) y ningún like; es una conversión de terceros no oficial, por lo que conviene verificar la reproducibilidad de los pesos frente al modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/multilingual-e5-large-CT2
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- CTranslate2 (runtime): https://github.com/OpenNMT/CTranslate2
- MTEB (benchmark de embeddings): https://huggingface.co/spaces/mteb/leaderboard
