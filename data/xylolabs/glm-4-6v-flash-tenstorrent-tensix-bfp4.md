# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4 es una cuantizacion y empaquetado de los pesos del decodificador de texto de zai-org/GLM-4.6V-Flash (modelo multimodal imagen-texto, arquitectura GLM-4V) realizada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (Blackhole/Wormhole) mediante el runtime tensix-runner y la libreria tt-metal/ttnn. No es un modelo entrenado desde cero, sino una conversion a block floating point (bfp4-mix) en el formato de tiles que espera el hardware Tensix.

El problema que resuelve es la ejecucion de un modelo multimodal de gran tamano en silicio no-GPU: los pesos se cuantizan en bloque a `bfloat4_b` y `bfloat8_b` en lugar de `bf16`, reduciendo el repositorio a 9.43 GB y permitiendo inferencia en un unico chip Blackhole p300c (180 W TDP en TT-QuietBox 2). Es relevante ahora porque demuestra que el formato block floating point de Tenstorrent aguanta el modelo con una divergencia media (KL) de 0.02167 y 92.8 % de coincidencia top-1 respecto al modelo en bf16.

La ficha documenta una version cuantizada y con licencia MIT derivada del modelo base; el modelo fundacional completo (capacidades de vision, parametros, contexto) se describe en la model card de zai-org/GLM-4.6V-Flash, de la cual esta conversion solo redistribuye el decodificador de texto y la cabeza LM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer decoder (GLM-4V, derivado de zai-org/GLM-4.6V-Flash); pesos cuantizados en bloques Tensix (bfloat4_b / bfloat8_b) |
| Parametros totales | no disponible (el repo pesa 9.43 GB en bfp4-mix-packed; no se indica numero de parametros) |
| Parametros activos | no disponible (no se indica si el modelo base es MoE) |
| Longitud de contexto | no disponible (el benchmark reporta tg128 a distancia 4096, pero no se declara la ventana maxima) |
| Tipos de cuantizacion | block floating point: bfloat4_b (attention y MLP down) y bfloat8_b (MLP gate/up), capas 0-2 en bfloat8_b; resto en bf16 |
| Idiomas soportados | zh (chino), en (ingles) segun tags de la model card; el KL se midio en ingles y coreano |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-mix-packed/`); unpack a bf16 para Transformers con `tensix_bfp.packed unpack` |
| Libreria / runtime | transformers (tag), ejecucion real en tensix-runner v0.2.0+ |
| Hardware objetivo | Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2) |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-4.6V-Flash es un transformer multimodal (image-text-to-text) de la familia GLM-4V. Esta ficha corresponde a la conversion para hardware Tensix: el decodificador de texto y la cabeza LM se empaquetan en tiles y se cuantizan en bloque con precision mixta, manteniendo en `bfloat4_b` las capas de atencion y la proyeccion `down` del MLP, y en `bfloat8_b` las proyecciones `gate`/`up` del MLP y las capas 0-2 completas. El resto de pesos permanece en `bf16`.

No se ha entrenado en esta publicacion (no hay RLHF/DPO ni datos de entrenamiento nuevos reportados). El ajuste tecnico es de cuantizacion y empaquetado: el repositorio `tensix-bfp-gptq` de Xylolabs define el formato block floating point y el comando de unpack, y la model card reporta una divergencia KL media de 0.02167 y un 92.8 % de coincidencia top-1 respecto al modelo en `bf16` sobre 16,256 posiciones (WikiText-2 y Wikipedia en coreano). El benchmark de la ficha se hizo con batch 1, decodificacion eager sin especulacion, paridad greedy 32/32 en el camino de texto.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino (idiomas declarados).
- Capacidad multimodal imagen-texto heredada del modelo base (pipeline `image-text-to-text`); esta conversion se centra en el decodificador de texto y la cabeza LM.
- Inferencia bilingue en el eje zh/en, con evaluacion de calidad adicional en coreano (KL) aunque no se declara como idioma soportado.
- Ejecucion sobre aceleradores Tenstorrent (tensix-runner/ttnn) como alternativa a GPU CUDA.
- Soporte de cuantizacion block floating point con precisión mixta (bfp4/bfp8/bf16).
- El pipeline original GLM-4V soporta entrada de imagenes, pero las capacidades detalladas (tool calling, agentes, razonamiento paso a paso) no estan documentadas en esta ficha y deben consultarse en la model card del modelo base.

## Casos de uso

- Inferencia on-premise en aceleradores Tenstorrent: desplegar el modelo multimodal en un unico chip Blackhole p300c a 50 W efectivos (180 W TDP), adecuado para entornos con requisitos de eficiencia energetica y sin GPU NVIDIA.
- Servicio de captioning y VQA bilingue: usar el pipeline `image-text-to-text` para describir imagenes y responder preguntas en ingles y chino en aplicaciones de e-commerce manejadas localmente.
- Evaluacion e investigacion de cuantizacion: el formato bfp4-mix-packed sirve como referencia para medir degradacion (KL 0.02167, top-1 92.8 %) frente al modelo en bf16 en tareas de investigacion sobre compresion.
- Procesamiento documental en edge: clasificacion y extraccion en flujos con imagenes y texto en chino/ingles, donde un chip de bajo consumo sustituye a una GPU.
- Desarrollo con agentes de codigo sobre tensix-runner: la model card incluye un prompt de arranque rapido para que un agente de codigo ejecute la inferencia, util en pipelines de automatizacion.
- Microservicio de generacion de texto multi-turno en servidores con aceleradores TT: integrado via tensix-runner con pipeline `image-text-to-text` para consultas de baja latencia en batch 1.
- Migracion de modelos a hardware no-CUDA: servir como plantilla reproducible (`tensix_bfp.packed unpack`) para convertir otros modelos GLM/Transformer al formato Tensix.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---:|---|
| KL media vs bf16 | 0.02167 | 16,256 posiciones, WikiText-2 + Wikipedia coreano |
| Coincidencia top-1 | 92.8 % | mismas posiciones |
| Prefill pp512 | 3,934 tok/s | Blackhole p300c, batch 1, ttnn 0.83.0 |
| Decode tg128 (d=0) | 11.57 tok/s | 1 chip, eager decode |
| Decode tg128 (d=4096) | 11.58 tok/s | 1 chip, eager decode |
| Consumo | 50.0 W | TT-QuietBox 2, 180 W TDP |
| Energia por token | 3.931 J/tok | 1 chip |
| Paridad greedy | 32/32 | camino de texto |

No se han publicado resultados comparativos de MMLU, HumanEval o GSM8K en la informacion disponible; los datos anteriores son de cuantizacion y de rendimiento en chip Tenstorrent. No hay resultados para el modelo base GLM-4.6V-Flash en esta ficha.

## Requisitos de hardware

- No cabe en GPU consumer: no hay soporte CUDA indicado; el formato y los kernels son especificos de Tenstorrent Tensix (tt-metal, ttnn, tt-forge).
- Hardware recomendado: un Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP). El benchmark se hizo en un unico chip, con 50.0 W medidos en generacion.
- Consumo y energia: 3.931 J/tok en decode (d=0 y d=4096 casi identicos), 3,934 tok/s en prefill pp512.
- Latencia: decode de unos 86 ms/token a 11.57 tok/s, lo que representa una generacion lenta para uso interactivo.
- Despliegue: tensix-runner v0.2.0+, con tt-metal/ttnn (`ttnn 0.83.0` en el benchmark). Para usar con Transformers hay que hacer `unpack` a bf16 usando `python -m tensix_bfp.packed unpack` de tensix-bfp-gptq; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Tamaño en disco: repositorio de 9.4 GB en safetensors empaquetados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4 (esta ficha) | no disponible | no disponible | KL 0.02167, top-1 92.8 %, 11.57 tok/s en Blackhole p300c | MIT | HF, requiere tensix-runner |
| zai-org/GLM-4.6V-Flash (modelo base) | no disponible | no disponible | no disponible | MIT (segun la conversion) | HF |
| Xylolabs GLM-4.6V-Flash-Tenstorrent-Tensix (bfp4-mix sin empaquetar) | no disponible | no disponible | Mismos pesos; unpack en bf16 | MIT | HF |
| Versiones GGUF de GLM-4V (comunidad) | no disponible | no disponible | no disponible | no disponible | HF |

No hay datos suficientes para comparar frente a otros modelos multimodales de tamano similar; la informacion no incluye parametros ni benchmarks de comparables.

## Limitaciones y advertencias

- Es una cuantizacion: introduce una degradacion medible (KL 0.02167, top-1 92.8 %) respecto al modelo en bf16; el 7.2 % de posiciones no coinciden.
- La ficha solo documenta el decodificador de texto y la cabeza LM; cualquier capacidad de vision del pipeline `image-text-to-text` queda fuera de esta conversion.
- Idiomas declarados limitados a chino e ingles; no hay datos de soporte para espanol. La evaluacion de KL en coreano no implica que sea idioma soportado.
- Hardware muy especifico: no funciona en GPU CUDA ni en CPU estandar sin el proceso de unpack a bf16. No hay soporte declarado en vLLM, llama.cpp, Ollama o TGI.
- Rendimiento de decode bajo (11.57 tok/s) inadecuado para chat interactivo en tiempo real a batch 1.
- Licencia MIT: uso comercial permitido, pero se debe citar zai-org/GLM-4.6V-Flash; las modificaciones se detallan en `NOTICE`.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se ha publicado informacion sobre parametros, ventana de contexto, tool calling o alucinaciones del modelo; evaluar con la model card del modelo base antes de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Model Zoo / guia de ejecucion: https://modelzoo.xylolabs.com/m/glm-4.6v-flash-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- NOTICE (cambios respecto al modelo base): https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4/blob/main/NOTICE
