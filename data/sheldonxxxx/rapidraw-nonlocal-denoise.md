# sheldonxxxx/RapidRAW-Nonlocal-Denoise

## Resumen

RapidRAW Nonlocal RAW Denoise es un repositorio de artefactos de ejecución para el denoising de imágenes RAW en formato Bayer desarrollado en el marco del proyecto RapidRAW. No se trata de un modelo entrenado desde cero: ambos artefactos (CoreML y ONNX) son conversiones del mismo checkpoint upstream, el `v1.0.0` de `rawnoise_25_15_9nbr.ckpt`, publicado por el grupo MIA-UIB en el repositorio `nonlocal-matchfilter`. La autoría intelectual del método corresponde a Marco Sánchez-Beeckman y Antoni Buades, y la licencia MIT se mantiene con atribución.

El modelo implementa un esquema de denoising no local basado en emparejamiento y filtrado de características aprendidas, descrito en el artículo "Learned Nonlocal Feature Matching and Filtering for RAW Image Denoising" (arXiv:2604.17453). Su relevancia práctica radica en que ofrece un pipeline de denoising RAW listo para producción en macOS (CoreML nativo) y Linux/CPU/CUDA (ONNX), con contratos de entrada y salida estrictos y verificación criptográfica de los artefactos.

El tamaño del repositorio es de 0,3 GB, con 14 descargas y sin likes en el momento de la consulta. No se dispone de información sobre el número de parámetros ni sobre la longitud de contexto, ya que no es un modelo de lenguaje sino una red convolucional/no local orientada a imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red no local de emparejamiento y filtrado de características (nonlocal matchfilter) para denoising RAW; no es un transformer de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 320×320 píxeles empaquetados por tesela |
| Tipos de cuantizacion | FLOAT32 en ambas variantes (CoreML y ONNX); no se documentan otras precisiones |
| Idiomas soportados | no disponible (modelo de imagen, no lingüístico) |
| Licencia | MIT (copyright Marco Sánchez Beeckman) |
| Formato de pesos | CoreML `.mlpackage` (FLOAT32, conversión directa TorchScript) y ONNX `.onnx` (FLOAT32, grafo reescrito) |

Especificaciones adicionales del contrato de entrada y salida:

| Parametro | Valor |
|---|---|
| Entrada | `raw_with_noise` `[1, 8, 320, 320]`, float32 (4 planos RGBG empaquetados + mapa de nivel de ruido de 4 canales) |
| Salida | `denoised_raw` `[1, 4, 320, 320]`, float32 (RAW empaquetado denoised) |
| Teselado del host | Teselas de 320 px empaquetados con halo de 40 px (núcleo retenido de 240 px), una pasada por tesela |
| Teselas por foto de 32,5 MP | 150 teselas con halo de 40 px; 247 teselas con halo de 64 px |
| Variante CoreML | `native-coreml-v1`, `coreml/packed.mlpackage`, SHA-256 `ecf8f41b...a98f5d3` |
| Variante ONNX | `native-onnx-v1`, `onnx/model.onnx`, SHA-256 `ba788a97...d23dd73c` |
| Checkpoint upstream | `rawnoise_25_15_9nbr.ckpt`, SHA-256 tensor-only `c16747d8...fbd3cad` |

## Arquitectura y entrenamiento

La arquitectura subyacente es una red de denoising no local que combina emparejamiento de características aprendidas con filtrado, según el artículo de Sánchez-Beeckman y Buades. El modelo opera sobre RAW Bayer empaquetado en cuatro planos RGBG junto con un mapa de nivel de ruido de cuatro canales, lo que le permite adaptar el filtrado al nivel de ruido estimado de la captura. No se dispone de información sobre el número de parámetros, la composición del dataset de entrenamiento ni el número de tokens o imágenes utilizadas, ya que la model card no los detalla.

