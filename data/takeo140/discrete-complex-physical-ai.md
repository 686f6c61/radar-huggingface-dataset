# Takeo140/discrete-complex-physical-ai

## Resumen
Discrete Complex Physical AI (Standard Cell) es un prototipo de nucleo de computacion y especificacion abierta para IA fisica basado en algebra lineal de complejos discretos, tambien descrito por el autor como IA de computacion cuantica discreta sin hardware cuantico. Lo desarrolla Takeo140 y se publica bajo licencia Apache 2.0 con pesos abiertos en Hugging Face. El modelo no es una red neuronal entrenada con descenso de gradiente al uso: es un nucleo determinista de tabla de busqueda, suma entera y cuantizacion, con estados complejos de 16 niveles de fase (4 bits) y 4 niveles de amplitud (2 bits).

La propuesta relevante es unificar control, comunicacion y silicio bajo un mismo simbolo discreto-complejo con todos los numeros alineados a potencias de dos, de modo que el mismo nucleo pueda ejecutarse en Python, FPGA o chip dedicado. El estado consta de 256 elementos con 32 conexiones por elemento (8.192 conexiones nominales), 32 canales de entrada y 32 de salida. Los parametros ocupan una carga util de 16.512 bytes (fichero de 16.532 bytes), con 1 byte por conexion.

