# scrollprize/lasagna-fiber

## Resumen
Lasagna Fiber-Tracing (S1A SD1 y SD2) es un repositorio de la organizacion ScrollPrize que contiene dos checkpoints historicos de trazado de fibras 3D sobre volumenes de tomografia computarizada (CT) del proyecto Vesuvius. El modelo no genera texto: recibe parches cubicos de 128 x 128 x 128 vóxeles de una unica canal de entrada procedentes de datos OME-Zarr y predice direccion (seis canales codificados para Z, Y y X) y presencia (un canal), siete canales de salida en total.

La biblioteca de inferencia declarada es `vesuvius` y el checkpoint es un fichero PyTorch `.pt` que embebe la configuracion completa. Ambas variantes provienen de la familia arquetectonica U-Net 3D con profundidad 5, ancho base 16, normalizacion BatchNorm y decodificador con pixel-shuffle. SD2 corresponde a la ejecucion `s1a_128_2_single_8x8_20260728_094259` (escala OME-Zarr 2, step 25.900) y SD1 a la ejecucion `s1a_128_1_single_8x8_20260801_084232` (escala OME-Zarr 1, step 91.500), vinculada al modelo Atlas `20260801084232`.

Es relevante en octubre de 2026 porque representa la pieza de segmentacion por fibras del pipeline de lectura virtual de papiros enrollados del proyecto Vesuvius, con checkpoints portables, hashes SHA-256 y configuracion de inferencia estandarizada. El repo ocupa 1,7 GB y declara 0 descargas y 0 "likes".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D, profundidad 5, ancho base 16, decodificador pixel-shuffle |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D; ventana de entrada 128 x 128 x 128 vóxeles) |
| Tipos de cuantizacion | no disponible (checkpoint en BF16 autocast durante entrenamiento; fichero `.pt` sin cuantizacion publicada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` |
| Canales de entrada | 1 |
| Canales de salida | 7 (6 de direccion: dos opciones con signo para Z, Y y X; 1 de presencia) |
| Ramas de direccion | 1 |
| Normalizacion de imagen | z-score |
| Normalizacion de red | BatchNorm |
| Entrenamiento (precision) | BF16 autocast |
| Tamano del repo | 1,7 GB |
| Variante SD2 | `s1a-128-sd2-single-25k`, step 25.900, OME-Zarr input group 2 |
| Variante SD1 | `s1a-128-sd1-atlas-20260801084232`, step 91.500, OME-Zarr input group 1, Atlas `20260801084232` |

## Arquitectura y entrenamiento
Ambos checkpoints comparten la misma familia `fiber_trace_3d_unet`: una U-Net 3D con cinco niveles de profundidad, 16 canales base, normalizacion BatchNorm y decodificador basado en pixel-shuffle. El decodificador condicionado esta desactivado (`conditioned_decoder_enabled: false`). La salida se compone de 6 canales de direccion codificados como dos opciones con signo para cada eje (Z, Y, X) mas un canal de presencia. El adaptador de inferencia decodifica esos canales en los productos estandar de prediccion de fibras de Lasagna; los consumidores deben usar el manifiesto `.lasagna.json` en lugar de interpretar los canales crudos.

El entrenamiento de SD2 se realizo con fibras S1A NML registradas sobre el volumen PHercParis4 a 2.400 um y 78 keV, con parches de 128 x 128 x 128 y learning rate 0,01. SD1 proviene de una ejecucion separada y es el checkpoint ya referenciado por el modelo Atlas `20260801084232`, con snapshot canonico `best91_5k.pt` (identico byte a byte a `best.pt` en esa ejecucion). Cada checkpoint embebe la configuracion historica completa (aumentos y rutas de datos), aunque esas rutas no son necesarias para inferencia. No se documentan fases de RLHF ni DPO porque no aplican: el modelo no es generativo de texto.

## Capacidades
- Prediccion de direccion de fibra 3D en seis canales con signo (Z, Y, X) sobre parches CT.
- Prediccion de presencia de fibra por vóxel.
- Inferencia sobre datos OME-Zarr con escalas de entrada especificas por variante.
- Soporte de dos variantes con checkpoints intercambiables en codigo pero no en pesos: SD2 (input group 2) y SD1 (input group 1).
- Integracion con el ecosistema Atlas de ScrollPrize mediante el identificador `20260801084232` para SD1.
- Entrada normalizada con z-score y entrenamiento en BF16.
- No dispone de tool calling, agentes, capacidad multilingue ni modo de razonamiento: es un modelo de vision 3D especializado.

## Casos de uso
- Trazado de fibras en volumenes de papiro: usar SD1 o SD2 sobre parches de 128 x 128 x 128 vóxeles procedentes de OME-Zarr para reconstruir la direccion y continuidad de las fibras del soporte, insumo necesario para la segmentacion posterior de capas.
- Reconstruccion de superficies de papiro: encadenar las predicciones de direccion y presencia para producir campos vectoriales 3D utilizables en algoritmos de superficie.
- Control de calidad en pipelines de escaneo: detectar regiones con prediccion de presencia baja o direccion incoherente antes de pasar a fases mas costosas del pipeline Villa.
- Reproduccion de resultados historicos: ejecutar el protocolo `python-sd2` con `metric_sd2_s1_single.json` para validar nuevos modelos frente a la linea base de SD2 en los conjuntos `paul4` y `fiber1`.
- Procesado de volumenes a distintas escalas: seleccionar SD2 para fuentes a escala OME-Zarr 2 y SD1 para fuentes a escala 1 (como el volumen PHercParis4 a 2.400 um y 78 keV).
- Investigacion academica sobre segmentacion 3D: reutilizar esta U-Net 3D con pixel-shuffle como base para experimentos en otros volumenes CT sin necesidad de entrenar desde cero.

## Benchmarks y rendimiento
El autor publica evaluaciones historicas con la revision de Villa `07451e4eb0f7e610a43deaa94d51669ded65daca`, el protocolo legado `python-sd2` y el fichero `metric_sd2_s1_single.json`. Los propios numeros se presentan como procedencia y no garantizan el rendimiento hasta en cualquier volumen.

| Conjunto de evaluacion | err/kvx | err/m | Longitud media de traza |
|---|---:|---:|---:|
| `paul4` | 1,0 | 105,0 | 9,2 mm |
| `fiber1` | 0,4 | 45,8 | 19,1 mm |

Estas metricas se obtuvieron con el evaluador historico Python Trace2CP y no son directamente comparables con las tablas posteriores de benchmark nativo sobre cinco pergaminos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con una U-Net 3D de profundidad 5 y ancho base 16 y parches de 128 x 128 x 128, el checkpoint ocupara 344 MB (variante SD2) y el consumo de activaciones dependera del batch y del dispositivo; el fichero SD1 no publica su tamano exacto, aunque la ejecucion es analoga.
- GPU recomendadas: no disponibles. Las dependencias de Villa se compilan con backend `cu128` (bootstrap con `--backend cu128`), lo que implica una GPU NVIDIA con soporte CUDA 12.8.
- Compatibilidad con GPU de consumo: no disponible explicitamente. Por el tamano de los pesos (344 MB en SD2) podria caber en tarjetas de gama media, pero no se documenta VRAM real ni compatibilidad probada.
- Opciones de despliegue: inferencia via el adaptador de Lasagna dentro del monorepo Villa de ScrollPrize; no se mencionan vLLM, llama.cpp, Ollama ni TGI, porque no aplican a este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han publicado en la informacion disponible modelos comparables ni datos de rendimiento de alternativas de trazas 3D de fibras del mismo proyecto. La unica comparacion interna documentada es entre las dos variantes del propio repositorio:

| Aspecto | SD2 (`s1a-128-sd2-single-25k`) | SD1 (`s1a-128-sd1-atlas-20260801084232`) |
|---|---|---|
| Escala OME-Zarr de entrada | 2 | 1 |
| Steps de entrenamiento | 25.900 | 91.500 |
| Vinculo Atlas | ninguno | modelo `20260801084232` |
| Snapshot canonico | `best_25_9k.pt` | `best91_5k.pt` |
| Salida Atlas | no disponible | presencia, nx, ny |
| Protocolo historico | `metric_sd2_s1_single.json` | no disponible |

Uso de SD2 en `paul4` y `fiber1`: ver tabla de benchmarks. No hay comparativa publica para SD1.

## Limitaciones y advertencias
- SD1 y SD2 no son intercambiables: cada una requiere el input group de OME-Zarr con el que fue entrenada (1 y 2 respectivamente).
- Las metricas publicadas corresponden al evaluador historico Trace2CP y no son comparables con los benchmarks nativos posteriores de cinco pergaminos.
- La licencia no esta declarada: no se puede asumir uso comercial sin confirmacion del titular.
- El modelo solo produce predicciones sobre parches de 128 x 128 x 128 y una unica canal de entrada; no se documentan otros tiempos ni canales.
- El adaptador de inferencia debe usarse a traves de los manifiestos `.lasagna.json`; interpretar los siete canales crudos por cuenta propia puede provocar errores.
- Riesgo de alucinacion y sesgos: no disponibles, aunque hay que tener en cuenta que la prediccion de direccion en fibras de bajo contraste puede ser ruidosa y que no se documentan estudios de robustez por ejemplar o material.
- El repositorio declara 0 descargas y 0 "likes": la comunidad no lo ha validado todavia.
- Dependencia del monorepo Villa y de los bindings de Volume Cartographer: no es un modelo autocontenido en una sola libreria.

## Enlaces
- Hugging Face: https://huggingface.co/scrollprize/lasagna-fiber
- Repositorio de inferencia (Villa): https://github.com/ScrollPrize/villa
- Revision historica de Villa: `07451e4eb0f7e610a43deaa94d51669ded65daca`
- Protocolo historico: `python-sd2` (dentro de Villa)
- Metrica historica: `metric_sd2_s1_single.json`
- No se han identificado en la informacion disponible papers, blogs, demos ni repositorios adicionales del autor.
