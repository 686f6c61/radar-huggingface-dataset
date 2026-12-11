# youttiao/microduck-expressive-cmu01t01playgroundjump-hd1910

## Resumen

El modelo `youttiao/microduck-expressive-cmu01t01playgroundjump-hd1910` es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una red neuronal exportada a ONNX que mapea observaciones de 61 dimensiones a 14 acciones de control a 50 Hz, pensada para ejecutar una rutina episódica de salto y retorno a la postura de pie sobre el robot físico.

La política es episódica: se ejecuta durante 26,92 segundos de movimiento efectivo dentro de una fase de 38,457143 segundos que el daemon del robot controla externamente. Se publica en el slot `ground_pick` del sistema de políticas de microduck, lo que implica que sustituye a la política oficial de recogida del suelo y que el parámetro `ground_pick_period` de la configuración del robot debe ajustarse exactamente al valor de entrenamiento para que la ejecución sea correcta.

El interés de esta ficha es limitado para el público general de IA, pero resulta relevante como ejemplo de despliegue de políticas RL en robótica de bajo coste: un único artefacto ONNX autocontenido (con normalizador de observaciones embebido), un manifiesto de configuración versionado y una integración directa con el daemon del robot mediante `robotctl`. El repositorio tiene un tamaño de 0,0 GB según Hugging Face y acumula 32 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (detalles de capas no disponibles), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso de control |
| Tipos de cuantizacion | no disponible (se distribuye como `policy.onnx`, presumiblemente FP32) |
| Idiomas soportados | no aplica (modelo de control motor, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas de microduck |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Duracion del episodio | 26,92 s de movimiento; fase de 38,457143 s |
| Slot de política | `ground_pick` |
| Libreria | `microduck` |
| Pipeline | `robotics` |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red (número de capas, anchura, tipo de activaciones). Lo que sí se especifica es el contrato de entrada y salida: 61 valores de observación por paso, 14 acciones de control, a 50 Hz, con un normalizador de observaciones integrado en el propio `policy.onnx`, de modo que el consumidor debe alimentar observaciones en crudo. La política es episódica y devuelve al robot a una postura de pie al finalizar.

El entrenamiento se realizó con el framework de RL de microduck (`pollen-robotics/microduck_rl`, rama `develop`, commit `93a150cea`), bajo la tarea `Mjlab-Expressive-Cmu01T01PlaygroundJump-MicroDuck-HD1910`, en la ejecución `2026-12-08_04-43-26_expressive_cmu01t01playgroundjump_hd1910`, a partir del checkpoint 999. El periodo de fase de entrenamiento fue de 38,457143 s, leído de `params/env.yaml` y coincidente con `command.period_s`. No se especifican el número total de pasos de entrenamiento, la composición del dataset de simulación, ni si se aplicaron técnicas de regularización o domain randomization más allá de lo implícito en el pipeline `Mjlab`.

## Capacidades

- Ejecución de una rutina episódica de salto y retorno a postura de pie sobre el robot microduck.
- Control motor a 50 Hz con 14 acciones y observaciones de 61 dimensiones.
- Autocontención: el normalizador de observaciones está embebido en el ONNX, sin pasos de preprocesado externos.
- Integración con el daemon del robot mediante `robotctl policy load` en el slot `ground_pick`.
- Sincronización de fase mediante el parámetro externo `ground_pick_period`, que debe coincidir con el periodo de entrenamiento.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades multilingües ni modo de razonamiento. Es exclusivamente una política de control.

## Casos de uso

- Demostración de locomoción expresiva en robótica de bajo coste: la política ejecuta un salto con retorno a postura estable, útil para vídeos de divulgación, ferias y demostraciones docentes con el microduck.
- Investigación en aprendizaje por refuerzo sim-a-real: sirve como referencia reproducible de un pipeline completo (entrenamiento en `microduck_rl`, exportación ONNX, despliegue en robot) para estudiar transferencia y sensibilidad a parámetros de fase.
- Pruebas de integración del daemon de microduck: al ocupar el slot `ground_pick`, permite validar el flujo de configuración `allow_community`, la carga de políticas de comunidad y el manejo de periodos de fase no estándar.
- Benchmarking de robustez frente a desajustes de fase: comparar el comportamiento con `ground_pick_period` correcto frente a valores alterados documenta empíricamente la sensibilidad de políticas episódicas a la sincronización temporal.
- Educación en robótica: material práctico para explicar observaciones, acciones, frecuencia de control y normalización embebida en un artefacto ONNX ejecutable en hardware real.
- Base para fine-tuning o reentrenamiento: el manifiesto y la referencia al repositorio de entrenamiento permiten reutilizar la configuración como punto de partida para nuevas habilidades en el mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo muy pequeño que probablemente quepa en cualquier GPU consumer e incluso pueda ejecutarse en CPU.
- GPU recomendadas: no disponibles; por el tamaño del artefacto, cualquier GPU moderna (RTX 4090, A100, H100) es sobredimensionada. La ejecución real ocurre en el cómputo a bordo del robot microduck.
- GPU consumer: presumiblemente sí en cualquier GPU consumer, aunque el dato no está confirmado en la información proporcionada.
- Opciones de despliegue: ONNX Runtime (formato nativo `policy.onnx`) y el daemon de microduck mediante `robotctl policy load ground_pick youttiao/microduck-expressive-cmu01t01playgroundjump-hd1910`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la política opera a 50 Hz (20 ms por paso de control); no se proporcionan cifras de latencia de inferencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / contrato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| youttiao/microduck-expressive-cmu01t01playgroundjump-hd1910 | Política RL para microduck (ONNX) | no disponible | 61 obs / 14 acciones a 50 Hz | no disponible | Hugging Face, 32 descargas |
| Política oficial `ground_pick` de microduck | Política RL para microduck | no disponible | contrato microduck | no disponible | distribuida con el robot |
| Otras políticas de comunidad en el slot `ground_pick` | Políticas RL para microduck | no disponible | contrato microduck | variable | Hugging Face (comunidad) |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- El parámetro `ground_pick_period` debe fijarse exactamente en `38.457143` en la configuración del robot; no se lee del `manifest.json`. Un valor de `0` hace que la fase salte el retorno y el movimiento no se ejecute; un valor negativo impide que la recogida termine y deja el robot bloqueado en la postura de alcance; un valor mucho mayor alimenta a la red con fases no vistas y puede provocar fallos, cojera o caída.
- La política es episódica y sustituye a la política oficial de `ground_pick`; su uso implica que la función de recogida del suelo del robot queda reemplazada por esta rutina de salto.
- Licencia no disponible: no puede confirmarse el permiso para uso comercial ni para redistribución.
- Sin datos de sesgos, alucinación o multilingüismo aplicables, al no ser un modelo generativo. El riesgo principal es físico: ejecución incorrecta con posible daño al robot o a su entorno.
- No se documentan métricas de robustez sim-a-real, tolerancia a perturbaciones ni comportamiento ante terreno irregular.
- El repositorio tiene 0,0 GB y 0 likes; la madurez y el soporte de la comunidad son mínimos.
- Requiere `allow_community = true` en la configuración del robot para cargar políticas de comunidad, lo que implica un cambio en la política de seguridad por defecto del daemon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-expressive-cmu01t01playgroundjump-hd1910
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `develop`, commit `93a150cea`); URL no proporcionada en la información disponible.
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon; URL no proporcionada en la información disponible.
