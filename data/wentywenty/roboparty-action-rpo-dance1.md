# wentywenty/roboparty-action-rpo-dance1

## Resumen

RPO Dance 1 es una política de control motriz para el robot humanoide `rpo`, distribuida como artefacto ONNX dentro del ecosistema Robopoly. No es un modelo de lenguaje ni un modelo generativo de propósito general: es una política de acciones entrenada para ejecutar una coreografía de baile concreta sobre un robot humanoide de 23 grados de libertad (DOF). El autor es el usuario de Hugging Face `wentywenty`, y el modelo se publica como piloto público de validación de la infraestructura de distribución de acciones Robopoly.

La relevancia del artefacto es fundamentalmente de infraestructura: demuestra un flujo de instalación, verificación y rollback de políticas robóticas mediante la CLI `robopoly`, con metadatos de seguridad (nivel S2), hash SHA256 de los pesos y trazabilidad hasta un commit concreto del repositorio upstream `Roboparty/roboparty_inference`. El repositorio tiene un tamaño de 0.0 GB, lo que sugiere que los pesos no están efectivamente alojados o que el contenido es mínimo.

No hay información sobre arquitectura interna de la red, número de parámetros, datos de entrenamiento ni resultados de benchmarks. La model card está mayoritariamente en chino y se limita a parámetros de ejecución y advertencias de seguridad. Todo lo que no figure explícitamente en esa información se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control motriz exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada `obs`, salida `actions`) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de control robótico, no lingüístico) |
| Licencia | código GPL-3.0-only; pesos `other` (licencia pendiente de confirmar) |
| Formato de pesos | ONNX (`models/policy_dance1.onnx`) |
| Frecuencia de inferencia | 250 Hz |
| Robot objetivo | `rpo`, 23 DOF |
| Nivel de seguridad | S2 |
| Entrada / salida | `obs` → `actions` |
| Datos de movimiento | `motions/dance1.npz` |
| Config de inferencia | `configs/dance1.yaml` |
| Runtime | onnxruntime |
| SHA256 de pesos | `125ce95a02a688e031548a09e29ac1d7df07cbfa8145fc99dd39c78475fffeb0` |
| Commit upstream | `ee9174c` (Roboparty/roboparty_inference) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de la política. El artefacto se distribuye como grafo ONNX ejecutable con onnxruntime, con una interfaz de observaciones (`obs`) a acciones (`actions`) a 250 Hz. Por el contexto (política de imitación de movimientos para humanoide con 23 DOF y datos de referencia en `motions/dance1.npz`), es plausible que se trate de una política entrenada por imitación de una captura de movimiento, pero esto no está confirmado en la información proporcionada.

Tampoco se documentan el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF/DPO (no aplicable en este dominio) ni innovaciones técnicas como decodificación especulativa o atención lineal. El único dato de trazabilidad es el commit upstream `ee9174c` en `Roboparty/roboparty_inference`, ruta `robots/rpo/models/policy_dance1.onnx`.

## Capacidades

- Ejecución de una coreografía de baile concreta (`dance1`) sobre el robot humanoide `rpo` de 23 DOF.
- Inferencia en tiempo real a 250 Hz mediante onnxruntime.
- Interfaz estandarizada de observaciones a acciones compatible con la CLI Robopoly.
- Instalación, verificación de integridad y rollback gestionados por `robopoly action`.
- Verificación criptográfica de pesos mediante SHA256.
- Clasificación de riesgo de la acción en nivel S2.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Validación de la cadena de distribución Robopoly: instalar la política con `robopoly action install`, verificar el hash con `robopoly action verify` y probar el rollback, como ensayo de un pipeline de despliegue de políticas robóticas antes de llevar acciones críticas a producción.
- Demostración de baile en ferias y eventos: el robot `rpo` ejecuta `dance1` como animación de escaparate, con el nivel de seguridad S2 y supervisión humana según exige la model card.
- Prueba de integración de onnxruntime en el stack de control del robot: sirve como referencia de una política ONNX a 250 Hz para medir latencia del runtime en el hardware real del `rpo`.
- Benchmark interno de repetibilidad: al ser una acción fija y verificable por hash, permite comparar comportamiento entre versiones de firmware o de runtime sin variabilidad de política.
- Formación de operadores: uso en entorno controlado para que el personal practique los protocolos de habilitación, confirmación manual y parada de emergencia exigidos por el nivel S2.
- Verificación de compatibilidad mecánica: comprobar que el robot `rpo` con 23 DOF ejecuta la secuencia sin alcanzar límites articulares problemáticos, antes de autorizar acciones de mayor riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de seguimiento de trayectoria, error articular, tasa de éxito ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.0 GB y no se documenta el tamaño del grafo ONNX ni de los pesos.
- GPU recomendadas: no disponible. El modelo está pensado para ejecutarse en el ordenador de control del robot `rpo`, no necesariamente en GPU de centro de datos.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamaño del modelo; al ser una política de control a 250 Hz, es habitual que este tipo de redes quepa en GPU integradas o de gama baja, pero no hay dato que lo confirme.
- Opciones de despliegue: onnxruntime (runtime declarado en la librería del repo) y la CLI `robopoly` para instalación y verificación.
- Latencia y throughput: la frecuencia objetivo es 250 Hz (periodo de 4 ms por ciclo de inferencia); no se documenta la latencia real medida.
- Requisitos de seguridad en el despliegue: soporte fiable del robot, parada de emergencia accesible, limitación de corriente y bus CAN con realimentación correcta.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada políticas comparables del mismo ecosistema, ni datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- Licencia de pesos pendiente de confirmación (`other`); el código es GPL-3.0-only. No se garantiza el uso comercial de los pesos.
- Modelo en fase de piloto público en Hugging Face; no debe tratarse como artefacto estable de producción.
- Solo se garantiza compatibilidad con el robot `rpo` de 23 DOF; su uso en otra plataforma no está soportado.
- Acción clasificada como S2: requiere confirmación humana explícita, espacio despejado y parada de emergencia accesible antes de ejecutarse.
- Instalar no equivale a habilitar: la habilitación debe confirmarla el usuario.
- Las previsualizaciones, si existen, pueden ser de simulación y no representan el comportamiento real en el robot físico.
- No hay información sobre sesgos, alucinación ni limitaciones idiomáticas porque el modelo no es lingüístico; el riesgo relevante es de seguridad física, no de contenido.
- El tamaño de 0.0 GB del repositorio plantea dudas sobre si los pesos están efectivamente disponibles; conviene verificar la integridad con el SHA256 publicado antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wentywenty/roboparty-action-rpo-dance1
- Repositorio upstream: `Roboparty/roboparty_inference` (commit `ee9174c`, ruta `robots/rpo/models/policy_dance1.onnx`); no se proporciona URL directa en la información disponible.
- No se han encontrado en la información proporcionada papers, blogs, demos ni repositorios adicionales.
