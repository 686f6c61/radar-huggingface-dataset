# SorenShi/ReTone

## Resumen

ReTone es un conjunto de ficheros de modelo publicados en Hugging Face por SorenShi para la demo en navegador del proyecto ReTone ("Adapting Joint Impedance Beneath Frozen Humanoid Motion Trackers"). No es un modelo de lenguaje: son grafos ONNX de control robótico para un humanoide simulado Unitree G1, que combinan un rastreador de movimiento corporal completo congelado (SuperMimic o GEAR-SONIC) con un adaptador de impedancia articular entrenado por el autor.

El problema que resuelve es la rigidez del seguimiento de movimiento en humanoides: en lugar de reentrenar el rastreador, ReTone inserta un adaptador de impedancia por debajo del mismo, manteniendo las ganancias PD oficiales del tracker. La demo ejecuta estos grafos con ONNX Runtime Web y física MuJoCo compilada a WebAssembly, de modo que el repositorio actúa como artefacto de despliegue para una simulación interactiva, no como un controlador autónomo listo para producción.

Su relevancia es acotada pero concreta: muestra un patrón de adaptación modular (adaptador ligero sobre política congelada) aplicado a control de humanoides, con artefactos reproducibles y código de referencia en Python (`retone_deploy`). El repositorio ocupa 0,5 GB y no tiene descargas ni métricas de uso publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de control robótico exportadas a ONNX (rastreador de movimiento + adaptador de impedancia con estado recurrente y modelo directo nominal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; observación de 930 dimensiones y objetivo de 680 en el caso SuperMimic) |
| Tipos de cuantizacion | no disponible (grafos ONNX en precisión de exportación; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT para los adaptadores ReTone (`*/actor.onnx`, `*/fm.onnx`); pesos de los trackers bajo licencias de terceros (`mit-and-third-party`) |
| Formato de pesos | ONNX; checkpoints PyTorch en `deploy/v1.0.0/` |

## Arquitectura y entrenamiento

El repositorio contiene dos familias de artefactos. Por un lado, los rastreadores congelados: `supermimic/policy.onnx` es la exportación ONNX del checkpoint de la reproducción independiente CuboiLeo/SuperMimic-Reproduced (MIT), con observación de 930 dimensiones, objetivo de 680 y 29 acciones articulares; `sonic/model_decoder.onnx` y `sonic/model_encoder_g1.onnx` provienen de GEAR-SONIC (NVIDIA GR00T-WholeBodyControl), donde el encoder `g1` es un subgrafo del original y su salida es bit-idéntica en modo 0 (seguimiento de referencia) según el autor, verificado sobre 200 entradas.

Por otro lado, los adaptadores ReTone: para cada tracker se publican `actor.onnx` (un paso de control con estado recurrente de entrada y salida) y `fm.onnx` (modelo directo nominal). El adaptador se sitúa por debajo del tracker congelado y modula la impedancia articular manteniendo las ganancias PD oficiales del tracker. No se documentan en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se empleó RL, imitación o ajuste supervisado para entrenar los adaptadores.

## Capacidades

- Control de locomoción y seguimiento de movimiento de un humanoide Unitree G1 en simulación MuJoCo.
- Adaptación de impedancia articular bajo un rastreador congelado, sin reentrenar la política base.
- Ejecución en navegador mediante ONNX Runtime Web con física MuJoCo en WebAssembly.
- Dos backends de rastreo intercambiables: SuperMimic (reproducción independiente) y GEAR-SONIC (encoder `g1` y decoder de NVIDIA).
- Modelo directo nominal (`fm.onnx`) para predicción del siguiente estado dentro del bucle de control.
- No soporta generación de texto, código, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Demo interactiva en navegador: la página del proyecto descarga los ONNX y ejecuta la simulación con ONNX Runtime Web y MuJoCo en WebAssembly, permitiendo probar el adaptador de impedancia sin instalación local.
- Investigación en control de humanoides: comparar el comportamiento del tracker congelado con y sin el adaptador ReTone bajo las mismas ganancias PD, usando las mismas condiciones de referencia.
- Prototipado de adaptadores modulares: reutilizar el patrón actor + modelo directo nominal para adaptar otras políticas congeladas sin reentrenarlas.
- Integración en pipelines de simulación MuJoCo: cargar los grafos ONNX desde el paquete Python de referencia `retone_deploy` para reproducir los resultados de la demo fuera del navegador.
- Evaluación de exportaciones ONNX: el encoder `g1` de SONIC permite ejecutar solo la rama G1 del encoder original, útil para reducir el grafo en despliegues embebidos.
- Docencia y divulgación: ilustrar el acoplamiento entre rastreador de movimiento, adaptador de impedancia y ganancias PD en un caso reproducible y de código abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de verificación es que la salida del encoder `g1` de SONIC es bit-idéntica a la del grafo original de NVIDIA en modo 0, comprobado sobre 200 entradas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,5 GB en disco y los grafos están pensados para ejecutarse en navegador con ONNX Runtime Web.
- GPU recomendadas: no disponible; la demo está diseñada para ejecución en cliente (navegador) sin GPU dedicada documentada.
- Cabe en GPU de consumo: no disponible como requisito; el despliegue previsto es en navegador.
- Opciones de despliegue: ONNX Runtime Web (demo oficial), ONNX Runtime en Python mediante `retone_deploy`, y checkpoints PyTorch en `deploy/v1.0.0/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ReTone (SorenShi) | Adaptador de impedancia sobre trackers congelados (ONNX) | no disponible | no aplica | sin benchmarks publicados | MIT (adaptadores) + terceros | Hugging Face, 0 descargas, 1 like |
| SuperMimic-Reproduced (CuboiLeo) | Política de seguimiento de movimiento para humanoide | no disponible | no aplica | no disponible | MIT | GitHub |
| GEAR-SONIC (NVIDIA GR00T-WholeBodyControl) | Encoder/decoder de control corporal completo | no disponible | no aplica | no disponible | licencia de NVIDIA (no especificada aquí) | Repositorio de NVIDIA |

No se dispone de datos de parámetros ni de rendimiento de los tres proyectos en la información proporcionada, por lo que la comparación se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- Los grafos no son un controlador autónomo: requieren el ensamblado de observaciones, el estimador de estado embarcado, el contrato de comandos del adaptador y el robot simulado, implementados en `play/sim/*.js` y en el paquete Python `retone_deploy`.
- Los pesos de los trackers son de terceros y conservan sus propias licencias; el uso comercial de esos ficheros depende de los términos de SuperMimic-Reproduced y de NVIDIA, no de la licencia MIT de los adaptadores.
- El encoder `sonic/model_encoder_g1.onnx` solo cubre la rama `g1`; no sustituye al encoder completo con las ramas `teleop` y `smpl`.
- `supermimic/policy.onnx` es la exportación de una reproducción independiente, no los pesos originales de los autores de SuperMimic.
- No hay información sobre sesgos, alucinación o idiomas porque no es un modelo de lenguaje; los riesgos se limitan al ámbito del control robótico simulado.
- No se documentan métricas de éxito de la tarea, estabilidad del controlador ni resultados en hardware real; toda la evidencia es de simulación.
- El repositorio no tiene descargas registradas y la licencia se declara como "other" con nombre `mit-and-third-party`, lo que exige revisar el fichero `LICENSE` antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/SorenShi/ReTone
- Página del proyecto: https://sorenshi.github.io/retone-project-page/
- Demo en vivo: https://sorenshi.github.io/retone-project-page/play/
- Código: https://github.com/SorenShi/retone
- Reproducción de SuperMimic: https://github.com/CuboiLeo/SuperMimic-Reproduced
- GEAR-SONIC (NVIDIA GR00T-WholeBodyControl): repositorio de NVIDIA citado en la model card, sin URL explícita en la información disponible
