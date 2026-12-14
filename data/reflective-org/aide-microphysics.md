# reflective-org/AIDE-Microphysics

## Resumen

AIDE-Microphysics es un conjunto de pesos de emuladores neuronales entrenados para sustituir el esquema de microfísica de aerosoles de sulfato TOMAS (seccionado en 40 bins de masa que cubren de 1,7 nm a ~10 µm) dentro de la pila de emulación climática AIDE, orientada a la simulación de inyección estratosférica de aerosoles. Lo desarrolla reflective-org y se distribuye con licencia Apache 2.0. El repositorio no contiene el codigo de inferencia: solo los `state_dict` de PyTorch, las estadisticas de normalizacion y la documentacion asociada en un repositorio de GitHub aparte.

El problema que resuelve es el coste computacional de la microfisica seccionada en modelos acoplados de quimica-clima: en lugar de integrar TOMAS en cada celda y paso de tiempo, los emuladores aprenden el operador de 6 horas que mapea el estado por caja (numero y masa en 40 bins, H2SO4 y SO2) y el forzamiento (presion, temperatura, humedad relativa y OH sobre una rejilla de 30 minutos) al estado siguiente. El modelo por defecto, un transformer de tokens por bin con dimension 384 y 6 capas, tiene 7,16 M de parametros y reporta errores medianos de 3,1 % en numero y 2,6 % en masa a 6 horas, con 2,9 µs/celda en fp16 sobre H200.

