# nullfoundry/Inkling-2-Mini-Uncensored-Maya

## Resumen

Inkling-2-Mini Uncensored Maya es un reempaquetado del modelo Inkling-2-Mini Uncensored en formato GGUF, adaptado al motor de inferencia maya (`maya-ik2`). No se trata de un nuevo modelo ni de un reentrenamiento: los pesos son exactamente los publicados por AtomicChat en su variante AD-Q4_K, que a su vez es una edición LoRA de rango 1 sobre `thinkingmachines/Inkling-2-Mini`. El autor, nullfoundry, únicamente reescribe el layout de tensores, los metadatos de arquitectura y los nombres de claves (`inkling2.*`, `n_visit` 48, 24 núcleos en bucle) para que el cargador de maya pueda leerlos.

El modelo base tiene 26.070.495.744 parámetros (aproximadamente 26 mil millones) y emplea una arquitectura de tipo transformer con núcleos en bucle (looped cores), una variante que reutiliza bloques internos varias veces para incrementar la profundidad efectiva sin aumentar proporcionalmente el número de parámetros. La variante "uncensored" elimina las restricciones de rechazo del modelo original, de modo que responde a peticiones que el Inkling-2-Mini estándar declinaría.

Su relevancia actual es limitada y muy específica: es un artefacto experimental, todavía en fase de pruebas según su propio autor, pensado para un motor propietario (maya) y no compatible con llama.cpp. Sirve como referencia para quienes trabajan con el ecosistema maya o quieren evaluar el impacto de una edición LoRA sin censura sobre un modelo de 26B en cuantización Q4_K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con núcleos en bucle (looped cores), layout `inkling2_loop` |
| Parametros totales | 26.070.495.744 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens en la configuración de producción del motor maya (`--max-context 32768`); la entrada de referencia unsloth opera a 196K, pero no se confirma el máximo nativo |
| Tipos de cuantizacion | Q4_K (AD-Q4_K, cuantización del archivo original); no se ofrecen otras variantes en este repo |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (layout maya, no cargable en llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente, `thinkingmachines/Inkling-2-Mini`, es un transformer con una estructura de núcleos en bucle: 24 núcleos que se recorren tres veces (`n_visit` 48 = 24 × 3), lo que permite reutilizar parámetros para simular mayor profundidad. Sobre esa base, AtomicChat aplicó una edición LoRA de rango 1 para producir la variante sin censura, y posteriormente la cuantizó a AD-Q4_K. Este repositorio no introduce ningún entrenamiento adicional: es una conversión de layout byte a byte de los pesos originales (sha256 del archivo fuente verificado e idéntico al publicado por AtomicChat).

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica destacable es el propio formato de bucle (`inkling2_loop`), que requiere un cargador específico y no es compatible con la implementación estándar de llama.cpp, que exige el layout fusionado del PR #32694.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento aritmético y resolución de problemas matemáticos de varios pasos (validado en GSM8K).
- Modo sin censura: responde a solicitudes que el modelo original rechazaría.
- No dispone de capacidad de visión: el proyector mmproj reside en el repositorio original y este archivo es solo texto.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el benchmark de GSM8K sugiere cierta capacidad de cadena de razonamiento, pero sin confirmación formal.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de motores de inferencia alternativos: sirve para probar el motor maya (`maya-ik2`) con un modelo de 26B en Q4_K sobre una única GPU de 24 GB, midiendo latencia y throughput reales frente a otras implementaciones.
- Investigación sobre alineación y censura: permite estudiar cómo una edición LoRA de rango 1 modifica el comportamiento de rechazo de un modelo base, comparando respuestas entre la variante censurada y la uncensored.
- Benchmarking de cuantización Q4_K: al ser un archivo con sha256 verificado y métricas KLD (0.0115) y top-1 (95,6 % frente a BF16), resulta útil para validar pipelines de cuantización y medir la degradación introducida.
- Pruebas de razonamiento matemático en local: con 85,4 % en las primeras 96 preguntas de GSM8K y ~74 tok/s en una RTX 3090, es viable para experimentos de evaluación de razonamiento sin infraestructura en la nube.
- Desarrollo de prototipos de asistentes sin restricciones: en entornos controlados de investigación donde se necesita un modelo que no bloquee consultas sensibles, siempre con revisión humana y cumplimiento normativo.
- Validación de formatos GGUF personalizados: como caso de estudio de conversión de layout entre ecosistemas (llama.cpp frente a maya) manteniendo los pesos idénticos.

## Benchmarks y rendimiento

Datos preliminares del autor, medidos sobre las primeras 96 preguntas del conjunto de test de GSM8K, decodificación greedy, solo texto, sin drafter, a través del servidor HTTP real:

| Metrica | Este archivo (AD-Q4_K, maya) | Base (unsloth UD-Q4_K_XL) |
|---|---:|---:|
| Preguntas resueltas | 82 / 96 = 85,4 % | 74 / 96 = 77,1 % |
| Tokens medios por pregunta | 327,8 | no disponible |
| Latencia media por pregunta | 4,42 s | no disponible |
| Tiempo total | 424,1 s (74,2 tok/s) | no disponible |
| Finalizaciones `stop` / `length` | 91 / 5 | no disponible |

Advertencia del autor: la comparación no es estrictamente equivalente, ya que la entrada base se ejecutó con contexto de 196K, drafter y paralelismo 4, mientras que esta medición usó decodificación simple, contexto de 32K y paralelismo 1. Además, el modelo hereda dos puertas no superadas del original: MMLU 79,15 % frente a 80,65 % y KL del primer token 0,94 frente a 0,10. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GB para el archivo Q4_K de 15,4 GiB más caché KV en fp8 y overhead del motor.
- GPU probada: una RTX 3090 (24 GB). Se espera funcionamiento en A100, H100 y RTX 4090 (24 GB), aunque no hay validación publicada en estas.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090).
- Despliegue: exclusivamente mediante el motor maya (`maya-ik2`) con `--engine maya`, `--max-context 32768`, `IK2_KV=fp8`, `IK2_BATCH_PREFILL=1`, `IK2_GATE_TILE=64` e `IK2_GATE_BF16=1`. No carga en llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: 4,42 s por pregunta de GSM8K y 74,2 tok/s en RTX 3090 con la configuración indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (96 preguntas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Inkling-2-Mini Uncensored Maya (este) | 26B | 32K (config. maya) | 85,4 % | Apache-2.0 | GGUF solo para motor maya |
| Inkling-2-Mini Uncensored (AtomicChat AD-Q4_K) | 26B | no disponible | no disponible (mismos pesos) | Apache-2.0 | GGUF para llama.cpp (PR #32694) |
| Inkling-2-Mini (base, thinkingmachines) | 26B | no disponible | no disponible | Apache-2.0 | safetensors y GGUF |
| unsloth Inkling-2-Mini UD-Q4_K_XL | 26B | 196K (config. usada) | 77,1 % | Apache-2.0 | GGUF para llama.cpp |

## Limitaciones y advertencias

- Modelo sin censura: responde a solicitudes que el original rechaza; el usuario es el único responsable del uso.
- Estado experimental: el autor indica explícitamente que no es una versión final ni lista para producción y desaconseja su despliegue.
- Dos puertas de calidad no superadas respecto al BF16 de referencia: MMLU 79,15 % frente a 80,65 % y KL del primer token 0,94 frente a 0,10.
- Compatibilidad restringida: no carga en llama.cpp ni en motores estándar; requiere el motor maya.
- Sin visión: el proyector mmproj no está incluido en este repositorio.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equilibrado.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de censura puede implicar obligaciones legales adicionales según la jurisdicción.
- Solo se ofrece una cuantización (Q4_K); no hay variantes de mayor precisión en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nullfoundry/Inkling-2-Mini-Uncensored-Maya
- Modelo original reempaquetado: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pull request de llama.cpp con el layout `inkling2_loop`: https://github.com/ggml-org/llama.cpp/pull/32694
- Web de AtomicChat: https://atomic.chat/
