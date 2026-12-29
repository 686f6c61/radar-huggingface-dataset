# strangelab/NAFNet-Compact-Darktable

## Resumen

NAFNet-Compact-Darktable es un modelo de eliminación de ruido (denoising) de imagen RGB en formato ONNX, empaquetado en un fichero `.dtmodel` apto para el módulo Neural Restore de darktable a partir de la versión 5.6.2 y 5.8.0. Lo publica el usuario `strangelab` y deriva de la arquitectura NAFNet (Non-linear Activation-Free Network), una red de restauración de imagen sin funciones de activación no lineales clásicas, aquí reducida a una variante "Compact" del modelo que darktable distribuye de serie.

El objetivo es sustituir al paquete NAFNet original (108,41 MB) por uno de 54,04 MB, aproximadamente la mitad, manteniendo en el conjunto de prueba de 18 recortes una diferencia máxima de 0,053 niveles de 8 bits respecto al modelo de serie antes del redondeo. Los tensores grandes se almacenan en FP16 y se expanden a FP32 en inferencia.

Es relevante ahora porque permite ejecutar denoising neuronal en darktable y en FilmLab, incluido modo offline en navegador mediante WebGPU o WebAssembly, con tiempos de proceso por recorte de 512 × 512 px de en torno a 1,42 s en CPU de Apple silicon y medianas de 1,58 s (WebGPU) y 6,59 s (WASM) en Chrome sobre un Apple M4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNet (red de restauracion de imagen sin activaciones no lineales), variante Compact orientada a denoising RGB |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a imagen; los recortes de prueba son de 512 x 512 px y tiles de 768 x 768 px) |
| Tipos de cuantizacion | pesos en FP16 almacenados y expandidos a FP32 en inferencia |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (FP16) dentro de un paquete `.dtmodel`; archivo `denoise-nafnet-compact.dtmodel` |

## Arquitectura y entrenamiento

Se trata de una red de restauración de imagen a imagen de tipo NAFNet, una arquitectura convolucional con bloques de eliminación de activaciones no lineales (el bloque NAFNet estándar usa convoluciones simples, normalización de capas y puertas multiplicativas en lugar de ReLU o GELU). La model card no detalla el número de parámetros ni la configuración de bloques de esta variante "Compact": los únicos datos de tamaño son el peso del paquete (54,04 MB, frente a 108,41 MB del paquete de referencia) y el tamaño del repositorio (0,1 GB).

No se proporciona información sobre el dataset de entrenamiento, el número de tokens o píxeles, la composición de los datos, ni si se empleó refuerzo con retroalimentación o preferencias. La model card sí detalla el proceso de verificación: se comparó darktable 5.6.2 sobre 18 recortes de prueba frente al NAFNet de serie, y se probó el modelo en FilmLab con cuatro recortes para medir latencia y con diez escenas nuevas de PolyU para medir PSNR RGB. La única optimización técnica documentada es el almacenamiento en FP16 con expansión a FP32 en tiempo de inferencia.

## Capacidades

- Eliminación de ruido en imágenes fotográficas RGB, aplicada tras el demosaicing en darktable (tarea Neural Restore) o en la pestaña Detail de FilmLab (AI denoise).
- Operación como modelo de imagen a imagen, con entrada y salida en RGB.
- Integración con darktable 5.6.2 y 5.8.0 (tarea de denoise RGB) y con la tarea de denoise de datos de sensor para ficheros RAW.
- Ejecución en navegador mediante ONNX Runtime Web: WebGPU y CPU con WebAssembly.
- Funcionamiento offline en el navegador tras la primera ejecución en línea, ya que FilmLab cachea el paquete de 54 MB.
- Control de intensidad en FilmLab mediante mezcla (blend) entre la imagen ruidosa y la salida del modelo (50 %, 75 % y 100 %), con el aval de que a 50 % se mejora el PSNR en 9 de 10 escenas.
- No dispone de capacidades de texto, visión por comprensión, tool calling, agentes ni multilingüismo: es exclusivamente un modelo de restauración de imagen.

## Casos de uso

