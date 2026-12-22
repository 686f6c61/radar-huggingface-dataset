# snxtyle/chitrapathak-scr-v12-multiscale

## Resumen

Chitrapathak SCR V12 (multi-scale) es un adaptador LoRA de PEFT sobre el modelo multimodal de vision y lenguaje `krutrim-ai-labs/Chitrapathak-2`, desarrollado por el usuario `snxtyle`. Su proposito es convertir imagenes de pagina completa de documentos gubernamentales indicos en HTML estructurado, preservando tablas con atributos `rowspan`, `colspan` y tablas anidadas, en lugar de aplanar el contenido a texto plano.

El adaptador se entrenó con resolucion multi-escala (lado largo muestreado entre 1150 y 1792 pixeles) para corregir un defecto de geometria del entrenamiento original: a diferentes escalas de inferencia, una columna estrecha podia interpretarse como prosa vertical y extraerse fuera de la tabla. Con 713 pasos de entrenamiento y unos 240 MB en disco, cubre marathi, gujarati, bengali e ingles.

El propio autor lo etiqueta como candidato de investigacion, no como adaptador de produccion recomendado. Su hermano `snxtyle/chitrapathak-scr-v5-pageframe` sigue siendo el despliegue por defecto, y la evaluacion comparativa presentada muestra mejoras claras en colocacion de celdas en marathi e ingles, pero sin diferencias estadisticamente significativas en la puntuacion compuesta DRS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo multimodal imagen-texto (base: `krutrim-ai-labs/Chitrapathak-2`) |
| Parametros totales | No disponible para el modelo base; adaptador de ~240 MB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Marathi (mr), gujarati (gu), bengali (bn), ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (PEFT/LoRA, `peft_type=LORA`, `r=32`, `alpha=64`, `task_type=CAUSAL_LM`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 sobre el modelo base multimodal Chitrapathak-2, con tarea `CAUSAL_LM` y pipeline `image-text-to-text`. Se entrenó durante 713 pasos (1425 exposiciones con padding) con resolucion multi-escala: el lado largo de la imagen se muestreo entre 1150 y 1792 pixeles. La motivacion tecnica es que el pipeline original `_fit_side` solo reduce la escala, de modo que un modelo entrenado a lado largo 1280 interpreta una columna estrecha como estructura tabular, mientras que a 2048 la ve a escala casi nativa y la trata como prosa vertical, extrayendola de la tabla. V12 se entrenó sobre ambas geometrias en una sola ejecucion para que un unico adaptador sobreviva a cualquiera de las escalas de inferencia.

La salida del modelo es HTML que contiene prosa y tablas. La inferencia se valido con lado largo 1792 y temperatura 0. El entrenamiento se realizó sobre documentos gubernamentales indicos escaneados a pagina completa (notificaciones, registros de tierras, esquemas, tablas presupuestarias, escrituras de venta). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre documentos escaneados a pagina completa.
- Comprension de documentos con salida en HTML estructurado, incluyendo prosa y tablas.
- Extraccion de tablas con atributos `rowspan` y `colspan`.
- Manejo de tablas anidadas (parcial; no resuelto de forma fiable segun el autor).
- Soporte multilingue en marathi, gujarati, bengali e ingles.
- Modo conversacional (`conversational` en los tags del repositorio).
- Capacidad multimodal imagen-texto (`image-text-to-text`).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Digitalizacion de notificaciones gubernamentales indicas: el adaptador convierte escaneos de pagina completa en HTML con tablas preservadas, adecuado para archivos administrativos donde se necesita reconstruir la estructura original y no solo el texto.
- Extraccion de registros de tierras: documentos con columnas y filas densas donde la colocacion correcta de celdas es critica; el adaptador muestra su mayor ganancia en marathi, con desplazamiento de celdas reducido de 0,246 a 0,078.
- Procesamiento de tablas presupuestarias: la salida HTML con `rowspan` y `colspan` permite reconstruir tablas complejas para su posterior carga en bases de datos o hojas de calculo.
- Extraccion de datos de escrituras de venta: documentos legales con prosa y tablas mixtas donde se requiere separar ambos tipos de contenido en la salida estructurada.
- Pipelines de document understanding en ingles: el adaptador obtiene 0,797 de celdas exactas en ingles frente a 0,587 de v5, lo que lo hace preferible para documentos en ese idioma.
- Investigacion y evaluacion de adaptadores LoRA multimodales: el repositorio incluye un protocolo de evaluacion reproducible (CERT100) util para comparar variantes de adaptadores sobre documentos identicos.
- Servido como LoRA dinamico en SGLang: el autor documenta el despliegue con `--lora-paths` y seleccion del adaptador por peticion mediante `model="base:scr-v12-multiscale"`, lo que permite servir varias variantes sobre un mismo modelo base.

## Benchmarks y rendimiento

Evaluacion sobre un benchmark congelado de 100 paginas (`CERT100`), de las cuales 81 documentos son elegibles para reconstruccion en los cuatro idiomas (mr 16, gu 29, bn 29, en 7). Los resultados son comparaciones relativas entre adaptadores sobre documentos identicos, no precision absoluta: solo 1 de las 100 referencias ha sido verificada por un humano.

Resultado a nivel de celda (proporcion de celdas de referencia, primera tabla por documento):

| Idioma | Modelo | exact | displaced | hallucinated | missing |
|---|---|---|---|---|---|
| Marathi | v5 | 0.592 | 0.246 | 0.016 | 0.117 |
| Marathi | v12 | 0.696 | 0.078 | 0.016 | 0.172 |
| Gujarati | v5 | 0.592 | 0.172 | 0.087 | 0.135 |
| Gujarati | v12 | 0.612 | 0.178 | 0.083 | 0.111 |
| Bengali | v5 | 0.698 | 0.092 | 0.063 | 0.130 |
| Bengali | v12 | 0.687 | 0.097 | 0.065 | 0.132 |
| English | v5 | 0.587 | 0.254 | 0.014 | 0.109 |
| English | v12 | 0.797 | 0.101 | 0.014 | 0.065 |

GriTS oficial (por documento, algoritmo de `microsoft/table-transformer`):

| Idioma | GriTS-Top v5 → v12 | GriTS-Con v5 → v12 |
|---|---|---|
| Marathi | 0.810 → 0.793 | 0.701 → 0.708 |
| Gujarati | 0.868 → 0.866 | 0.782 → 0.799 |
| Bengali | 0.886 → 0.904 | 0.817 → 0.818 |
| English | 0.923 → 0.931 | 0.895 → 0.877 |

Significancia estadistica (bootstrap pareado a nivel de documento, 4000 remuestreos). De 96 pruebas metrica por idioma, solo dos sobreviven a la correccion por comparaciones multiples y se contradicen: Gujarati WER (0.208 → 0.188) favorece a v12 y la fuga entre celdas en marathi (0.042 → 0.102) favorece a v5.

Puntuacion compuesta DRS:

| Idioma | n | base | v5 | v12 | Δ v12−v5 | IC 95% |
|---|---|---|---|---|---|---|
| Marathi | 16 | 4.80 | 65.85 | 68.41 | +2.56 | [−2.50, +8.00] |
| Gujarati | 29 | 2.49 | 68.01 | 68.41 | +0.40 | [−1.52, +2.27] |
| Bengali | 29 | 4.96 | 73.07 | 72.12 | −0.95 | [−4.40, +2.05] |
| English | 7 | 9.20 | 79.70 | 80.34 | +0.65 | [−6.25, +9.77] |

Ningun intervalo de confianza excluye cero, por lo que ningun idioma muestra una diferencia compuesta soportada estadisticamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador ocupa ~240 MB en disco, pero el modelo base multimodal debe cargarse completo; no se especifica el tamano del base.
- GPU recomendadas: no disponible. La inferencia se valido a lado largo 1792, lo que implica resolucion de imagen alta y requisitos de memoria superiores a los de un modelo solo de texto.
- Cabe en GPU de consumo: no disponible; sin datos del modelo base no puede determinarse.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `PeftModel`, y SGLang como LoRA dinamico (`--lora-paths scr-v12-multiscale=<path>`, peticion con `model="base:scr-v12-multiscale"`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| snxtyle/chitrapathak-scr-v12-multiscale | LoRA sobre Chitrapathak-2 | ~240 MB (adaptador) | No disponible | other | Hugging Face (13 descargas) |
| snxtyle/chitrapathak-scr-v5-pageframe | LoRA sobre Chitrapathak-2 | No disponible | No disponible | No disponible | Hugging Face; adaptador de produccion recomendado |
| krutrim-ai-labs/Chitrapathak-2 | Modelo base multimodal | No disponible | No disponible | No disponible | Hugging Face |

Segun la evaluacion del autor, v12 es preferible a v5 en documentos marathi con muchas tablas, documentos en ingles, topologia de rejilla en bengali y OCR en gujarati. v5 es preferible para menor fuga de texto en marathi, para bengali en conjunto y como opcion por defecto en produccion. Ninguno de los dos resuelve las tablas anidadas.

## Limitaciones y advertencias

- No es un adaptador de produccion recomendado: el autor indica explicitamente que v5 es el despliegue actual.
- Las referencias del benchmark no estan verificadas de forma independiente: 81 de 100 son HTML sintetico consistente con el render, no transcripciones humanas. Las cifras deben interpretarse como comparaciones entre adaptadores y no como precision absoluta.
- Las tablas anidadas no estan resueltas: 15 de 81 referencias contienen anidamiento y ninguno de los dos adaptadores lo reconstruye de forma fiable.
- Fuera de alcance: escritura manual, fotografias en angulo, sellos y firmas. El protocolo de evaluacion trata sellos, firmas y marcas de agua del escaner como contenido a omitir, no a transcribir.
- La salida cruda puede entrar en bucles de repeticion en maquetaciones adversarias; si se adopta v12, el autor recomienda aplicar post-procesado de repeticion y reparacion de columnas.
- En marathi, la mejora en colocacion de celdas se compensa parcialmente con mas celdas ausentes (0.117 → 0.172), de modo que la ganancia de extremo a extremo es menor que la ganancia de colocacion.
- La fuga entre celdas en marathi empeora con v12 (0.042 → 0.102), diferencia estadisticamente significativa a favor de v5.
- Sin diferencias compuestas estadisticamente soportadas en ningun idioma segun el bootstrap pareado.
- Licencia "other": deben revisarse los terminos del modelo base `krutrim-ai-labs/Chitrapathak-2` antes de cualquier uso comercial.
- El repositorio tiene 13 descargas y 0 likes; no hay evidencia de adopcion externa.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/snxtyle/chitrapathak-scr-v12-multiscale
- Modelo base: https://huggingface.co/krutrim-ai-labs/Chitrapathak-2
