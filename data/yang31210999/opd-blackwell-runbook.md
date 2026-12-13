# yang31210999/opd-blackwell-runbook

## Resumen

`opd-blackwell-runbook` es un repositorio alojado en Hugging Face por el usuario `yang31210999` que, segun su model card, no contiene un modelo de lenguaje entrenado, sino un **manual operativo y conjunto de scripts** para convertir una maquina ajena de 8 GPU en un "nodo remoto" de un proyecto de entrenamiento distribuido. El repositorio describe un canal de control basado en `git pull` sobre ficheros YAML con instrucciones firmadas y numeradas (`seq`), una cola de tareas con nombres en lista blanca y un mecanismo de latido (heartbeat) hacia un repositorio privado de GitHub cuando Hugging Face no esta disponible.

El documento esta escrito en chino y describe la version v3.13 del sistema, con secciones sobre arranque en frio, orden de comandos para nodos nuevos, formato de cola, gestion de entornos virtuales, copia de pesos, escaneo de directorios historicos, tolerancia a fallos y una variante "FAST_START" pensada para maquinas prestadas que pueden ser recuperadas en dos horas. No se trata de un modelo con pesos publicados ni de una arquitectura de red neuronal; es infraestructura de orquestacion para entrenamiento de modelos (menciona vLLM, verl, SFT de parametros completos, LoRA, flash-attn y GPUs Blackwell y Hopper).

Dado que no hay pesos, configuracion de transformer, tokenizador ni resultados de evaluacion, esta ficha documenta el repositorio como artefacto tecnico, indicando explicitamente "no disponible" en todos los campos propios de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; es un runbook de orquestacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la documentacion esta redactada en chino) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene scripts y documentacion, no pesos) |

## Arquitectura y entrenamiento

El repositorio no describe un modelo entrenado, sino un sistema de control distribuido. Segun la model card, el canal de bajada es exclusivamente `git`: el proyecto empuja ficheros `control/<nodo>.yaml` con un campo `seq`, cada instruccion se ejecuta una sola vez, en orden, y caduca por defecto a las 2 o 24 horas; cada instruccion genera un recibo de vuelta. No existe shell arbitrario: las acciones pertenecen a una lista blanca definida en `scripts/control_rules.py`, se rechazan parametros con metacaracteres de shell y cualquier cambio en las reglas exige una linea `rules <version>` en `control/CHANGES.md`, so pena de que el nodo revierta al commit anterior y reporte `rules_refused`.

El sistema incluye un identificador de nodo derivado de los primeros 8 caracteres del sha256 del hostname (para no exponer nombres de maquina, rutas ni usuarios), una cola por nodo en `tasks/queue_<nombre>.txt` con fases `open`, `auto` y `locked`, y un mecanismo de latido con un repositorio privado de GitHub como respaldo cuando Hugging Face no responde. La version v3.13 anade soporte para maquinas sin GPU (nodo derivado como `<nombre>-cpu`) y reglas de colocacion de datos: en maquinas sin GPU se instala primero en disco compartido, en maquinas con GPU se instala en disco local. La variante `FAST_START` comprime el arranque eliminando comprobaciones de `verify`, la deteccion de vLLM en tarjetas Hopper y el canario `PROBE-TAIL`, dejando como unica verificacion real la puerta de 3K (`PROBE-E12B-P0THINK-3K`). El entrenamiento mencionado (SFT de parametros completos sobre la base, con fallback automatico a LoRA si un proceso falla) se ejecuta con `verl` y `vLLM` sobre GPUs de 130 GB por tarjeta en el modo de parametros completos.

## Capacidades

- Orquestacion remota de nodos de entrenamiento mediante instrucciones versionadas en Git, sin acceso SSH.
- Lista blanca de acciones (`env-probe`, `queue`, `setenv`, `setup`, `run`, `dispatch`, `store`, `tail`, `kill`, `restart-loops`, `verify`) con validacion de parametros.
- Gestion de colas por nodo con fases y dependencias entre tareas.
- Aprovisionamiento de entornos virtuales con `uv`, con reutilizacion de entornos historicos encontrados en disco y modo "in-place" mediante fichero `.pth`.
- Verificacion de integridad de pesos mediante sha256 contra el manifiesto del Hub.
- Escaneo de directorios historicos con limites (4 niveles, 6000 directorios, 60 segundos) y resultados almacenados solo localmente con permisos 600.
- Tolerancia a fallos: puntos de control de reanudacion cada `DR_EVERY` pasos, espejo a `<repositorio>/dr/<tarea>/` y restauracion automatica en una maquina nueva.
- Soporte para tarjetas Blackwell y Hopper con deteccion de perfil.
- Modo sin GPU para preparar y almacenar pesos y entornos en disco compartido.
- No soporta: inferencia de un modelo de lenguaje concreto, tool calling, agentes conversacionales ni capacidades multimodales, al no ser un modelo.

## Casos de uso

