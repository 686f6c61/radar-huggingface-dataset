# UnimeType/Transliteration-4B-GGUF

## Resumen

UnimeType Transliteration-4B es un modelo de 4B parámetros especializado en transliteración: convierte texto escrito en sistemas romanizados (pinyin, romaji, hindi romanizado, hinglish, arabizi) al sistema de escritura de destino (chino simplificado, japonés, devanagari, árabe). Lo desarrolla UnimeType, empresa centrada en herramientas de entrada de texto y conversión lingüística, y se distribuye aquí en formato GGUF cuantizado a 8 bits para inferencia local.

El modelo deriva de Qwen/Qwen3.5-4B mediante ajuste fino y está pensado como motor "Convert" on-device, no como traductor ni corrector. Su valor diferencial está en preservar literales protegidos dentro de mensajes mixtos: palabras en inglés, URLs, fragmentos de código, números y secuencias de puntuación deben quedar intactos mientras solo se translitera la parte correspondiente al idioma objetivo.

Con 4.205.751.296 parámetros y licencia Apache 2.0, es relevante para desarrolladores que necesitan un conversor de teclado o de entrada de texto ejecutable en local, sin dependencia de API, con control explícito de temperatura cero y modo de razonamiento desactivado. El repositorio conserva esta versión por reproducibilidad; el propio autor remite a generaciones posteriores (2.0 v2.1 y 3.0).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-4B; detalles internos no disponibles) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como especificación; el ejemplo de despliegue usa `-c 16384` |
| Tipos de cuantización | Q8_0 (GGUF); existen Safetensors y MLX 6-bit en repositorios separados |
| Idiomas soportados | en, zh, ja, hi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0); Safetensors y MLX 6-bit en repositorios alternativos |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base Qwen/Qwen3.5-4B, un transformer decoder-only de 4B parámetros. La model card no documenta la arquitectura interna del base ni el proceso de entrenamiento: no se especifican número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO o supervisión específica para transliteración. Tampoco se detalla la técnica de ajuste (SFT, LoRA fusionado u otra).

La innovación relevante no está en la arquitectura sino en el comportamiento entrenado: el modelo opera en modo "Convert" con instrucciones de sistema que fijan un único idioma de destino, exigen devolver solo el texto convertido y desactivan el razonamiento mediante `enable_thinking: false`. El pipeline de producción de UnimeType aplica prompts específicos (no reproducidos en la model card) y un evaluador propio que comprueba estructura de contexto y preservación de literales protegidos. El autor advierte que el ejemplo de `llama-server` incluido no reproduce ese pipeline de producción.

## Capacidades

- Transliteración pinyin a chino simplificado, romaji a japonés, hindi romanizado y hinglish a devanagari, y arabizi a árabe.
- Preservación de palabras en inglés, URLs, direcciones de correo, fragmentos de código, números y secuencias de puntuación dentro de mensajes mixtos.
- Conversión de mensajes multi-cláusula con estructura de líneas y saltos de línea.
- Modo conversacional con contexto multi-turno (el autor reporta una suite específica de contexto conversacional).
- Compatible con endpoints OpenAI (`/v1/chat/completions`) vía llama.cpp.
- Razonamiento desactivable mediante `enable_thinking: false` y `--reasoning off`.
- No realiza traducción, pulido de texto ni explicaciones: es exclusivamente conversión de sistema de escritura.

## Casos de uso

- Teclados y métodos de entrada en móvil: integración como motor local que convierte pinyin o romaji en caracteres nativos mientras el usuario escribe, sin enviar pulsaciones a un servidor; el tamaño de 4B en Q8_0 permite ejecución on-device en hardware con memoria suficiente.
- Normalización de mensajes de chat multilingües: en una aplicación de mensajería, convertir la parte romanizada de un mensaje hinglish a devanagari preservando las palabras en inglés, URLs y emojis, usando temperatura 0 para reducir variabilidad.
- Preprocesado de datos para pipelines de NLP: transliterar corpus de pinyin o arabizi a su escritura nativa antes de alimentar modelos de análisis, manteniendo intactos identificadores, cifras y código embebido.
- Procesamiento de formularios y entradas de usuario: convertir nombres o direcciones escritos en romanización a la escritura local, con comprobación posterior de los literales protegidos por parte de la aplicación.
- Herramientas de accesibilidad y productividad: conversores web o de escritorio sin instalación de servidor, apoyados en el endpoint compatible con OpenAI que expone llama.cpp.
- Automatización de atención al cliente en mercados con romanización habitual: normalizar consultas de usuarios que escriben en hinglish o arabizi antes de pasarlas a un sistema de clasificación o respuesta.
- Integración en editores de código o documentación: convertir comentarios romanizados a la escritura local sin tocar bloques de código, URLs ni números de línea, gracias a las comprobaciones de preservación de code-span y literales numéricos.

## Benchmarks y rendimiento

Los datos publicados son resultados del pipeline de producción de UnimeType con Q8_0 sobre Apple silicon (M5 Pro, 48 GB), no benchmarks académicos ni una evaluación ciega independiente. Se ejecutaron el 6 de septiembre de 2026.

