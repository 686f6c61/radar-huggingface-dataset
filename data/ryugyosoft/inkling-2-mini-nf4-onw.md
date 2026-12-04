# ryugyosoft/Inkling-2-Mini-nf4-onw

## Resumen

Inkling 2 Mini nf4 onw es una conversión del modelo Thinking Machines Inkling 2 Mini para su uso con onw, una aplicación que ejecuta modelos de lenguaje sobre la NPU de Intel. El modelo original es un Mixture of Experts (MoE) de 26.000 millones de parámetros totales con 128 expertos, de los que se activan 8 por token. Su rasgo arquitectónico más singular es una estructura en bucle: las 12 capas centrales se repiten 3 veces, de modo que cada token atraviesa 48 capas de cálculo efectivo.

Esta versión concreta no es un nuevo entrenamiento, sino una redistribución de pesos derivada del GGUF UD-Q4_K_M de Unsloth. El autor ha convertido los expertos a NF4 (4 bits con escala por fila, tras una rotación de Hadamard de 128 dimensiones) para que la NPU de Intel los lea de forma óptima. Los expertos se calculan en la NPU, mientras que la atención, el enrutador del MoE y el control del bucle permanecen en CPU.

Es relevante porque demuestra inferencia de un MoE de 26B sobre hardware de consumo con NPU integrada (Lunar Lake, NPU 4000 en adelante), alcanzando unos 10 tok/s con 16 GB de memoria y streaming de expertos desde SSD. La licencia Apache-2.0 facilita su uso comercial y la integración mediante API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con estructura en bucle (12 capas internas repetidas 3 veces) |
| Parametros totales | 26B (modelo base) |
| Parametros activos | 8 de 128 expertos por token |
| Longitud de contexto | 65536 tokens |
| Tipos de cuantizacion | NF4 para expertos (escala por fila tras rotacion de Hadamard de 128 dimensiones); Q8 para proyecciones de atencion en CPU |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binario propietario de onw (`experts.bin`, `cpu.bin`) mas `engine.json`, `tokenizer.json` y plantilla de chat |
| Tamano del repo | 14.1 GB |
| Hardware objetivo | Intel NPU 4000 o superior (Lunar Lake en adelante) |
| Version de la app | onw 3.7.0 o superior |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura MoE con 128 expertos y activación de 8 por token. La innovación estructural es el bucle: las 12 capas intermedias se ejecutan 3 veces, lo que resulta en 48 capas de cómputo por token sin incrementar el número de parámetros. El enrutador selecciona los expertos en cada iteración del bucle.

Esta conversión no incluye información sobre el dataset de entrenamiento original ni sobre procesos de RLHF o DPO; la model card se limita al proceso de conversión. El autor detalla el pipeline técnico: los pesos originales están en NVFP4 con escalas fp8 cada 16 elementos; se aplica una rotación de Hadamard de 128 dimensiones y se convierten a NF4 con escala por fila. La divergencia respecto al GGUF de referencia medida en KL es de 0,027 con un prompt de 600 tokens (proyección de prompt también en NPU) y de aproximadamente 0,004 en generación. Respecto a la versión INT4 previa, el error de pesos baja del 13,4 % al 10,8 %.

La inferencia separa el trabajo: la NPU calcula los 8 expertos seleccionados en una sola ejecución (48 veces por token), mientras que la CPU gestiona las proyecciones de atención en Q8, el enrutador y el control del bucle. Para la carga del prompt se agrupan las multiplicaciones por experto de modo que cada peso se lee una sola vez, y solo el último token se recalcula de forma exacta en CPU. El sistema incluye streaming de expertos desde SSD con lectura directa (sin caché del sistema operativo) y un mecanismo de prelectura basado en coincidencia de secuencias del historial de conversación con retroceso exacto en caso de fallo.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Modo de razonamiento con profundidad configurable (none a high).
- Llamada a herramientas (tool calling / function calling).
- Razonamiento multi-paso dentro del modo de pensamiento.
- Capacidad de código y matemáticas heredada del modelo base (no cuantificada en la información disponible).
- Inferencia sobre NPU de Intel con reparto CPU/NPU.
- API compatible con OpenAI para integración con aplicaciones externas.
- Sin capacidad de visión: la model card indica explícitamente que no lee imágenes.

## Casos de uso

