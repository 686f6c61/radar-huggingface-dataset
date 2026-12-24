# wgradkowski/film-dust

## Resumen

`film-dust` es un modelo de segmentación de imagen en formato ONNX desarrollado por el usuario de Hugging Face `wgradkowski`, diseñado para detectar polvo, pelusa y rayas en escaneos de negativos de película tanto monocromos como en color. Lo relevante es que realiza la detección a partir de las muestras lineales visibles, sin necesidad de un plano infrarrojo: algo que el film blanco y negro de plata tradicional no puede ofrecer y que los escaneos en color sin ICE no tienen.

Técnicamente es una U-Net pequeña que procesa la imagen por teselas mediante ONNX Runtime, aplicando después un filtro de contraste que conserva únicamente las detecciones que destacan respecto al grano de la película. El paquete de modelo recomendado (`r35-balanced-v8`) reduce las falsas alarmas en negativos en color y conserva el decodificador monocromo de la versión anterior.

Junto al modelo, el proyecto distribuye una herramienta de línea de comandos escrita en Rust que lee TIFF y DNG de SilverFast de forma nativa, sin dependencias de Python, y que produce un mapa de confianza, una máscara de detección, un overlay y metadatos de procedencia. No repara las imágenes: solo detecta y sugiere.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net convolucional pequeña, ejecutada tesela a tesela mediante ONNX Runtime |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; procesado por teselas sobre imágenes de escaneo 16 bits) |
| Tipos de cuantización | no disponible (pesos ONNX; no se documentan cuantizaciones alternativas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx` acompañado de `dust-model.json` y fichero de checksums `SHA256SUMS`) |

| Otros parámetros | Valor |
|---|---|
| Pipeline declarado | image-segmentation |
| Entradas admitidas | Intensidad lineal `H×W` (monocromo) o RGB lineal `H×W×3` |
| Rango de entrada | uint16 en archivos; `npy` float32 en `run-tensor` |
| Salida del modelo | Mapa de confianza float (uint16 × 65535 en `confidence.tif`, float32 con `--float`) |
| Salida tras filtro | Máscara binaria uint8 (0/255 en `mask.tif`, 0/1 en `filter-tensor`) |
| Punto de operación por defecto | `threshold 0.5`, `min-contrast 4.0` |
| Runtime requerido | ONNX Runtime 1.23.2 |
| Herramienta cliente | CLI en Rust, Rust 1.93 o superior |
| Tamaño del repositorio | 0,1 GB |
| Revisiones disponibles | `v0.8.0` como recomendada; versiones anteriores citadas: `v6`, `v7` (`r26-dual-v7`) |

## Arquitectura y entrenamiento

El modelo es una U-Net pequeña que se ejecuta de forma teselada (tile by tile) sobre las muestras lineales del escaneo mediante ONNX Runtime. La red produce un mapa de confianza por píxel, al que se aplica posteriormente un filtro de contraste que descarta las detecciones cuya intensidad no destaca frente al grano de la película, con un umbral configurable (`--min-contrast`, por defecto 4.0) o desactivable (`--no-filter`).

El proyecto separa explícitamente el modelo de la lógica de negocio: `run-tensor` ejecuta la red sobre un `.npy` y `filter-tensor` aplica el punto de operación a un mapa de confianza y a la intensidad de origen, lo que permite reproducir el comportamiento de `predict` y realizar pruebas de paridad. No se documenta en la información disponible el número de tokens, píxeles o imágenes de entrenamiento, la composición del conjunto de datos ni si se empleó RLHF o DPO, algo que además no aplica a un modelo de segmentación. Sí se indica que el decodificador monocromo de la versión v7 se mantiene en la v8 y que la v8 reduce las falsas alarmas en negativos en color.

Una innovación destacable del empaquetado es el contrato de modelo: la red se verifica por tamaño y SHA-256 contra su manifiesto antes de cargarse, y el contrato del paquete es compartido con RAWmakase (`pch/rawmakase`). Además, el contrato de entrada es estricto: solo se aceptan escaneos de SilverFast en TIFF (primera página RGB o gris de 16 bits) o DNG con `LinearRaw` sin comprimir de 16 bits, sin perfil ICC, con etiqueta de software SilverFast y propiedades XMP `LSI/` como `HDRScan="Yes"` y `Gamma="1"`.

## Capacidades

- Detección de polvo, pelusa y fibras (incluidas pelusas grandes y fibras con forma de bolas de pelo, sin producir "donuts" huecos) sobre escaneos de negativos monocromos y en color.
- Detección de rayas largas de transporte y de emulsión.
- Funciona sin plano infrarrojo, por lo que es aplicable a film blanco y negro de plata y a escaneos en color carentes de ICE.
- Procesado teselado de imágenes de alta resolución, con mapa de confianza a resolución completa.
- Filtrado por contraste para discriminar defectos reales frente al grano de la película.
- Soporte de punto de operación configurable (`--threshold`, `--min-contrast`, `--no-filter`) y de número de hilos (`--threads`).
- Lectura nativa de TIFF y DNG de SilverFast; no modifica ni repara la imagen, solo genera máscaras y sugerencias.
- Trazabilidad completa: `provenance.json` con SHA-256 de entrada y salidas, hechos del escaneo, modelo, versión, manifiesto, teselado, punto de operación, componentes encontrados, conservados y descartados, librería de runtime y tiempos.
- Escritura atómica de salidas (escritura en archivo temporal, sincronización y renombrado), de modo que una ejecución interrumpida no deja salidas truncadas.
- Comandos de inspección (`inspect`) que emiten una línea JSON por archivo con tamaño, canales, bits, orientación, hechos declarados y si el archivo cumple el contrato de entrada.

## Casos de uso

- Digitalización de archivos fotográficos en blanco y negro: escaneos de film de plata sin plano infrarrojo pueden pasarse por `film-dust predict` para obtener `mask.tif` y `overlay.png` que guíen la limpieza manual o automática en el editor de retoque.
- Flujos de trabajo con SilverFast: al aceptar TIFF y DNG de SilverFast con contrato verificado, la herramienta se integra directamente en el pipeline de escaneo sin conversiones intermedias.
- Control de calidad de laboratorio de escaneo: el comando `inspect` valida en lote si cada archivo cumple el contrato (bits, orientación, XMP, ausencia de ICC) y devuelve los motivos cuando no lo cumple, útil para auditar remesas de escaneos antes del procesado.
- Automatización de limpieza con revisión humana: el overlay greyscale con detecciones en rojo (lado largo máximo de 2048 px) permite revisar sugerencias antes de aplicar el "healing", algo recomendado especialmente en bordes.
- Reproducibilidad y auditoría de archivo: el `provenance.json` registra SHA-256 de entrada y salida, versión del modelo, manifiesto y tiempos, lo que permite reconstruir qué se detectó, qué se conservó y qué se descartó en cada activo digitalizado.
- Integración en herramientas de terceros: `run-tensor` y `filter-tensor` sobre `.npy` permiten embeber la red en otros pipelines (incluido RAWmakase, que comparte el contrato de paquete) y ejecutar pruebas de paridad frente a `predict`.
- Procesado por lotes en entornos sin Python: la CLI en Rust con ONNX Runtime enlazado dinámicamente se puede desplegar en máquinas de escaneo con restricciones de dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las referencias de rendimiento que aparecen en la model card son ejemplos visuales (detección de rayas largas y de pelusas en v6 frente a v7, y escaneos reales de 35 mm no vistos durante el entrenamiento: Kodak Tri-X 400, Rollei Retro 400S, Kentmere Pan 200 y Kodak Gold 200), no métricas cuantitativas. La model card indica que `MODEL_CARD.md` del repositorio contiene mediciones, pero esas cifras no están incluidas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio de pesos ocupa 0,1 GB y la inferencia se ejecuta por teselas, lo que acota la memoria por paso; aun así, el mapa de confianza a resolución completa y el filtrado posterior operan sobre toda la imagen y dominan el uso de memoria.
- GPU recomendadas: no disponibles. El proyecto no declara requisitos de GPU; se ejecuta con ONNX Runtime 1.23.2, que permite ejecución en CPU y en GPU según la build del runtime.
- Encaje en GPU de consumo: no confirmado en la información disponible; por el tamaño del paquete (0,1 GB) es plausible en GPU de consumo, pero no hay datos publicados.
- Opciones de despliegue: binario `film-dust` en Rust con librería compartida de ONNX Runtime 1.23.2 (`--runtime`, variable `FILM_DUST_ORT_LIB` o `RAWMAKASE_ORT_LIB`, o librería junto al ejecutable o en `lib/`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. `provenance.json` incluye tiempos de ejecución por archivo, pero no se publican valores de referencia.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Requisito de IR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| film-dust (wgradkowski) | U-Net ONNX, segmentación | Detección de polvo y rayas en negativos mono y color | No | MIT | Hugging Face y GitHub Releases (v0.8.0) |
| Soluciones ICE de escáner (Nikon/Fujifilm) | Propietario, embebido en hardware/software | Detección mediante plano infrarrojo | Sí | Propietaria | Solo con escáneres y software compatibles |
| Algoritmos de detección de defectos en plugins de retoque (por ejemplo, filtros "despeckle" o "dust and scratches") | Heurísticos de procesado de imagen | Umbral y morfología sobre la imagen visible | No | Variable | Incluidos en suites de edición de imagen |

No se dispone de datos cuantitativos comparativos (parámetros, contexto o rendimiento) de estas alternativas en la información proporcionada; la comparación es cualitativa y se limita a enfoque, requisito de infrarrojo, licencia y canal de disponibilidad.

## Limitaciones y advertencias

- El modelo solo infiere: no repara ni modifica la imagen. Genera mapa de confianza, máscara, overlay y procedencia.
- La versión recomendada `r35-balanced-v8` puede pasar por alto polvo fino; la propia model card recomienda revisar las sugerencias antes de aplicar el healing, en especial junto a los bordes.
- El contrato de entrada es restrictivo: se rechazan archivos que no sean escaneos de SilverFast con las condiciones indicadas (TIFF de 16 bits RGB o gris, DNG `LinearRaw` sin comprimir, sin etiqueta de software SilverFast, con perfil ICC, con etiquetas de recorte o reescalado de niveles, o con propiedades XMP `LSI/` distintas). Los motivos de rechazo se listan en la salida de `inspect`.
- Riesgo de falsos positivos y negativos inherente a la detección sobre grano de película; el filtro de contraste (`--min-contrast`) es el principal control, y desactivarlo (`--no-filter`) aumenta la sensibilidad a costa de detecciones espurias.
- Sesgos conocidos: no disponibles. La model card menciona mejoras específicas para negativos en color en la versión v8, pero no se documentan sesgos por tipo de película, fabricante o condiciones de escaneo más allá de los ejemplos mostrados.
- Licencia MIT: permite uso comercial y modificación con atribución y conservación del aviso de copyright. Si se redistribuye ONNX Runtime, deben incluirse su `LICENSE` y `ThirdPartyNotices.txt`.
- En producción: fijar la revisión exacta del paquete (`v0.8.0`) y verificar `SHA256SUMS` antes de ejecutar, ya que la red se valida por tamaño y SHA-256 contra su manifiesto; usar los archivos de `provenance.json` para auditar cada lote.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wgradkowski/film-dust
- Revisión del paquete v0.8.0: https://huggingface.co/wgradkowski/film-dust/tree/v0.8.0
- Releases del proyecto en GitHub (incluye v0.8.0, `r35-balanced-v8`): https://github.com/gradusnikov/film-dust/releases/tag/v0.8.0
- Repositorio del proyecto: https://github.com/gradusnikov/film-dust
- ONNX Runtime 1.23.2: https://github.com/microsoft/onnxruntime/releases/tag/v1.23.2
- Model card ampliada referenciada en el README: `MODEL_CARD.md` dentro del repositorio del proyecto (no se incluye en la información disponible la URL directa)
- Proyecto relacionado que comparte contrato de paquete: `pch/rawmakase` (referenciado en la model card; no se incluye en la información disponible la URL directa)
