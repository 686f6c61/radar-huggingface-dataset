# wdashidsdfd/Modality-G-Schur-Pi05

## Resumen

Modality-G-Schur-Pi05 es un conjunto de pesos y utilidades de investigacion para el modelo de vision-lenguaje-accion (VLA) π0.5, orientado a tolerancia a fallos de sensores en robotica. Lo publica el usuario wdashidsdfd en Hugging Face bajo licencia Apache 2.0, con un repositorio de 7,6 GB que incluye un modelo base de 12 capas (`Bal12-K4`, ~4,2 GB), siete parches precalculados en formato `.pt` y codigo de evaluacion en PyTorch.

El problema que aborda es la degradacion del rendimiento de un VLA cuando sensores de camara fallan durante la ejecucion (pantalla negra, ruido MIPI, oclusion parcial) o cuando se remapean sensores/actuadores. La propuesta es un metodo de reconstruccion de pesos en forma cerrada basado en el complemento de Schur generalizado (G-Schur), sin retropropagacion ni muestras de entrenamiento con fallos: se precalculan regresores de prefijo entre vistas y parches de pesos a partir de fotogramas de calibracion normales, y el fallo se gestiona mediante un cambio de puntero en lectura de `0,068 ms` con rollback exacto de `0,053 ms`.

Es relevante porque demuestra que la tolerancia a fallos puede obtenerse sin reentrenamiento, con latencias de conmutacion por debajo del milisegundo y sin degradar el rendimiento cuando el sensor se recupera. Los resultados se reportan sobre la suite de simulacion LIBERO (40 tareas, 200 episodios, semilla 42).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA π0.5 (modelo base `Bal12-K4` de 12 capas; variante oficial de 18 capas) con parches de pesos G-Schur |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los artefactos se distribuyen en safetensors y `.pt` sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo base) y `.pt` (parches precalculados) |
| Libreria | PyTorch |
| Tamano del repositorio | 7,6 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: parte de π0.5, un VLA que combina un codificador visual (se menciona SigLIP) con un modelo de lenguaje para generar acciones, y le aplica una capa de tolerancia a fallos denominada Modality-G-Schur. El componente `Bal12-K4` es una variante de 12 capas (~4,2 GB) y se referencia tambien una variante oficial de 18 capas. El metodo se describe como 100 % sin retropropagacion y sin muestras de entrenamiento con fallos: a partir de fotogramas de calibracion normales de las dos camaras (2.000 fotogramas para 12L, 800 para 18L) se ajusta en forma cerrada un regresor de prefijo entre vistas y se calculan parches de pesos mediante un complemento de Schur generalizado con preservacion de varianza (VP-Schur) y un esquema en cascada.

La conmutacion en tiempo de ejecucion es un cambio de puntero de solo lectura: `0,068 ms` para activar el parche y `0,053 ms` para revertir con error nulo (`Δ = 0.0`). El repositorio incluye modulos `modality_gschur.py` (OAS-Schur, VP-Schur analitico y puntero reversible) y `modality_gschur_v2.py` (G-Schur en cascada, regresion de prefijo entre vistas y completado de oclusion multiescala), ademas de inyectores deterministas de fallos y scripts de evaluacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Control robotico de vision-lenguaje-accion en tareas de manipulacion de LIBERO (40 tareas evaluadas).
- Tolerancia a fallos de sensores: pantalla negra del sensor de muneca o de la camara principal, ruido MIPI y oclusion parcial del 50 %.
- Conmutacion dinamica de parche en mitad de episodio con rollback exacto al recuperarse la senal.
- Remapeo de sensores y actuadores: pinza invertida 5x y rotacion de camara de 180 grados, con `State R² = 96,2 %`.
- Funcionamiento con fotogramas de calibracion normales, sin reentrenamiento ni datos de fallo.
- Evaluacion reproducible mediante `quick_reproduce.py` sobre MuJoCo/LIBERO.
- No se declaran capacidades de generacion de texto general, codigo, matematicas, tool calling, agentes ni multilingue.

## Casos de uso

- Robotica de manipulacion con camaras propensas a fallos: el modelo mantiene la politica activa cuando el sensor de muneca deja de dar imagen, pasando de `0,00 %` a `70,50 %` de exito en LIBERO con el parche `bal12k4_wrist_blackout_m256.pt`.
- Recuperacion tras fallo transitorio en mitad de episodio: con el watchdog y el parche `bal12k4_wrist_blackout_m64.pt` se pasa de `16,00 %` a `89,50 %` en el escenario de pantalla negra entre los pasos 40 y 140, con rollback sin perdida al volver la senal.
- Tolerancia a ruido de interfaz de camara: el escenario de ruido MIPI alcanza `88,50 %` frente a `35,00 %` de la linea base sin parche.
- Oclusion parcial de la camara principal: con el parche `bal12k4_main_occlude50_mspatch.pt` sobre el modelo oficial de 18 capas se obtiene `93,50 %`, cerca del limite limpio de `94,9 %`.
- Reconfiguracion de hardware sin reentrenar: el parche `bal12k4_cross_emb_gripper_rot180.pt` permite operar con pinza invertida y camara girada 180 grados, subiendo de `3,50 %` a `62,00 %`.
- Validacion en simulacion antes de desplegar en un robot real: los scripts `eval_dynamic_failover.py` y `eval_cross_embodiment.py` permiten medir la tasa de exito con inyeccion determinista de fallos.
- Investigacion sobre tolerancia a fallos en VLA: el repositorio sirve como referencia reproducible para comparar metodos de parcheo de pesos frente a LoRA o enmascarado.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre LIBERO (40 tareas, 200 episodios, semilla 42, modo eager):

