# steadfastgaze/Qwen4-35B-A3B-Waffle-GGUF

## Resumen

Qwen4-35B-A3B-Waffle-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicadas por el usuario steadfastgaze bajo licencia Apache 2.0. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros nominales, de los que alrededor de 3.000 millones estan activos en cada inferencia segun la nomenclatura A3B, y cuenta con vision tower para entrada multimodal, cabeza MTP (multi-token prediction) para decodificacion especulativa y un contexto evaluado de hasta 34.816 tokens en las pruebas de cuantizacion.

El valor diferencial de esta publicacion no es el modelo en si, sino el proceso de cuantizacion: los archivos fueron generados con Waffle, un cuantizador experimental que calcula la sensibilidad de la distribucion de salida de cada tensor y reparte tipos de cuantizacion estandar de llama.cpp para alcanzar un tamano objetivo sin salirse del runtime canonico. Se ofrecen tres variantes, Q4_K_XL (24,7 GB), Q3_K_XL (19,4 GB) e IQ2_XXS (12,4 GB), todas con la cabeza MTP integrada y acompanadas de un mmproj-BF16.gguf de 0,90 GB para la torre de vision.

Es relevante ahora porque el autor publica metricas reproducibles de divergencia KL contra el modelo original en BF16 sobre 925.000 tokens, con comparaciones directas frente a las cuantizaciones Dynamic de Unsloth y frente a la variante i1-IQ2_S de mradermacher, lo que permite a desarrolladores evaluar el compromiso tamano-calidad de forma cuantitativa antes de desplegar. El repo ocupa 191,1 GB en total e incluye tres carpetas con particiones dobles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con cabeza MTP y torre de vision; arquitectura Qwen4 |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura del modelo indica 3B activos) |
| Longitud de contexto | hasta 34.816 tokens en las pruebas de cuantizacion (maximo nativo no confirmado) |
| Tipos de cuantizacion | Q4_K_XL, Q3_K_XL, IQ2_XXS; tablas n-gram en Q8_0; mmproj en BF16; cabeza MTP en Q4_K |
| Idiomas soportados | no disponible (la evaluacion incluye texto web en 24 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), particion doble por carpeta; mmproj-BF16.gguf separado para vision |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B (revision `c93e56b887`) es un transformer con capas de mezcla de expertos, cabeza de prediccion multi-token (MTP) y una torre de vision independiente. La cuantizacion conserva la cabeza MTP dentro del primer archivo GGUF en todos los builds, lo que permite activar decodificacion especulativa mediante `--spec-type draft-mtp`. En una prueba de doce prompts, el 59-60 % de los tokens redactados por el modelo borrador fueron aceptados, frente al 61 % del modelo BF16 original.

El proceso de cuantizacion emplea Waffle, un cuantizador experimental no publico que calcula la sensibilidad de la distribucion de salida a cada tensor, asigna tipos de cuantizacion estandar de llama.cpp para lograr un tamano determinado y aplica codificadores propios. Los tipos resultantes son todos estandar, de modo que los archivos se cargan con llama.cpp sin parches. La revision de finales de diciembre de 2026 regenero los tres archivos con mejoras del cuantizador y con respuestas generadas por el propio Qwen4-35B-A3B junto al texto de calibracion. Los datos sobre tokens de entrenamiento, composicion del dataset y si hubo RLHF o DPO no se detallan en la informacion disponible para el modelo base.

La segunda particion de cada carpeta contiene tablas n-gram a Q8_0 que ocupan 21,8 GB, pero no consumen VRAM: llama.cpp las mapea desde disco y lee solo las 16 filas cortas que necesita cada token. En GPU integrada conviene anadir `--load-mode mmap`, ya que en ese entorno llama.cpp no mapea archivos por defecto y cargaria las tablas en RAM.

## Capacidades