- Asistente conversacional local en portátiles con Lunar Lake: el modelo corre sobre la NPU con 16 GB de RAM, permitiendo un chatbot privado sin conexión a servicios en la nube, con unos 10 tok/s y contexto de hasta 64K tokens.
- Automatización de agentes con tool calling: la profundidad de razonamiento configurable y el soporte de function calling permiten construir agentes que encadenan llamadas a APIs en un portátil sin GPU dedicada.
- Procesamiento de documentos largos en japonés e inglés: con 65536 tokens de contexto se pueden resumir o extraer información de contratos, informes o transcripciones extensas manteniendo el modelo en local.
- Integración en herramientas de desarrollo mediante API compatible con OpenAI: sustituir un endpoint remoto por el servidor local de onw en editores o scripts que ya usan la interfaz OpenAI.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en el dispositivo, es apto para datos sensibles en sanidad, legal o administración pública donde no se permite enviar información a terceros.
- Prototipado de aplicaciones de IA en hardware Intel: sirve como banco de pruebas para desarrolladores que quieran validar flujos de inferencia en NPU antes de escalar a servidores con aceleradores Intel.
- Uso educativo e investigación sobre arquitecturas MoE con bucle: el modelo permite experimentar con un MoE de 26B en un equipo de consumo, útil para estudiar el comportamiento de enrutadores y del bucle en generación real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente proporciona métricas de rendimiento de inferencia y de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| Generación de texto | ~10 tok/s (Lunar Lake, NPU 4000, 16 GB, Ubuntu) |
| Generación en chat | ~8,5-9,5 tok/s |
| Carga de prompt | ~14 s para 600 tokens |
| Divergencia KL (prompt 600 tokens) | 0,027 |
| Divergencia KL (generación) | ~0,004 |
| Error de pesos vs. original | 10,8 % (frente a 13,4 % de la versión INT4) |
| Memoria total en RAM | ~15 GB (si cabe entera) |
| Memoria en RAM en equipo de 16 GB | ~8,5 GB (resto por streaming desde SSD) |

## Requisitos de hardware

- NPU Intel 4000 o superior (Lunar Lake en adelante); no funciona en NPU de generaciones anteriores.
- RAM: 16 GB mínimo para el modo con streaming; ~15 GB si se quiere mantener todo el modelo en memoria.
- Almacenamiento: 14,1 GB para el modelo; se recomienda SSD por el streaming de expertos.
- GPU no necesaria; el cómputo principal recae en la NPU y la CPU.
- No cabe en GPU de consumo convencionales en este formato, ya que los pesos están empaquetados para onw y la NPU de Intel.
- Despliegue: exclusivamente mediante la aplicación onw 3.7.0 o superior; expone una API compatible con OpenAI. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con estos pesos.
- Latencia estimada de carga de prompt: ~14 s para 600 tokens; throughput de generación ~10 tok/s.
- Ajuste recomendado en equipos de 16 GB: limitar el contexto a 8K-16K para reservar más expertos en memoria y mejorar la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Formato |
|---|---|---|---|---|---|
| Inkling 2 Mini nf4 onw (esta ficha) | 26B totales, 8/128 activos | 65536 | Apache-2.0 | NPU Intel 4000+ | Binario onw |
| Inkling 2 Mini onw (INT4) | 26B totales, 8/128 activos | 65536 | Apache-2.0 | NPU Intel 4000+ | Binario onw |
| thinkingmachines/Inkling-2-Mini (original) | 26B totales, 8/128 activos | no disponible | Apache-2.0 | GPU convencional | safetensors (presumiblemente) |
| unsloth/Inkling-2-Mini-GGUF (UD-Q4_K_M) | 26B totales, 8/128 activos | no disponible | Apache-2.0 | CPU/GPU con llama.cpp | GGUF |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoría en la información proporcionada. La diferencia clave entre esta versión y la INT4 es la fidelidad de cuantización (10,8 % frente a 13,4 % de error de pesos) con tamaño y velocidad prácticamente idénticos.

## Limitaciones y advertencias

- Solo funciona en NPU Intel 4000 o superior; no es portable a GPU NVIDIA, AMD ni a NPU de generaciones previas.
- Requiere la aplicación onw 3.7.0 o posterior; los pesos no son compatibles con llama.cpp, vLLM, Ollama ni TGI.
- Idiomas limitados a japonés e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Sin capacidad de visión: no procesa imágenes.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- La cuantización NF4 introduce un error de pesos del 10,8 % y una divergencia KL de 0,027 en prompt, lo que puede degradar tareas sensibles a la precisión numérica.
- El streaming de expertos desde SSD degrada el rendimiento si el almacenamiento es lento o si el contexto es muy largo.
- En equipos de 16 GB, la memoria disponible limita el contexto práctico a 8K-16K tokens para mantener velocidad aceptable.
- No se han publicado datos sobre sesgos del modelo base ni sobre su comportamiento en dominios especializados.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo convertido; conviene validar el comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/Inkling-2-Mini-nf4-onw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Aplicación onw: https://huggingface.co/ryugyosoft/onw
- Versión INT4 previa: https://huggingface.co/ryugyosoft/Inkling-2-Mini-onw
