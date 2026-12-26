# rinaldiden/asmile

## Resumen

Asmile v1.2.22 es un sistema de asistencia a la conduccion para bicicletas de traccion humana desarrollado por el proyecto Moving One Billion People (autor de Hugging Face: rinaldiden). No es un modelo de lenguaje, sino un ensamblaje de siete componentes de vision por computador empaquetados en ONNX que perciben la carretera con dos camaras estereo y actuan sobre el freno y el manillar mientras una persona pedalea. Su relevancia radica en que demuestra un pipeline de conduccion autonoma de nivel L2/L3 parcial ejecutado en hardware de borde (Raspberry Pi), con modelos de segmentacion y estereoscopia destilados y cuantizados a INT8.

El repositorio publica dos familias de redes: segmentacion semantica con arquitectura DDRNet-23-Slim (61 clases, entrada en gris de 512x288, INT8, formato NHWC) y estimacion de distancia a partir de un par estereo ("piccolino stereo", con una variante optimizada que reduce un 47 % el computo en Mac sin cambiar pesos ni decisiones). La documentacion del autor reporta latencias de extremo a extremo en la bicicleta numero 001 de 111 ms en la mediana, 157 ms en el percentil 95 y 212 ms de maximo.

El proyecto se encuentra en fase de pruebas en carretera: el frenado automatico esta activo desde el 11 de diciembre de 2026 y las correcciones de direccion desde el 19 de diciembre, siempre con el conductor en la bicicleta y con las manos en el manillar. La autonomia completa (L4) no existe todavia. El modelo no declara resultados de benchmarks publicos de segmentacion o profundidad en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de segmentacion: DDRNet-23-Slim (CNN piramidal bilateral). Modelo de distancia: red estereo "piccolino" (arquitectura no detallada en el repositorio) |
| Parametros totales | No disponible en la model card (el candidato S3n de segmentacion tiene 143 M MAC frente a 490 M MAC del maestro; no se indica el recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (vision por computador). Entrada de segmentacion: 512x288 en escala de grises |
| Tipos de cuantizacion | INT8 (variantes `_int8`, formato NHWC); la distancia dispone de variante optimizada por computo |
| Idiomas soportados | it, en |
| Licencia | other |
| Formato de pesos | ONNX (archivos `.onnx`); el repositorio ocupa aproximadamente 2,3 GB |

## Arquitectura y entrenamiento

El compartimento de segmentacion emplea DDRNet-23-Slim, una red convolucional con estructura dual-resolution que fusiona ramas de alta y baja resolucion para producir 61 clases semanticas sobre una entrada monocroma de 512x288. El modelo en uso fue distilado a partir de un maestro, segun la model card (`asmile_seg_ddrnet23slim_r4_512x288_61cl_s4m_s0_int8_nhwc_rs.onnx`), y convive con una version de reserva de la version 1. El compartimento de distancia estima la profundidad a partir del par estereo de camaras; el autor subraya que la distancia procede siempre de ambas camaras y nunca de una sola. La variante "veloce" comparte red y pesos con la v3d pero reduce un 47 % el computo en Mac, y sobre 5656 decisiones las salidas son identicas.

El entrenamiento no se documenta en detalle en la informacion proporcionada: no hay numero de tokens (no aplica), composicion del conjunto de datos, ni uso de RLHF o DPO (no es un modelo generativo de lenguaje). Las innovaciones destacadas son de ingenieria de borde: cuantizacion INT8, decodificacion estereo optimizada, y un candidato D084 de ciclo a dos etapas que separa la inferencia de distancia y la toma de decisiones en dos hilos, reduciendo la latencia del banco de 93-111 ms a 30-40 ms en la mediana (158-212 ms a 61-83 ms en el percentil 99).

## Capacidades

- Segmentacion semantica de 61 clases sobre imagenes monocromas de 512x288.
- Estimacion de distancia estereo a partir de dos camaras.
- Deteccion de objetos, seguimiento de trazas, filtrado, definicion de un "corredor" de circulacion y aplicacion de reglas de frenado y correccion de direccion.
- Control del freno: calculo proporcional al peligro, pre-carga a 20 grados, limite a 20 km/h, frenado por colision a partir de 0,1 km/h y liberacion del freno con aviso acustico si no hay comando.
- Control de direccion: correcciones activas frente a muros desde el 19 de diciembre de 2026; las curvas amplias funcionan solo en modo sombra.
- Ejecucion en hardware de borde (Raspberry Pi), con exportacion ONNX.
- Capacidades multilingues: la documentacion y la interfaz del proyecto estan en italiano e ingles; el modelo no procesa texto.
- Capacidad especial de accesibilidad: proyecto orientado a la liberacion del movimiento de personas con movilidad reducida ("Moving One Billion People").

## Casos de uso

- Asistencia al frenado en bicicleta: el modelo evalua la distancia de obstaculos y peatones mediante el par estereo y ordena una frenada proporcional al peligro, manteniendola mientras la causa persista, con un limite de 20 km/h. Es adecuado porque la latencia medida de fotograma a decision es de 111 ms en la mediana y la cadena completa de 18 frenadas solicitadas en carretera fueron ejecutadas.
- Correccion de trayectoria frente a muros y bordes de calzada: la segmentacion de 61 clases define el corredor de circulacion y las reglas aplican correcciones mas pequenas por encima de 10 km/h. Encaja en este escenario porque el sistema combina percepcion semantica y una capa determinista de reglas verificable por pruebas de regresion.
- Coste de computo reducido: la version optimizada del modelo estereo consume un 47 % menos de computo en Mac con salidas identicas sobre 5656 decisiones, lo que permite priorizar el procesado de distancia en un hilo dedicado (candidato D084).
- Agricultura y reparto en entornos controlados: el corredor y la distancia estereo pueden reutilizarse para detectar puertas, muros y fin de via en recintos cerrados, ya que las reglas tratan los portones como muros y la finalizacion de carretera como limite del corredor.
- Investigacion en conduccion autonoma de bajo coste: el repositorio documenta los niveles L0 a L4, los tiempos por etapa y las versiones descartadas (distancias en int8 con penalizacion p99 del 41 %), lo que sirve como base reproducible para experimentos de destilacion y cuantizacion en hardware modesto.
- Validacion de pipelines ONNX para vision en Raspberry Pi: la separacion en siete compartimentos medibles por separado permite integrar metricas de regresion por etapa en CI, tal como el autor hace con el verificador `asmile-regressione`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo no es de lenguaje. El autor cuando publica metricas internas de sistema:

| Metrica | Valor reportado |
|---|---|
| Latencia de fotograma a decision (giro del 16/12, 808 muestras) | 111 ms mediana, 157 ms p95, 212 ms maximo |
| Cadena de borde | 84 ms mediana, 110 ms p95 |
| Reglas de conduccion v1.2.22 en Mac | 11,0 a 2,3 ms mediana; 19,5 a 5,3 ms p99 |
| Frenadas solicitadas y recibidas en carretera (16/12) | 18 de 18; 6 por encima de 35 grados |
| Frenadas solicitadas y movidas en banco (servo simulado) | 19 de 19; maximo 23 ms de solicitud a primer comando |
| Error de distancia (candidato S3n, juicio del metro) | 1,7 % a 1,5 % |
| Distancia en el Pi a plena carga (ciclo a dos etapas, candidato) | 93-111 a 30-40 ms mediana; 158-212 a 61-83 ms p99 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 2,3 GB, pero los modelos en uso son variantes cuantizadas INT8 de tamano reducido; la ejecucion se distribuye en un Raspberry Pi y un Mac.
- GPU recomendadas: no se indican modelos concretos de GPU; el autor reporta medidas en Mac y en Raspberry Pi, y la cuantizacion INT8 con disposicion NHWC sugiere ejecucion en CPU o acelerador de borde.
- Compatibilidad con GPU de consumo: no se confirma ni se descarta; el diseno apunta a hardware de borde en vez de a GPUs dedicadas.
- Opciones de despliegue: ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 111 ms medianos de fotograma a decision en carretera; 157 ms p95 y 212 ms maximo; las reglas por si solas bajan a 2,3 ms medianos en la version v1.2.22.
- Restriccion de acttuacion: el servo del freno se ejecuta a 50 Hz y no debe superar los 50 grados.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de segmentacion o estereoscopia en hardware de borde, ni datos de modelos alternativos de conduccion autonoma para bicicletas.

## Limitaciones y advertencias

- Asmile no conduce de forma autonoma: el conductor permanece en la bicicleta con las manos en el manillar y la palanca de freno; el nivel L4 se declara explicitamente como "no".
- El frenado esta en pruebas en carretera desde el 11 de diciembre de 2026 y las correcciones de direccion desde el 19 de diciembre; las curvas amplias solo operan en modo sombra.
- El modelo de segmentacion maneja 61 clases, pero no se documentan sus sesgos ni su comportamiento fuera de los datos de entrenamiento del autor.
- Riesgo de alucinacion: no aplica como tal, pero existe riesgo de error de percepcion en segmentacion y distancia; el error de metro reportado es del 1,5 al 1,7 % en laboratorio y la version INT8 de distancia fue descartada por un empeoramiento del p99 del 41 %.
- Limitaciones de idioma: la documentacion solo esta en italiano e ingles.
- Licencia "other": las condiciones de uso comercial no estan detalladas en la informacion disponible; debe consultarse el texto licenciado del repositorio antes de cualquier uso en produccion.
- El candidato S3n y el ciclo a dos etapas no estan a bordo ni publicados como modelos oficiales.
- Cualquier despliegue en produccion requiere atender a la comunicacion entre la cadena de percepcion y los actuadores: la prueba en carretera se limita a un unico vehiculo (#001) y a un conductor.
- La model card menciona tratamientos de distancia en formato int8 con penalizacion de cola (p99 +41 %), dato relevante si se optimiza agresivamente la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/rinaldiden/asmile
- Evolucion del proyecto: archivo `EVOLUZIONE.md` dentro del repositorio de Hugging Face (no se proporciona URL directa).
