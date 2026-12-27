# Xylolabs/DeepSeek-V4.1-Flash-1214-Strata

## Resumen

DeepSeek-V4.1-Flash-1214-Strata es un checkpoint de pesos empaquetados ("Strata") del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por Xylolabs para su ejecucion en cuatro chips Tenstorrent Blackhole mediante el runtime `tt-model` y el runner `tt-strata`. El paquete ocupa 131,81 GB en el repositorio (131,8 GB reportados por Hugging Face) y requiere ademas 203 GB de tablas Engram mapeadas en memoria host, descargadas por separado del repositorio upstream.

El modelo base es una arquitectura MoE (mixture of experts) identificada en los tags como `deepseek_v41` y `moe`, con decodificacion especulativa MTP (multi-token prediction) disponible en el runtime, aunque desactivada en las mediciones publicadas. El interes actual radica en que demuestra una via de despliegue de un modelo MoE de gran tamano sobre hardware no-NVIDIA (Tenstorrent Blackhole, configuracion tp4-ep4), con metricas de eficiencia energetica publicadas: 149,1 W y 20,50 J/token.

La relevancia practica es acotada pero clara: no es un modelo nuevo entrenado, sino un formato de pesos y un runner optimizados para un acelerador especifico. Quien no disponga de hardware Tenstorrent no puede aprovechar este checkpoint directamente y deberia recurrir al modelo base en su formato original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), tipo `deepseek_v41`; tablas Engram externas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el checkpoint indica arquitectura MoE, pero no se detalla el ratio) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (tag `fp8`); empaquetado propietario Strata para Tenstorrent |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos upstream); Apache-2.0 para el empaquetado Strata y el codigo del runner |
| Formato de pesos | safetensors (48 shards en el repo upstream; el paquete Strata incluye capas 2 a 7 propias) |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo upstream DeepSeek-V4.1-Flash-1214, de arquitectura MoE con atencion tipo transformer. Xylolabs no entrena el modelo: reempaqueta los pesos en formato Strata y los adapta a una configuracion paralela tp4-ep4 (tensor parallel 4, expert parallel 4) sobre cuatro chips Tenstorrent Blackhole, tipicamente en una TT-QuietBox 2 con dos P300x2.

Un elemento distintivo es la separacion de las tablas Engram (203 GB), que no se incluyen en el repositorio Strata y se mapean en memoria host desde el repositorio upstream, descargando los shards `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors`. El runtime soporta MTP (multi-token prediction) para decodificacion especulativa, si bien las cifras publicadas se obtuvieron con MTP desactivado. No se han publicado datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si el modelo base utilizo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo, heredados del modelo base DeepSeek-V4.1-Flash-1214.
- Soporte de agentes: la model card incluye un prompt de arranque para asistentes de programacion que ejecutan el modelo en `tt-model`.
- Ejecucion en hardware Tenstorrent Blackhole con paralelismo tp4-ep4.
- Decodificacion especulativa mediante MTP en el runtime (desactivada en los benchmarks publicados).
- Capacidades multilingues: no disponibles (el campo de idiomas del repositorio esta vacio).

## Casos de uso

- Despliegue on-premise de un MoE grande sobre infraestructura Tenstorrent: el paquete Strata permite servir el modelo en cuatro chips Blackhole con `tt-model serve`, sin GPU NVIDIA, en entornos donde la eficiencia energetica o la soberania de hardware son requisito.
- Evaluacion de coste energetico por token en centros de datos: las metricas publicadas (149,1 W, 20,50 J/token, 7,27 tok/s de generacion) permiten calcular el coste operativo frente a alternativas GPU para cargas de generacion de texto.
- Investigacion en quantizacion y empaquetado para aceleradores no-NVIDIA: el formato Strata y el codigo `tt-strata` (Apache-2.0) sirven como base para reproducir y extender el flujo de conversion de checkpoints safetensors fp8.
- Asistencia a programacion mediada por agentes: la model card proporciona un prompt listo para que un agente de codigo arranque el servidor en el puerto 20000 y ejecute comprobaciones con `tt-model check`.
- Banco de pruebas de decodificacion especulativa: el runtime permite activar MTP, por lo que es util para medir el impacto de la decodificacion especulativa en latencia y throughput sobre Blackhole.
- Validacion de integridad de checkpoints en pipelines MLOps: las 10 comprobaciones de respuesta (`Answer checks 10/10`) y la instruccion de redescargar las capas 2 a 7 si se descargo antes del 23 de diciembre de 2026 muestran un flujo de verificacion reproducible.