El proyecto se encuentra en fase de prototipo: el rendimiento en su banco sintetico (RMSE entero de 0,1140 frente a persistencia de 0,0153) no alcanza aun a la linea base trivial, y no hay validacion en sensores, robots, FPGA ni GPU reales. Su interes actual reside en la forma del estandar, la implementacion de referencia sin dependencias y el perfil de actividad, no en el rendimiento predictivo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Nucleo de computacion determinista de complejos discretos (tabla de busqueda + suma entera + cuantizacion); no es un transformer ni un modelo entrenado por gradiente |
| Parametros totales | 8.192 conexiones nominales, 1 byte por conexion; carga util de parametros de 16.512 bytes (fichero de 16.532 bytes) |
| Parametros activos | No aplica (no es MoE); en media se activan 262,8 conexiones por tick (aproximadamente 3,2 % de las 8.192 nominales) |
| Longitud de contexto | No disponible; la ventana usada en el banco de pruebas es de 16 pasos, sin especificacion de contexto general |
| Tipos de cuantizacion | Discretizacion propia: fase de 16 niveles (4 bits) y amplitud de 4 niveles (2 bits, incluido 0); 1 byte por conexion (1 bit de retardo, 3 bits de amplitud, 4 bits de fase); acumulador entero con signo de 20 bits o mas (24 bits recomendado) |
| Idiomas soportados | No disponible (el modelo no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario propietario `.dcp` (16.532 bytes) y JSON equivalente para inspeccion y diffing; el encoder/decoder lineal externo se distribuye en `.npz` (580 float32, 2.320 bytes) |

## Arquitectura y entrenamiento
El nucleo es un sistema dinamico discreto: cada elemento mantiene un estado complejo cuantizado (fase de 4 bits, amplitud de 2 bits) y en cada tick actualiza su valor mediante una tabla de busqueda, sumas enteras sobre las 32 conexiones entrantes y una cuantizacion entera sin `atan2` ni raiz cuadrada. En los bordes de fase, el redondeo va en la direccion de incremento del numero de fase. El acumulador es entero con signo de 20 bits o mas (24 bits recomendados) y prohibe el desbordamiento circular. La actualizacion por defecto es de 1 tick fijo; la ejecucion multi-tick es una extension opcional. Las conexiones y elementos con amplitud 0 contribuyen exactamente 0 y pueden omitirse, lo que en chip permite un ahorro equivalente a clock gating.

El entrenamiento no forma parte del nucleo: los parametros de orden se determinan externamente y pueden obtenerse por aprendizaje o por metodos analiticos como minimos cuadrados e identificacion de sistemas. Las diferencias entre aplicaciones se absorben en los parametros de orden ajustados por el integrador, la fabricacion y la sede de control. En el banco sintetico se emplean cinco sistemas (pendulo, oscilador amortiguado, proyectil con rozamiento, orbita y Lorenz-63), ventana de 16, semilla de entrenamiento 42, semilla de prueba 999 y 11.500 ventanas de prueba, con un encoder/decoder lineal externo de 580 float32 (2.320 bytes) contabilizado fuera del nucleo.

## Capacidades
- Actualizacion determinista de estado discreto-complejo con 256 elementos y 32 canales de entrada y salida.
- Computo en aritmetica entera pura, con cuantizacion de fase y amplitud integrada en el nucleo.
- Ejecucion de 1 tick fijo por defecto y modo multi-tick opcional (2, 4 y 8 ticks).
- Omision de conexiones y elementos con amplitud 0, con perfil de actividad como indicador indirecto de consumo.
- Extension opcional de tramas diferenciales: media de 29,3 bytes por tick frente a 205 bytes de la trama completa (estado de 192 bytes; solo fase, 128 bytes).
- Posible implementacion en Python sin dependencias (Python 3.9 o superior), FPGA o chip mediante logica de celda estandar.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas generales, vision, audio, tool calling ni capacidad multilingue.

## Casos de uso
- Control de sistemas fisicos embebidos: el nucleo actualiza el estado con 1 tick fijo y aritmetica entera, por lo que puede integrarse en lazo de control determinista donde la variabilidad de punto flotante no es admisible.
- Inferencia en microcontroladores y FPGA: la carga util de 16.512 bytes y la ausencia de dependencias permiten desplegar el nucleo en dispositivos con memoria limitada y sintetizarlo en logica de celda estandar.
- Identificacion de sistemas con parametros analiticos: los parametros de orden pueden obtenerse por minimos cuadrados o identificacion de sistemas sin necesidad de entrenamiento por gradiente, adecuado para calibrar cada unidad fabricada.
- Protocolo de comunicacion entre controlador y silicio: el mismo simbolo discreto-complejo con fases y amplitudes alineadas a potencias de dos sirve como formato de trama; con la extension diferencial se reduce el trafico a 29,3 bytes por tick de media.
- Fusion de sensores con perfil de actividad: el contador de conexiones activas (262,8 por tick, aproximadamente 3,2 %) y de elementos activos (36,6 de 256) sirve como indicador de presupuesto computacional en tiempo de ejecucion.
- Investigacion en cuantizacion extrema: con 6 bits efectivos por conexion (2 de amplitud y 4 de fase) y un acumulador acotado, el nucleo es una plataforma de estudio de los limites de la cuantizacion en modelos fisicos.
- Prototipado rapido de estandares: la implementacion de referencia en Python 3.9 sin dependencias permite validar la especificacion DCP-SPEC-0.1 antes de portarla a hardware.

## Benchmarks y rendimiento
Los datos disponibles corresponden a un banco sintetico de cinco sistemas fisicos con ventana de 16 y 11.500 ventanas de prueba, en RMSE normalizado.

| Metrica | Valor |
|---|---|
| RMSE de persistencia | 0,0153 |
| RMSE del modelo entero (1 tick por defecto) | 0,1140 |
| RMSE multi-tick 2 / 4 / 8 | 0,1146 / 0,1144 / 0,1145 (sin mejora) |
| Techo de extrapolacion lineal | aproximadamente 0,0021 |
| Sustituto continuo | aproximadamente 0,0073 |
| Conexiones efectivas | 262,8 por tick (aproximadamente 3,2 % de 8.192) |
| Elementos activos | 36,6 de 256 (amplitud 0 en el 85,7 %) |
| Amplitud media | 0,188 |
| Comunicacion de estado | 192 bytes (trama completa de 205 bytes); solo fase, 128 bytes |
| Trama diferencial | 29,3 bytes de media (8,7 elementos cambiados por tick) |
| Latencia en Python | 1,40 ms/tick secuencial; 0,287 ms por celda y tick en lote vectorizado (medida proxy, no es latencia de chip ni GPU) |
| Acotacion | 100.000 ticks con entrada aleatoria, amplitud maxima 3, sin rotura |

El modelo entero (0,1140) queda por debajo del rendimiento de la persistencia (0,0153); el autor atribuye la brecha a la cuantizacion de 6 bits y a la estrechez de los 32 canales de entrada y salida. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- Inferencia de referencia en CPU: Python 3.9 o superior sin dependencias; 1,40 ms/tick en modo secuencial y 0,287 ms por celda y tick en lote vectorizado.
- Memoria: el fichero de pesos es de 16.532 bytes y el estado completo de 192 bytes, por lo que cabe en cualquier microcontrolador actual.
- GPU: no se requiere GPU; no hay mediciones de latencia en GPU ni en chip.
- Hardware dedicado: el diseno apunta a logica de celda estandar en FPGA o ASIC, con parada equivalente a clock gating en elementos de amplitud 0, aunque no se ha validado en silicio.
- Despliegue: no es compatible con `transformers`, `pipeline()`, la Inference API de Hugging Face, vLLM, llama.cpp, Ollama ni TGI; el despliegue se realiza con la implementacion de referencia del repositorio de GitHub.
- Energia: el consumo en julios no se ha medido; la actividad (conexiones y elementos activos por tick) se reporta como indicador indirecto.

## Comparativa con modelos similares
No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (nucleos de complejos discretos para IA fisica con pesos abiertos); el propio autor lo enmarca como prototipo y especificacion propia (DCP-SPEC-0.1, borrador).

## Limitaciones y advertencias
- Prototipo: solo se ha evaluado en sistemas sinteticos; no hay validacion en sensores reales, robots reales, FPGA, chips ni GPU reales.
- Rendimiento insuficiente: el RMSE entero (0,1140) es peor que la persistencia (0,0153); el techo de extrapolacion lineal es de aproximadamente 0,0021 y un sustituto continuo alcanza aproximadamente 0,0073.
- Cuantizacion muy agresiva: 6 bits por conexion y solo 32 canales de entrada y salida limitan la precision; el modo multi-tick (2, 4 u 8 ticks) no mejora el resultado.
- La acotacion observada en 100.000 ticks con entrada aleatoria no constituye una prueba de estabilidad.
- El consumo energetico en julios no se ha medido; el perfil de actividad es solo un indicador proxy.
- No compatible con los pipelines estandar de Hugging Face; requiere el codigo del repositorio de GitHub.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero al tratarse de un borrador de especificacion (DCP-SPEC-0.1) y un prototipo sin validacion fisica, no es apto para produccion.
- El repo de Hugging Face tiene un tamano de 0.0 GB y no registra descargas ni likes; los parametros entrenados se presentan como obtenidos externamente sin detallar el procedimiento.
- No hay informacion sobre sesgos, idiomas ni alucinacion, ya que el modelo no procesa lenguaje natural.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Takeo140/discrete-complex-physical-ai
- Codigo y especificacion (DCP-SPEC-0.1, Draft): https://github.com/Takeo140/discrete-complex-physical-ai
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25588531
- Release v0.1.0: https://github.com/Takeo140/discrete-complex-physical-ai/releases/tag/v0.1.0
