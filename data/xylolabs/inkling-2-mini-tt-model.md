# Xylolabs/Inkling-2-Mini-tt-model

## Resumen

Inkling-2-Mini-tt-model es un bundle de despliegue publicado por Xylolabs que permite ejecutar el modelo de lenguaje thinkingmachines/Inkling-2-Mini sobre hardware Tenstorrent Blackhole P150 (un unico chip). No es un modelo entrenado desde cero, sino un paquete de scripts, manifiesto y pesos cuantizados en formato bfp4 (52,16 GB) que se sirven mediante un servidor HTTP compatible con la API de OpenAI.

El modelo base es un transformer de arquitectura MoE (mezcla de expertos) con 40 capas y 4 bucles de expertos, segun se detalla en la model card para la construccion del grafo de decodificacion. El bundle integra tensix-runner, tensix-kernels, ttnn 0.83.0 y se gestiona con tt-model-manager, lo que facilita el arranque en equipos con Linux x86_64 y el driver TT-KMD >= 2.11.

Su relevancia radica en que demuestra la inferencia de un MoE de gran tamano en aceleradores Tenstorrent con cuantizacion bfp4, con un rendimiento medido de 4,99 tokens/s en decodificacion sobre 512 tokens nuevos y un consumo de 35,6 W en un chip P150. La licencia Apache 2.0 del bundle y de los pesos facilita su evaluacion y uso en entornos experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas x 4 bucles de expertos, segun el grafo de decodificacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1280 tokens (max_model_len configurado en el servidor) |
| Tipos de cuantizacion | bfp4 (formato blackfloat de Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (bundle y pesos; pesos seguidos de thinkingmachines/Inkling-2-Mini) |
| Formato de pesos | bfp4 empaquetados (52,16 GB en el repositorio de pesos); sin safetensors ni GGUF publicados en este bundle |

## Arquitectura y entrenamiento

El modelo base thinkingmachines/Inkling-2-Mini es un transformer con mezcla de expertos. Segun la descripcion del bundle, la decodificacion se ejecuta sobre un grafo de 40 capas por 4 bucles de expertos, lo que indica un esquema MoE con reutilizacion iterativa de capas de expertos. El bundle utiliza un buffer de traza en dispositivo de 256 MiB para alojar ese grafo de decodificacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; todos esos datos figuran como no disponibles en la informacion proporcionada. La innovacion tecnica principal del bundle de Xylolabs es la ejecucion nativa en Tenstorrent mediante tensix-runner y tensix-kernels, con cuantizacion bfp4 generada por tensix-bfp-gptq, y un servidor HTTP compatible con OpenAI (max_num_seqs = 1).

## Capacidades

- Generacion de texto autoregresiva con hasta 1280 tokens de contexto.
- Soporte de tool calling / function calling: la model card menciona comprobaciones con `tt-model check --tools` y correcciones para preservar tipos de argumentos y ocultar cadenas de parada en streaming.
- Soporte de streaming de respuestas (los streams mantienen listas y ocultan cadenas de parada).
- Modo de razonamiento: no se menciona explicitamente en la informacion disponible (no disponible).
- Multilinguismo: no disponible.
- Vision o audio: no disponible.
- Servidor compatible con la API HTTP de OpenAI, apto para integrarse con clientes existentes.

## Casos de uso

- Servicio local de generacion de texto en hardware Tenstorrent Blackhole P150: el bundle expone un servidor HTTP compatible con OpenAI en el puerto 20000, lo que permite sustituir un backend de GPU por un acelerador Tenstorrent en entornos de prueba.
- Validacion de pipelines de tool calling: la comprobacion `tt-model check --tools` y el soporte de argumentos tipados permiten verificar la integracion de function calling antes de desplegar agentes.
- Prototipado de agentes de un solo turno: con max_num_seqs = 1 el servidor atiende una peticion cada vez, lo que encaja en demos y pruebas de concepto de agentes donde la concurrencia no es critica.
- Evaluacion de cuantizacion bfp4: el repositorio de pesos incluye datos de divergencia KL y precision de answer-check, utiles para investigar el impacto de la cuantizacion en un MoE de 40 capas.
- Investigacion sobre ejecucion MoE en aceleradores no-GPU: el grafo de decodificacion con 4 bucles de expertos documentado sirve para estudiar el rendimiento de arquitecturas MoE en chips Tensix.
- Entornos de baja potencia: con 35,6 W medidos en un chip P150, el bundle es adecuado para laboratorios o talleres que operan con limites estrictos de consumo.
- Integracion en flujos CI/CD de pruebas de inferencia: los comandos `tt-model pull`, `tt-model serve` y `tt-model stop` permiten automatizar el arranque y apagado del servicio.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Decodificacion sobre 512 tokens nuevos | 4,99 tok/s | Perfil p150, 1 chip |
| Consumo | 35,6 W | Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP) |
| Energia por token | 7,146 J/tok | bfp4, 1 chip |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. La model card remite al repositorio Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix para datos de divergencia KL y precision de answer-check, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- Acelerador: Blackhole P150 (1 chip). Requiere Linux x86_64 y driver TT-KMD >= 2.11.
- Memoria del dispositivo: los pesos en bfp4 ocupan 52,16 GB en el repositorio; el grafo de decodificacion usa un buffer de traza de 256 MiB.
- Consumo medido: 35,6 W en el chip P150; las pruebas se realizaron en QuietBox 2 (4x Blackhole p300c, 180 W TDP).
- No cabe en GPU de consumo: el despliegue esta orientado a hardware Tenstorrent, no a RTX 4090 ni similares.
- Despliegue: tt-model-manager (comandos tt-model pull/serve/check/stop), tensix-runner, tensix-kernels de Xylolabs y ttnn==0.83.0.
- Servidor: HTTP compatible con OpenAI, max_num_seqs = 1, max_model_len = 1280.
- Rendimiento estimado: 4,99 tokens/s en decodificacion; el primer arranque empaqueta caches locales de MoE y compila kernels TT-NN por longitud de prompt.
- vLLM aparece en las etiquetas del repositorio, aunque la documentacion proporcionada describe el servidor de tt-model.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Despliegue | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-tt-model (Xylolabs) | MoE, 40 capas x 4 bucles de expertos | 1280 tokens | Apache 2.0 | Tenstorrent Blackhole P150 | Bundle en HF, 0 descargas a la fecha de consulta |
| thinkingmachines/Inkling-2-Mini (modelo base) | MoE | no disponible | Apache 2.0 | Segun model card del autor base | Repositorio en HF |
| Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix | Pesos bfp4 del base | no disponible | Apache 2.0 (pesos apache-2.0) | Tenstorrent Blackhole | Repositorio en HF (52,16 GB) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a licencia, arquitectura y formato de despliegue.