| Escenario de fallo | Calibracion | Linea base sin parche | LoRA (400 pasos) | Modality-G-Schur | Conmutacion / rollback |
|---|---|---|---|---|---|
| Pantalla negra en episodio `[40, 140)` y recuperacion | 12L, 2.000 fotogramas | 16,00 % / 43,00 % | no disponible | 89,50 % (179/200) | 0,068 / 0,053 ms, `Δ = 0.0` |
| Ruido MIPI en episodio `[40, 140)` y recuperacion | 12L, 2.000 fotogramas | 35,00 % | no disponible | 88,50 % (pantalla negra permanente: 77,50 %) | 0,072 / 0,061 ms, `Δ = 0.0` |
| Pantalla negra estatica de muneca desde el paso 0 | 12L, 2.000 fotogramas | 0,00 % / 4,50 % / 7,00 % | 24,50 % / 36,50 % | 70,50 % (M=256) / 69,50 % (M=64) | 0,047 ms, `Δ = 0.0` |
| Pantalla negra de muneca / oclusion del 50 % de camara principal | 18L oficial, 800 fotogramas | 12,00 % / 61,50 % | no disponible | 58,00 % / 93,50 % | 0,076 ms, `Δ = 0.0` |
| Remapeo de pinza 5x y camara girada 180 grados | 12L, 2.000 fotogramas | 3,50 % | no disponible | 62,00 % (17,7x), `State R² = 96,2 %` | 0,046 ms, `Δ = 0.0` |

Datos adicionales reportados: reduccion del 33,1 % del tiempo total con pantalla negra en episodio (`1.004,7` a `672,1 s`), atribuida a un 40,8 % menos de pasos de simulacion por parada temprana y a un 3,62 % de aceleracion por paso al omitir SigLIP; latencia de paso de `31,14 ms` en el escenario estatico y `30,61 ms` en remapeo (+2,34 %). El watchdog reporta 110.522 fotogramas con 100 % de deteccion. No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base `Bal12-K4` ocupa ~4,2 GB en disco y el repositorio completo 7,6 GB, por lo que la inferencia en precision de entrenamiento requiere mas memoria que el peso en disco.
- GPU recomendadas: no disponible; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada; el tamano de pesos (~4,2 GB) es compatible con GPUs de 8-12 GB en precision reducida, pero no hay cifras publicadas.
- Despliegue: el flujo documentado es PyTorch con MuJoCo/LIBERO (`MUJOCO_GL=egl`) y scripts propios (`quick_reproduce.py`, `eval_dynamic_failover.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: `31,14 ms` por paso en el escenario de pantalla negra estatica y `30,61 ms` en remapeo; conmutacion de parche en `0,046-0,076 ms` y rollback en `0,053-0,061 ms`.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Rendimiento en LIBERO con fallo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Modality-G-Schur-Pi05 | Parches de pesos G-Schur en tiempo de ejecucion | no disponible | no disponible | 70,50 % con pantalla negra estatica; 89,50 % con fallo transitorio | Apache 2.0 | Hugging Face |
| π0.5 oficial (18L) | VLA sin capa de tolerancia a fallos | no disponible | no disponible | 12,00 % / 61,50 % segun escenario | no disponible | Referenciado en la model card |
| LoRA (400 pasos) sobre π0.5 | Ajuste fino con datos de fallo | no disponible | no disponible | 24,50 % / 36,50 % | no disponible | Referenciado en la model card |
| Enmascarado / linea base sin parche | Enmascarado de entrada | no disponible | no disponible | 0,00 %-16,00 % segun escenario | no disponible | Referenciado en la model card |

La comparativa se limita a las lineas base incluidas en la propia model card; no hay datos de otros VLA de terceros en la informacion disponible.

## Limitaciones y advertencias

- El alcance es el mismo dominio de tarea de despliegue: el autor declara explicitamente que no se afirma generalizacion fuera de dominio (OOD) a tareas no vistas.
- Los parches se ajustan con fotogramas de calibracion normales de la tarea concreta; cambiar de tarea o de configuracion de camaras exige recalcularlos.
- Los resultados provienen de simulacion (LIBERO/MuJoCo) con 200 episodios y una unica semilla (42); no hay validacion en robot real ni intervalos de confianza.
- No se publican datos de parametros, contexto, cuantizacion ni idiomas, lo que dificulta la comparacion con otros VLA.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta, creado el 13 de diciembre de 2026: no hay evidencia de uso externo ni de revision independiente.
- Algunos resultados de la model card son parciales y no se aclaran todas las combinaciones de escenario, calibracion y parche.
- Licencia Apache 2.0 permite uso comercial, pero las dependencias del modelo base π0.5 y de LIBERO/MuJoCo pueden tener condiciones propias que deben revisarse.
- Los parches son ficheros `.pt` que requieren confianza en su origen; cargarlos implica ejecutar codigo de deserializacion de PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/wdashidsdfd/Modality-G-Schur-Pi05
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos externos.
