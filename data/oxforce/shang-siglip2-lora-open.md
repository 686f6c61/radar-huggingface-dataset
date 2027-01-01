# Oxforce/shang-siglip2-lora-open

## Resumen

Shang-siglip2-lora-open es un adaptador LoRA de recuperación visual para glifos de escritura oracular de la dinastía Shang (甲骨文), desarrollado por Oxforce (proyecto HANING). Se construye sobre el codificador visual de google/siglip2-base-patch16-224 y ha sido entrenado con imágenes de sub-caracteres estándar del conjunto de datos público KLOBIP/OBIMD. El problema que resuelve es la búsqueda de formas visualmente similares entre grafías oraculares, una tarea de paleografía en la que la comparación manual de variantes es costosa y donde la escasez de imágenes por código es habitual.

El adaptador almacena únicamente los cambios de pesos (4,5 MiB) del último bloque visual de SigLIP 2: LoRA de rango 16 en los bloques de atención 6 a 11 más una cabeza de proyección residual de 768 × 768. No incluye los pesos del modelo base ni datos de evolución posterior de los caracteres. Su relevancia estriba en que mejora la recuperación Top-1 en el escenario de una sola imagen entre un 14,0 y un 15,8 puntos porcentuales frente al base congelado, lo que lo hace útil para una tarea concreta y poco cubierta por modelos generales.