## Limitaciones y advertencias

- No es un modelo nuevo: es un bundle de despliegue; las capacidades reales dependen de thinkingmachines/Inkling-2-Mini.
- Contexto muy limitado: 1280 tokens, insuficiente para tareas de contexto largo.
- Concurrencia nula: max_num_seqs = 1 implica atender una peticion cada vez.
- Rendimiento bajo: 4,99 tokens/s en decodificacion, adecuado para pruebas pero no para produccion de alto trafico.
- Requiere hardware especifico: Blackhole P150, Linux x86_64 y TT-KMD >= 2.11; no funciona en GPU convencional.
- El primer arranque compila kernels TT-NN por longitud de prompt y empaqueta caches de MoE, lo que anade latencia inicial.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- Cambios recientes en el bundle (v0.4.0 de tensix-runner y tensix-kernels) corrigen el orden de las matrices de expertos; recomienda volver a descargar el bundle.
- Idiomas, sesgos y riesgo de alucinacion del modelo base: no disponibles en la informacion proporcionada.
- Uso comercial: la licencia Apache 2.0 lo permite tanto en el bundle como en los pesos, sujeto a los terminos del modelo base.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Inkling-2-Mini-tt-model
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pesos bfp4: https://huggingface.co/Xylolabs/Inkling-2-Mini-Tenstorrent-Tensix
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/inkling-2-mini-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
