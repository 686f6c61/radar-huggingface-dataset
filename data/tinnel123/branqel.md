# tinnel123/BRANQEL

## Resumen

BRANQEL es un conjunto de artefactos de investigación (checkpoints, backbones congelados, particiones de evaluación y telemetría) publicado por el usuario tinnel123 para el trabajo *BRANQEL: Counterfactual Branch Residuals and Certified Shortlist Calibration for Latent World Models*. No es un modelo de lenguaje generativo, sino un sistema de control predictivo basado en modelos del mundo latentes (world models) orientado a robótica y control continuo. Combina un backbone JEPA congelado, un adaptador residual de ramas contrafactuales (CBR) y un calibrador conformal de listas cortas para seleccionar acciones en bucles de control MPC.

El paquete incluye 15 bundles de adaptadores y calibradores entrenados sobre tres entornos (Push-T, OGBench-Cube y Reacher) y tres arquitecturas de backbone (SIGReg/LeWM, SMWM y DINO-WM), además de 15 backbones base congelados y particiones de evaluación disjuntas por episodio. La relevancia actual reside en su enfoque hacia la calibración certificada y la evaluación reproducible en control robótico, un área donde la comparabilidad entre métodos suele ser débil.

El tamaño del repositorio es de 1,5 GB y la licencia es MIT. No se dispone de información sobre idiomas soportados ni sobre resultados de benchmarks en formato estándar de NLP, ya que el modelo opera sobre estados latentes y acciones continuas, no sobre texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model latente tipo JEPA con adaptador residual de ramas contrafactuales (CBR) y calibrador conformal de listas cortas; backbones congelados SIGReg/LeWM, SMWM, PLDM, forward-only y DINO-WM |
| Parametros totales | 18,1 M (adaptadores compactos JEPA) y 41,55 M (checkpoints DINO-WM con encoder congelado); tamano del backbone base no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre horizontes de planificacion MPC, no sobre tokens de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de control robótico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`branqel_bundle.pt`, `weights.pt`), configuracion YAML y JSON de metricas |

## Arquitectura y entrenamiento

BRANQEL se construye sobre backbones de world model latente con arquitectura JEPA (Joint Embedding Predictive Architecture), que predicen representaciones latentes del estado futuro en lugar de reconstruir observaciones. El sistema añade tres componentes entrenables sobre el backbone congelado: un proyector congelado U_P, un adaptador residual CBR de inicializacion cero (r_θ) y un ensemble PGUC de tres cabezas (f_φ), junto con un calibrador conformal de split (q_0.10). Esta separacion permite evaluar el adaptador de forma aislada sobre un backbone fijo, lo que facilita la reproducibilidad y la comparacion entre arquitecturas.

El entrenamiento se realiza sobre caches de ramas contrafactuales y listas cortas pre-codificadas para tres entornos (Push-T, OGBench-Cube, Reacher) con semillas 42, 43 y 44. Las particiones de datos son disjuntas por episodio y verificadas programaticamente: 100 episodios de test, 140 de calibracion, 280 de entrenamiento de listas cortas de horizonte y 480 estados de ancla de bloque unico, con solapamiento cero de identificadores de episodio y de hashes fisicos SHA-256. No se especifica el numero de tokens ni la composicion del dataset en terminos linguisticos, ya que el modelo no procesa texto. La innovacion destacable es la calibracion conformal de listas cortas con auditorias oracle/wrong-swap a K=8 y presupuestos B en {50, 25}.

## Capacidades

- Prediccion de estados latentes futuros en entornos de control continuo (Push-T, OGBench-Cube, Reacher).
- Planificacion de acciones mediante model-predictive control (MPC) en bucle cerrado.
- Generacion de ramas contrafactuales para evaluar acciones alternativas.
- Calibracion conformal de listas cortas de acciones con garantias de cobertura.
- Ensemble de tres cabezas PGUC para estimacion de incertidumbre.
- Evaluacion reproducible con particiones disjuntas por episodio y checksums SHA-256.
- Soporte de transferencia entre arquitecturas de backbone (SIGReg, SMWM, DINO-WM).
- No soporta tool calling, function calling, agentes linguisticos ni capacidades multilingues.
- No dispone de modo thinking, vision general ni audio; la vision se limita a la codificacion de estados visuales en los backbones DINO-WM.