El modelo no es generativo: produce un vector de 3.072 dimensiones (`grid2x2`) que se compara por similitud coseno contra una galería de glifos candidatos. La card insiste en que la semejanza visual solo ofrece pistas de recuperación y no permite establecer una lectura de forma automática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 base con adaptador LoRA (r=16, alpha=32) sobre el codificador visual; extracción de características por cuadrantes 2x2 |
| Parametros totales | No disponible (solo se publica el adaptador: 4,5 MiB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; no aplica ventana de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (la card no declara idiomas; el dominio es paleografía) |
| Licencia | CC BY 4.0 |
| Formato de pesos | No disponible en la información proporcionada (se mencionan `best.pt` y carga de LoRA) |

## Arquitectura y entrenamiento

El modelo mantiene congelado el codificador visual de google/siglip2-base-patch16-224 y ajusta únicamente las proyecciones q_proj, k_proj, v_proj y out_proj de los seis últimos bloques de atención (índices 6 a 11) mediante LoRA con rango 16, alpha 32 y dropout 0,05. Tras el pooling se aplica una cabeza residual compartida de 768 × 768 sin sesgo. La extracción final divide la rejilla de 14 × 14 parches en cuatro cuadrantes (superior izquierda, superior derecha, inferior izquierda, inferior derecha), promedia cada uno, aplica la proyección y concatena en ese orden para obtener un vector de 3.072 dimensiones que, tras normalización L2, permite calcular similitud coseno mediante producto escalar.

El entrenamiento utiliza la versión `4820d2f1` del subconjunto público `tier1_open` de KLOBIP/OBIMD (licencia CC BY 4.0): 6.138 imágenes de entrenamiento en 469 clases y 688 imágenes de validación interna en 51 clases no vistas, para un total de 6.826 imágenes y 520 clases. Se usa pérdida contrastiva supervisada con lotes de 32 clases × 4 imágenes, semilla `20261231` y AdamW (tasa 0,0002 durante dos épocas y 0,00008 después). La validación alcanzó 56/57 consultas en Top-10 en la época 2, por lo que se aplicó parada temprana y se conservó el checkpoint de la época 2. Solo se ha entrenado con una única semilla y no se auditó el corpus de preentrenamiento original del modelo base.

## Capacidades

- Recuperación visual de glifos de escritura oracular de la dinastía Shang: dado un glifo normalizado, devuelve los candidatos más próximos por similitud coseno.
- Representación por vector de 3.072 dimensiones (`grid2x2`), apta para búsqueda por vecinos más cercanos (dot product / cosine).
- Evaluación en escenarios de una sola imagen por consulta, donde otros modelos tienden a degradarse.
- Funcionamiento en modo multiespecimen por clase: agrega las características de varias imágenes de una misma clase para mejorar el ranking.
- Compatibilidad con técnicas de reordenación posteriores como CSLS (escalado local de similitud entre dominios, k=10).
- No incorpora generación de texto, tool calling, agentes, capacidades multilingües declaradas ni visión generalista.

## Casos de uso

- Búsqueda de variantes glíficas para investigadores de paleografía: el adaptador recibe una imagen de glifo Shang normalizada y ordena la galería de OBIMD por similitud, reduciendo la revisión manual a una lista corta por inspección.
- Cribado de solicitudes pendientes de revisión: la card estima que 6.209 de 9.408 códigos pendientes (66,0 %) cuentan con una sola imagen; el modelo está afinado precisamente para ese régimen escaso de una imagen por consulta, donde la ganancia frente al base congelado es mayor (49,2 % frente a 35,2 % con CSLS).
- Estudio de grafías raras o únicas: al funcionar con una sola imagen por consulta, permite encontrar vecinos aunque no exista un conjunto heterogéneo de especies del mismo carácter.
- Agrupación y sugerencia de enlaces entre fuentes para revisión experta: la card reporta una precisión por pares del 89,5 % y un F1 B³ de 0,876 en 631 nodos con el umbral High, lo que lo hace usable como generador de propuestas que un especialista verifica uno a uno.
- Construcción de un índice visual local sobre catálogos propios normalizados: el vector de 3.072 dimensiones se puede indexar con cualquier librería de ANN (por ejemplo FAISS o hnswlib) para desplegar un buscador interno de glifos.
- Herramientas docentes o demos de exploración: la estructura de embedding permite construir interfaces de comparación lado a lado de glifos candidatos para divulgación de escrita oracular.
- Integración como componente en pipelines de investigación paleográfica: dado que el adaptador es un LoRA ligero de 4,5 MiB, se puede cargar sobre siglip2-base en entornos de investigación sin redistribuir los pesos del modelo base.

## Benchmarks y rendimiento

Resultados reportados en la card. Evaluación de recuperación Top-1 en el conjunto de prueba HUST-OBC (271 clases etiquetadas no vistas por ambos entrenamientos; 187 clases con objetivo en la galería de OBIMD):

| Condición | Adaptador abierto (`tier1_open`) | Base congelado |
|---|---|---|
| Consulta multiespecimen, coseno | 157/187 | 114/187 |
| Consulta multiespecimen, CSLS (k=10) | 166/187 | 156/187 |
| Consulta de una sola imagen, CSLS (k=10) | 49,2 % | 35,2 % |

Ganancia en una sola imagen: +14,0 puntos porcentuales (IC 95 % por bootstrap por clase emparejado: [12,3; 15,8]).

Clustering entre fuentes (631 nodos, umbral High, características sin centrado por fuente): precisión por pares 89,5 %, recall por pares 66,9 %, F1 B³ 0,876; 15 de 61 controles negativos fueron fusionados.

Dev-80 (80 caracteres no vistos en el ajuste; 38 con coincidencia en la galería Shang, 42 sin variante):

| Codificador | Top-1 | Top-5 | Top-10 | Top-20 | Top-50 | MRR@50 | Full MRR |
|---|---|---|---|---|---|---|---|
| Base congelado | 10 (26,3 %) | 18 (47,4 %) | 21 (55,3 %) | 25 (65,8 %) | 27 (71,1 %) | 0,36310 | 0,36572 |
| Base + adaptador | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Validación interna del proceso de ajuste: Top-10 en 56 de 57 consultas en la época 2.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el adaptador pesa 4,5 MiB y se suma a los requisitos del base google/siglip2-base-patch16-224 (no publicados aquí).
- GPU recomendadas: no disponibles. Al ser un modelo de visión de tipo ViT-Base (patch 16, 224 × 224, 14 × 14 parches), es habitual que quepa en GPUs de consumo, pero la card no lo confirma.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: no se documentan; la card enlaza un Space de Hugging Face para prueba en línea y un repositorio de código, pero no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Shang-siglip2-lora-open | LoRA sobre SigLIP 2 ViT-Base | No disponible (adaptador 4,5 MiB) | No aplica | Top-1 49,2 % (una imagen, CSLS, HUST-OBC); +14,0 pp sobre base | CC BY 4.0 | Hugging Face + Space |
| SigLIP 2 (base congelado) | Codificador visual | No disponible | No aplica | Top-1 35,2 % (una imagen, CSLS, HUST-OBC) | No disponible | google/siglip2-base-patch16-224 |
| no disponible | — | — | — | — | — | — |

No se han identificado otros adaptadores de recuperación paleográfica de escritura oracular sujetos a comparación en la información disponible.

## Limitaciones y advertencias

- La semejanza visual no establece una lectura: la card advierte editorialmente que no se use para fusionar fichas de caracteres sin verificación por contexto de inscripción, procedencia y criterio experto.
- No se publica la comparativa completa de la Dev-80 del adaptador; solo el base congelado.
- Los resultados con CSLS son análisis post hoc en tiempo de recuperación, no un comportamiento por defecto del modelo.
- El intervalo de confianza corresponde a un único entrenamiento (una sola semilla); no incluye variación entre ejecuciones.
- En la evaluación de clustering, 15 de 61 controles negativos se fusionaron incorrectamente: los enlaces propuestos deben revisarse individualmente.
- El rango de dominio se limita a la `tier1_open` del dataset OBIMD; no se distribuyen pesos `tier2_research`, imágenes restringidas, características ni identificadores de imagen.
- Las pruebas con HUST-OBC son solo de investigación local; las tasas de éxito no se extrapolan más allá de las clases etiquetadas evaluadas.
- Idioma y sesgos: la card no declara sesgos ni idiomas soportados; el material fuente es escritura oracular Shang y la descripción está en chino e inglés.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero el uso en producción debe respetar la atribución y no redistribuir los pesos base bajo la misma licencia sin verificar la del modelo base.
- No se ha auditado el corpus de preentrenamiento del SigLIP 2 base; "no visto" en la card solo se refiere a esta adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Oxforce/shang-siglip2-lora-open
- Space de demostración: https://huggingface.co/spaces/Oxforce/shang-glyph-neighbors
- Archivo público / 公益站: https://oracle.haning.me/
- Repositorio de código y líneas base: https://github.com/Oxforce/haning-oracle-mcp
- Dataset KLOBIP/OBIMD: https://huggingface.co/datasets/KLOBIP/OBIMD (revisión `4820d2f11a8f45f3347591fdcd5f6466706b0dce`)
- Modelo base: google/siglip2-base-patch16-224 (Hugging Face)
- Referencias arXiv mencionadas en las etiquetas: arxiv:2407.03900 y arxiv:2502.14786