- Generacion de texto conversacional y modo razonamiento, con respuestas de razonamiento corto y largo evaluadas en las tablas de calidad.
- Entrada multimodal de imagenes mediante el archivo `mmproj-BF16.gguf` (0,90 GB) pasado con `--mmproj`; la torre de vision no esta integrada en los pesos principales.
- Decodificacion especulativa con la cabeza MTP integrada, activable con `--spec-type draft-mtp` en llama.cpp.
- Sesiones de agente de codigo multi-turno, evaluadas en contextos de hasta 34.816 tokens.
- Procesamiento de texto web en 24 idiomas segun el conjunto de evaluacion empleado; el modelo no declara una lista oficial de idiomas.
- Compatible con endpoints (tag `endpoints_compatible`) y con el pipeline de text-generation de llama.cpp.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU unica: la variante Q4_K_XL de 24,7 GB de pesos permite servir el modelo con llama.cpp en una GPU de 32-48 GB sin perder la cabeza MTP ni la torre de vision.
- Agente de codigo sobre repositorio: las sesiones multi-turno de agente con contextos de 34.816 tokens estan evaluadas especificamente, y la variante Q4_K_XL muestra una divergencia KL de 0,0111 frente al BF16 en ese escenario, lo que la hace adecuada para tareas de edicion de codigo asistida.
- Servidor de razonamiento interactivo con streaming: llama-server expone el modelo con la cabeza MTP activa, reduciendo la latencia de generacion en respuestas de razonamiento largo gracias al 59-60 % de aceptacion en la decodificacion especulativa.
- Entornos con memoria muy limitada: IQ2_XXS de 12,4 GB de pesos entra en GPUs consumer de 16-24 GB; el autor reporta una divergencia KL entre 0,064 y 0,226 segun el tipo de texto, frente a 0,010 en Q4_K_XL, por lo que es apta para uso exploratorio o de baja exigencia.
- Analisis de documentos con imagenes: pasando `mmproj-BF16.gguf` se habilita la lectura de figuras y capturas junto al texto, utile para revision de informes o extraccion de datos de imagenes en flujos locales.
- Evaluacion comparativa de cuantizaciones: los archivos sirven como referencia reproducible para quien quiera medir el impacto de la cuantizacion en un mismo modelo usando las tablas de KL publicadas como linea base.
- Uso en contenedores o nodos sin GPU dedicada con GPU integrada: con `--load-mode mmap` las tablas n-gram permanecen en disco y solo los pesos del primer archivo consumen memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. En su lugar el autor publica divergencia KL respecto al modelo original en BF16, medida en llama.cpp sobre texto fuera de la calibracion (cuanto menor, mejor):

| Texto | Tokens | Contexto (mediana / max) | BF16 repetido | Q8_0 (38 GB) | Q4_K_XL (24,7 GB) | Q3_K_XL (19,4 GB) | IQ2_XXS (12,4 GB) |
|---|---|---|---|---|---|---|---|
| Texto web, codigo y WikiText (63 secuencias) | 129.000 | 2.048 / 2.048 | 0,0098 | 0,0161 | 0,0201 | 0,0349 | 0,1217 |
| Respuestas de razonamiento corto (238) | 203.000 | 886 / 8.194 | 0,0066 | 0,0111 | 0,0128 | 0,0212 | 0,0695 |
| Respuestas de razonamiento largo (52) | 374.000 | 8.415 / 10.568 | 0,0054 | 0,0095 | 0,0105 | 0,0180 | 0,0637 |
| Sesiones de agente de codigo multi-turno (12) | 141.000 | 34.816 / 34.816 | 0,0061 | 0,0102 | 0,0111 | 0,0185 | 0,0717 |
| Texto web en 24 idiomas (38) | 78.000 | 2.048 / 2.048 | 0,0157 | 0,0255 | 0,0337 | 0,0603 | 0,2257 |

Comparacion frente a las cuantizaciones Dynamic de Unsloth (28 de diciembre de 2026) y al i1-IQ2_S de mradermacher, a tamano igual o menor; entre parentesis, cociente entre la KL de Waffle y la del rival:

| Texto | Tokens | Contexto (mediana / max) | UD-Q4_K_XL (25,1 GB) | UD-Q3_K_XL (19,4 GB) | UD-IQ2_XXS (12,4 GB) | i1-IQ2_S (12,4 GB) |
|---|---|---|---|---|---|---|
| Texto web, codigo y WikiText | 129.000 | 2.048 / 2.048 | 0,0225 (0,89 ± 0,01) | 0,0408 (0,86 ± 0,01) | 0,1747 (0,70 ± 0,01) | 0,3710 (0,33 ± 0,01) |
| Respuestas de razonamiento corto | 203.000 | 886 / 8.194 | 0,0151 (0,85 ± 0,01) | 0,0245 (0,87 ± 0,01) | 0,0951 (0,73 ± 0,01) | 0,2968 (0,23 ± 0,01) |
| Respuestas de razonamiento largo | 374.000 | 8.415 / 10.568 | 0,0127 (0,82 ± 0,01) | 0,0208 (0,87 ± 0,01) | 0,0795 (0,80 ± 0,01) | 0,2956 (0,22 ± 0,01) |
| Sesiones de agente de codigo multi-turno | 141.000 | 34.816 / 34.816 | 0,0129 (0,86 ± 0,01) | 0,0202 (0,91 ± 0,01) | 0,0800 (0,90 ± 0,01) | 0,3489 (0,21 ± 0,01) |

La actualizacion de finales de diciembre de 2026 reporta una KL entre un 8 y un 25 % inferior a la de los archivos previos en respuestas propias del modelo, entre un 9 y un 21 % inferior en sesiones de agente de codigo y entre un 1 y un 6 % inferior sobre texto reservado.

## Requisitos de hardware

