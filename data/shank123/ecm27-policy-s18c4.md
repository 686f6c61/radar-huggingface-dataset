# shank123/ecm27-policy-s18c4

## Resumen

`ecm27-policy-s18c4` es un artefacto de envío para la ronda de simulación del Singapore Embodied AI Challenge for Manufacturing (ECM 2027), en la tarea `ChamberServiceTask`. Lo publica el equipo `ECM-415` (contacto: `yangyi.guo@u.nus.edu`, Universidad Nacional de Singapur) bajo el identificador `shank123/ecm27-policy-s18c4` en Hugging Face. No es un modelo de lenguaje ni una red neuronal con pesos publicados: es una imagen Docker `linux/amd64` autocontenida que actúa como servidor gRPC de política (`ecm27.policy.v1.Policy`) y que el evaluador invoca a través de la variable de entorno `ECM27_EVAL_ENDPOINT`.

El paquete pesa 74,76 MiB (`78.391.296` bytes) y funciona sin acceso a red (`--network none` verificado), sin GPU y con menos de 512 MiB de RAM, lo que indica una política ligera basada en NumPy y biblioteca estándar de Python, no un modelo fundacional. Su relevancia es logística y de reproducibilidad: permite a los organizadores cargar y ejecutar la política con un único `docker load` y sin dependencias externas, algo crítico en entornos de evaluación aislados.

Al tratarse de un envío de competición, no hay información pública sobre arquitectura interna, datos de entrenamiento, benchmarks ni licencia concreta más allá de la etiqueta `other`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control para simulación; runtime NumPy + stdlib + grpcio/protobuf) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (no se distribuyen pesos de red neuronal) |
| Idiomas soportados | No disponible |
| Licencia | `other` (sin términos detallados en la información disponible) |
| Formato de pesos | Imagen Docker `linux/amd64` (`ecm27-policy-s18c4-amd64.tar`, 74,76 MiB) |

Datos adicionales del artefacto:

| Campo | Valor |
|---|---|
| Team ID | `ECM-415` |
| Team Lead Email | `yangyi.guo@u.nus.edu` |
| Image Tag | `ecm27-policy:s18c4` |
| Plataforma | `linux/amd64` |
| Archive SHA256 | `f8c1cd05dfb3b9a49a980d43b85d46b4c0427289c2013724249472e7e3120b33` |
| Image ID | `sha256:cf92e41a7239652943d709c65b23b98af60b1de1fab55cb8c51d369c7c4630f5` |
| Protocolo | gRPC client (`ecm27.policy.v1.Policy`) vía `ECM27_EVAL_ENDPOINT` |
| Acceso a red | Ninguno (`--network none` verificado) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la política: no se especifica si es una heurística, un árbol de decisión, un controlador clásico o una red neuronal pequeña. Los requisitos de runtime indican que el contenedor se ejecuta con `2–4 vCPU`, `0` GPU y menos de 512 MiB de RAM, y que sus únicas dependencias son NumPy, la biblioteca estándar de Python y `grpcio`/`protobuf`. Esto descarta el uso de frameworks de deep learning pesados (PyTorch, TensorFlow) en el contenedor.

Tampoco hay datos sobre el proceso de entrenamiento: número de episodios, simulador utilizado, composición del dataset, técnicas de RL o imitación, ni refuerzo con feedback humano. El repositorio incluye el `Dockerfile` exacto empleado para construir la imagen, lo que permite auditar las dependencias instaladas, pero no el código de la política ni sus parámetros. El único dato operativo relevante es que soporta batching con tamaño arbitrario `N` y que se han verificado `N=1` y `N=4` entornos concurrentes con resets independientes por entorno (`terminated`/`truncated`).

## Capacidades

