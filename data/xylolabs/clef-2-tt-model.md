# Xylolabs/clef-2-tt-model

## Resumen

clef-2-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base Cloudflare/clef-2 sobre hardware Tenstorrent Blackhole P300x2 (cuatro chips Blackhole) mediante el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con OpenAI. No es un modelo entrenado desde cero: es un artefacto de inferencia optimizado (bundle con manifiesto, scripts y pesos en formato bfp4 empaquetado de 64,58 GB) que traslada un modelo de texto de Cloudflare al acelerador Tensix.

El problema que resuelve es la falta de soporte de primera clase para modelos grandes en aceleradores Tenstorrent: el bundle incluye gestor de modelos (tt-model), caché de kernels TT-NN compilados por longitud de prompt y preparación previa de los expertos MoE, de modo que el arranque en producción sea reproducible. La relevancia es acotada pero clara: permite evaluar hardware Blackhole con un modelo de texto real y una interfaz estándar (vLLM/OpenAI-compatible) sin reescribir la pila de servicio.

La model card no publica detalles de arquitectura del modelo base (número de parámetros, longitud de contexto de entrenamiento, datos), solo el contrato de servicio: `max_num_seqs = 1` y `max_model_len = 2048` en la configuración servida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el bundle referencia preparación de "expertos", lo que sugiere mezcla de expertos; el modelo base es Cloudflare/clef-2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens en la configuracion servida (`max_model_len = 2048`) |
| Tipos de cuantizacion | bfp4 empaquetado (`bfp4-packed/`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle); pesos conforme a Cloudflare/clef-2, tambien Apache-2.0 |
| Formato de pesos | bfp4 empaquetado (64,58 GB), cargados desde Xylolabs/clef-2-Tenstorrent-Tensix (revision `af7392d0b24f`) |

Datos adicionales del bundle: plataforma objetivo Blackhole P300x2 (cuatro chips), ttnn 0.83.0, TT-KMD >= 2.11, SFPI 7.96.0, Linux x86_64, servidor HTTP compatible con OpenAI con una sola peticion concurrente.

## Arquitectura y entrenamiento

La model card no documenta la arquitectura del modelo base ni su procedimiento de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si documenta es la capa de ejecucion: los pesos se cargan en precision bfp4 empaquetada y se ejecutan con tensix-kernels y tensix-runner sobre ttnn, con commits fijados en `install.sh` para garantizar reproducibilidad.