## Benchmarks y rendimiento

Los unicos datos publicados son las comprobaciones de respuesta y las mediciones de velocidad del propio autor, sobre TT-QuietBox 2, CPU host Ryzen 9 9950X a 4,3 GHz (boost desactivado), con MTP desactivado, 512 tokens de entrada en prosa inglesa y 128 tokens de salida.

| Checkpoint | Tamano | Answer checks | Time to first token | Velocidad de prompt | Velocidad de generacion | Potencia | J/token | Memoria por chip |
|---|---|---|---|---|---|---|---|---|
| Strata P300x2 | 131,81 GB | 10/10 | 12,5 s | 41,0 tok/s | 7,27 tok/s | 149,1 W | 20,50 | 31,41 GiB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible, ni comparativas con otros checkpoints.

## Requisitos de hardware

- Hardware objetivo: cuatro chips Tenstorrent Blackhole, en configuracion tp4-ep4 (el autor cita una TT-QuietBox 2 con dos P300x2).
- Memoria por chip: 31,41 GiB en la configuracion medida.
- Memoria host adicional: 203 GB para mapear las tablas Engram del modelo upstream.
- CPU host de referencia: Ryzen 9 9950X con boost desactivado (4,3 GHz).
- No cabe en GPU de consumo: el checkpoint requiere el runtime `tt-model` o `tt-strata` sobre Blackhole; no se documenta soporte para CUDA, llama.cpp, Ollama, vLLM ni TGI.
- Despliegue: `tt-model-manager` con el paquete `Xylolabs/DeepSeek-V4.1-Flash-1214-Strata-tt-model`, o el runner `python -m tt_strata.runners.deepseek_v41_runner` con `--chips 4 --serve --port 20000`.
- Latencia y throughput medidos: 12,5 s hasta el primer token, 41,0 tok/s en procesamiento de prompt y 7,27 tok/s en generacion, con un consumo de 149,1 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Strata (Xylolabs) | no disponible (MoE) | no disponible | 10/10 answer checks; 7,27 tok/s en 4x Blackhole | MIT (pesos) / Apache-2.0 (codigo) | Hugging Face, solo para Tenstorrent Blackhole |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (upstream) | no disponible | no disponible | no disponible en esta informacion | MIT | Hugging Face, formato safetensors generico |
| deepseek-ai/DeepSeek-V4.1-Flash-1214-Strata-tt-model | no disponible | no disponible | no disponible | no disponible | Hugging Face, paquete de despliegue |

La comparativa con modelos de terceros del mismo tamano no esta disponible en la informacion proporcionada. La unica diferencia documentada entre el checkpoint Strata y el upstream es el empaquetado para Blackhole y el requisito de descargar por separado las tablas Engram y determinadas capas.

## Limitaciones y advertencias

- Dependencia total de hardware Tenstorrent Blackhole: el checkpoint no es utilizable en GPU NVIDIA, AMD ni en CPU con llama.cpp u Ollama.
- Requiere 203 GB adicionales de memoria host para las tablas Engram, ademas de los 131,81 GB del repositorio.
- Si se descargo el repositorio antes del 23 de diciembre de 2026, las capas 2 a 7 deben descargarse de nuevo; de lo contrario el checkpoint es incorrecto.
- No se publican datos de sesgo, tasas de alucinacion ni evaluaciones de seguridad; al ser un reempaquetado del modelo base, hereda los sesgos de este.
- No hay informacion sobre idiomas soportados ni longitud de contexto; no debe asumirse cobertura multilingue.
- Las mediciones publicadas (7,27 tok/s) corresponden a MTP desactivado y a un host concreto; el rendimiento real puede variar.
- Las tablas Engram se mapean en memoria host, lo que implica un cuello de botella de ancho de banda que condiciona la latencia.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Blackhole, Tensix y Wormhole son marcas de Tenstorrent Inc.
- La licencia MIT aplica a los pesos upstream; el codigo de empaquetado y el runner Strata usan Apache-2.0 con atribucion a Jiyong Youn (hletrd) y Xylolabs Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Strata
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paquete de despliegue tt-model: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Strata-tt-model
- Repositorio tt-strata (v0.1.4): https://github.com/XylolabsInc/tt-strata/tree/v0.1.4
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (activos e imagenes de marca): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- BENCHMARKS.md: ./BENCHMARKS.md (referenciado en la model card, no accesible desde la informacion proporcionada)
