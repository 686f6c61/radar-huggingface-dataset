# skywood/neospike-ko-gec

## Resumen

neospike-ko-gec es un corrector ortográfico y de espaciado para coreano desarrollado por el usuario skywood (titular del copyright: Daniel-Heo). No es un modelo generativo al uso: se trata de un pequeño modelo de lenguaje a nivel de byte (111 MB) que, dado un texto con errores, genera candidatos de corrección y elige el más probable según su puntuación de lenguaje, combinándolo con una tabla de patrones de error extraída de corpus. Funciona en local, sin conexión a internet ni servicios externos, sobre PC con o sin GPU.

El problema que resuelve es concreto: la corrección rápida de ortografía y espaciado en coreano dentro de pipelines de entrenamiento de datos (el autor lo diseñó para limpiar material coreano antes de entrenar otros modelos). Frente a alternativas mucho más grandes, como un modelo NLLB de 3.3B o un ET5 de 1.3 GB, este corrector consigue una precisión comparable con un modelo dos órdenes de magnitud menor y una tasa de falsos positivos muy inferior.

La relevancia actual está en su eficiencia: 111 MB, 16 ms por frase en lote (23 ms frase a frase) sobre una RTX 3080, y licencia Apache-2.0 que permite uso comercial. La información disponible no detalla la arquitectura interna más allá de que es un modelo de lenguaje a nivel de byte y que emplea la librería flash-linear-attention, lo que sugiere componentes de atención lineal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje a nivel de byte (byte-level); usa flash-linear-attention (detalles internos no disponibles) |
| Parámetros totales | no disponible (peso f16 de 111 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; el procesamiento trocea fragmentos de más de 512 bytes |
| Tipos de cuantización | f16 (archivo `neospike-ko-gec-f16.safetensors`); otras no disponibles |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (f16) |

## Arquitectura y entrenamiento

El modelo es un pequeño LM a nivel de byte que puntúa frases candidatas y selecciona la más natural. La corrección combina dos fuentes de candidatos: una tabla de patrones de error (`check_patterns.tsv`, con 5.555 patrones) extraída del corpus de corrección ortográfica del Instituto Nacional de la Lengua Coreana, y candidatos generados por sustitución de un solo jamo (letra) cuando el patrón no está en la tabla. Cada edición se acepta solo si la ganancia en bits del modelo supera una penalización asociada al tipo de edición (por ejemplo, +3,98 bit frente a −3,04 para un patrón, o +25,41 bit frente a −10,00 para un jamo). El proceso aplica una segunda pasada de corrección sobre el resultado cuando hay cambios.

El entrenamiento se realizó sobre corpus del Instituto Nacional de la Lengua Coreana («Modu-ui Malmunchi»): corpus escrito (3,11 GB), corpus escrito 2025 (3,57 GB) y corpus oral (1,06 GB). El autor indica que entrenar con FineWeb producía demasiadas faltas de ortografía y que el entrenamiento con corpus específico de corrección no dio buenos resultados, por lo que la tabla de patrones se extrajo de ese corpus de corrección. No se especifica el número de tokens ni si hubo RLHF o DPO. El corpus original no se distribuye con el modelo.

## Capacidades

- Corrección de espaciado en coreano: separar palabras unidas y unir palabras mal separadas.
- Corrección de erratas y faltas ortográficas frecuentes recogidas en la tabla de patrones (p. ej. 할께요→할게요).
- Corrección de errores de un solo jamo no presentes en la tabla (p. ej. 몆→몇, 취양→취향).
- Modo verboso (`-v`) que explica cada edición con su ganancia en bits y su penalización.
- Procesamiento por lotes de archivos completos (`--file`) con salida en UTF-8 BOM y preservación de saltos de línea.
- Protección de documentos: los términos que aparecen tres o más veces se tratan como nombres propios y no se modifican en sus caracteres (el espaciado sí puede corregirse).
- Ejecución en CPU (`--device cpu`) o GPU CUDA; no requiere conexión a red.
- No soporta tool calling, agentes, visión ni audio.

## Casos de uso

- Limpieza de corpus coreano antes de entrenar modelos: el autor lo diseñó para corregir la ortografía de material coreano en pipelines de entrenamiento; su velocidad (16 ms por frase en lote) permite procesar grandes volúmenes sin cuello de botella.
- Preprocesado de datasets para fine-tuning: aplicar el corrector a los textos de entrenamiento reduce el ruido ortográfico que, según el autor, aparece al usar fuentes web como FineWeb.
- Revisión de documentación técnica y de negocio: el modo `--file` procesa un documento entero conservando estructura y saltos de línea, adecuado para manuales o informes en coreano.
- Corrección en herramientas de escritura locales: al ejecutarse sin conexión y en 111 MB, puede integrarse en editores o procesadores de texto de escritorio que no pueden enviar datos a la nube.
- Normalización de textos de atención al cliente: corrige espaciado y erratas en mensajes de chat o correos antes de almacenarlos o analizarlos.
- Etiquetado y control de calidad de datos: la protección de términos repetidos y el informe de ediciones en modo verboso permiten auditar qué se ha cambiado y por qué en cada lote.
- Preparación de material editorial o periodístico: corrige erratas frecuentes y espaciado en textos de noticias y blogs con baja tasa de falsos positivos (0,4 %).

## Benchmarks y rendimiento

Resultados sobre el conjunto público `test_1000.json` (1.000 pares generados por IA, cinco dominios de 200 pares cada uno), medidos en una RTX 3080:

| Modelo | Tamaño | Aciertos | Falsos positivos | Tiempo por frase |
|---|---|---|---|---|
| neospike-ko-gec-f16 | 111 MB | 654/1.000 (65,4 %) | 4/1.000 (0,4 %) | 16 ms (23 ms frase a frase) |
| j5ng/et5-typos-corrector | 1,3 GB | 617/1.000 (61,7 %) | 168/1.000 (16,8 %) | 318 ms |
| sionic-ai/nllb-200-ko-gec-3.3B | 13,4 GB | 654/1.000 (65,4 %) | 70/1.000 (7,0 %) | 410 ms |

Desglose por tipo de error (aciertos / falsos positivos):

| Tipo | Ítems | neospike | et5 | nllb |
|---|---|---|---|---|
| Espaciado | 335 | 312 / 3 | 270 / 62 | 301 / 21 |
| Ortografía | 335 | 174 / 1 | 178 / 50 | 186 / 27 |
| Mixto | 330 | 168 / 0 | 169 / 56 | 167 / 22 |
| Total | 1.000 | 654 / 4 | 617 / 168 | 654 / 70 |

Throughput declarado por el autor: 3.060 bytes/s y 1.230 caracteres/s (915 sílabas hangul/s) sobre RTX 3080. El tiempo de carga inicial es de unos 11 segundos, excluido de las cifras por frase.

## Requisitos de hardware

- Inferencia en GPU: 111 MB de pesos en f16; cabe holgadamente en cualquier GPU con al menos 1 GB de VRAM libre.
- GPU recomendadas: NVIDIA con CUDA (medido en RTX 3080). Funciona en GPU de consumo de gama media y baja.
- CPU: soportado con `--device cpu`, más lento (sin cifras publicadas).
- Software: Python 3.12, torch 2.14.1+cu130, numpy 2.4.6, safetensors 0.8.0, flash-linear-attention 0.6.0 y triton-windows 3.9.0 en Windows. En CPU solo se requieren torch, numpy y safetensors.
- Despliegue: no se documenta integración con vLLM, llama.cpp, Ollama ni TGI; se ejecuta mediante el script `check.py` incluido en el repositorio.
- Latencia: 16 ms por frase en lote y 23 ms frase a frase en RTX 3080.

## Comparativa con modelos similares

| Modelo | Tamaño | Aciertos (test_1000) | Falsos positivos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neospike-ko-gec | 111 MB | 65,4 % | 0,4 % | Apache-2.0 | Hugging Face |
| j5ng/et5-typos-corrector | 1,3 GB | 61,7 % | 16,8 % | no disponible | Hugging Face |
| sionic-ai/nllb-200-ko-gec-3.3B | 13,4 GB | 65,4 % | 7,0 % | no disponible | Hugging Face |

El corrector de skywood iguala en aciertos al modelo NLLB de 3.3B con una tasa de falsos positivos 17 veces menor y un tamaño 120 veces inferior. Frente al ET5, mejora tanto la precisión como, sobre todo, la tasa de falsos positivos.

## Limitaciones y advertencias

- No corrige partículas gramaticales (을↔를, 에↔의): la regla se excluyó deliberadamente.
- No corrige errores de caracteres que no estén en la tabla de patrones y que no se resuelvan cambiando un solo jamo.
- No modifica puntuación.
- Puede "corregir" neologismos, escritura afectiva (좋긔, 갓겜, 쵝오) o nombres propios no presentes en el diccionario.
- En la prueba de adecuación al estándar, las variantes dialectales o de chat que no son errores se cuentan como fallo, por lo que la puntuación real de utilidad puede diferir de la publicada.
- Solo cubre coreano; no hay soporte multilingüe.
- Los términos repetidos tres o más veces se protegen de cambios de caracteres, lo que puede dejar errores reales sin corregir en ese caso.
- El corpus de entrenamiento no se distribuye; la reproducibilidad del entrenamiento no está garantizada.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de copyright (`NOTICE`, Daniel-Heo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skywood/neospike-ko-gec
- Corpus del Instituto Nacional de la Lengua Coreana («Modu-ui Malmunchi»): https://corpus.korean.go.kr
- Modelo comparativo j5ng/et5-typos-corrector: https://huggingface.co/j5ng/et5-typos-corrector
- Modelo comparativo sionic-ai/nllb-200-ko-gec-3.3B: https://huggingface.co/sionic-ai/nllb-200-ko-gec-3.3B
- PyTorch (instalación de torch con CUDA): https://pytorch.org
