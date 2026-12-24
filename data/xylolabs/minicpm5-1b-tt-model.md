# Xylolabs/MiniCPM5-1B-tt-model

## Resumen

MiniCPM5-1B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base openbmb/MiniCPM5-1B sobre un chip Tenstorrent Blackhole `P150` mediante el stack tensix-runner/tensix-kernels y `ttnn==0.83.0`, exponiendo un servidor HTTP compatible con la API de OpenAI. No es un modelo nuevo: es una integracion de inferencia que carga los pesos del modelo en formato `bfp8` (bloque de punto flotante de 8 bits) desde el repositorio Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix (1,53 GB).

El modelo base tiene 1.000 millones de parametros y esta orientado a generacion de texto; la ficha del paquete no aporta detalles sobre arquitectura, datos de entrenamiento ni idiomas. Su relevancia es de infraestructura: demuestra la ejecucion de un LLM de 1B en aceleradores no-GPU (Tenstorrent Blackhole) con una interfaz compatible con OpenAI, lo que facilita integrarlo en herramientas existentes sin reescribir clientes.

El repositorio registra 0 descargas y 0 likes en el momento de la consulta y fue creado el 20 de diciembre de 2026. La licencia es Apache-2.0 tanto para los scripts de despliegue como para los pesos heredados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base openbmb/MiniCPM5-1B, tipo transformer segun la nomenclatura MiniCPM; no detallado en la informacion proporcionada) |
| Parametros totales | 1.000 millones (1B, segun el identificador del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor incluido) |
| Tipos de cuantizacion | `bfp8` (bloque de punto flotante de 8 bits); pesos en `bfp8/` de 1,53 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto); pesos sujetos a la licencia de openbmb/MiniCPM5-1B (apache-2.0) |
| Formato de pesos | `bfp8` (carpeta `bfp8/`, 1,53 GB, commit `855e7421b9be`); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna ni el proceso de entrenamiento del modelo base openbmb/MiniCPM5-1B: no se indican numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas del modelo. Lo unico confirmado es que se trata de un modelo de 1B parametros para generacion de texto, del que Xylolabs ha generado una version en `bfp8`.

El componente diferenciador de este repositorio es la capa de ejecucion: tensix-runner y tensix-kernels (commits fijados en `install.sh`) sobre `ttnn==0.83.0`, con pesos servidos como un modelo de inferencia tipo `vllm` en un servidor HTTP compatible con OpenAI. La primera ejecucion compila kernels TT-NN por longitud de prompt en la cache `.tt-cache`. El paquete se distribuye mediante `tt-model-manager` (`tt-model pull --with-weights` y `tt-model serve`).

## Capacidades

- Generacion de texto en modo completion/chat via API compatible con OpenAI.
- Soporte de tool calling, verificable con `tt-model check --tools`.
- Ejecucion con prompt de sistema y control de parametros habituales del servidor OpenAI (no detallado que parametros concretos).
- Servicio de inferencia con una sola peticion concurrente (`max_num_seqs = 1`).
- Razonamiento, codigo, matematicas, vision, audio o agentes multi-paso: no detallados en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de generacion de texto local en un Blackhole `P150`: usar `tt-model serve` para exponer un endpoint OpenAI y conectar cualquier cliente compatible. Apropiado por su baja friccion de integracion y consumo de 60 W medido en la prueba de referencia.
- Asistentes de chat con contexto moderado: con 4224 tokens de ventana y soporte de tool calling, sirve para conversaciones de soporte con prompt de sistema fijo y llamadas a herramientas sencillas.
- Prototipado de pipelines de agentes tecnicos: el endpoint `--tools` permite validar flujos basicos de function calling antes de migrar a hardware con mayor concurrencia.
- Inferencia en entornos con restricciones de potencia: los 60 W medidos y el TDP de 180 W del chasis QuietBox 2 lo hacen interesante para despliegues embebidos o de borde con suministro limitado.
- Evaluacion de hardware Tenstorrent: el modelo sirve como benchmark reproducible (ISL 512, OSL 128) para comparar versiones de `ttnn` y kernels en Blackhole.
- Generacion de texto por lotes de baja concurrencia: tareas de reescritura, clasificacion o resumen de documentos cortos procesados secuencialmente, donde el throughput (alrededor de 253 tokens/s de generacion) es suficiente.
- Experimentacion con cuantizacion `bfp8`: el repo facilita comparar la calidad de la version `bfp8` frente al modelo base original con las metricas de divergencia KL publicadas en el repositorio de pesos.

