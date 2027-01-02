# ryanshuo/ecm2027-chamber-service-policy

## Resumen

`ecm2027-chamber-service-policy` es una política de robótica encarnada publicada por el usuario de Hugging Face `ryanshuo` para la pista de simulación del Singapore Embodied AI Challenge for Manufacturing (ECM 2027), concretamente para la tarea `ChamberServiceTask` sobre el robot `Galbot-Mobile`. No es un modelo de lenguaje, sino un artefacto de despliegue: una imagen Docker `linux/amd64` completamente offline que actúa como cliente gRPC del simulador (`ecm27.policy.v1.Policy`, métodos `GetObservation` y `Step`) y devuelve acciones continuas de 19 dimensiones en el marco de la raíz del robot.

La política combina un codificador visual multi-vista basado en ResNet-18 con un Transformer CVAE-ACT de 34,69 millones de parámetros, entrenado exclusivamente con los episodios `batch1`, `batch3` y `batch4` del conjunto `sgeaichallenge/ecm2027_sim_data/Roco_ChamberTask_LeRobot_v30/` a 50 Hz, sin episodios de `batch2`. Se complementa con un controlador híbrido en bucle cerrado que usa únicamente cámaras y propiocepción, sin estado privilegiado.

Su relevancia radica en que prioriza la eficiencia de recursos: funciona solo en CPU (PyTorch 2.6.0+cpu), no consume VRAM y libera por completo la GPU para Isaac Sim, con unos 650 MB de memoria residente máxima y menos de 5 ms por paso amortizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multi-view ResNet-18 + Transformer CVAE-ACT, con controlador híbrido en bucle cerrado |
| Parametros totales | 34,69 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia de texto) |
| Tipos de cuantizacion | No disponible; artefacto distribuido en `float32` para acciones y pesos del modelo dentro de la imagen Docker |
| Idiomas soportados | No disponible (política robótica, sin interfaz de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Imagen Docker `ecm27-policy:latest` sobre `linux/amd64`, empaquetada en `ecm27-policy.tar.gz` (354.171.685 bytes / 337,76 MiB) |

## Arquitectura y entrenamiento

La política es un ACT (Action Chunking Transformer) con componente CVAE: las observaciones RGB de varias vistas se procesan con un ResNet-18 compartido y se fusionan con la propiocepción y las órdenes de tarea en un Transformer que genera trozos de acción. El modelo tiene 34,69 M de parámetros y se entrenó a 50 Hz exclusivamente sobre `batch1`, `batch3` y `batch4` de `sgeaichallenge/ecm2027_sim_data/Roco_ChamberTask_LeRobot_v30/`, con cero episodios de `batch2`. No se menciona RLHF, DPO ni ningún otro ajuste por preferencias.

Sobre el modelo se añade un controlador híbrido cerrado (`ECM27_HYBRID_MODE=full`) que solo consume cámara y propiocepción: la pose de la base se estima mediante cinemática directa legal de Galbot (`joint_pos`, `eef_pos`, `eef_quat`) y los estados de esponja y tapa se perciben únicamente con las cámaras de cabeza y muñeca más `gripper_pos`. El espacio de acciones es de 19 dimensiones en `float32`, nunca truncado desde 20D, con cuaterniones `[x,y,z,w]` normalizados, comprobaciones de finitud y recorte estricto a ±10. El protocolo gRPC admite tamaño de lote dinámico `N` de 1 a 27, `reset(i)` independiente por entorno, límite de mensaje de 64 MiB y recuperación de tiempo de espera `FAILED_PRECONDITION`. Se verificó ejecución bajo `docker run --network=none` con `num_envs=1`, `num_envs=3` y 8 de 8 pruebas unitarias de protocolo y cinemática.

## Capacidades

- Generación de acciones de control continuo de 19D en el marco raíz del robot a partir de observaciones visuales multi-vista y propiocepción.
- Integración como cliente gRPC (`GetObservation` / `Step`) con el simulador de la pista de simulación ECM 2027.
- Procesamiento de lotes dinámicos de 1 a 27 entornos simultáneos con reinicio independiente por entorno.
- Estimación de pose de base mediante cinemática directa de Galbot, sin acceso a estado privilegiado.
- Percepción de estados de tarea (esponja, tapa) únicamente mediante RGB de cabeza y muñeca y `gripper_pos`.
- Operación completamente offline dentro de un contenedor Docker `linux/amd64`, sin conexión de red.
- Ejecución íntegra en CPU sin ocupar VRAM, pensada para coexistir con Isaac Sim en la misma máquina.

## Casos de uso

- Evaluación oficial en la pista de simulación de ECM 2027: se carga la imagen con `docker load` y se ejecuta como cliente gRPC contra el simulador, gestionando `num_envs` de 1 a 27 en paralelo.
- Entrenamiento y evaluación conjunta con Isaac Sim en una sola GPU: al no reservar VRAM, el simulador dispone del 100 % de la memoria gráfica mientras la política consume entre 2 y 4 GB de RAM de sistema.
- Experimentación local reproducible: el contenedor es autocontenido y offline, lo que permite validar protocolo, cinemática y política con `docker run --network=none` antes de enviar resultados.
- Investigación en robótica encarnada sobre entrenamiento sin estado privilegiado: útil para comparar políticas basadas solo en cámara y propiocepción frente a enfoques que leen el estado del simulador.
- Desarrollo de controladores híbridos: el modo `ECM27_HYBRID_MODE=full` sirve como referencia para combinar imitación con controladores de bucle cerrado.
- Integración en pipelines de validación automática: la latencia inferior a 5 ms por paso permitida la ejecución de barridos amplios de episodios en hardware de CPU modesto (2 vCPU mínimos).
- Pruebas de conformidad de espacio de acciones: su manejo de cuaterniones normalizados, recorte ±10 y nunca truncado desde 20D puede reutilizarse como plantilla de verificación en otros proyectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento reportados son operativos: carga en frío de aproximadamente 0,21–0,25 segundos, menos de 5 ms por paso amortizado en CPU x86_64, y 8 de 8 pruebas unitarias de protocolo y cinemática superadas.

## Requisitos de hardware

- VRAM: 0 GB; la imagen usa PyTorch 2.6.0+cpu.
- CPU: 4 núcleos recomendados (`OMP_NUM_THREADS=4`), mínimo 2 vCPU.
- RAM: 2 a 4 GB de sistema, con un pico residente aproximado de 650 MB.
- GPU recomendadas: ninguna requerida; la GPU queda libre para Isaac Sim (A100, H100, RTX 4090 o cualquier otra según el requisito del simulador, no especificado en la ficha).
- Cabe en cualquier GPU consumer porque no usa GPU.
- Despliegue: imagen Docker `ecm27-policy:latest` sobre `linux/amd64`, lanzada con `docker run --network <evaluator-network> -e ECM27_EVAL_ENDPOINT=simulator:50000 ecm27-policy:latest`; entrada por defecto `python -u -m ecm2027_policy.grpc_client`.
- Latencia y throughput: 0,21–0,25 s de carga en frío y menos de 5 ms por paso amortizado en CPU x86_64.

## Comparativa con modelos similares

No disponible. La ficha no incluye datos de otras políticas de la misma tarea o del mismo tamaño para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el artefacto permite uso comercial o redistribución.
- Política especializada en una sola tarea (`ChamberServiceTask`) y un solo robot (`Galbot-Mobile`); no es transferible sin reentrenamiento.
- Entrenada exclusivamente con `batch1`, `batch3` y `batch4`; el comportamiento frente a la distribución de `batch2` no está documentado.
- Solo se ha verificado bajo `docker run --network=none` con `num_envs=1`, `num_envs=3` y pruebas unitarias; no hay datos de robustez fuera de esa configuración.
- La licencia e integridad del artefacto dependen de verificar el SHA256 `30ac8828a7e04634a1b4452220b940105f234db646a56e11b79f857fbf361024`; debe comprobarse antes del despliegue.
- Depende de las 9 observaciones oficiales y de la cinemática directa de Galbot; si cambian las interfaces del simulador, el cliente gRPC puede dejar de funcionar.
- No incluye soporte de lenguaje ni capacidades multimodales generales, por lo que no debe evaluarse como un LLM.
- No hay resultados de benchmarks publicados que respalden el desempeño en la tarea.

## Enlaces

- Hugging Face: https://huggingface.co/ryanshuo/ecm2027-chamber-service-policy
- Conjunto de datos de entrenamiento citado: `sgeaichallenge/ecm2027_sim_data/Roco_ChamberTask_LeRobot_v30/` (no se proporcionó URL directa)
- Referencia del reto: Singapore Embodied AI Challenge for Manufacturing (ECM 2027), pista de simulación (no se proporcionó URL directa)
- Isaac Sim: simulador mencionado en la ficha, sin URL directa en la información disponible