La innovacion tecnica destacable esta en el pipeline de puesta en marcha: la primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache` y prepara los expertos, lo que supera los 15 minutos con cuatro chips y caché vacia; los arranques posteriores leen dicha preparacion de `.cache/moe_pack` y bajan a unos 11 minutos en el mismo hardware. Los valores de divergencia KL y de exactitud de comprobacion de respuestas se publican en el repositorio hermano Xylolabs/clef-2-Tenstorrent-Tensix, no en esta model card.

## Capacidades

- Generacion de texto (entrada de texto, salida de texto).
- Tool calling / function calling: la entrada del changelog del 30 de diciembre de 2026 indica que las llamadas a herramientas conservan los tipos de los argumentos.
- Streaming de respuestas; el mismo changelog indica que los streams mantienen listas y ocultan las cadenas de parada.
- Servicio compatible con OpenAI mediante servidor HTTP (unico modelo servido, una peticion a la vez).
- Gestion de configuracion y arranque mediante la CLI `tt-model` (pull, serve, check, stop).
- Capacidades multilingues: no disponible.
- Vision, audio, modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia de texto sobre aceleradores Tenstorrent: el bundle permite servir Cloudflare/clef-2 en Blackhole P300x2 con un contrato compatible con OpenAI, util para equipos que quieren validar cargas reales de generacion en hardware Tensix sin portar el modelo a mano.
- Integracion como backend de un cliente OpenAI existente: al exponer un servidor HTTP compatible, basta cambiar la URL base y el nombre del modelo para reutilizar SDKs y frameworks que ya hablan el protocolo de OpenAI.
- Evaluacion comparativa de hardware: al fijar versiones de ttnn, SFPI, kernels y commits, permite reproducir mediciones de latencia y de calidad (KL, exactitud de comprobacion de respuestas) frente a otras plataformas.
- Lotes de generacion de baja concurrencia: con `max_num_seqs = 1` y `max_model_len = 2048` es adecuado para cargas de un usuario o tareas batch pequeñas, no para servidores de alta concurrencia.
- Agentes simples con tool calling: el soporte de llamadas a herramientas con tipos de argumentos preservados encaja en flujos de un solo paso donde el modelo invoca funciones y el orquestador ejecuta.
- Entornos de desarrollo y demostracion: el arranque asistido por agentes de codigo (`tt-model pull`, `serve`, `check`, `stop`) facilita montar una demo reproducible en una maquina con Blackhole.
- Prototipado de streaming en frontales de chat: el soporte de streams que conservan listas y ocultan cadenas de parada simplifica integrar el backend en interfaces de conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a Xylolabs/clef-2-Tenstorrent-Tensix para los valores de divergencia KL y de exactitud de comprobacion de respuestas, sin cifras en esta ficha.

Tiempos de puesta en marcha documentados:

| Escenario | Tiempo |
|---|---|
| Primer arranque, cuatro chips, `.tt-cache` vacia | mas de 15 minutos |
| Arranque posterior desde `.cache/moe_pack` | aproximadamente 11 minutos |

## Requisitos de hardware

- Acelerador obligatorio: Tenstorrent Blackhole P300x2 con cuatro chips Blackhole (tag `p300x2`).
- Sistema operativo y software: Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0; el instalador aprovisiona SFPI 7.96.0 en el entorno virtual del bundle si hace falta.
- Peso en disco: pesos bfp4 empaquetados de 64,58 GB, mas la cache de kernels TT-NN y el directorio `.cache/moe_pack`.
- GPU consumer (RTX, A100, H100): no aplica; el bundle esta dirigido exclusivamente a hardware Tenstorrent y no documenta ruta alternativa.
- Despliegue: CLI `tt-model` de tenstorrent/tt-model-manager con `pull --with-weights`, `serve`, `check` y `stop`; servidor HTTP compatible con OpenAI en el puerto indicado (ejemplo en la card: 20000). El tag del bundle menciona vLLM, pero la card describe el servidor OpenAI sobre ttnn.
- Concurrencia y latencia: `max_num_seqs = 1`, por lo que no hay paralelismo de peticiones; no se publican cifras de latencia por token ni de throughput.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de parametros, contexto o rendimiento de Cloudflare/clef-2 en formato original ni de otros bundles de Xylolabs para Tenstorrent, por lo que no se puede construir una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Ventana de contexto de 2048 tokens en la configuracion servida; insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Concurrencia limitada a una peticion (`max_num_seqs = 1`): no es apto para servidores multiusuario sin replicacion externa.
- Tiempo de arranque muy alto (mas de 15 minutos la primera vez, unos 11 minutos despues), lo que penaliza despliegues con arranques frecuentes o autoescalado.
- Dependencia estricta de hardware y versiones: Blackhole P300x2, TT-KMD >= 2.11, ttnn 0.83.0 y commits fijados en `install.sh`; cualquier desviacion puede romper la ejecucion.
- No hay informacion sobre sesgos, idiomas soportados ni calidad de alucinacion del modelo base en esta card.
- Licencia Apache-2.0 en scripts y manifiesto, y pesos conforme a Cloudflare/clef-2 (apache-2.0): el uso comercial parece permitido, pero conviene revisar los terminos del modelo base.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son marcas de Tenstorrent Inc.
- El bundle solo sirve el modelo de texto: no se documentan capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-2-tt-model
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Pesos Tenstorrent/Tensix: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-tt-model/
- Gestor de modelos: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (activos y licencia): https://github.com/XylolabsInc/tensix-bfp-gptq
