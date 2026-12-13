# wentywenty/roboparty-action-rpo-getup

## Resumen

RPO Getup es una política de control robótico entrenada para que un robot humanoide de la plataforma RPO se levante tras una caída. No es un modelo de lenguaje: es un artefacto de inferencia en formato ONNX que mapea observaciones (`obs`) a acciones motoras (`actions`) a una frecuencia de 250 Hz, pensado para ejecutarse en el bucle de control de un robot físico de 23 grados de libertad (DOF).

Lo publica el usuario wentywenty bajo el paraguas del ecosistema Roboparty, una infraestructura de distribución y verificación de acciones robóticas (instalación, verificación y rollback mediante el comando `robopoly action`). El modelo deriva del repositorio upstream `Roboparty/roboparty_inference`, en la ruta `robots/rpo/models/policy_getup.onnx`, con commit `ee9174c`.

Su relevancia es acotada pero concreta: las maniobras de recuperación tras caída son uno de los problemas más delicados en humanoides, porque exigen control dinámico fiable y tienen riesgo físico real. El autor clasifica la acción con nivel de seguridad `S2`, lo que implica que solo debe ejecutarse con el entorno despejado y confirmación humana. El repositorio está marcado como piloto público de Hugging Face y la licencia de los pesos está pendiente de confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control entrenada, exportada a ONNX; no se detalla la red subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de observaciones, no texto) |
| Tipos de cuantizacion | no disponible (se distribuye directamente como ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | código GPL-3.0-only; pesos `other` (pendiente de confirmar) |
| Formato de pesos | ONNX (`models/policy_getup.onnx`) |
| Entrada / salida | `obs` → `actions` |
| Frecuencia de inferencia | 250 Hz |
| Robot objetivo | RPO, 23 DOF |
| Nivel de seguridad | S2 |
| Runtime | onnxruntime |
| Tamaño del repo | 0.0 GB (según Hugging Face) |
| SHA256 de pesos | `4327d9400e38952e31b62df4db241bbe16bc3cfc36832998aae631d15375dfcd` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la política: no se especifica si es un MLP, una red recurrente o un transformer ligero, ni el número de parámetros. Lo que sí se conoce es el contrato de despliegue: un grafo ONNX con entrada de observaciones y salida de acciones, ejecutado a 250 Hz, lo que fija un presupuesto de cómputo por paso de 4 ms. Esa frecuencia es coherente con políticas de control entrenadas mediante aprendizaje por refuerzo (RL) y destiladas o exportadas para inferencia en tiempo real, aunque el autor no confirma el algoritmo.

Tampoco se detallan los datos de entrenamiento, el número de pasos de simulación, la composición del dataset ni si hubo ajuste fino sobre hardware real. El repositorio incluye un fichero de movimientos (`motions/getup.npz`) y un fichero de configuración de inferencia (`configs/getup.yaml`), que presumiblemente contienen la trayectoria de referencia y los parámetros de observación/acción (escalados, filtros, límites articulares), pero su contenido no está disponible en la información proporcionada. El tag `rpo` en el nombre sugiere que el entrenamiento se realizó específicamente para la morfología y la dinámica de la plataforma RPO.

## Capacidades

- Ejecución de una política de levantamiento tras caída para el robot humanoide RPO de 23 DOF.
- Inferencia en tiempo real a 250 Hz mediante ONNX Runtime.
- Mapeo directo de observaciones a acciones articulares (control de posición o torque, no especificado).
- Integración con el ecosistema Roboparty para instalación, verificación y rollback versionado (`@v1.0.0`).
- Reproducción de una secuencia de movimiento de referencia almacenada en `motions/getup.npz`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es exclusivamente una política motora.

## Casos de uso

- Recuperación autónoma tras caída en laboratorio: el robot ejecuta la política de levantamiento cuando el operador confirma el entorno despejado, reduciendo la intervención manual en sesiones de prueba repetidas.
- Validación de pipelines de control: sirve como caso de prueba end-to-end para verificar que la cadena de observación, inferencia ONNX a 250 Hz y envío de comandos por CAN funciona con latencias aceptables.
- Pruebas de seguridad y procedimientos de parada: al estar clasificado como S2, se usa para entrenar al equipo en protocolos de habilitación, límite de corriente y acceso a parada de emergencia antes de desplegar políticas de mayor riesgo.
- Benchmark interno de políticas de getup: comparar esta política frente a otras variantes del mismo robot en métricas de tiempo de levantamiento, consumo de par y estabilidad.
- Integración en simulación: cargar el ONNX en un simulador del modelo RPO para comprobar la reproducibilidad de la maniobra antes de pasarla a hardware real.
- Base para ajuste fino: partir de esta política como inicialización para entrenar variantes adaptadas a distintas condiciones de suelo o carga útil, siempre que la licencia de los pesos se aclare.
- Docencia e investigación en robótica humanoide: ejemplo reproducible de política de recuperación distribuida con verificación criptográfica de pesos (SHA256) y control de versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de tasa de éxito, tiempo de levantamiento, consumo energético ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0.0 GB y el grafo ONNX es presumiblemente muy pequeño, pero no se confirma.
- GPU recomendadas: no disponibles. Por la frecuencia de 250 Hz y el reducido tamaño aparente, es probable que la inferencia en CPU sea suficiente, pero el autor no lo especifica.
- ¿Cabe en GPU de consumo? No disponible como dato confirmado; por el tamaño del artefacto es plausible, pero no verificable con la información dada.
- Opciones de despliegue: ONNX Runtime (runtime declarado), integrado en la pila Roboparty mediante `robopoly action install` y `robopoly action verify`.
- Latencia y throughput: la única cifra publicada es la frecuencia de operación de 250 Hz (periodo de 4 ms por paso); no se detallan latencias medidas ni throughput en hardware concreto.
- Requisitos de plataforma física: robot RPO de 23 DOF, bus CAN operativo con realimentación correcta, soporte fiable, parada de emergencia accesible y limitación de corriente en la fuente de alimentación.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de levantamiento comparables ni datos de rendimiento que permitan una comparación rigurosa. Como referencia de categoría, existirían políticas de getup para otros humanoides (por ejemplo, plataformas tipo Unitree o Boston Dynamics), pero no se dispone de sus especificaciones en esta búsqueda y no se deben inferir cifras.

## Limitaciones y advertencias

- Licencia de pesos pendiente de confirmación: el autor indica explícitamente que la licencia de los pesos está por determinar y que el uso actual es solo para validación pública. No debe asumirse uso comercial permitido.
- El código se declara GPL-3.0-only, lo que impone obligaciones de copyleft si se integra en un producto.
- Solo se garantiza compatibilidad con el modelo de robot RPO y 23 DOF; usarla en otra morfología o configuración de articulaciones no está soportado.
- Clasificación de seguridad S2: maniobra de riesgo que requiere entorno despejado y confirmación humana antes de ejecutarse. Instalar no equivale a habilitar.
- Las previsualizaciones, si existen, pueden corresponder a simulación y no representan el comportamiento en hardware real.
- No hay datos publicados sobre tasa de éxito, robustez ante distintas superficies, tolerancia a perturbaciones ni comportamiento ante fallos de sensores.
- Riesgo de daño físico y material si se ejecuta sin soporte adecuado, sin parada de emergencia accesible o con realimentación CAN defectuosa.
- No es un modelo de lenguaje: no admite prompts, instrucciones en lenguaje natural ni razonamiento; cualquier expectativa en ese sentido es un error de categoría.
- Al ser un piloto público con 0 descargas y 0 likes en el momento del registro, carece de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wentywenty/roboparty-action-rpo-getup
- Repositorio upstream citado: `Roboparty/roboparty_inference` (ruta `robots/rpo/models/policy_getup.onnx`, commit `ee9174c`); no se proporciona URL directa en la información disponible.
- Documentación de Roboparty / comandos `robopoly action`: no disponible en la información proporcionada.