- Denoising en flujo de revelado RAW con darktable: se selecciona Neural Restore tras el demosaicing y se aplica el modelo a escenas tomadas con ISO alto, reduciendo ruido cromático y de luminancia con un coste de unos 1,42 s por recorte de 512 × 512 px en CPU.
- Distribución de un denoiser neuronal de bajo peso: al ocupar 54,04 MB frente a 108,41 MB, encaja en instalaciones de escritorio con espacio o ancho de banda limitados, sin cambios de configuración en darktable (se importa el `.dtmodel` desde Preferencias → AI).
- Edición fotográfica en navegador: FilmLab descarga el paquete y lo ejecuta con ONNX Runtime Web, dando mediana de 1,58 s por recorte en WebGPU y 6,59 s en WASM sobre Apple M4, lo que permite edición rápida sin instalación local.
- Flujo offline en localizaciones sin conectividad: tras una primera ejecución en línea, la caché del navegador permite aplicar denoising en campo sin red, útil para trabajo con portátiles en exteriores.
- Mejora selectiva de detalle: con la mezcla al 50 % el modelo mejora el PSNR RGB en 9 de 10 escenas de PolyU, de modo que actúa como paso intermedio antes de enfoque o aumento de contraste, no como sustituto del retoque fino.
- Evaluación o integración en pipelines propios: el modelo está en ONNX FP16, por lo que puede cargarse con ONNX Runtime fuera de darktable y FilmLab para procesar lotes de recortes en un servidor de CPU, manteniendo el mismo comportamiento numérico documentado.
- Comparación de calidad con el modelo de serie: el paquete Compact permite sustituir el NAFNet estándar en instalaciones existentes para reducir el tamaño distribuido sin alterar la salida (diferencia máxima de 0,053 niveles de 8 bits antes del redondeo).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Paquete Compact | 54,04 MB |
| Paquete de referencia Compact | 108,41 MB |
| Diferencia absoluta maxima frente al modelo de serie (niveles de 8 bits, antes de redondeo) | 0,053 |
| Tiempo de proceso por recorte de 512 x 512 px en darktable 5.6.2 (CPU Apple silicon) | ~1,42 s (igual que el modelo de serie) |
| Mediana WebGPU por recorte caliente en FilmLab (Chrome 158, Apple M4) | 1,58 s |
| Mediana CPU WebAssembly por recorte caliente en FilmLab (Chrome 158, Apple M4) | 6,59 s |
| Escenas con mejora de PSNR RGB frente a la entrada ruidosa al 50 % de intensidad | 9 de 10 |
| Escenas con mejora de PSNR RGB frente a la entrada ruidosa al 100 % de intensidad | 7 de 10 |
| PSNR RGB medio en 10 recortes de PolyU | 34,90 dB antes del denoising; 35,70 dB al 50 %; 35,65 dB al 75 %; 35,34 dB al 100 % |

Estos resultados los declara el autor del modelo y no están verificados de forma independiente (`verified: false` en el model-index).

## Requisitos de hardware