Es relevante ahora porque la modificacion de la radiacion solar mediante inyeccion estratosferica exige ensembles largos y muchas perturbaciones de escenario, algo inviable con microfisica completa. La ficha se basa exclusivamente en la model card y los metadatos publicados; no hay informacion sobre benchmarks estandar de AA o NLP porque el modelo no es de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizacion por bin (bin-token transformer); variante student PackTF para `cs_b` |
| Parametros totales | 7,16 M (`bintf_d384`), 2,15 M (`bintf_d256`), 2,1 M (`cs_b`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 40 bins de numero + 40 de masa + H2SO4 + SO2 y forzamiento de 6 h en rejilla de 30 min |
| Tipos de cuantizacion | fp16 y fp32 recomendados; bf16 desaconsejado (ensancha las colas de error a 14 dias) |
| Idiomas soportados | no disponible (modelo fisico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `state_dict` en `model.pt` (`{"model": state_dict}`) y `norm_stats.npz` |

## Arquitectura y entrenamiento

Los emuladores son transformers que tratan cada uno de los 40 bins de masa como un token, con dimension de modelo 384 y 6 capas en el modelo por defecto, y 256 con 4 capas en la variante rapida. La variante `cs_b` es un student PackTF de dimension 256 y 4 capas. La entrada es el logaritmo del estado por caja de 1 m³ (numero y masa por bin, H2SO4 y SO2) junto con el forzamiento de 6 horas muestreado cada 30 minutos (P, T, RH, OH). La salida debe proyectarse siempre con `project="chem"`, que impone consistencia de dos momentos y conservacion de azufre.

El entrenamiento se realizo sobre ejecuciones del modelo de cajas TOMAS-JAX con horizontes de 6 horas a 14 dias. La mayoria de las condiciones iniciales proceden de celdas reales de una simulacion CESM2.2 WACCM-CARMA de junio de 1991 que incluye la erupcion del Pinatubo (SO2 inyectado el 15 de junio de 1991), con sobremuestreo de las celdas de penacho. Los experimentos de inyeccion estratosferica anaden pulsos de SO2 muestreados (de 1 ppbv a 1000 ppmv) o inyeccion continua sobre esos estados. Un conjunto separado usa distribuciones lognormales sinteticas y entornos sinteticos para evitar la dependencia de las formas de distribucion de CARMA y de las condiciones de junio de 1991. `cs_b` se entreno ademas con estados capturados del modelo acoplado AIDE-SAI. La model card no detalla el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO, algo por otra parte ajeno a este dominio.

## Capacidades

- Emulacion del operador de 6 horas de la microfisica de sulfato TOMAS con 40 bins (1,7 nm a ~10 µm).
- Prediccion conjunta de numero y masa por bin, H2SO4 y SO2 con consistencia de dos momentos y conservacion de azufre mediante la proyeccion `chem`.
- Estabilidad en cadenas de 14 dias (con degradacion de colas: error p90 de numero en dia 14 en torno al 70 %).
- Modo acoplado a AIDE-SAI: `cs_b` ejecuta fisica TOMAS en el 0,3 % superior de celdas con mayor cambio esperado y emula el resto.
- Dos regimenes de velocidad: 2,9 µs/celda en fp16 sobre H200 para `bintf_d384` y 1,1 µs/celda para `bintf_d256`.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: es un emulador numerico de un proceso fisico.

## Casos de uso

- Ensembles de inyeccion estratosferica de aerosoles: sustituir TOMAS en cada celda y paso de 6 horas permite generar decenas de miembros con distintas dosis y calendarios de SO2 a un coste despreciable frente a la microfisica completa.
- Acoplamiento clima-quimica a escala global: integrar el emulador en CESM2.2 WACCM-CARMA o en la pila AIDE para producir campos de aerosol de sulfato en corridas de decadas sin cuello de botella en microphysics.
- Exploracion de sensibilidad de parametros: barridos de temperatura, humedad relativa y concentracion de OH sobre estados del Pinatubo para cuantificar la incertidumbre en la formacion de la capa de aerosol.
- Prototipado rapido de escenarios de geoingenieria: con 1,1 µs/celda en `bintf_d256` se pueden evaluar miles de pulsos de SO2 (1 ppbv a 1000 ppmv) antes de lanzar la simulacion completa.
- Validacion y downscaling de simulaciones CARMA: usar los emuladores como referencia rapida para comparar distribuciones de tamano en celdas de penacho sobremuestreadas.
- Investigacion docente y reproducible: el reducido tamano (7,16 M de parametros) y la licencia Apache 2.0 permiten ejecutar el emulador en una GPU de consumo para experimentos de laboratorio sobre microfisica de sulfato.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la model card, medidos con protocolos de evaluacion propios y no comparables entre filas.

| Modelo | Parametros | Error mediano N a 6 h | Error mediano M a 6 h | Coste | Notas |
|---|---|---|---|---|---|
| `bintf_d384` | 7,16 M | 3,1 % | 2,6 % | 2,9 µs/celda (fp16, H200) | Estable en cadenas de 14 dias; opcion por defecto |
| `bintf_d256` | 2,15 M | ~1,5-2 puntos peor | ~1,5-2 puntos peor | 1,1 µs/celda | Prioriza velocidad |
| `cs_b` | 2,1 M | no disponible | no disponible | no disponible | Acoplado: 15 dias frente a fisica completa con N −0,8 %, AOD +0,2 %, H2SO4 +1,4 %; no validado en modo standalone |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp16 para cualquiera de las tres variantes (7,16 M, 2,15 M y 2,1 M de parametros), mas el estado intermedio de la caja; no se especifica en la model card.
- GPU recomendadas: H200 para las cifras de latencia publicadas (2,9 µs/celda en `bintf_d384`); cualquier GPU con soporte de fp16 es suficiente por tamano.
- GPU de consumo: cabe holgadamente en RTX 4090, RTX 3090 o incluso en GPUs de gama media, aunque no hay mediciones publicadas en esas tarjetas.
- Despliegue: PyTorch nativo mediante `aide_micro.schemes.tomas40.emulator.load("bintf_d384")`, que descarga `tomas40/bintf_d384/model.pt` y verifica el sha256. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,9 µs/celda (`bintf_d384`) y 1,1 µs/celda (`bintf_d256`) en fp16 sobre H200. Con bf16 las colas de error a 14 dias se ensanchan, por lo que se recomienda fp16 o fp32.

## Comparativa con modelos similares

No se dispone de informacion sobre emuladores alternativos de microfisica de aerosoles en la documentacion proporcionada. La comparacion interna entre las tres variantes del propio repositorio es la siguiente:

| Modelo | Parametros | Uso previsto | Precision | Licencia |
|---|---|---|---|---|
| `bintf_d384` | 7,16 M | Standalone por defecto | 3,1 % / 2,6 % a 6 h | Apache 2.0 |
| `bintf_d256` | 2,15 M | Standalone rapido | ~1,5-2 puntos peor a 6 h | Apache 2.0 |
| `cs_b` | 2,1 M | Acoplado a AIDE-SAI | No validado standalone | Apache 2.0 |

## Limitaciones y advertencias

- Solo modela aerosol de sulfato; no cubre otros tipos de aerosol ni quimica heterogenea.
- Solo opera con pasos de 6 horas; no esta entrenado para otros intervalos temporales.
- Entrenado para estratosfera y troposfera superior; la precision en otras estaciones, contaminacion troposferica o aerosoles no sulfatados no se ha probado.
- El error crece en cadenas de varios dias: en el dia 14 el percentil 90 del error en numero ronda el 70 %, por lo que para corridas acopladas largas debe usarse el esquema hibrido de AIDE-SAI (fisica TOMAS en las celdas con mayor cambio esperado).
- `cs_b` no esta validado en modo standalone; solo debe usarse dentro del modelo acoplado.
- Los numeros reportados proceden de protocolos de evaluacion distintos por modelo y no son comparables entre filas.
- Riesgo de extrapolacion fuera del dominio de entrenamiento (condiciones de junio de 1991 y pulsos de SO2 de 1 ppbv a 1000 ppmv); no hay estimacion de incertidumbre fuera de ese rango.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece ninguna garantia sobre la idoneidad de las predicciones para decisiones de politica climatica.
- El repositorio de Hugging Face no incluye el codigo de inferencia; es necesario clonar el repositorio de GitHub y respetar la interfaz `emulator.load` con verificacion de sha256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reflective-org/AIDE-Microphysics
- Codigo, interfaz y documentacion: https://github.com/reflective-org/AIDE-Microphysics
- Guia de modelos (`docs/MODELS.md`): https://github.com/reflective-org/AIDE-Microphysics/blob/main/docs/MODELS.md
- Arquitectura (`aide_micro/schemes/tomas40/models.py`): https://github.com/reflective-org/AIDE-Microphysics/blob/main/aide_micro/schemes/tomas40/models.py
