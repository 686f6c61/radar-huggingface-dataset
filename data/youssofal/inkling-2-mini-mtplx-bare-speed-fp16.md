# Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed-FP16

## Resumen

Inkling-2-Mini-MTPLX-Bare-Speed-FP16 es un paquete cuantizado del modelo abierto Inkling 2 Mini de Thinking Machines Lab, optimizado para ejecutarse en Macs con Apple Silicon (M1 y M2) mediante MTPLX, el runtime que lleva la predicción multi-token (MTP) a macOS. El modelo original es un Mixture-of-Experts de 26.400 millones de parametros totales, con 3.400 millones activos por token, cabeza draft propia y una ventana de contexto de hasta 1.048.576 tokens.

El paquete ocupa 16,02 GB e incluye vision (pipeline image-text-to-text), tool calling y capacidades de programacion y agentes. Los expertos estan en NVFP4 (4 bits), con atencion y capa de salida tambien en 4 bits y pesos en FP16; esta variante "Bare Speed" prioriza el tamano de descarga frente a la calidad de replicacion de distribucion (KL media de 0,0292 respecto a los pesos oficiales, 94,1% de coincidencia top-1).

Su relevancia radica en hacer viable un MoE de 26B en equipos de consumo Apple con 32 GB de memoria unificada, y como ajuste tensionado en 24 GB, con soporte directo de clientes de agentes como Claude Code, Codex, OpenCode, Pi y Hermes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con cabeza draft de prediccion multi-token (MTP); runtime MLX/MTPLX |
| Parametros totales | 26.4B (modelo base Inkling-2-Mini) |
| Parametros activos | 3.4B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (segun memoria disponible: 28.672 con 24 GB, 163.840 con 32 GB, 749.568 con 64 GB, 1.048.576 con 96 GB o mas) |
| Tipos de cuantizacion | Expertos NVFP4 (4 bits), ultimas 4 capas convertidas desde MXFP8; atencion y salida en 4 bits; pesos FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (runtime MTPLX/MLX) |

## Arquitectura y entrenamiento

El modelo base thinkingmachines/Inkling-2-Mini es un Mixture-of-Experts de 26.4B parametros totales y 3.4B activos por token, con una cabeza draft para prediccion multi-token que habilita decodificacion especulativa. El paquete esta empaquetado en 24 capas de expertos: 20 en NVFP4 tal como los libero Thinking Machines y las 4 ultimas convertidas de MXFP8 a NVFP4, con atencion y proyeccion de salida cuantizadas a 4 bits y pesos en FP16 para Macs M1 y M2.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable del ecosistema es MTPLX de Youssofal, que lleva MTP y decodificacion especulativa a Apple Silicon via MLX; el muestreo por defecto replica el de Thinking Machines (temperatura 1.0, sin top-p ni top-k).

## Capacidades

- Generacion de texto, programacion y tareas de agentes.
- Capacidad multimodal de vision: pipeline image-text-to-text, con lectura de capturas de pantalla (el autor documenta que el modelo leyo el nombre y los numeros de un test fallido desde una captura).
- Soporte de tool calling y function calling.
- Soporte de flujos de agentes multi-paso, compatible con clientes como Claude Code, Codex, OpenCode, Pi y Hermes.
- Capacidades multilingues: no disponibles.
- Ventana de contexto muy extendida (hasta 1.048.576 tokens segun memoria disponible).
- Ejecucion local en macOS 14 o superior sobre Apple Silicon, con APIs OpenAI y Anthropic servidas localmente (127.0.0.1:8000).

## Casos de uso

- Asistente de programacion local en Mac: la integracion directa con Claude Code, Codex, OpenCode, Pi y Hermes permite lanzar un agente de codigo sobre los pesos locales con un solo comando `mtplx start`, sin enviar codigo a la nube.
- Revision de codigo y depuracion asistida por capturas: el modelo puede leer errores en imagenes y sugerir correcciones, util en pipelines de revision donde los logs llegan como capturas de pantalla.
- Agentes autonomos con tool calling: en tareas de varias etapas (buscar, editar, verificar), la cabeza MTP acelera la generacion sobre hardware Apple sin GPU dedicada.
- Desarrollo asistido en equipos de memoria limitada: con 32 GB o incluso 24 GB de memoria unificada, se puede ejecutar un MoE de 26B en local, util para developers sin acceso a GPUs dedicadas.
- Prototipado local con APIs OpenAI o Anthropic compatibles: mediante `mtplx serve` se expone el modelo en 127.0.0.1:8000 para conectar herramientas existentes que hablan esos protocolos.
- Conversaciones tecnicas de contexto largo: la ventana escalable hasta 1.048.576 tokens permite cargar repositorios o documentacion extensa con 64-96 GB de memoria unificada.
- Evaluacion offline y confidencial de modelos abiertos: al ser Apache 2.0 y ejecutarse en local, es adecuado para entornos con restricciones de privacidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye, en cambio, metricas de fidelidad de cuantizacion frente a los pesos oficiales (KL media y coincidencia top-1) y tests internos:

| Paquete | Descarga | Expertos | Atencion, salida y vocabulario | KL media | Coincidencia top-1 |
|---|---:|---|---|---:|---:|
| **Bare Speed FP16** (este) | 16.02 GB | 4-bit (NVFP4) | 4-bit | 0.0292 | 94.1% |
| Optimized Speed FP16 | 17.24 GB | 4-bit + 1 capa 8-bit (MXFP8) | 8-bit | 0.0155 | 96.1% |
| Optimized Quality FP16 | 20.19 GB | como lanzado (4-bit, ultimas 4 capas 8-bit) | 16-bit | 0.0174 | 95.7% |

Medicion del 22 de noviembre de 2026, tras un prompt de 4.142 tokens y 256 posiciones en la ruta de codigo de M1/M2. Este paquete aprobo 6 de 6 tests pequenos de programacion. No hay velocidades medidas en M1/M2; como referencia, el gemelo BF16 alcanzo 61 tokens por segundo en un M5 Max con MTPLX 3.2.0.

## Requisitos de hardware

- VRAM/memoria estimada: 16.02 GB de descarga; requiere 32 GB de memoria unificada para ejecucion comoda y es un "ajuste tensionado" con 24 GB; 16-18 GB no son suficientes (el autor recomienda modelos mas pequenos en esos equipos).
- GPU compatibles: Apple Silicon M1 y M2 (incluidos M1 Max, M1 Ultra, M2 Max, M2 Ultra), MacBook Pro y Mac Studio con macOS 14 o superior.
- Cabe en GPU consumer: si, en equipos Mac de 24-32 GB o mas, mediante memoria unificada.
- Opciones de despliegue: MTPLX 2.13 o posterior (recomendado 3.2 en M1-M4), instalable con `brew install youssofal/mtplx/mtplx` o `pip install mtplx`; app MTPLX para macOS; `mtplx serve` expone APIs OpenAI y Anthropic en 127.0.0.1:8000. No se indica soporte para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no medidos en M1/M2; referencia de 61 tok/s en M5 Max para el gemelo BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-MTPLX-Bare-Speed-FP16 | 26.4B totales / 3.4B activos | Hasta 1.048.576 tokens | 4-bit (NVFP4) + FP16 | Apache 2.0 | Mac M1/M2 via MTPLX |
| Inkling-2-Mini-MTPLX-Optimized-Speed-FP16 | 26.4B totales / 3.4B activos | Hasta 1.048.576 tokens | 4-bit con 1 capa 8-bit; atencion/salida 8-bit | Apache 2.0 | Mac M1/M2, 32 GB |
| Inkling-2-Mini-MTPLX-Optimized-Quality-FP16 | 26.4B totales / 3.4B activos | Hasta 1.048.576 tokens | como el oficial (4-bit, ultimas 4 capas 8-bit); atencion/salida 16-bit | Apache 2.0 | Mac M1/M2, 36 GB+ |
| Qwen 3.5 9B FP16 (MTPLX) | no disponible | no disponible | FP16 | no disponible | Mac M1/M2 con 16-18 GB (modelo mas pequeno sugerido) |
| MiMo V2.6 Qwen 9B (MTPLX) | no disponible | no disponible | no disponible | no disponible | Mac M3-M5 con 16-18 GB |

## Limitaciones y advertencias

- Es una cuantizacion agresiva (4-bit en atencion, salida y vocabulario): KL media de 0.0292 y coincidencia top-1 del 94,1% frente a los pesos oficiales, frente al 0.0155 y 96,1% del paquete Optimized Speed. Puede degradar la calidad en tareas sensibles.
- En 24 GB de memoria solo cabe un contexto de 28.672 tokens; la ventana maxima de 1.048.576 exige 96 GB o mas.
- No hay mediciones de velocidad en M1/M2; el rendimiento sera inferior a los 61 tok/s del M5 Max con BF16.
- Limitaciones de idioma: no Hay informacion disponible sobre idiomas soportados.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la model card; se recomienda validar en produccion como cualquier modelo cuantizado.
- Licencia Apache 2.0, permisiva para uso comercial, pero el runtime MTPLX y el propio modelo base pueden tener condiciones propias; verificar antes de desplegar.
- Requiere macOS 14 o superior y MTPLX 2.13 o posterior (en M1-M4 mejor 3.2), y no funciona en equipos de 16-18 GB.
- Las etiquetas del modelo mencionan un modo de razonamiento (thinking), pero los detalles de comportamiento no estan disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed-FP16
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime MTPLX: https://mtplx.com
- Benchmarks y tests de MTPLX para Inkling 2 Mini: https://mtplx.com/models/inkling-2-mini/
- Comparativa MTPLX: https://mtplx.com/compare/
- Paquete Optimized Speed FP16: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed-FP16
- Paquete Optimized Quality FP16: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Quality-FP16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