Los artefactos publicados no implican reentrenamiento ni cambio de precisión respecto al checkpoint upstream. La variante CoreML es una conversión directa de TorchScript con `coremltools-direct-torchscript` en FLOAT32, con sampler estático empaquetado, pensada para inferencia nativa con CoreML.framework en macOS. La variante ONNX es una exportación FLOAT32 del mismo checkpoint con el grafo reescrito para acelerar la inferencia: se eliminan nodos de sesgo todo-cero y las convoluciones 1×1 densas y agrupadas se expresan como multiplicaciones matriciales. Los pesos y la precisión no cambian, aunque los resultados pueden diferir a nivel de redondeo porque las multiplicaciones matriciales suman en distinto orden. El repositorio incluye `onnx/rewrite-report.json` y `onnx/manifest.json` para auditar la reescritura y el SHA-256 del export sin reescribir del que deriva.

## Capacidades

- Denoising de imágenes RAW en formato Bayer con entrada empaquetada en cuatro planos RGBG y mapa de nivel de ruido de cuatro canales.
- Inferencia nativa en macOS mediante CoreML.framework (variante `native-coreml-v1`).
- Inferencia en CPU y Linux CUDA mediante ONNX Runtime (variante `native-onnx-v1`).
- Procesamiento por teselas con halo configurable, lo que permite aplicar el modelo a fotografías de resolución arbitraria.
- Adaptación al nivel de ruido mediante el canal de mapa de ruido de la entrada.
- Verificación de integridad de artefactos mediante SHA-256 y `distribution.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No se documentan modos especiales como thinking, visión general o audio.

## Casos de uso

- Revelado RAW automatizado en RapidRAW: el modelo se instala y verifica automáticamente mediante la herramienta MCP `install_model` con `kind: "nonlocal"`, y se aplica por teselas a cada fotografía durante el flujo de revelado. Es adecuado porque el host ya gestiona el teselado, la estimación de ruido y la escritura DNG.
- Procesamiento por lotes de archivos RAW en Linux: la variante ONNX con CUDA permite denoisar lotes de fotografías en servidores sin macOS, usando el mismo checkpoint y contrato de entrada que la variante CoreML.
- Aplicaciones de escritorio para macOS: la variante CoreML nativa se integra directamente con CoreML.framework sin necesidad de un proveedor de ejecución ONNX, lo que simplifica el despliegue en apps Mac.
- Preprocesado para pipelines de visión por computador: el denoising previo de RAW reduce el ruido antes de tareas de detección, segmentación o análisis fotográfico, mejorando la relación señal-ruido de la entrada.
- Fotografía computacional de alta resolución: con 150 teselas para una foto de 32,5 MP y unos 23 s de tiempo de modelo (halo de 40 px), el modelo es viable para revelado interactivo o semi-interactivo en equipos con GPU RTX 5060 Ti.
- Investigación en denoising de imágenes: el repositorio proporciona artefactos reproducibles con hashes verificables, útiles para comparar implementaciones CoreML y ONNX del mismo checkpoint y para auditar reescrituras de grafo.
- Integración en herramientas de terceros: cualquier aplicación que respete el contrato de entrada `[1, 8, 320, 320]` float32 y la salida `[1, 4, 320, 320]` float32 puede reutilizar los artefactos, aunque el autor solo prevé la instalación automática por RapidRAW.

## Benchmarks y rendimiento

Los datos disponibles son medidas de rendimiento y paridad numérica, no benchmarks estándar de calidad de denoising (PSNR, SSIM) frente a otros modelos.

| Metrica | Resultado |
|---|---|
| Reescritura del grafo ONNX | Pasa las mismas puertas de fixtures congelados que el export sin reescribir en las 18 teselas de fixture, en CPU y CUDA (diferencia elementwise ≤ 1e-4 + 1e-4·\|referencia\|, MAE ≤ 1e-5, percentil 99 del error absoluto ≤ 1e-4) |
| Tiempo por tesela 320×320 en RTX 5060 Ti | 153 ms con grafo reescrito frente a 370 ms sin reescribir (2,4×), con CUDA, TF32 y optimización de grafo desactivadas |
| Tiempo por tesela en CPU | no medido |
| Tiempo de modelo para foto de 32,5 MP | ~23 s con halo de 40 px (150 teselas) frente a ~38 s con halo de 64 px (247 teselas); no incluye decodificación RAW, estimación de ruido ni escritura DNG |
| Paridad del halo de 40 px | Diferencia máxima de 0,031 desviaciones estándar de ruido frente a referencia convergida de halo grande en nueve recortes de 768 px; 99,9% dentro de 0,012 |
| Diferencia en sRGB 8 bits (halo 40 vs 64 px) | 99,9% de píxeles difieren como máximo 0,71 niveles de 255 al nivel de ruido normal; peor píxel único 6,8 niveles |
| Diferencia con multiplicador de ruido a la mitad | 99,9% dentro de 2,2 niveles; ~0,1% de píxeles por encima de 2 niveles; peor píxel único 44 niveles |
| CoreML | 18/18 teselas de fixture pasan por el backend CoreML de RapidRAW; la paridad en fotografía completa se midió por última vez con el halo de 64 px y no se ha repetido |

No se han publicado resultados de benchmarks de calidad de imagen (PSNR, SSIM) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo opera sobre tensores de `[1, 8, 320, 320]` float32, lo que supone una huella de activaciones moderada, pero el tamaño del repositorio (0,3 GB) incluye ambos artefactos y no permite derivar la VRAM exacta.
- GPU recomendadas: RTX 5060 Ti medida con 153 ms por tesela en CUDA; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, según la medición en RTX 5060 Ti; no se confirma para GPUs con menos memoria.
- Opciones de despliegue: CoreML.framework nativo en macOS (variante CoreML) y ONNX Runtime en CPU o CUDA en Linux (variante ONNX). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 153 ms por tesela de 320×320 en RTX 5060 Ti con el grafo ONNX reescrito; ~23 s de modelo para una foto de 32,5 MP con halo de 40 px. El tiempo en CPU no fue medido.
- Almacenamiento: repositorio de 0,3 GB con ambos artefactos y metadatos de verificación.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El repositorio no incluye comparaciones con otros denoisers RAW (por ejemplo, basados en CNN o transformers de imagen), ni resultados de calidad frente a alternativas. Por tanto, la comparativa se indica como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RapidRAW Nonlocal RAW Denoise | no disponible | no aplica (teselas 320×320) | 153 ms/tesela en RTX 5060 Ti; paridad numérica documentada | MIT | Hugging Face, 14 descargas |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo nuevo: son artefactos de conversión del checkpoint upstream `v1.0.0`; cualquier mejora o cambio de comportamiento depende del proyecto MIA-UIB.
- La paridad comercial no está establecida, según indica explícitamente la model card.
- No se proporciona ni se espera una API de inferencia alojada; el uso previsto es la instalación automática por RapidRAW.
- El contrato de entrada es rígido: `[1, 8, 320, 320]` float32 con cuatro planos RGBG y mapa de ruido de cuatro canales; no admite otras resoluciones o formatos sin teselado del host.
- El teselado con halo de 40 px introduce diferencias numéricas frente a una referencia de halo grande; con el multiplicador de ruido a la mitad, aproximadamente el 0,1% de los píxeles supera 2 niveles de diferencia en sRGB de 8 bits y el peor píxel único alcanza 44 niveles.
- La variante ONNX reescrita puede diferir del export original a nivel de redondeo por el orden de suma de las multiplicaciones matriciales.
- La paridad de CoreML en fotografía completa no se ha vuelto a medir con el halo de 40 px; la última medición usó el halo de 64 px.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas, al no ser un modelo lingüístico; tampoco se detallan limitaciones de generalización a sensores, ISOs o patrones de ruido no representados en el entrenamiento.
- La licencia MIT permite uso comercial con atribución, pero la model card advierte que la paridad comercial no está establecida, lo que exige validación propia antes de producción.
- El repositorio tiene muy poca tracción (14 descargas, 0 likes) y depende de revisiones inmutables fijadas por RapidRAW; no se debe confiar en `main` sin verificar `distribution.json` y los SHA-256.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sheldonxxxx/RapidRAW-Nonlocal-Denoise
- Proyecto RapidRAW: https://github.com/sheldonxxxx/RapidRAW
- README de denoise de RapidRAW: https://github.com/sheldonxxxx/RapidRAW/blob/main/denoise/README.md
- Proyecto upstream MIA-UIB nonlocal-matchfilter: https://github.com/MIA-UIB/nonlocal-matchfilter
- Artículo: "Learned Nonlocal Feature Matching and Filtering for RAW Image Denoising", Marco Sánchez-Beeckman y Antoni Buades, arXiv:2604.17453 (https://arxiv.org/abs/2604.17453)
