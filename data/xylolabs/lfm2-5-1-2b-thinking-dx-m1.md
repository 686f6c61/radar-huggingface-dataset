# Xylolabs/LFM2.5-1.2B-Thinking-DX-M1

## Resumen

LFM2.5-1.2B-Thinking-DX-M1 es un paquete de cuantizacion INT8 en formato DXNN v9 del modelo LiquidAI/LFM2.5-1.2B-Thinking (commit `fa4681e33c27`), preparado por Xylolabs para ejecutarse sobre el acelerador de borde DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo entrenado desde cero: es una conversión del modelo base de LiquidAI a un formato compilado especifico de NPU, con pesos cuantizados a 8 bits y grafos precompilados para decodificacion y prefill.

El modelo subyacente es un transformer de 1.200 millones de parametros con modo de razonamiento (etiquetas think), orientado a inferencia en dispositivos de borde. La relevancia de este paquete es que permite ejecutar un modelo de razonamiento de 1,2B en hardware de bajo consumo (modulo M.2 DX-M1) con un footprint de 1,10 GiB en decodificacion y una velocidad de 26,18 tokens por segundo, algo que no es posible con el modelo en precision completa en ese tipo de acelerador.

El repo ocupa 3,0 GB e incluye el pack de pesos, los grafos compilados y los directorios de prefill. La licencia del modelo base es lfm1.0 (etiquetada como "other" en Hugging Face).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI LFM2.5-1.2B-Thinking; empaquetado DXNN v9 para NPU DEEPX DX-M1) |
| Parametros totales | 1.200 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso configura `--ctx 512`; la ventana maxima del modelo base no se indica en la informacion proporcionada) |
| Tipos de cuantizacion | INT8 (pesos cuantizados en formato DXNN v9) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | DXNN v9 (pack compilado para dx-open-runtime); no safetensors ni GGUF |
| Libreria | dxrt |
| Tamano del repo | 3,0 GB |
| Hardware objetivo | DEEPX DX-M1 (modulo M.2) |
| Footprint en inferencia | 1,10 GiB en decodificacion; 2,06 GiB con prefill S=16 |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-1.2B-Thinking, un transformer de 1,2B parametros con capacidad de razonamiento explicito (etiquetas think). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Este paquete concreto no modifica la arquitectura del modelo: aplica una cuantizacion INT8 y compila los grafos para el NPU DEEPX DX-M1 en formato DXNN v9. El runtime dx-open-runtime (rama `feat/dx-llm-supergraphs`) ejecuta los grafos precompilados de decodificacion y prefill, con soporte de `--fast` y `--fast-math`. La cuantizacion se evalua con metricas de fidelidad frente al modelo original: KL de 0,02003 sobre WikiText-2 (92,7% de retencion) y KL de 0,02484 en chat (96,4% de retencion), lo que indica una degradacion moderada respecto al modelo en precision completa.

## Capacidades

- Generacion de texto con modo de razonamiento (etiquetas think).
- Razonamiento multi-paso orientado a tareas de logica y matematicas (capacidad heredada del modelo base Thinking).
- Generacion de codigo (capacidad del modelo base; no se detalla en la informacion proporcionada).
- Inferencia en dispositivo de borde sobre NPU DEEPX DX-M1 con cuantizacion INT8.
- Ejecucion con prefill y decodificacion mediante grafos compilados (dx-open-runtime).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible (el modelo base es de texto).

## Casos de uso

