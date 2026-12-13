# wentywenty/roboparty-action-rpo-dance0

## Resumen

RPO Dance 0 es una política de control motriz para el robot humanoide `rpo` (23 grados de libertad), empaquetada como un modelo ONNX que mapea observaciones (`obs`) a acciones (`actions`) a una frecuencia de 250 Hz. Lo publica el usuario wentywenty bajo el paraguas del ecosistema Robopoly, un formato de distribución de "acciones" o habilidades para robots que se instala, verifica y revierte mediante una CLI (`robopoly action install/verify/rollback`). No es un modelo de lenguaje ni un modelo fundacional generativo: es un controlador específico para ejecutar una coreografía de baile (`dance0`).

El modelo se distribuye como un único artefacto ONNX (`models/policy_dance0.onnx`) acompañado de una configuración de inferencia (`configs/dance0.yaml`) y los datos de movimiento de referencia (`motions/dance0.npz`). Su relevancia es acotada pero interesante para quien trabaje en robótica humanoide: muestra el patrón de empaquetado y versionado de políticas de control como artefactos reproducibles, con metadatos de seguridad (`S2`), trazabilidad de origen (commit `ee9174c` del repositorio `Roboparty/roboparty_inference`) y verificación por hash SHA256 del peso.

Se trata de un artefacto en fase de pilotaje público: el repositorio pesa 0.0 GB según los metadatos de Hugging Face, no tiene descargas ni likes, y la propia model card advierte de que la licencia de los pesos está pendiente de confirmación y de que cualquier previsualización disponible corresponde a simulación, no a comportamiento real en hardware. Cualquier evaluación debe hacerse con esa cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control motriz exportada a ONNX; no se detalla la red subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de control, no de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | other (código GPL-3.0-only; pesos con licencia pendiente de confirmación) |
| Formato de pesos | ONNX (`models/policy_dance0.onnx`) |
| Robot objetivo | `rpo`, 23 DOF |
| Frecuencia de inferencia | 250 Hz |
| Entrada / salida | `obs` → `actions` |
| Nivel de seguridad declarado | S2 |
| Hash SHA256 del peso | a7ecbeeaa8484faf3e169fecfcd1d8c4d64afa88fc43610bd544a70c6e3d30ea |
| Libreria | onnxruntime |
| Pipeline declarado | robotics |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de la política. La model card no describe el tipo de red (MLP, transformer, política recurrente, etc.), el número de parámetros, el algoritmo de entrenamiento ni el volumen o composición de los datos de entrenamiento. El nombre del artefacto incluye el término "rpo", que coincide con el identificador de la familia de robots (`rpo`) y con el prefijo del repositorio de origen (`Roboparty/roboparty_inference`); no hay información adicional que permita confirmar si se refiere a un algoritmo concreto de optimización de políticas.

Lo que sí está documentado es el contrato de ejecución: la política consume un vector de observaciones y produce un vector de acciones a 250 Hz, con los datos de movimiento de referencia almacenados en `motions/dance0.npz` y la configuración de inferencia en `configs/dance0.yaml`. La trazabilidad del artefacto está garantizada mediante el commit de origen y el hash SHA256 del peso, lo que permite reproducibilidad y auditoría del binario distribuido. No hay información sobre innovaciones técnicas como decodificación especulativa, atención lineal o mecanismos equivalentes, que por otra parte no aplican a este tipo de controlador.

## Capacidades

- Ejecución de una coreografía de baile predefinida (`dance0`) sobre el robot humanoide `rpo` de 23 DOF.
- Generación de acciones motrices a partir de observaciones a 250 Hz, adecuada para bucles de control en tiempo real.
- Integración con el ecosistema Robopoly mediante instalación, verificación y rollback versionados (`@v1.0.0`).
- Verificación de integridad del artefacto por hash SHA256.
- Clasificación de seguridad `S2`, que exige confirmación humana y condiciones de entorno controladas antes de la ejecución.
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modos de pensamiento: es un controlador específico de una tarea.

## Casos de uso

- Demostraciones de robótica humanoide en ferias y eventos: la política reproduce una coreografía de baile pregrabada sobre el robot `rpo`, lo que permite mostrar capacidades de coordinación motriz sin desarrollo adicional de control.
- Validación de la cadena de herramientas Robopoly: sirve como artefacto de referencia para probar el flujo `install` → `verify` → `rollback` en un entorno de integración continua de habilidades robóticas.
- Pruebas de banco de un robot `rpo` antes de desplegar políticas propias: al ser una política conocida y versionada, permite comprobar que el bus CAN, la alimentación y la realimentación de sensores funcionan correctamente.
- Investigación en reproducción de movimientos: los datos en `motions/dance0.npz` y la configuración `dance0.yaml` permiten estudiar cómo se mapea una referencia de movimiento a acciones ejecutables a 250 Hz.
- Formación y documentación interna de equipos de robótica: el artefacto ilustra el patrón de empaquetado de políticas con metadatos de seguridad, licencia y trazabilidad, útil como plantilla para políticas propias.
- Evaluación comparativa de controladores en simulación: al ser un ONNX ejecutable con onnxruntime, puede cargarse en un simulador del robot `rpo` para comparar su comportamiento con otras políticas antes de pasar a hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio figura como 0.0 GB y no se documenta el número de parámetros de la política, por lo que no puede estimarse con rigor.
- GPU recomendadas: no disponibles. Al ser un controlador a 250 Hz, la latencia del bucle de control es el requisito dominante, no el rendimiento en cómputo masivo; una política de este tipo suele ejecutarse en CPU o en GPUs de gama baja, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada. No se especifica si el artefacto ONNX requiere aceleración por GPU o si está pensado para ejecución en la CPU del propio robot.
- Opciones de despliegue: onnxruntime (librería declarada) y la CLI de Robopoly (`robopoly action install/verify/rollback`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la frecuencia de operación declarada es de 250 Hz (periodo de 4 ms por ciclo de control); no se publican mediciones de latencia real ni de throughput.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada políticas comparables para el robot `rpo` ni artefactos equivalentes del ecosistema Robopoly con los que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La licencia de los pesos está pendiente de confirmación ("other"); el código es GPL-3.0-only. No debe asumirse uso comercial permitido hasta que el autor lo aclare.
- El modelo está en fase de pilotaje público en Hugging Face, con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción.
- Solo se garantiza compatibilidad con el robot `rpo` de 23 DOF; usarlo en otra máquina o con otra configuración de grados de libertad no está soportado.
- La clasificación de seguridad `S2` implica riesgo: la model card exige confirmación humana antes de habilitar el movimiento, soporte fiable, parada de emergencia accesible, limitación de corriente y realimentación CAN correcta. Los movimientos de riesgo solo deben ejecutarse con el área despejada y confirmación manual.
- Cualquier previsualización disponible corresponde a simulación y no representa el comportamiento real en hardware.
- No hay información sobre sesgos, alucinación o limitaciones de contexto en el sentido habitual, porque no es un modelo generativo; el riesgo relevante es de comportamiento físico inseguro o divergencia entre simulación y realidad.
- El repositorio figura con tamaño 0.0 GB en los metadatos, lo que puede indicar que el artefacto no está efectivamente alojado o que los metadatos no reflejan su contenido; conviene verificar la descarga antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wentywenty/roboparty-action-rpo-dance0
- Repositorio de origen: `Roboparty/roboparty_inference` (commit `ee9174c`), referencia citada en la model card; no se proporciona URL directa.
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