- Política de control para la tarea `ChamberServiceTask` del simulador ECM 2027 (ronda de simulación).
- Servidor gRPC cliente que implementa el servicio `ecm27.policy.v1.Policy` y se conecta al evaluador mediante `ECM27_EVAL_ENDPOINT`.
- Ejecución 100% offline: no requiere acceso a red externa (`--network none` verificado).
- Soporte de batching con tamaño arbitrario `N`, con gestión independiente de `terminated` y `truncated` por entorno.
- Ejecución sin GPU: solo CPU (2–4 vCPU) y menos de 512 MiB de RAM.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni multilingüismo; no aplican a este artefacto.

## Casos de uso

- Evaluación oficial en ECM 2027: el evaluador carga la imagen con `docker load` y ejecuta el entrypoint por defecto apuntando a `ECM27_EVAL_ENDPOINT`; el contenedor actúa como cliente gRPC de la política durante la ronda de simulación.
- Reproducción de resultados por parte de los organizadores: el archivo `SHA256SUMS.txt` y el `Dockerfile` permiten verificar integridad y reconstruir la imagen bit a bit, algo útil para auditar envíos de competición.
- Ejecución en infraestructura aislada: al no requerir red ni GPU, puede desplegarse en contenedores con `--network none` y límites de 1–2 GiB de RAM, encajando en clústeres de evaluación con políticas de seguridad estrictas.
- Evaluación paralela de entornos: el soporte de batching con `N=4` entornos concurrentes permite lanzar varias instancias de la tarea en un mismo proceso y reducir el tiempo total de evaluación.
- Integración en pipelines de CI de robótica: el contenedor puede usarse como política de referencia en tests de integración de un simulador de manufactura, comparando trayectorias y tasas de éxito entre versiones.
- Despliegue en hardware de borde sin acelerador: con 2–4 vCPU y menos de 512 MiB de RAM, es viable en equipos industriales o mini-PC para pruebas de concepto de control de cámara de servicio.
- Referencia para otros equipos: el formato de envío (Docker + gRPC + SHA256 + Dockerfile) sirve como plantilla reproducible para futuros envíos a la competición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, recompensas medias, tiempos de episodio ni comparaciones con otras políticas del challenge.

## Requisitos de hardware

- CPU: `2–4 vCPU`.
- GPU: `0` (no requerida); memoria de GPU `0 MiB`.
- RAM: menos de `512 MiB` en uso; se recomienda un límite de contenedor de `1–2 GiB`.
- Almacenamiento: el archivo Docker ocupa `74,76 MiB` (`78.391.296` bytes).
- Red: ninguna (`--network none` verificado); el contenedor solo necesita alcanzar el endpoint del evaluador indicado en `ECM27_EVAL_ENDPOINT`.
- Plataforma: `linux/amd64`.
- Opciones de despliegue: Docker (`docker load` + `docker run`); no se documentan vLLM, llama.cpp, Ollama ni TGI porque no aplica a este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada otras políticas del challenge ECM 2027 ni artefactos comparables con los que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Es un artefacto de competición, no un modelo reutilizable: no se publican pesos, código de la política ni descripción de la arquitectura, por lo que no puede inspeccionarse ni adaptarse a otras tareas.
- La licencia es `other` sin texto de términos en la información disponible; antes de cualquier uso fuera del challenge debe contactarse con el equipo `ECM-415` para conocer las condiciones.
- El ámbito de aplicación está restringido a la tarea `ChamberServiceTask` del simulador ECM 2027; no hay evidencia de generalización a otros entornos.
- No hay datos de rendimiento, tasas de éxito ni benchmarks publicados, por lo que no es posible estimar su calidad frente a otras políticas.
- El contenedor está construido solo para `linux/amd64`; no se ha verificado su funcionamiento en `arm64` ni en otras arquitecturas.
- No hay información sobre sesgos, alucinación o comportamiento ante entradas fuera de distribución; en robótica, esto se traduce en riesgo de acciones no seguras si el entorno difiere del de entrenamiento.
- La ausencia de acceso a red implica que cualquier dependencia no incluida en la imagen provocará un fallo en tiempo de ejecución.
- El repositorio tiene 0 descargas en el momento de la consulta, lo que sugiere que no ha sido validado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/shank123/ecm27-policy-s18c4
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información proporcionada.
