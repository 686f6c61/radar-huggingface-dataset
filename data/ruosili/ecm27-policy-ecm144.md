# ruosili/ecm27-policy-ecm144

## Resumen

ECM-144 policy es el archivo de imagen Docker del cliente de policy del equipo ECM-144 para la ronda de simulación del Singapore Embodied AI Challenge for Manufacturing 2027. No es un modelo de lenguaje ni un checkpoint de red neuronal en formato convencional: el repositorio contiene un tarball comprimido con una imagen Docker (`ecm27-policy:latest`) que arranca un cliente gRPC y se conecta a un simulador externo mediante la variable de entorno `ECM27_EVAL_ENDPOINT`.

El artefacto está pensado para su uso dentro del entorno de evaluación del challenge: se carga con `docker load`, se ejecuta sin argumentos y emite acciones en el formato legacy de rueda de 20 dimensiones. El repositorio ocupa 0,8 GB y no publica información sobre arquitectura, parámetros, entrenamiento ni benchmarks, por lo que la ficha se limita a documentar lo que el autor declara explícitamente.

Su relevancia es acotada: sirve como referencia de despliegue reproducible de una policy de robótica/embodied AI en simulación, pero no permite evaluar calidad del modelo fuera del simulador del challenge ni reutilizarlo como modelo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene una imagen Docker con un cliente gRPC, no un checkpoint) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | imagen Docker (`ecm27-policy:latest`) empaquetada como `ecm144_ecm2027_policy_v13h.tar.gz` con fichero `.sha256` |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura de la policy. La model card solo describe el mecanismo de despliegue: una imagen Docker para `linux/amd64` cuyo entrypoint arranca un cliente gRPC que se conecta a `ECM27_EVAL_ENDPOINT` (por ejemplo `simulator:50000`) y no requiere acceso a red adicional. El cliente soporta un número arbitrario de entornos `N` y emite acciones en formato legacy de rueda de 20 dimensiones.

Tampoco hay datos sobre el dataset de entrenamiento, el número de tokens o episodios, ni sobre técnicas de ajuste (RL, imitation learning, RLHF). La versión del artefacto se identifica en el nombre del fichero como `v13h`, pero no se detalla qué cambios introduce respecto a versiones anteriores.

## Capacidades

- Cliente gRPC para evaluación en simulación: se conecta al endpoint indicado por `ECM27_EVAL_ENDPOINT` y opera sin argumentos adicionales.
- Soporte de múltiples entornos en paralelo: cualquier número `N` de entornos, con un consumo declarado de 1 core de CPU por cada 2 entornos (aproximadamente 2 cores para `N = 4`).
- Emisión de acciones en formato legacy de rueda de 20 dimensiones.
- Ejecución íntegramente en CPU: no requiere GPU ni memoria de GPU (0 GPU memory).
- Consumo de memoria declarado: aproximadamente 300 MB de RAM por entorno.
- Verificación de integridad del artefacto mediante `sha256sum -c ecm144_ecm2027_policy_v13h.tar.gz.sha256`.
- No se declaran capacidades de generación de texto, razonamiento, código, visión, tool calling ni multilingüismo.

## Casos de uso

- Evaluación en la ronda de simulación del challenge: cargar la imagen con `docker load`, ejecutarla contra el simulador del evaluador y obtener las acciones de la policy para cada entorno. Es el uso previsto por el autor.
- Reproducción de resultados del equipo ECM-144: el tarball y su `.sha256` permiten reconstruir exactamente el artefacto enviado, lo que facilita auditar o replicar la participación.
- Despliegue en infraestructura de evaluación sin GPU: al ser CPU-only y consumir unos 300 MB de RAM por entorno, puede ejecutarse en nodos de cómputo convencionales junto al simulador.
- Escalado horizontal de entornos: el cliente admite cualquier `N`, de modo que el evaluador puede lanzar tantos entornos como cores disponibles (1 core por cada 2 entornos).
- Integración en pipelines de CI de evaluación: el entrypoint sin argumentos y la única dependencia de red (`ECM27_EVAL_ENDPOINT`) simplifican automatizar la ejecución dentro de un job de contenedores.
- Referencia de empaquetado para otras policies del challenge: sirve como plantilla de cómo distribuir un cliente gRPC de policy con verificación de integridad y configuración por variable de entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU: no requerida (CPU only, 0 de memoria de GPU).
- CPU: 1 core por cada 2 entornos; aproximadamente 2 cores para `N = 4`.
- RAM: aproximadamente 300 MB por entorno.
- Plataforma: `linux/amd64`.
- Almacenamiento: el repositorio ocupa 0,8 GB (tarball comprimido de la imagen Docker).
- Despliegue: Docker (`docker load` + `docker run`), con la variable `ECM27_EVAL_ENDPOINT` apuntando al simulador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras policies del challenge ni artefactos comparables en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo reutilizable fuera del challenge: el cliente espera un simulador compatible en `ECM27_EVAL_ENDPOINT` y emite acciones en un formato legacy de rueda de 20 dimensiones específico del entorno de evaluación.
- No se publica ninguna información sobre arquitectura, entrenamiento, datos ni métricas, por lo que no es posible evaluar su calidad ni su comportamiento fuera del simulador.
- La licencia es `other` sin texto adicional en la model card: no se especifican condiciones de uso comercial, redistribución ni atribución. Debe consultarse al autor antes de cualquier uso fuera del challenge.
- El artefacto está empaquetado como imagen Docker para `linux/amd64`; no hay pesos en safetensors ni GGUF, por lo que no se puede inspeccionar ni cuantizar el modelo.
- El nombre del fichero (`v13h`) sugiere iteraciones previas no documentadas; no hay changelog ni garantía de compatibilidad entre versiones.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual al no tratarse de un modelo de lenguaje, pero tampoco hay información sobre el comportamiento de la policy ante entradas fuera de distribución.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin señales de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ruosili/ecm27-policy-ecm144
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