- Asistentes locales en dispositivos de borde: el paquete esta disenado para ejecutarse en un modulo DEEPX DX-M1 con un footprint de 1,10 GiB en decodificacion, lo que permite desplegar un modelo de razonamiento de 1,2B en equipos con restricciones de memoria y consumo.
- Procesamiento de texto en tiempo real con latencia controlada: con un TTFT de 451,7 ms y 26,18 tokens por segundo en decodificacion, es adecuado para aplicaciones interactivas de baja concurrencia en hardware embebido.
- Clasificacion y resumen de documentos cortos en el borde: la ventana de contexto configurable (el ejemplo usa 512 tokens) permite procesar fragmentos de texto en local sin enviar datos a la nube.
- Razonamiento asistido en entornos aislados: el modo Thinking permite resolver problemas de logica o matematicas en dispositivos sin conexion, manteniendo los datos en el propio hardware.
- Prototipado de pipelines de IA en NPU: el runtime dx-open-runtime y los grafos precompilados permiten validar flujos de inferencia LLM sobre DX-M1 antes de pasar a produccion.
- Evaluacion de cuantizacion INT8: las metricas de KL sobre WikiText-2 y chat permiten comparar la fidelidad del paquete frente al modelo base en tareas de generacion y conversacion.
- Integracion en sistemas embebidos con requisitos de privacidad: al ejecutarse en local sobre NPU, evita el envio de prompts a servicios externos.

## Benchmarks y rendimiento

Datos publicados en la model card para DEEPX DX-M1 M.2 (`dx_open_llm`, `dxm1-open 3.2.2`, 128 tokens de entrada / 128 de salida, greedy, mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---|
| Footprint | 1,10 GiB (decodificacion) / 2,06 GiB (con prefill S=16) |
| TTFT | 451,7 ms |
| Velocidad de decodificacion | 26,18 tok/s (38,20 ms/tok) |
| WikiText-2 KL | 0,02003 (92,7%) |
| Chat KL | 0,02484 (96,4%) |
| Answer check | 22/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: acelerador DEEPX DX-M1 en formato modulo M.2.
- Footprint de memoria en inferencia: 1,10 GiB en decodificacion; 2,06 GiB con prefill S=16.
- GPU consumer: no aplica; el paquete DXNN v9 no esta pensado para GPU, sino para NPU DEEPX.
- Opciones de despliegue: dx-open-runtime (binario `dx_open_llm`, compilado con Cargo/Rust). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 451,7 ms y 26,18 tok/s en decodificacion (medidos en DX-M1 M.2 con configuracion greedy de 128/128).
- Requisitos de compilacion: Rust/Cargo para construir `dx_open_llm` desde la rama `feat/dx-llm-supergraphs` del repositorio dx-open-runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking-DX-M1 (este) | 1,2B | no disponible | DXNN v9 (INT8) | lfm1.0 | NPU DEEPX DX-M1 |
| LiquidAI/LFM2.5-1.2B-Thinking | 1,2B | no disponible | safetensors (modelo base) | lfm1.0 | GPU/CPU |
| Alternativas de 1,2B con razonamiento | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base LiquidAI/LFM2.5-1.2B-Thinking: mismo numero de parametros y misma licencia, pero el paquete DX-M1 anade cuantizacion INT8 y compilacion para NPU a cambio de una ligera perdida de fidelidad (92,7% en WikiText-2 y 96,4% en chat segun las metricas KL). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: el paquete solo es ejecutable sobre DEEPX DX-M1 con dx-open-runtime; no es portable a GPU ni a CPU sin reconvertir el modelo.
- Perdida de fidelidad por cuantizacion: las metricas KL indican una retencion del 92,7% en WikiText-2 y del 96,4% en chat respecto al modelo base; el answer check es de 22/33, lo que sugiere errores en una parte no trivial de las respuestas.
- Riesgo de alucinacion: inherente a un modelo de 1,2B; el modo de razonamiento no elimina este riesgo.
- Contexto limitado en el ejemplo de uso: la configuracion mostrada usa `--ctx 512`; la ventana maxima real del modelo base no se especifica en la informacion proporcionada.
- Idiomas soportados no documentados: no se indica que idiomas cubre el modelo.
- Licencia lfm1.0: es una licencia "other"; deben revisarse las condiciones de uso comercial en el archivo LICENSE del repositorio antes de desplegar en produccion.
- Repositorio recien creado: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de soporte de la comunidad.
- El paquete no incluye informacion sobre tool calling, agentes ni capacidades multilingues; no deben asumirse en produccion sin verificacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Thinking-DX-M1
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking/tree/fa4681e33c27d2861d1eacc9d29ccb68840344a0
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio de referencia de Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y MANIFEST: referenciados en la model card dentro del propio repositorio de Hugging Face (no se proporciona URL directa en la informacion disponible).