## Benchmarks y rendimiento

Datos medidos en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`) para el perfil `p150`:

| Perfil | ISL | OSL | Usuarios | TTFT | pp (tokens/s) | tg (tokens/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 29.9 | 17.133,5 | 253,79 | 60.0 | 0,216 | 1 chip bfp8 (d4096: 210,17) |

No se incluyen resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de calidad en la informacion proporcionada. Las metricas de divergencia KL y de exactitud de comprobacion de respuestas se remiten al repositorio Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix.

## Requisitos de hardware

- Acelerador obligatorio: 1 chip Tenstorrent Blackhole `P150` (no se menciona soporte para GPU convencional en este paquete).
- Sistema operativo: Linux x86_64.
- Requisitos de software: TT-KMD >= 2.11, `tt-model` (tt-model-manager) y `ttnn==0.83.0`; `install.sh` instala SFPI 7.96.0 en el venv del bundle si falta.
- Memoria de pesos: 1,53 GB en `bfp8`, que debe residir en la memoria del dispositivo Blackhole.
- No cabe en GPU de consumo como RTX 4090 porque el paquete esta compilado para el backend Tensix/TT-NN; para GPU habria que usar el modelo base openbmb/MiniCPM5-1B con otro runtime.
- Opciones de despliegue: `tt-model pull` / `tt-model serve` (servidor HTTP compatible con OpenAI), con `tt-model check` y `tt-model stop` para verificacion y parada.
- Latencia y throughput: TTFT de 29,9 ms con ISL 512, prefill de 17.133,5 tokens/s, generacion de 253,79 tokens/s y 0,216 J por token con 1 usuario.
- Primera ejecucion: compila kernels por longitud de prompt en `.tt-cache`, por lo que el arranque inicial es mas lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-1B-tt-model | 1B (base) | 4224 | Tenstorrent Blackhole P150 (ttnn 0.83.0) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| openbmb/MiniCPM5-1B | 1B | no disponible en esta ficha | Cualquiera compatible con el modelo base | Apache-2.0 | Hugging Face (modelo base) |
| Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix | 1B (base) | no disponible | Tenstorrent (solo pesos `bfp8`) | Apache-2.0 (pesos heredados) | Hugging Face (repositorio de pesos) |

Esta comparativa se limita a los artefactos relacionados que aparecen en la informacion proporcionada; no se dispone de datos de rendimiento de modelos alternativos de 1B para contrastar calidad.

## Limitaciones y advertencias

- Servidor de una sola peticion (`max_num_seqs = 1`): no apto para cargas concurrentes sin poner en cola o escalar instancias.
- Ventana maxima de 4224 tokens: insuficiente para documentos largos o conversaciones extensas.
- Dependencia fuerte de hardware y versiones: Blackhole `P150`, TT-KMD >= 2.11 y `ttnn==0.83.0`; los commits de tensix-runner y tensix-kernels estan fijados en `install.sh`.
- Compilacion de kernels en el primer arranque segun longitud de prompt en `.tt-cache`: el coste de arranque no es despreciable y puede requerir precarga.
- Cuantizacion `bfp8`: introduce perdida de precision frente a los pesos originales; la magnitud debe verificarse con las metricas de KL publicadas en el repositorio de pesos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, como en cualquier modelo de 1B de generacion de texto.
- Idiomas soportados y sesgos: no disponibles; el modelo base no documenta cobertura linguistica en esta ficha.
- Restricciones de licencia: Apache-2.0 permite uso comercial siempre que se conserven avisos de copyright (`LICENSE`, `NOTICE`, Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.); los pesos siguen la licencia del modelo base openbmb/MiniCPM5-1B.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte de la comunidad limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-tt-model
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Pesos `bfp8`: https://huggingface.co/Xylolabs/MiniCPM5-1B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (imagenes y utilidades del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