- VRAM estimada para pesos en inferencia: entorno a 24,7 GB en Q4_K_XL, 19,4 GB en Q3_K_XL y 12,4 GB en IQ2_XXS. El archivo `mmproj-BF16.gguf` anade 0,90 GB si se usa vision.
- Las tablas n-gram de 21,8 GB no consumen VRAM en el flujo normal de mapeo de llama.cpp; el almacenamiento total por carpeta es de 46,5 GB, 41,1 GB y 34,2 GB respectivamente.
- GPUs recomendadas: variantes de 48-80 GB (A100 40 GB insuficiente en Q4_K_XL sin cuantizar mas, H100 80 GB, A6000 48 GB, RTX 6000 Ada 48 GB) para Q4_K_XL con contexto amplio, sumando la cache KV. Q3_K_XL cabe en GPUs de 24 GB (RTX 4090, RTX 3090) con margen para cache. IQ2_XXS cabe en GPUs consumer de 16-24 GB.
- Cabe en GPU consumer: si, Q3_K_XL en 24 GB e IQ2_XXS en 16-24 GB; Q4_K_XL en consumer solo con GPU modesta de contexto reducido o descarga parcial.
- Opciones de despliegue: llama.cpp (llama-server o llama-cli) en su build estandar; compatible con runners basados en GGUF y con endpoints. El mmproj exige soporte de `--mmproj` en el runtime.
- Latencia y throughput: no se publican cifras absolutas. Como proxy, la cabeza MTP da un 59-60 % de aceptacion en la decodificacion especulativa frente al 61 % del BF16, con impacto directo en el throughput.
- En GPU integrada es necesario pasar `--load-mode mmap` para evitar que las tablas n-gram se carguen en RAM.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Calidad medida (KL vs BF16, texto web) | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Waffle-GGUF (Q4_K_XL) | 56,38 millones de millones (metadatos Hub) | hasta 34.816 en evaluacion | 0,0201 | Apache 2.0 | GGUF, llama.cpp, repo 191,1 GB |
| Unsloth UD-Q4_K_XL | mismo modelo base | no disponible | 0,0225 | Apache 2.0 (heredada del base) | GGUF, Dynamic 3.5, 25,1 GB |
| Unsloth UD-IQ2_XXS | mismo modelo base | no disponible | 0,1747 | Apache 2.0 (heredada del base) | GGUF, 12,4 GB |
| mradermacher i1-IQ2_S | mismo modelo base | no disponible | 0,3710 | Apache 2.0 (heredada del base) | GGUF, 12,4 GB con cabezas a mayor precision |

La comparativa directa con otras familias de modelos (por ejemplo, Qwen3-MoE o Mistral de tamano equivalente) no esta disponible en la informacion proporcionada. En la comparacion publicada, las cuantizaciones Waffle quedan por debajo de la KL de Unsloth Dynamic 3.5 en todos los tramos de tamano y muy por debajo del i1-IQ2_S en el rango de 2 bits.

## Limitaciones y advertencias

- La divergencia KL mide distancia a la distribucion del modelo original; no equivale a calidad en tareas concretas, y no sustituye a un benchmark de tarea.
- La cuantizacion IQ2_XXS presenta una KL entre 6 y 15 veces mayor que Q4_K_XL segun el tipo de texto (hasta 0,2257 en texto multilingue), por lo que su uso en produccion es arriesgado.
- El cuantizador Waffle es experimental y no publico: la reproducibilidad exacta de los archivos no esta garantizada por el usuario.
- El modelo base puede presentar sesgos y alucinaciones habituales en modelos de lenguaje; la cuantizacion agravia estos efectos, especialmente en los formatos de 2 y 3 bits.
- El maximo de contexto soportado por el modelo base no esta declarado en la informacion; 34.816 tokens es el maximo usado en las evaluaciones, no un limite verificado.
- La lista oficial de idiomas no esta disponible; el soporte multilingue solo esta respaldado por el conjunto de evaluacion de 24 idiomas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen/Qwen4-35B-A3B antes de desplegar en produccion.
- La torre de vision no esta incluida en los archivos de pesos principales; sin cargar `mmproj-BF16.gguf` no hay capacidades multimodales.
- El repo ocupa 191,1 GB en disco; el espacio libre debe contemplar la particion completa de cada variante.
- El autor indica que la cifra de BF16 repetido actua como limite inferior de error por redondeo; ninguna cuantizacion puede acercarse mas a la distribucion original que esa referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/steadfastgaze/Qwen4-35B-A3B-Waffle-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia de calidad en la model card: seccion Quality del README del repositorio, con grafico comparativo de divergencia KL frente a Unsloth Dynamic 3.5 y mradermacher i1-IQ2_S
- Documentacion de llama.cpp (runtime requerido, no enlazada en la informacion disponible)
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a esta publicacion.
