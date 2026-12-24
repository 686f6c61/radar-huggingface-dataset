# tsilva/SuperMarioBros-Nes-v0_Level6-3

## Resumen
SuperMarioBros-Nes-v0_Level6-3 es una politica de refuerzo (policy) entrenada desde cero con GradLab para superar el nivel 6-3 de Super Mario Bros. de NES. El autor, tsilva, la publica como un bundle reproducible que incluye pesos (`model.zip`), manifiesto, receta de entrenamiento y una previsualizacion en video. No se trata de un modelo de lenguaje, sino de un agente especializado en un unico entorno de Atari/NES emulado, empaquetado con la libreria `gradlab` y distribuido bajo el pipeline `reinforcement-learning`.

La relevancia practica es limitada fuera del propio ecosistema GradLab: sirve como ejemplo verificable de entrenamiento con PPO mas self-imitation learning (SIL), con bertura de frames y retardos iniciales muestreados uniformemente entre 0 y 30 frames del emulador. El checkpoint seleccionado reporta 305/310 despejes (98,4 % +/- 1,7 pp) en un panel de evaluacion interno de 310 episodios, con 14,9 millones de transiciones de entrenamiento.

El modelo esta orientado a la reproducibilidad de experimentos de RL y a servir de referencia para estudiar tecnicas de estabilidad (SIL) en entornos con recompensa dispersa como Super Mario Bros.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Politica de reinforcement learning entrenada con PPO + self-imitation learning (arquitectura de red no especificada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (politica sobre observaciones del emulador NES; entradas con frames agrupados y retardo inicial de 0 a 30 frames) |
| Tipos de cuantizacion | no disponible (pesos en `model.zip`, formato propio de GradLab) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (politica GradLab), acompanado de `model.json` (manifiesto) y `recipe.yaml` (receta) |

## Arquitectura y entrenamiento
La model card indica que se trata de una politica entrenada desde cero con PPO combinado con self-imitation learning, utilizando frames agrupados (pooled frames) y muestreo uniforme del retardo inicial entre 0 y 30 frames del emulador. El entrenamiento se realizo en el nivel 6-3 de Super Mario Bros. y acumulo 14.909.440 transiciones. La provenance publica es la siguiente: semilla 4401, run `gradlab-66b4c63e315a1b3ae60b965be7f8acca` y checkpoint `checkpoint-14909440-27ed03ec9893c4b8`.

El checkpoint se selecciono sobre un panel de evaluacion estocastico congelado de diez episodios para cada retardo inicial entre 0 y 30 frames (310 episodios en total). La model card advierte explicitamente que no se uso ningun holdout independiente y que las metricas reportadas corresponden a un maximo sobre el propio panel de seleccion, lo que puede introducir sesgo optimista. No se especifica en la documentacion disponible la arquitectura exacta de la red (capas, tipo de encoder visual, numero de parametros) ni detalles de la composicion de datos o funciones de recompensa.

## Capacidades
- Control de politica para el nivel 6-3 de Super Mario Bros. (NES) en el entorno emulado.
- Despeje del nivel con retardo inicial nulo en 10/10 episodios evaluados.
- Robustez a retardos iniciales variables: 305/310 despejes en el panel de evaluacion (0 a 30 frames).
- Politica estocastica evaluada de forma congelada con diez semillas de accion.
- Integracion directa con GradLab para reproduccion, evaluacion y generacion de replays (`gradlab play`).
- No soporta tool calling, agentes, multi-step reasoning general, vision fuera del emulador ni capacidades multilingues.

## Casos de uso
- Reproduccion de experimentos de RL: ejecutar `gradlab play` con el bundle para verificar los numeros reportados (305/310 despejes, 516,8 +/- 3,8 pasos por despeje) y auditar la receta `recipe.yaml`.
- Estudio comparativo de PPO + SIL: usar el checkpoint como referencia frente a variantes sin self-imitation learning sobre el mismo nivel y presupuesto de 14,9 millones de transiciones.
- Base para investigacion en robustez temporal: el muestreo uniforme de retardos iniciales de 0 a 30 frames lo convierte en un punto de partida para estudiar politicas tolerantes a latencias de accion.
- Generacion de videos de replay (`replay.mp4`) para demos de tecnicas de RL en entornos clasicos.
- Evaluacion de frameworks de RL reproducibles: sirve como benchmark ligero de GradLab u otros frameworks que importen el formato `model.zip`.
- Docencia en aprendizaje por refuerzo profundo: ejemplo minimo (repositorio de 0,1 GB) con metricas y trazabilidad completas (seeds, run ID, checkpoint ID).
- Prueba de conceptos de agentes basados en emulador NES, aunque limitada a un unico nivel y a la distribucion de retardos muestreada.

## Benchmarks y rendimiento
La model card no presenta comparativa con modelos externos, pero si un panel de evaluacion interno. Los datos reportados son:

| Metrica | Valor |
|---|---|
| Despejes en el panel de evaluacion | 305/310 (98,4 % +/- 1,7 pp) |
| Despejes con retardo inicial cero | 10/10 |
| Pasos de politica por despeje | 516,8 +/- 3,8 |
| Transiciones de entrenamiento | 14.909.440 |

No se han publicado resultados de benchmarks en la informacion disponible. Las metricas anteriores provienen del propio panel de seleccion del checkpoint, sin holdout independiente.

## Requisitos de hardware
- VRAM estimada: no disponible; no se publican parametros ni tamano de red, y el repositorio completo ocupa 0,1 GB, por lo que la inferencia cabe previsiblemente en cualquier GPU consumer y en CPU, aunque no se da una cifra oficial.
- GPU recomendadas: no especificadas; al no ser un modelo de lenguaje no requiere A100/H100.
- Cabe en GPU consumer: si, en principio, dado el tamano del bundle (0,1 GB), aunque no se confirma en la documentacion.
- Opciones de despliegue: `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level6-3'`; requiere un ROM de Super Mario Bros. NES obtenido legalmente y el entorno GradLab.
- Latencia y throughput: no disponibles. La unica cifra de coste por episodio es la longitud media de la politica por despeje (516,8 +/- 3,8 pasos).

## Comparativa con modelos similares
No disponible. La busqueda web y la model card no proporcionan modelos comparables de la misma tarea y libreria con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias
- Entrenado y evaluado exclusivamente en el nivel 6-3 de Super Mario Bros. NES; no generaliza a otros niveles ni juegos.
- Las metricas (305/310) proceden del propio panel de seleccion del checkpoint; no hay holdout independiente, por lo que el rendimiento en produccion puede ser inferior.
- No se especifica la arquitectura de red ni el numero de parametros, lo que dificulta la comparacion con otros trabajos.
- Requiere un ROM de Super Mario Bros. NES obtenido legalmente para ejecutarse.
- La licencia no esta disponible; el uso comercial o su redistribucion deben consultarse con el autor.
- No es un modelo de lenguaje ni un agente general: no soporta instrucciones en lenguaje natural, tool calling ni razonamiento simbolico.
- La evaluacion se realizo con politica estocastica congelada y diez semillas de accion; no se detalla el comportamiento con otra politica de exploracion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level6-3
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Codigo de entrenamiento (runtime source): https://github.com/tsilva/gradlab/tree/3db4f5bf2e3e4505bc0cbc030971361429acfabd
- Archivo de la run privada verificada: https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/7fb7f0bd6bfd9b46d198503394e2c218b14582b2/gradlab-66b4c63e315a1b3ae60b965be7f8acca.tar.zst
- Coleccion de politicas Mario: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