## Casos de uso

- Control robótico de manipulacion en Push-T: el adaptador CBR selecciona acciones de empuje sobre un objeto en un entorno 2D, usando el backbone SIGReg congelado y el calibrador conformal para acotar el riesgo de la lista corta de acciones.
- Manipulacion 3D en OGBench-Cube: el sistema planifica secuencias de agarre y colocacion de un cubo, aprovechando el ensemble PGUC para estimar la incertidumbre de cada rama contrafactual antes de ejecutar la accion.
- Control de brazo robotico en Reacher: el modelo genera trayectorias continuas hacia un objetivo, con evaluacion en bucle cerrado y telemetria por episodio para medir exito y coste normalizado J.
- Investigacion en world models: los backbones congelados y las particiones disjuntas permiten comparar variantes de adaptadores sin reentrenar el backbone, aislando el efecto del adaptador residual.
- Validacion de calibracion conformal: el calibrador q_0.10 y las auditorias oracle/wrong-swap a K=8 permiten verificar empiricamente la cobertura de las listas cortas en produccion.
- Reproduccion de resultados academicos: los scripts `reproduce_tables.py` y `evaluate.py` permiten regenerar las tablas del paper y ejecutar evaluaciones MPC con presupuestos B=50 y B=25.
- Benchmarking de arquitecturas de world model: la presencia de cinco backbones (SIGReg, SMWM, PLDM, forward-only, DINO-WM) facilita la comparacion cruzada bajo el mismo protocolo de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona telemetria de evaluacion en `results/ALL_METRICS_VERIFIED.json` y 98 ficheros `eval_*.json` con exito por episodio, coste normalizado J, latencia y trayectorias fisicas, pero no se proporcionan los valores numericos en la informacion suministrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; los adaptadores son compactos (18,1 M de parametros) y los checkpoints DINO-WM alcanzan 41,55 M, por lo que la huella deberia ser reducida, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano de los adaptadores es plausible en GPUs consumer, pero no se aporta dato explicito.
- Opciones de despliegue: PyTorch nativo mediante los scripts del repositorio (`scripts/evaluate.py`, `scripts/reproduce_tables.py`, `scripts/download_assets.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BRANQEL | 18,1 M (adaptadores) / 41,55 M (DINO-WM) | No disponible | Control MPC con world models latentes | MIT | Hugging Face y GitHub |
| DINO-WM | No disponible en la informacion | No disponible | World model latente basado en DINO | No disponible | Usado como backbone congelado dentro de BRANQEL |
| LeWM/SIGReg | No disponible en la informacion | No disponible | World model latente JEPA | No disponible | Usado como backbone congelado dentro de BRANQEL |
| SMWM | No disponible en la informacion | No disponible | World model latente | No disponible | Usado como backbone congelado dentro de BRANQEL |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- No es un modelo de lenguaje: no procesa texto ni soporta tareas de NLP, tool calling ni agentes linguisticos.
- Los resultados de evaluacion no se incluyen con valores numericos en la informacion disponible; la telemetria esta en ficheros JSON que no se han podido inspeccionar.
- El rendimiento esta acotado a los tres entornos evaluados (Push-T, OGBench-Cube, Reacher); la generalizacion a otros dominios roboticos no esta demostrada.
- La calibracion conformal depende de las particiones de calibracion proporcionadas; su validez fuera de esas distribuciones no esta garantizada.
- No se especifican sesgos conocidos ni riesgos de alucinacion en el sentido linguistico, pero la seleccion de acciones en entornos fisicos conlleva riesgo de fallo mecanico si se despliega sin supervision.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio es de 1,5 GB y requiere descarga completa de checkpoints, particiones y caches para reproducir los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/tinnel123/BRANQEL
- Repositorio de codigo: https://github.com/tinnel123666888/BRANQEL
- Paper: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
