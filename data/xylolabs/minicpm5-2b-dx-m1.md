# Xylolabs/MiniCPM5-2B-DX-M1

## Resumen

MiniCPM5-2B-DX-M1 es un paquete cuantizado en INT8 del modelo openbmb/MiniCPM5-2B, preparado por Xylolabs especificamente para el acelerador NPU DEEPX DX-M1. No se trata de un modelo entrenado desde cero, sino de una conversion del checkpoint base (revision `42433e90dad9`) al formato DXNN v9 que consume el runtime dx-open-runtime, orientado a inferencia en hardware de borde con bajo consumo.

El modelo base MiniCPM5-2B pertenece a la familia MiniCPM de OpenBMB, disenada para despliegue en dispositivos con recursos limitados. Al estar cuantizado a INT8 y empaquetado para la NPU DX-M1, el resultado es un artefacto de 5.9 GB en el repositorio que permite ejecutar un LLM de aproximadamente 2.000 millones de parametros en un modulo M.2 de bajo perfil termico.

Su relevancia radica en que demuestra el flujo de cuantizacion y empaquetado para NPUs de borde, con metricas publicadas de fidelidad frente al modelo original (KL sobre WikiText-2 y chat) y de rendimiento en el hardware objetivo. Es un caso practico de portabilidad de modelos open source a aceleradores especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de MiniCPM5-2B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | Aproximadamente 2.000 millones (segun el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `--ctx 512`) |
| Tipos de cuantizacion | INT8 (formato DXNN v9) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (pack y graphs para dx-open-runtime); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete no introduce entrenamiento nuevo: es una conversion del checkpoint openbmb/MiniCPM5-2B a INT8 y su compilacion a grafos DXNN v9 para la NPU DEEPX DX-M1. La arquitectura subyacente es la del modelo base MiniCPM5-2B, un transformer de aproximadamente 2.000 millones de parametros; la informacion proporcionada no detalla el numero de capas, dimensiones de atencion ni datos de entrenamiento del modelo original.

La innovacion tecnica de este artefacto reside en el pipeline de cuantizacion y empaquetado: el repositorio incluye un pack de decodificacion (`2.11 GiB`) y grafos de prefill para secuencia 16 (`3.96 GiB` en total), con un binario `dx_open_llm` del runtime que ejecuta el modelo sobre DX-M1. Se publican metricas de fidelidad de la cuantizacion frente al modelo original, lo que permite evaluar la perdida introducida por el INT8.

## Capacidades

- Generacion de texto autoregresiva en modo greedy (el benchmark emplea 128 tokens de entrada y 128 de salida en modo greedy).
- Inferencia en NPU de borde mediante el runtime dx-open-runtime y el binario `dx_open_llm`.
- Ejecucion con prefill y decodificacion separados, con grafos especificos para prefill de secuencia 16.
- Soporte de cuantizacion INT8 con opciones de matematica rapida (`--fast-math`) y control de hilos (`--threads`).
- Capacidades especificas del modelo base (razonamiento, codigo, tool calling, multilingue) no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia en dispositivos de borde con NPU DEEPX DX-M1: el paquete esta compilado para esta NPU y permite ejecutar un LLM de 2B en un modulo M.2, adecuado para equipos embebidos, kioscos o gateways industriales donde no hay GPU.
- Asistentes locales de bajo consumo: con un footprint de decodificacion de 2.11 GiB, el modelo cabe en memoria de un sistema empotrado y puede atender tareas de generacion de texto sin conexion a la nube.
- Prototipado de pipelines de cuantizacion: el repositorio sirve como referencia para convertir checkpoints de Hugging Face a INT8 y empaquetarlos para NPUs, incluyendo metricas de fidelidad KL.
- Evaluacion de fidelidad de cuantizacion: los valores de KL sobre WikiText-2 (0.03931, 92.2%) y chat (0.01302, 96.3%) permiten comparar la perdida del INT8 frente al modelo original en tareas de lenguaje.
- Clasificacion y respuesta a preguntas de dominio acotado: el benchmark de answer check (25/33) sugiere uso en tareas de QA simples con prompts cortos.
- Despliegue en entornos con restricciones termicas y de espacio: el formato DXNN y el runtime en Rust permiten integrar el modelo en aplicaciones nativas sin dependencias de Python.

## Benchmarks y rendimiento

Datos publicados en la model card para DEEPX DX-M1 M.2 (`dx_open_llm`, `dxm1-open 3.2.2`, 128 entrada / 128 salida, greedy, mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---|
| Footprint | 2.11 GiB decodificacion / 3.96 GiB con prefill S = 16 |
| TTFT / Decode | 875.9 ms / 14.06 tok/s (71.12 ms/tok) |
| WikiText-2 KL | 0.03931 (92.2%) |
| Chat KL | 0.01302 (96.3%) |
| Answer check | 25/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU DEEPX DX-M1 en formato M.2; el paquete no esta pensado para GPU convencional.
- VRAM/memoria: footprint de 2.11 GiB en decodificacion y 3.96 GiB con prefill de secuencia 16.
- No cabe en GPUs consumer en su formato actual: los pesos estan en DXNN v9, no en safetensors ni GGUF.
- Despliegue: runtime dx-open-runtime (Rust), binario `dx_open_llm`, rama `feat/dx-llm-supergraphs`.
- Latencia y throughput: TTFT de 875.9 ms y 14.06 tok/s en decodificacion sobre DX-M1 M.2.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-DX-M1 | ~2B | no disponible | DXNN v9 (INT8) | Apache 2.0 | Hugging Face, runtime dx-open-runtime |
| openbmb/MiniCPM5-2B (base) | ~2B | no disponible | safetensors (presumible) | Apache 2.0 | Hugging Face |
| Alternativas de 2B en NPU de borde | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos de 2B cuantizados para NPU no esta disponible en la informacion proporcionada. El modelo base openbmb/MiniCPM5-2B es la referencia directa, pero sus especificaciones completas no se detallan aqui.

## Limitaciones y advertencias

- El paquete esta acoplado a la NPU DEEPX DX-M1 y al runtime dx-open-runtime; no es portable a GPU o CPU sin reconversion.
- La cuantizacion INT8 introduce perdida de fidelidad: los KL publicados (92.2% en WikiText-2, 96.3% en chat) indican degradacion respecto al modelo original.
- El answer check de 25/33 muestra que el modelo falla en aproximadamente un 24% de las preguntas evaluadas.
- La longitud de contexto efectiva no esta documentada; el ejemplo de uso emplea 512 tokens, lo que sugiere ventanas cortas en la practica.
- Los idiomas soportados no estan disponibles; no se puede asumir multilingue sin verificacion.
- Riesgo de alucinacion propio de un modelo de 2B cuantizado, agravado por la perdida de precision del INT8.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse los ficheros LICENSE y NOTICE del repositorio para las condiciones del empaquetado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-DX-M1
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y MANIFEST: referenciados en la model card, sin URL directa en la informacion proporcionada.
