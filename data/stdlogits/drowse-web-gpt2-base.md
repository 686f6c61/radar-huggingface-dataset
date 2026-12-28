# stdlogits/drowse-web-gpt2-base

## Resumen

drowse-web-gpt2-base es una conversión a float16 de GPT-2 Base (124,4 millones de parámetros) publicada por stdlogits para alimentar drowse.ai, una aplicación que ejecuta el modelo en el navegador mediante WebGPU e intercepta el flujo residual durante la generación para leer y dirigir la activación. El repositorio contiene únicamente los pesos en float16 (con cómputo en float32), el tokenizador y el paquete de geometría base (estadísticas neutras y variedades de concepto por defecto para cada contexto); no incluye lentes ni paquetes de unidades.

El modelo mantiene la arquitectura GPT-2 original de openai-community/gpt2 con una longitud de contexto de 1024 tokens y está orientado a generación de texto autocompletada sin instrucciones. Su relevancia radica en ser un caso práctico de interpretabilidad mecánica en el cliente: el motor WebGPU melatonin permite inspeccionar el flujo residual (stream residual) y manipular conceptos en el dispositivo, sin servidor, con verificación de SHA-256 por archivo y revisiones inmutables.

Al ser una conversión directa del checkpoint original, hereda las limitaciones de GPT-2 y la licencia mixta por componente (mixed-artifact-licenses), detallada en LICENSES.md.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 (según checkpoint base openai-community/gpt2) |
| Parametros totales | 124.439.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | Pesos float16; no se documentan formatos cuantizados adicionales (GGUF, INT8, etc.) |
| Idiomas soportados | no disponibles |
| Licencia | mixed-artifact-licenses (licencia por componente; ver LICENSES.md) |
| Formato de pesos | Safetensors (checkpoint float16 de Transformers) |

## Arquitectura y entrenamiento

Es una conversión de pesos, no un entrenamiento nuevo. El modelo base es openai-community/gpt2 (revisión 607a30d783dfa663caf39e06633721c8d4cfcd7e), un transformer decoder-only de 124.439.808 parámetros con atención causal y ventana de 1024 tokens. Los pesos se almacenan en float16 y el cómputo se realiza en float32, según indica la model card.

No se documenta en la información disponible el corpus de entrenamiento original (número de tokens, composición, uso de RLHF o DPO) ni innovaciones técnicas del propio checkpoint; la única particularidad del repositorio es el paquete de geometría base: estadísticas neutras y variedades de concepto (manifolds) por defecto ajustadas con el motor melatonin. La conversión se genera con `browser-runtime/convert_f16_artifacts.py` del repositorio stdlogits/drowse.ai, y los artefactos del paquete se listan en `hosted-pack-artifacts.json` con sus digests.

## Capacidades

- Generación de texto por autocompletado (modelo base, no afinado para seguir instrucciones ni chat).
- Lectura e intervención del flujo residual mediante el paquete de geometría base (estadísticas neutras y variedades de concepto), orientada a interpretabilidad y dirección de la generación.
- Ejecución íntegra en el dispositivo del usuario mediante WebGPU con el motor melatonin.
- Integración con Transformers (librería declarada) y compatibilidad con endpoints y text-generation-inference según las etiquetas del Hub.
- Verificación de integridad de descargas: revisiones inmutables y comprobación de SHA-256 por archivo en la aplicación drowse.ai.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión, audio o modo thinking: no disponibles.

## Casos de uso

- Interpretabilidad mecánica en el navegador: usar el modelo junto con el paquete de geometría para inspeccionar qué conceptos se activan en el flujo residual durante una generación, sin infraestructura de servidor.
- Dirección de la generación (steering): ajustar el vector de activación extraído en capas intermedias para aumentar o reducir un concepto concreto en la salida, útil en demostraciones y docencia de interpretabilidad.
- Prototipado de aplicaciones WebGPU: emplear el checkpoint float16 y el motor melatonin como referencia reproducible para medir rendimiento de inferencia en el cliente con 1024 tokens de contexto.
- Completado de texto local sin conexión: autocompletar fragmentos en una aplicación web o PWA sin depender de una API externa, apto para entornos con requisitos de privacidad (los datos no salen del dispositivo).
- Investigación reproducible: cada descarga queda fijada a una revisión inmutable y verificada por SHA-256, lo que facilita comparar experimentos sobre exactamente los mismos pesos float16.
- Base para experimentos de conceptos por contexto: el paquete incluye variedades de concepto por defecto para cada contexto, de modo que se pueden contrastar intervenciones a distintas longitudes de secuencia dentro de la ventana de 1024 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de una conversión float16 de GPT-2 Base sin cambios de arquitectura, el rendimiento esperado en tareas de generación sería el del checkpoint original, pero la model card no aporta cifras.

## Requisitos de hardware

- VRAM estimada: con 124,4 millones de parámetros en float16, los pesos ocupan aproximadamente 249 MB; añadiendo activaciones y caché KV para 1024 tokens, la huella se mantiene en el orden de cientos de MB.
- Cabe holgadamente en GPU de consumo (RTX 3090, RTX 4090, GPUs integradas con suficiente memoria compartida para WebGPU) y también en el navegador cuando hay soporte de WebGPU.
- Despliegue: Transformers (formato nativo del repositorio), Text Generation Inference y endpoints compatibles, indicados en las etiquetas del Hub; el motor WebGPU melatonin del proyecto es el destinado a la aplicación drowse.ai. No se documenta compatibilidad con llama.cpp, Ollama ni GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| stdlogits/drowse-web-gpt2-base | 124,4 M | 1024 tokens | mixed-artifact-licenses | Conversión float16 de GPT-2 + paquete de geometría para interpretabilidad en WebGPU |
| openai-community/gpt2 (base) | 124,4 M | 1024 tokens | MIT (según el modelo original; verificar LICENSES.md en esta conversión) | Checkpoint original en Transformers, sin artefactos de interpretabilidad |
| alternativas de 124 M con contexto 1024 | no disponible | no disponible | no disponible | No se han consultado datos adicionales |

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no tiene modo chat ni system prompt y produce completados directamente a partir del prefijo.
- Ventana de contexto limitada a 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Con 124,4 millones de parámetros, presenta las limitaciones típicas de GPT-2: alto riesgo de alucinación, razonamiento aritmético y lógico débil, y calidad de código limitada.
- Sesgos conocidos del corpus de entrenamiento de GPT-2 (estereotipos de género, raza y profesión, según la documentación pública del modelo original).
- La licencia es mixta por componente: es imprescindible revisar LICENSES.md antes de un uso comercial, porque las condiciones de los pesos originales y las de los artefactos del paquete pueden diferir.
- El paquete de geometría base no incluye lentes ni paquetes de unidades; funcionalidades de interpretabilidad más avanzadas requieren artefactos adicionales no presentes en este repositorio.
- La inferencia en navegador depende de WebGPU y del motor melatonin; en equipos sin WebGPU u con memoria gráfica insuficiente no es viable.
- No se han publicado resultados de benchmarks ni evaluaciones de idiomas; el soporte multilingüe efectivo no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/drowse-web-gpt2-base
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-gpt2-base/blob/main/LICENSES.md
- Modelo base: https://huggingface.co/openai-community/gpt2/tree/607a30d783dfa663caf39e06633721c8d4cfcd7e
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Repositorio de la aplicación drowse.ai: https://github.com/stdlogits/drowse.ai
- Aplicación: https://drowse.ai