| Comprobación del pipeline | Resultado |
|---|---:|
| Suite fija de conversión, salida exacta aceptada | 101 / 127 |
| Suite de contexto conversacional, concordancia exacta con referencia válida | 14 / 71 |
| Estructura de contexto y recuento de literales protegidos | 74 / 76 |
| Recuento y orden de literales protegidos, casos elegibles | 31 / 32 |
| Preservación de palabras latinas, casos elegibles de suite fija | 47 / 48 |
| Preservación de URLs, casos de contexto | 16 / 16 |
| Preservación de code-span, casos de contexto | 16 / 16 |
| Preservación de literales numéricos, casos de contexto | 16 / 16 |
| Preservación de secuencias de puntuación, casos de contexto | 15 / 16 |

Advertencias del autor: la suite fija incluye 20 casos enrutados localmente, por lo que son resultados de pipeline y no precisión bruta del modelo; se excluyen cinco referencias inválidas de la concordancia de contexto pero se mantienen los 76 casos en las comprobaciones de estructura; las referencias de contexto son generadas por modelo y no revisadas por hablantes nativos; las suites se usaron en desarrollo y no constituyen un benchmark ciego independiente. El orden de alias no se fijó entre procesos, por lo que las puntuaciones no demuestran una mejora controlada frente a MLX.

## Requisitos de hardware

- El archivo publicado es Q8_0; el repositorio completo ocupa 9,0 GB.
- VRAM/memoria estimada: el autor no declara mínimo de memoria ni velocidad. Como referencia orientativa, Q8_0 de 4B ronda los 4-5 GB de pesos más overhead de contexto; con `-c 16384` el consumo crece de forma apreciable.
- Entorno verificado: Apple M5 Pro con 48 GB de memoria, llama.cpp nativo con Metal, revisión `9e0e220594af405a62835dc3a27495729fd8506b`, `-ngl 99`, `-np 1`.
- CUDA (NVIDIA), ROCm (AMD), iOS, Android y LM Studio están explícitamente no verificados para este archivo.
- Opciones de despliegue: llama.cpp (`llama-server`) con endpoint compatible con OpenAI; existen pesos Safetensors y MLX 6-bit en repositorios separados para otros runtimes.
- Latencia y throughput: no disponibles; el autor no hace ninguna afirmación al respecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration-4B (este) | 4,21B | no disponible (ejemplo a 16k) | Transliteración con preservación de literales | Apache 2.0 | GGUF Q8_0, Safetensors, MLX 6-bit |
| UnimeType Transliteration-2.0-4B (v2.1) | no disponible | no disponible | Misma tarea, 4 idiomas; 88,4 % de precisión estricta reportada | no disponible en la información | GGUF; versión 0.8B también publicada |
| UnimeType Transliteration-3.0-4B | no disponible | no disponible | Motor on-device de 12 idiomas, hasta +16 pp de precisión ciega según el autor | no disponible en la información | GGUF; familia 0.8B/2B/4B/9B |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista de texto | no disponible en la información | Safetensors |

No se dispone de datos de benchmarks independientes que permitan comparar rendimiento entre estas variantes; las cifras citadas de 2.0 y 3.0 provienen del propio autor.

## Limitaciones y advertencias

- El modelo convierte, no traduce ni corrige: no debe usarse para pulir texto o explicar contenidos.
- Un caso de contexto en árabe generó un salto de línea final extra y falló la comprobación de formato de producción; se reprodujo con una exportación BF16 local bajo una petición de producción controlada.
- Fragmentos cortos en inglés pueden convertirse en lugar de preservarse.
- Un caso de contexto en japonés perdió puntuación y un emoji.
- Nombres ambiguos, elecciones de dialecto y fragmentos cortos pueden producir conversiones erróneas.
- La preservación de literales protegidos no está garantizada: el autor recomienda revisar el resultado antes de reemplazar el texto.
- Las referencias de la suite de contexto son generadas por modelo y no revisadas por hablantes nativos; no hay benchmark ciego independiente.
- La concordancia exacta en contexto conversacional es baja (14/71), lo que limita su uso en diálogos sin validación posterior.
- CUDA, ROCm, iOS, Android y LM Studio no están verificados para este archivo.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos lingüísticos ni evaluación de equidad.
- Repositorio conservado por reproducibilidad: el autor recomienda migrar a Transliteration 2.0 v2.1 o 3.0 para desarrollo nuevo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-4B-GGUF
- Pesos Safetensors: https://huggingface.co/UnimeType/Transliteration-4B-Safetensors
- Pesos MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Versión 2.0 v2.1 GGUF: https://huggingface.co/UnimeType/Transliteration-2.0-4B-GGUF
- Versión 2.0 0.8B: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Versión 3.0 4B GGUF: https://huggingface.co/UnimeType/Transliteration-3.0-4B-GGUF
- Colección Transliteration 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la app de teclado: https://unimetype.com/download
- Conversor pinyin a chino: https://unimetype.com/tools/pinyin-to-chinese
- Conversor romaji a hiragana: https://unimetype.com/tools/romaji-to-hiragana
- Conversor inglés a hindi: https://unimetype.com/tools/english-to-hindi
- Conversor translit a cirílico: https://unimetype.com/tools/translit-to-cyrillic
