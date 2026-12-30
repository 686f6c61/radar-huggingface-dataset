# ryanshuo/ecm2027-chamber-service-policy

## Resumen

`ecm2027-chamber-service-policy` es una política de control robótico desarrollada por el usuario `ryanshuo` para el track de simulación del Singapore Embodied AI Challenge for Manufacturing (ECM 2027), concretamente para la tarea `ChamberServiceTask` sobre el robot `Galbot-Mobile`. Se distribuye como imagen Docker autocontenida y 100 % offline para `linux/amd64`, con el modelo y su cliente gRPC empaquetados en un archivo de 337,77 MiB.

El sistema no es un modelo de lenguaje: combina una política CVAE-ACT de 34,69 millones de parámetros (ResNet-18 multi-vista más Transformer) con un controlador híbrido de lazo cerrado que usa únicamente cámaras y propiocepción. La política se entrenó exclusivamente sobre los lotes `batch1`, `batch3` y `batch4` del dataset `sgeaichallenge/ecm2027_sim_data/Roco_ChamberTask_LeRobot_v30/`, a 50 Hz.

Su relevancia práctica es doble: por un lado, cumple el protocolo oficial `ecm27.policy.v1.Policy` con acciones nativas de 19 dimensiones; por otro, todo el cómputo corre en CPU (0 GB de VRAM, menos de 5 ms por paso amortizado), lo que deja toda la GPU libre para el simulador Isaac Sim.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 multi-vista + Transformer CVAE-ACT (política de imitación) con controlador híbrido de lazo cerrado |
| Parametros totales | 34,69 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de acciones; ventana de observación no especificada) |
| Tipos de cuantizacion | no disponible (ejecución en PyTorch `torch==2.6.0+cpu`) |
| Idiomas soportados | no disponible (modelo robótico, sin salida de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | imagen Docker `ecm27-policy:latest` (archivo `ecm27-policy.tar.gz`, 354.172.436 bytes); formato interno de pesos no disponible |

## Arquitectura y entrenamiento

La política emplea un codificador visual ResNet-18 aplicado a múltiples vistas de cámara y un Transformer CVAE-ACT que genera acciones continuas. El espacio de acciones es de 19 dimensiones en el marco raíz del robot (`float32`), con cuaterniones `[x,y,z,w]` normalizados, comprobaciones de finitud y recorte estricto al rango ±10. El protocolo gRPC oficial (`GetObservation` / `Step`) admite tamaño de lote dinámico N de 1 a 27, `reset(i)` independiente por entorno y recuperación de timeouts mediante `FAILED_PRECONDITION`. El límite de mensaje es de 64 MiB.

El entrenamiento se realizó únicamente con los lotes `batch1`, `batch3` y `batch4` del dataset `sgeaichallenge/ecm2027_sim_data/Roco_ChamberTask_LeRobot_v30/` a 50 Hz, con cero episodios de `batch2`. Junto con la política se ejecuta un controlador híbrido de lazo cerrado (`ECM27_HYBRID_MODE=full`) que solo consume las 9 observaciones oficiales: la pose base se estima mediante cinemática directa legal de Galbot (`joint_pos`, `eef_pos`, `eef_quat`) y los estados de esponja y tapa se perciben desde las cámaras RGB de cabeza y muñeca más `gripper_pos`. No se registra uso de estado privilegiado en ningún punto.

## Capacidades

- Generación de acciones continuas de 19 dimensiones en el marco raíz del robot para la tarea `ChamberServiceTask`.
- Percepción visual multi-vista (cámaras de cabeza y muñeca) junto con propiocepción (`joint_pos`, `eef_pos`, `eef_quat`, `gripper_pos`).
- Control de lazo cerrado híbrido que combina la política aprendida con lógica de control determinista.
- Inferencia por lotes dinámicos (N de 1 a 27) y reinicio independiente por entorno.
- Ejecución completamente offline (`docker run --network=none` verificado).
- Recuperación ante timeouts de reloj de pared mediante `FAILED_PRECONDITION`.
- No soporta generación de texto, tool calling, razonamiento multilingüe, visión generalista ni modo de pensamiento.

## Casos de uso

- Evaluación en el track de simulación ECM 2027: se carga como contenedor Docker y se conecta al simulador mediante `ECM27_EVAL_ENDPOINT` para resolver `ChamberServiceTask` sobre `Galbot-Mobile` en Isaac Sim.
- Despliegue en infraestructura con GPU limitada: al requerir 0 GB de VRAM y 2-4 GB de RAM, el contenedor puede convivir con el simulador en la misma máquina sin competir por la GPU.
- Entornos de evaluación aislados: la ejecución offline verificada con `--network=none` permite pruebas reproducibles en clústeres sin acceso externo.
- Pruebas de protocolo y cinemática: los 8 tests unitarios end-to-end de protocolo y cinemática incluidos sirven de base para validar integraciones de nuevos clientes gRPC.
- Inferencia por lotes en paralelismo masivo: el soporte de N hasta 27 entornos con `reset(i)` independiente permite evaluar múltiples episodios en una sola instancia.
- Reproducción de resultados de investigación: la imagen fija versiones (`torch==2.6.0+cpu`, SHA256 del archivo) y permite replicar exactamente el entorno de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento declarados son operativos: carga en frío de 0,21-0,25 s, menos de 5 ms por paso amortizado en CPU x86_64, y una memoria residente pico de aproximadamente 650 MB. Se indica además que 8 de 8 tests unitarios de protocolo y cinemática pasan.

## Requisitos de hardware

- VRAM: 0 GB (PyTorch `torch==2.6.0+cpu`; todo el cómputo es en CPU).
- CPU: 4 núcleos recomendados, mínimo 2 vCPU, con `OMP_NUM_THREADS=4`.
- RAM: 2-4 GB de sistema, con ~650 MB de memoria residente pico.
- GPU recomendada: ninguna; la GPU queda libre al 100 % para Isaac Sim.
- Cabida en GPU consumer: irrelevante, no requiere GPU.
- Despliegue: Docker (`docker load` de la imagen `ecm27-policy:latest`, plataforma `linux/amd64`) con entrypoint `python -u -m ecm2027_policy.grpc_client`.
- Latencia: 0,21-0,25 s de carga en frío; menos de 5 ms por paso amortizado. Throughput agregado no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (políticas de imitación para `ChamberServiceTask` / `Galbot-Mobile`). No disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ecm2027-chamber-service-policy` | 34,69 M | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 1 like) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución del modelo o de la imagen Docker.
- Especialización extrema: la política está entrenada solo para `ChamberServiceTask` con `Galbot-Mobile`; no es transferible a otras tareas, robots o entornos sin reentrenamiento.
- Sesgo de datos: el entrenamiento excluye explícitamente `batch2`, lo que puede introducir sesgos de distribución respecto a escenarios presentes únicamente en ese lote.
- Riesgo de fallo en condiciones fuera de distribución: al depender de RGB y propiocepción, cambios de iluminación, texturas o calibración de cámaras pueden degradar el rendimiento; no se publican métricas de éxito que permitan cuantificarlo.
- No es un modelo de lenguaje: no ofrece generación de texto, razonamiento simbólico ni capacidades multilingües.
- Repositorio con 0 descargas y 1 like, creado y actualizado el mismo día: madurez y mantenimiento no verificables.
- El tamaño del repo (0,4 GB) corresponde al archivo de imagen; los pesos internos y su formato no se detallan en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ryanshuo/ecm2027-chamber-service-policy
- Dataset citado en la model card: `sgeaichallenge/ecm2027_sim_data/Roco_ChamberTask_LeRobot_v30/` (no se proporciona URL directa en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
