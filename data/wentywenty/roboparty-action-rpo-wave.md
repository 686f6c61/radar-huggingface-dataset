# wentywenty/roboparty-action-rpo-wave

## Resumen

RPO Wave es una política de control motriz para robots humanoides, empaquetada como un artefacto ONNX que ejecuta un gesto de saludo (wave) sobre la plataforma robótica `rpo` de Roboparty. No se trata de un modelo de lenguaje: es un controlador de acciones que mapea observaciones del robot (`obs`) a comandos de articulación (`actions`) a una frecuencia de 250 Hz, pensado para ejecutarse en el bucle de control de un humanoide de 23 grados de libertad (DOF).

El modelo se distribuye a través del ecosistema `robopoly`, un sistema de instalación y verificación de acciones robóticas con soporte de versionado y rollback. La política se acompaña de un fichero de configuración de inferencia (`configs/wave.yaml`) y de datos de movimiento (`motions/wave.npz`), lo que sugiere un flujo de despliegue empaquetado y reproducible.

Su relevancia es acotada y experimental: se publica como piloto público en Hugging Face, con la licencia de los pesos pendiente de confirmación y con la advertencia explícita de que las previsualizaciones, si existen, son de simulación y no garantizan el comportamiento en hardware real. Es un artefacto de robótica, no un modelo fundacional, y debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control motriz exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada `obs`, salida `actions`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | `other` (código GPL-3.0-only; pesos con licencia pendiente de confirmación) |
| Formato de pesos | ONNX (`models/policy_wave.onnx`) |

Otros datos técnicos declarados:

| Parametro | Valor |
|---|---|
| Mecanismo de inferencia | onnxruntime |
| Frecuencia de control | 250 Hz |
| Entrada / salida | `obs` → `actions` |
| Máquina objetivo | `rpo` (Roboparty) |
| Grados de libertad (DOF) | 23 |
| Nivel de seguridad | S1 |
| Configuración de inferencia | `configs/wave.yaml` |
| Datos de movimiento | `motions/wave.npz` |
| SHA256 de pesos | `d9134fc42cfa3c08267faa33b99145828c25630017f69ac6beec257a3c6a021f` |
| Commit upstream | `ee9174c` |
| Tamaño del repo | 0.0 GB (según Hugging Face) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la política. Se sabe que el artefacto desplegable es un grafo ONNX (`policy_wave.onnx`) ejecutado mediante onnxruntime, con una interfaz de entrada de observaciones (`obs`) y salida de acciones (`actions`) a 250 Hz, lo que es coherente con una política de control reactiva típica en robótica de piernas y brazos. El número de parámetros, las capas, el tipo de red (MLP, transformer, política de difusión u otra) y el algoritmo de entrenamiento no se especifican en la model card.

Tampoco se documentan el volumen de datos de entrenamiento, la composición del dataset, ni si hubo aprendizaje por refuerzo, imitación o ajuste fino con preferencias. El nombre del repositorio incluye el término `rpo`, que aparece también como etiqueta y como nombre de la máquina objetivo, pero la model card no desarrolla su significado ni el proceso de entrenamiento asociado. Los datos de movimiento incluidos (`motions/wave.npz`) sugieren una referencia cinemática del gesto, sin que se detalle si se usaron para entrenamiento, para reproducción o para validación.

## Capacidades

- Ejecución de un gesto de saludo (wave) sobre el humanoide `rpo` de 23 DOF.
- Generación de comandos de acción a partir de observaciones del robot a 250 Hz.
- Inferencia portable vía ONNX Runtime, sin dependencia de frameworks de deep learning completos.
- Integración con el sistema de paquetes `robopoly` para instalación, verificación y rollback de la acción.
- Clasificación de seguridad S1, con requisitos de confirmación humana antes de la ejecución.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni soporte multilingüe, al no ser un modelo de lenguaje.

## Casos de uso

- Demostración de saludo en un humanoide `rpo`: la política reproduce el gesto `wave` a 250 Hz, adecuada para presentaciones públicas y validación de la cadena de control en el robot.
- Prueba de integración del pipeline `robopoly`: instalar, verificar y ejecutar la acción permite validar el flujo completo de despliegue de políticas en la plataforma antes de pasar a acciones de mayor riesgo.
- Validación en simulación previa a hardware: al ser un artefacto ONNX con configuración YAML asociada, se puede cargar en un entorno simulado del modelo `rpo` para comprobar la interfaz `obs` → `actions` sin riesgo físico.
- Verificación de compatibilidad de DOF y cinemática: sirve para comprobar que un robot de 23 DOF con la configuración declarada responde correctamente a una política empaquetada.
- Banco de pruebas de latencia y determinismo: con una frecuencia de 250 Hz y ejecución ONNX, es útil para medir el coste de inferencia por ciclo en la electrónica de control del robot.
- Base para desarrollo de nuevas acciones: el paquete incluye configuración y datos de movimiento, por lo que puede servir como plantilla para crear y versionar otras políticas con el mismo formato.
- Rollback y control de versiones en flotas: el comando `robopoly action rollback` permite revertir a una versión anterior de la acción, útil en entornos de validación con varios robots.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0.0 GB según Hugging Face, lo que sugiere un artefacto de pesos muy pequeño, pero no se confirma el tamaño exacto del fichero ONNX.
- GPU recomendadas: no disponible. Al ejecutarse con onnxruntime, puede correr en CPU o en GPU compatibles con ONNX Runtime, pero no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No disponible con certeza; por el tamaño declarado del repositorio es probable que sí, pero no se confirma.
- Opciones de despliegue: onnxruntime (librería declarada), con integración en el sistema `robopoly` mediante `robopoly action install`, `robopoly action verify` y `robopoly action rollback`.
- Latencia y throughput: la frecuencia de control declarada es de 250 Hz, es decir, un ciclo de 4 ms por paso de inferencia; no se publican medidas reales de latencia ni de throughput.
- Requisitos de seguridad: soporte mecánico fiable, parada de emergencia accesible, limitación de corriente en la alimentación y realimentación CAN operativa antes de ejecutar la acción.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de acción comparables ni datos de rendimiento que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia de los pesos está pendiente de confirmación (`other`); el código se declara GPL-3.0-only. No se garantiza el uso comercial de los pesos.
- Publicación en fase de piloto público en Hugging Face; el propio autor indica que los pesos están pendientes de confirmación.
- Las previsualizaciones, si existen, son de simulación y no representan el comportamiento en hardware real.
- Solo se garantiza compatibilidad con la máquina `rpo` y 23 DOF; su uso en otras plataformas no está soportado.
- Nivel de seguridad S1: la instalación no implica habilitación; se requiere confirmación humana antes de ejecutar y, en acciones de riesgo, despejar el entorno.
- Requiere condiciones físicas específicas: soporte fiable, parada de emergencia accesible, limitación de corriente y realimentación CAN correcta.
- No hay información sobre sesgos, alucinación o comportamiento fuera de distribución, al no ser un modelo generativo de lenguaje.
- No se documentan límites de contexto ni de idioma porque no aplican.
- Ausencia de benchmarks y de métricas de éxito del gesto impide evaluar su robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wentywenty/roboparty-action-rpo-wave
- Repositorio upstream declarado: `Roboparty/roboparty_inference`, ruta `robots/rpo/models/policy_wave.onnx`, commit `ee9174c` (no se proporciona URL directa en la información disponible).
