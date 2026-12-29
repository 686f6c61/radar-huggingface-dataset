# xinyuan-h/lumen-neutts-mini-1

## Resumen
Lumen NeuTTS Mini 1 Pack es un paquete de activos de síntesis de voz (TTS) en dispositivo derivado de `neuphonic/neutts-mini-1` y del proyecto `neuphonic/neutts` v2.0.0, empaquetado por el autor `xinyuan-h` para su uso en la aplicación Reading Partner (Lumen). El repositorio no contiene un modelo único, sino un conjunto de pesos cuantizados en formato GGUF (`neutts-backbone-q8_0.gguf` y `neutts-decoder-q8_0.gguf`), voces predefinidas en formato `.mtv`, datos del front-end de texto y runtimes nativos sin telemetría.

El modelo resuelve el problema de disponer de TTS local y ligero (unos 37 millones de parámetros totales y 0,1 GB de repositorio) sin dependencias de nube. Es relevante ahora porque el creciente interés en asistentes de lectura y accesibilidad en dispositivo exige alternativas empaquetadas, reproducibles y con licencia explícita, como esta, aunque su adopción en la comunidad es todavía mínima (0 descargas y 0 likes en el momento de redactar esta ficha).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS con backbone y decoder separados) |
| Parametros totales | 37.043.409 (según metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | No disponibles (voces incluidas en chino e inglés) |
| Licencia | NeuTTS Open License v1.1 |
| Formato de pesos | GGUF (q8_0) |

## Arquitectura y entrenamiento
El paquete se compone de dos ficheros GGUF cuantizados a q8_0: un backbone (`neutts-backbone-q8_0.gguf`) y un decoder (`neutts-decoder-q8_0.gguf`), lo que sugiere una arquitectura de dos etapas típica de los sistemas TTS neuronales (generación de representaciones acústicas y decodificación a audio). Se incluyen además voces predefinidas en formato `.mtv` (`yt_691.mtv` en chino y `oscar.mtv` en inglés), datos del front-end de texto bajo `neutts-data/` y runtimes nativos precompilados sin telemetría en `runtime/v2.0.0/`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación (RLHF/DPO). El modelo es una derivación de `neuphonic/neutts-mini-1` y de `neuphonic/neutts` v2.0.0, por lo que la arquitectura y el entrenamiento originales corresponden a esos proyectos; el autor de este repositorio solo realiza el empaquetado.

## Capacidades
- Síntesis de voz (TTS) en dispositivo a partir de texto.
- Dos voces incluidas: una en chino (`yt_691.mtv`) y una en inglés (`oscar.mtv`).
- Ejecución local mediante runtimes nativos sin telemetría.
- Datos de front-end de texto incluidos para el preprocesamiento de la entrada.
- No se dispone de información sobre clonación de voz, control de prosodia, emoción, tool calling ni capacidades de agente.

## Casos de uso
- Lectura en voz alta en aplicaciones de lectura: el paquete incluye voces y runtimes nativos pensados para Reading Partner, de modo que puede integrarse directamente en un lector que convierta texto a audio localmente.
- Accesibilidad para personas con discapacidad visual: al ejecutarse en dispositivo sin telemetría, permite narrar contenido sin enviar texto a servicios externos.
- Aprendizaje de idiomas: las voces en chino e inglés permiten practicar pronunciación y escucha en ambas lenguas dentro de una misma aplicación.
- Asistentes sin conexión: su tamaño reducido (0,1 GB de repositorio) facilita incluirlo en aplicaciones de escritorio o móviles que deban funcionar sin red.
- Prototipado de pipelines TTS en GGUF: los ficheros q8_0 permiten evaluar el modelo con runtimes compatibles con GGUF antes de integrarlo en producción.
- Investigación en TTS ligero: con 37 millones de parámetros, sirve como referencia de bajo coste para comparar calidad y latencia frente a modelos TTS mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con 37 millones de parámetros en q8_0, el peso de los ficheros GGUF es de aproximadamente 37 MB, por lo que la inferencia cabe holgadamente en memoria de cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con unos pocos cientos de MB libres sería suficiente, aunque no se han publicado requisitos oficiales.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del modelo; no se especifican modelos concretos.
- Opciones de despliegue: runtimes nativos incluidos en `runtime/v2.0.0/`; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lumen NeuTTS Mini 1 Pack | 37.043.409 | No disponible | NeuTTS Open License v1.1 | GGUF en Hugging Face |
| neuphonic/neutts-mini-1 | No disponible | No disponible | No disponible | Hugging Face |
| neuphonic/neutts (v2.0.0) | No disponible | No disponible | No disponible | GitHub |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de calidad ni de mantenimiento.
- La licencia NeuTTS Open License v1.1 restringe el uso comercial según el umbral de ingresos anuales de la Sección 5; es necesario revisar `LICENSE` y `THIRD_PARTY_NOTICES.md` antes de usarlo en producción.
- Solo se incluyen dos voces (chino e inglés); no hay información sobre otros idiomas.
- No se dispone de información sobre sesgos, riesgo de alucinación o limitaciones de contexto del modelo.
- Al ser un paquete derivado, la responsabilidad sobre la arquitectura y el entrenamiento originales recae en los proyectos `neuphonic/neutts-mini-1` y `neuphonic/neutts`.
- No se confirma compatibilidad con los ecosistemas de despliegue más habituales (vLLM, llama.cpp, Ollama, TGI).

## Enlaces
- Hugging Face: https://huggingface.co/xinyuan-h/lumen-neutts-mini-1
- Modelo base: https://huggingface.co/neuphonic/neutts-mini-1
- Repositorio original: https://github.com/neuphonic/neutts