- Aprovisionamiento de maquinas prestadas de 8 GPU: el operador local pega una linea de `COLDSTART.md`, introduce dos tokens y el resto del ciclo (instalacion, verificacion, lanzamiento de tareas) lo ejecuta el equipo remoto mediante ficheros de control versionados en Git, sin acceso SSH ni credenciales de shell.
- Entrenamiento supervisado de parametros completos mientras se prepara el entorno principal: `SFT-WARM` ocupa las tarjetas 1 a 7 al arrancar, sin esperar a que termine la instalacion, y cede las tarjetas automaticamente (`sft_yield`) cuando llega una tarea registrada.
- Recuperacion tras perdida de una maquina efimera: los puntos de control se replican cada 5 pasos a un repositorio de larga duracion y la siguiente maquina restaura el estado con `dr_restore` al lanzar una tarea con el mismo nombre.
- Preparacion anticipada de artefactos en una maquina sin GPU: se ejecuta `env-probe`, `queue h2a`, `setup 2`, `run FETCH-all` y `store` para dejar pesos base, pesos propios y paquetes de entorno en disco compartido antes de que llegue la maquina de entrenamiento.
- Reutilizacion de instalaciones previas en discos compartidos: el escaneo historico localiza entornos y modelos de ejecuciones anteriores, copia el modelo base al disco local con verificacion sha256 y enlaza el entorno con `.pth` para evitar descargas por una red externa lenta.
- Auditoria y trazabilidad de operaciones: cada instruccion deja recibo (incluidas las rechazadas), los cambios de reglas exigen registro en `control/CHANGES.md` y el estado del nodo se publica periodicamente, lo que permite reconstruir la secuencia de acciones sobre una maquina.
- Gestion de espacio en disco de larga duracion: `store_sync.sh` prioriza estados de reanudacion, reserva 100 GB y ordena el resto por coste de reobtencion (paquetes flash-attn, entornos, pesos propios, modelos base ausentes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio no define requisitos de inferencia porque no contiene un modelo. Los requisitos que menciona son para entrenamiento y orquestacion.
- GPUs objetivo: tarjetas Blackwell (deteccion de perfil propia) y Hopper (las tarjetas con capacidad de computo inferior a 10 usan directamente el perfil A).
- Memoria por tarjeta en SFT de parametros completos: aproximadamente 130 GB por GPU, segun la model card.
- Nodos descritos: maquinas de 8 GPU; `SFT_WARM_GPUS` por defecto ocupa las tarjetas 1 a 7 y deja la 0 para instalacion y canario.
- Maquinas sin GPU: soportadas como nodos de preparacion (`setup 2`, `FETCH-all`, `store`) con identificador `<nombre>-cpu`.
- Almacenamiento: se exige un minimo de 50 GB en el disco candidato; disco compartido para nodos sin GPU y disco local para nodos con GPU.
- Red: se menciona que el ancho de banda externo es muy limitado y que la prefetch usa 32 conexiones.
- Opciones de despliegue: no aplica (no hay modelo que servir); el sistema usa `uv`, `verl` y `vLLM` como dependencias del entorno de entrenamiento.
- Latencia del canal de control: entre 1 y 1,5 minutos desde el push de una instruccion hasta el recibo.
- Objetivos declarados de arranque: estado en 5 minutos, inicio de descarga de pesos en 10 minutos, primera ejecucion de entrenamiento en 2,5 horas.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje y no existen alternativas comparables en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no genera texto, no razona, no soporta tool calling ni dispone de pesos, tokenizador o configuracion de arquitectura.
- La documentacion esta integramente en chino, lo que limita su uso por equipos no sinohablantes.
- Licencia no declarada: no hay autorizacion explicita de uso, modificacion ni redistribucion; el uso comercial queda sin marco legal claro.
- El diseno asume confianza en el repositorio remoto: aunque hay lista blanca de acciones y validacion de parametros, un cambio malicioso en `control_rules.py` o en los scripts de tarea podria ampliar la superficie de ejecucion en la maquina anfitriona.
- El nodo ejecuta `git pull` cada 60 segundos contra un repositorio externo; requiere conectividad saliente y expone el patron de trafico.
- El escaneo de directorios historicos toca rutas del anfitrion (incluidos directorios de otros usuarios en discos compartidos); aunque los resultados se guardan localmente con permisos 600, el proceso puede leer metadatos de instalaciones ajenas.
- La variante `FAST_START` desactiva comprobaciones (`verify`, canario `PROBE-TAIL`, deteccion de vLLM en Hopper) y reduce la confianza en que el entorno este correctamente instalado antes de lanzar entrenamiento.
- Los objetivos de tiempo (5 minutos, 10 minutos, 2,5 horas) son metas declaradas, no garantias medidas; no se aportan datos de cumplimiento.
- No hay evidencia de uso, descargas ni validacion por terceros: el repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- Riesgo de alucinacion y sesgos: no aplica, al no existir un modelo generativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yang31210999/opd-blackwell-runbook
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a este repositorio.
