# zelusmeetai/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-Q4_0-GGUF

## Resumen

Este repositorio contiene una cuantización GGUF en Q4_0 puro del modelo Qwen3.5-9B-Uncensored-HauhauCS-Aggressive, un derivado sin censura del Qwen3.5 de 9B de Alibaba. Lo publica el usuario zelusmeetai y su propósito es específico: proporcionar pesos con todos los bloques en Q4_0 para que funcionen con el backend Qualcomm Hexagon (NPU) de llama.cpp y con pruebas de auto-verificación en GPU, que requieren estrictamente este formato de bloque. Los GGUF publicados del modelo original mezclan tipos de cuantización, lo que rompe esos flujos.

El modelo base tiene 8.953.803.264 parámetros (unos 9B) y la cuantización ocupa 5,05 GB en disco. Se generó con `llama-quantize` de llama.cpp (release b13042) a partir del GGUF Q8_0 del repositorio original, usando la opción `--pure` para forzar Q4_0 en todos los tensores. La licencia declarada es Apache-2.0.

Es relevante ahora porque el despliegue en NPU de Qualcomm (Hexagon) y los pipelines de validación en GPU exigen formatos de bloque homogéneos, y este repositorio resuelve esa carencia concreta para un modelo de 9B que cabe en dispositivos de consumo. No obstante, la información publicada sobre el modelo base (idiomas, contexto, datos de entrenamiento) es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5 de 9B; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (todos los bloques); origen Q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-Q4_0.gguf`, 5.051.130.240 B) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. Se trata de un derivado de la familia Qwen3.5 de 9B, con 8.953.803.264 parámetros, pero la model card del repositorio no describe capas, atención, ni si incorpora mecanismos híbridos. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

Lo que sí está documentado es el proceso de cuantización: se partió del GGUF Q8_0 del repositorio HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive (commit `0a41c68809d375475f954be12ba7c40efa56c2a9`), y se aplicó `llama-quantize --allow-requantize --pure ... Q4_0` con llama.cpp b13042. La innovación técnica de este repositorio es precisamente la homogeneidad del formato: todos los bloques de pesos quedan en Q4_0, condición necesaria para el backend Hexagon de llama.cpp y para pruebas de auto-verificación en GPU. El SHA-256 del archivo resultante es `6f73548b4730e34e04d98c82e97724d6a9d654eb6738248706b3b53628f5cf2e`.

## Capacidades

- Generación de texto conversacional: el tag `conversational` indica uso orientado a diálogo multi-turno.
- Modelo sin censura (uncensored): el nombre del modelo base sugiere un ajuste que reduce los rechazos en contenido sensible, aunque no se documentan los detalles del ajuste.
- Inferencia en dispositivo (on-device): el tag `on-device` y el tamaño de 5,05 GB permiten ejecución local.
- Compatibilidad con llama.cpp: formato GGUF y backend Hexagon (NPU de Qualcomm).
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere despliegue vía API compatible con endpoints estándar.
- Tool calling, agentes, visión, audio, modo thinking o capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia en NPU Qualcomm: el propósito declarado del repositorio es alimentar el backend Hexagon de llama.cpp, que exige bloques Q4_0 puros; se usaría en dispositivos con SoC Snapdragon para ejecutar un modelo de 9B localmente sin GPU dedicada.
- Auto-verificación en GPU: los pipelines de validación que requieren Q4_0 homogéneo pueden usar este archivo para comprobar el comportamiento del cuantizador y del runtime sin mezclar tipos de bloque.
- Asistente conversacional local: con 5,05 GB y tag `conversational`, cabe en equipos de consumo y sirve para diálogos multi-turno sin depender de la nube.
- Prototipado de aplicaciones sin censura: útil para investigar comportamientos del modelo en dominios donde los filtros estándar interfieren, siempre con las advertencias de la sección de limitaciones.
- Despliegue vía endpoints compatibles: el tag `endpoints_compatible` permite integrarlo en servicios que expongan una API tipo OpenAI para pruebas internas.
- Evaluación comparativa de cuantizaciones: al ser Q4_0 puro, sirve como referencia para medir la degradación frente al Q8_0 original en tareas de generación de texto.
- Pruebas de latencia en hardware móvil: el tamaño reducido permite medir throughput en NPU y comparar con ejecución en CPU/GPU del mismo dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: unos 5,05 GB solo para los pesos; con overhead de contexto y runtime, prever 6-7 GB en Q4_0.
- GPU recomendadas: no se especifican en la información proporcionada; por tamaño, cualquier GPU con 8 GB o más puede alojar los pesos.
- GPU de consumo: cabe en tarjetas de 8 GB (por ejemplo, RTX 3060 Ti, RTX 4060) y en equipos con 16 GB de RAM unificada.
- NPU: backend Qualcomm Hexagon de llama.cpp, que es el objetivo declarado del repositorio.
- Opciones de despliegue: llama.cpp (incluido el backend Hexagon), y por formato GGUF también Ollama y otros runners compatibles; vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zelusmeetai/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-Q4_0-GGUF | 8,95B | no disponible | GGUF Q4_0 puro | Apache-2.0 | Cuantización específica para NPU Hexagon |
| HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive (Q8_0) | 8,95B | no disponible | GGUF Q8_0 | Apache-2.0 | Modelo base de esta cuantización; mayor precisión y tamaño |
| Qwen3.5-9B (original de Alibaba) | ~9B | no disponible | safetensors y GGUF | no disponible | Modelo con alineación estándar, sin el ajuste uncensored |

No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: el ajuste uncensored puede producir contenido sensible, ofensivo o inapropiado; requiere moderación externa en producción.
- Riesgo de alucinación: no se documenta ninguna mitigación específica en la información disponible.
- Idiomas y contexto: no disponibles; no se puede garantizar cobertura multilingüe ni una ventana de contexto concreta.
- Licencia: Apache-2.0 permite uso comercial, pero la model card del repositorio original no incluye archivo LICENSE propio; el autor de esta cuantización añade el texto canónico de Apache-2.0.
- Precisión: Q4_0 es una cuantización agresiva; puede degradar tareas de razonamiento o código frente al Q8_0 original.
- Madurez: el repositorio tiene 0 descargas y 0 likes, creado y actualizado el 2026-12-12; no hay evidencia de uso en producción.
- Compatibilidad: el formato Q4_0 puro está pensado para Hexagon y pruebas de GPU; otros runtimes pueden esperar mezclas de tipos y comportarse de forma distinta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive-Q4_0-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- llama.cpp (herramienta de cuantización y runtime): https://github.com/ggml-org/llama.cpp
- Texto de la licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
