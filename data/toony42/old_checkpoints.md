# toony42/old_checkpoints

## Resumen

`toony42/old_checkpoints` no es un modelo ejecutable, sino un archivo de artefactos de entrenamiento publicado en Hugging Face: logs, checkpoints LoRA y estados de optimizador procedentes de experimentos de ajuste fino con refuerzo (familia GRPO) sobre modelos de difusion de video, en concreto sobre la familia SkyReels-I2V. El repositorio lo mantiene el usuario `toony42` y ocupa 3010,3 GB, de los cuales el grueso corresponde al archivo `skyreels_all.zip` (54,37 GB comprimido, repartido en seis partes de 10 GB por el limite de 50 GB por fichero de Hugging Face).

El contenido reune 13 arboles de experimentos mas un directorio `_promptdemo_skyreels`, con 24.864 ficheros, 633 enlaces simbolicos y 2.734 directorios. Cada ejecucion incluye checkpoints LoRA (actual, antiguo y EMA) junto con estado del optimizador, snapshots por epoca en `permanent/epoch_N/`, videos y puntuaciones de evaluacion VBench-I2V y logs de Weights & Biases.

Su relevancia es de tipo reproducible y de investigacion: permite auditar y volver a analizar barridos de hiperparametros (variantes epg, pepg, grpo, epg-guidance5.0, diffusionnft, ram, flow_grpo, noise_split_dd08, entre otras) sobre generacion de video imagen-a-video. No contiene pesos base de un modelo de lenguaje ni una model card con especificaciones de inferencia, por lo que no debe tratarse como un modelo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefactos de ajuste LoRA sobre modelos de difusion de video de la familia SkyReels-I2V) |
| Parametros totales | no disponible (no se publican pesos base; solo adaptadores LoRA y estados de optimizador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el payload se almacena en tensores bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LoRA en checkpoints de entrenamiento (formato exacto no disponible); videos en mp4; logs de W&B; archivo ZIP almacenado sin compresion (`zip -0`) |

## Arquitectura y entrenamiento

El repositorio agrupa ejecuciones de ajuste fino con aprendizaje por refuerzo de tipo GRPO (Group Relative Policy Optimization) y variantes derivadas, aplicadas mediante LoRA sobre modelos de difusion de video para la tarea imagen-a-video (I2V). Las etiquetas del repositorio confirman `video-generation`, `reinforcement-learning`, `grpo` y `lora`. El archivo principal, `skyreels_all.zip`, contiene 13 arboles de experimentos y un directorio de demostracion de prompts, con 24.864 ficheros, 633 enlaces simbolicos y 2.734 directorios.

Las variantes documentadas por el autor son `skyreels_default` (con cuatro subvariantes: epg, pepg, grpo y epg-guidance5.0), `skyreels_bump`, `skyreels_bump_epg`, `skyreels_bump_ram`, `skyreels_bump_diffusionnft`, `skyreels_bump_ta05_epg`, `skyreels_diffusionnft`, `skyreels_ram`, `skyreels_noise_split_dd08`, `skyreels_flow_grpo`, `skyreels_i2v_base_eval`, `skyreels_wan_extended_a14b` y `_promptdemo_skyreels`. Cada ejecucion almacena `checkpoints/` con LoRA actual, antiguo y EMA mas estado del optimizador, snapshots en `permanent/epoch_N/`, resultados de `evaluation_vbench_i2v/` (videos y puntuaciones) y logs de `wandb/`.

No se documenta en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas adicionales como DPO o decodificacion especulativa. El empaquetado se hizo con `zip -0` (sin deflacion) porque el contenido son tensores bf16 y video mp4 que comprimen solo alrededor de un 9 %, y con `zip -y` para preservar enlaces simbolicos.

## Capacidades

- Almacenamiento y distribucion de checkpoints LoRA de ajuste con RL (familia GRPO) para modelos de difusion de video.
- Conservacion de estados de optimizador y snapshots por epoca, lo que permite reanudar o reanalizar entrenamientos.
- Evaluacion integrada de generacion imagen-a-video mediante VBench-I2V (videos generados y puntuaciones).
- Trazabilidad de experimentos mediante logs de Weights & Biases incluidos en el archivo.
- Reconstruccion del archivo original a partir de seis partes de 10 GB con verificacion SHA-256.
- No es un modelo de inferencia: no ofrece generacion de texto, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Reproduccion de experimentos de RL: descargar el repositorio, reensamblar `skyreels_all.zip` con `cat skyreels_all.zip.part* > skyreels_all.zip`, verificar con `sha256sum -c` y descomprimir para recuperar exactamente los arboles de entrenamiento originales.
- Analisis comparativo de variantes de GRPO: estudiar las diferencias entre `epg`, `pepg`, `grpo`, `epg-guidance5.0`, `diffusionnft`, `ram` y `flow_grpo` a partir de sus logs de W&B y sus metricas VBench-I2V.
- Auditoria de curvas de entrenamiento: los logs de W&B y los snapshots `permanent/epoch_N/` permiten reconstruir la evolucion de la recompensa y del rendimiento por epoca.
- Reutilizacion de adaptadores LoRA: los checkpoints LoRA (actual, antiguo y EMA) pueden cargarse sobre el modelo base SkyReels-I2V correspondiente para evaluar el efecto del ajuste con refuerzo.
- Investigacion sobre ajuste con RL de modelos de difusion de video: el material sirve como referencia de configuracion de hiperparametros y de pipeline de evaluacion VBench-I2V.
- Archivado a largo plazo de artefactos de investigacion: el repositorio funciona como copia congelada de ejecuciones antiguas, con verificacion de integridad mediante SHA-256.
- Analisis de estabilidad del entrenamiento: la presencia de estados de optimizador y de checkpoints EMA permite estudiar divergencias, colapsos o mejoras de estabilidad entre variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye evaluaciones VBench-I2V por ejecucion (`evaluation_vbench_i2v/`), pero no se proporcionan puntuaciones numericas en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 3010,3 GB; el archivo principal `skyreels_all.zip` son 54,37 GB repartidos en seis partes de 10 GB, mas el espacio necesario para reensamblarlo y descomprimirlo (se recomienda reservar al menos el doble del tamano del ZIP en disco).
- VRAM para inferencia: no disponible. El repositorio no contiene un modelo de inferencia, sino checkpoints LoRA y estados de optimizador.
- GPU recomendadas: no disponible. El autor no documenta requisitos de GPU para las ejecuciones archivadas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica como modelo; la descarga se realiza con `huggingface-cli download toony42/old_checkpoints --local-dir old_checkpoints`. Para cargar los LoRA seria necesario el modelo base SkyReels-I2V y un framework de difusion compatible, no documentado en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada repositorios comparables de checkpoints LoRA de RL sobre modelos de difusion de video con los que establecer una comparativa de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo desplegable: contiene artefactos de entrenamiento, no pesos base ni una model card con especificaciones de inferencia.
- Tamano muy elevado: 3010,3 GB de repositorio y 54,37 GB solo para el ZIP principal, con necesidad de espacio adicional para reensamblar y extraer.
- Enlaces simbolicos rotos: 590 de los 633 enlaces simbolicos apuntan a `~/.cache/wandb/*` fuera del archivo y no resolveran tras la extraccion; son solo logs de depuracion de W&B.
- Fuga de metadatos: la metadata de W&B incrusta rutas absolutas originales, nombre de host y nombre de usuario del cluster de entrenamiento.
- El archivo se almacena sin compresion (`zip -0`), por lo que no se reduce el espacio en disco respecto al contenido original.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no hay modelo de lenguaje implicado.
- La licencia Apache 2.0 se aplica al repositorio, pero los derechos sobre el modelo base SkyReels-I2V y sobre los datos de entrenamiento subyacentes no se detallan en la informacion disponible; conviene verificar la licencia del modelo base antes de cualquier uso comercial.
- Los experimentos son antiguos y el propio nombre del repositorio (`old_checkpoints`) indica que se trata de material archivado, no mantenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/toony42/old_checkpoints