- Tamaño de paquete de 54,04 MB en FP16, con expansión a FP32 en inferencia; no se publica el consumo de VRAM ni de RAM. Por el tamaño de los tensores, cabría esperar un consumo bajo, pero no hay cifras confirmadas.
- Ejecución CPU: verificada en darktable 5.6.2 sobre un Mac con Apple silicon a ~1,42 s por recorte de 512 × 512 px, y en FilmLab con CPU WebAssembly a 6,59 s de mediana por recorte de 768 × 768 px.
- Ejecución GPU en navegador: verificada con WebGPU en Chrome 158 sobre Apple M4 a 1,58 s de mediana por recorte de 768 × 768 px.
- Compatibilidad con GPU de escritorio: no disponible en la información proporcionada.
- Opciones de despliegue: darktable (Neural Restore, importación del `.dtmodel`), FilmLab en navegador con ONNX Runtime Web (WebGPU o WASM) y ONNX Runtime en entornos propios.
- Latencia estimada: 1,58 s (WebGPU) y 6,59 s (WASM) por recorte de 768 × 768 px en un Apple M4, excluyendo decodificación de archivos y exportación; el primer pase por backend se excluyó de las mediciones.
- Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NAFNet-Compact-Darktable | no disponible | Recortes de 512 x 512 px; tiles de 768 x 768 px | Paquete 54,04 MB; diferencia maxima 0,053 niveles frente al modelo de serie; PSNR 35,70 dB al 50 % en 10 escenas | MIT | Hugging Face, paquete `.dtmodel` y archivo ONNX |
| NAFNet para darktable (modelo de serie) | no disponible | Operacion equivalente en darktable | Paquete 108,41 MB; mismo tiempo de proceso (~1,42 s por 512 x 512 px) | no disponible en la informacion | Incluido en darktable |
| Otros modelos NAFNet de denoising general | no disponible | no disponible | no disponible | no disponible | No se han encontrado comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Los resultados de calidad (PSNR, diferencia máxima de 0,053) son mediciones del autor, no verificadas de forma independiente (`verified: false`).
- Diferencia máxima nula frente al modelo de serie solo en el conjunto de 18 recortes de prueba; no hay garantía de equivalencia exacta en otras imágenes ni resoluciones.
- El modelo actúa como denoiser generalista: no hay documentación de sesgos, pero los resultados en 10 escenas de PolyU muestran mejora en 9 de 10 al 50 % y solo en 7 de 10 al 100 %, por lo que la intensidad máxima puede degradar calidad en algunos casos (el PSNR medio baja a 35,34 dB).
- Se recomienda empezar al 50 % de intensidad y comparar detalle fino con el original.
- No es un modelo de lenguaje: no tiene capacidades multilingües, de razonamiento ni de tool calling, y los campos de idiomas no están disponibles.
- En darktable, importar el fichero no desactiva un denoiser NIND ya activo: hay que comprobar la columna Enabled tras la importación.
- Para RAW, darktable requiere la tarea de denoise de datos de sensor; este modelo está orientado a RGB tras el demosaicing.
- En FilmLab, el runtime ONNX y el modelo se cachean por separado: vaciar la caché HTTP puede romper el modo offline sin borrar el modelo, y es necesario ejecutar una vez en línea para restaurarlo.
- No se documenta el entrenamiento del modelo (datos, procedencia, posibles derechos de autor sobre las imágenes de entrenamiento), lo que complica la evaluación legal en entornos corporativos aunque la licencia sea MIT.
- La licencia MIT permite uso comercial sin restricciones documentadas, pero la ausencia de información sobre los datos de entrenamiento es un caveat de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/NAFNet-Compact-Darktable
- Paquete para darktable: https://huggingface.co/strangelab/NAFNet-Compact-Darktable/resolve/main/denoise-nafnet-compact.dtmodel
- Model card (fuente de mediciones y limitaciones): https://huggingface.co/strangelab/NAFNet-Compact-Darktable/blob/39773b296f706e947cd2aaabd36bd481cce1a485/README.md
- FilmLab (aplicación web con AI denoise): https://dwnickerson.github.io/FilmLab/
- Cargador de ONNX Runtime Web en FilmLab: https://github.com/dwnickerson/FilmLab/blob/97164c7412508c8c2801e750a350851d714a7666/js/ai.js#L54-L99
- Implementación de la mezcla (blend) en FilmLab: https://github.com/dwnickerson/FilmLab/blob/97164c7412508c8c2801e750a350851d714a7666/js/main.js#L1663-L1675
- Guía de preferencias de IA de darktable 5.8: https://docs.darktable.org/usermanual/5.8/en/preferences-settings/ai/
- Guía de importación de darktable 5.6: https://docs.darktable.org/usermanual/5.6/en/preferences-settings/ai/
- Código de importación de modelos de IA en darktable: https://github.com/darktable-org/darktable/blob/f3d053079ad7634bb614d9fa5f51ea6f181600a2/src/common/ai_models.c#L296-L310
- Conjunto PolyU Real-World Noisy Images: https://github.com/csjunxu/PolyU-Real-World-Noisy-Images-Dataset/tree/3af0f2646b267a00446fe4b7113a15e67bc80b4e/CroppedImages
