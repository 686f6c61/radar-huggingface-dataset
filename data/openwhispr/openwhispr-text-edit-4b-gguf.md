# OpenWhispr/openwhispr-text-edit-4b-GGUF

## Resumen

OpenWhispr Text Edit 4B es un modelo especializado en la edición de transcripciones de voz (post-ASR) desarrollado por OpenWhispr para dictado en tiempo real y ejecución local. Parte de Qwen/Qwen3.5-4B y se distribuye exclusivamente en formato GGUF cuantizado para llama.cpp. Su función no es conversacional general: recibe una transcripción en bruto (de Whisper o del propio motor OpenWhispr Ribbon 1) y la limpia preservando el contenido literal del hablante.

El modelo elimina muletillas, tartamudeos y falsos arranques, resuelve autocorrecciones habladas ("el martes, no, espera, el jueves"), formatea números, fechas, divisas, listas y entidades técnicas habladas (identificadores `snake_case`, flags CLI, rutas de fichero, símbolos), y aplica diccionarios personalizados, diccionarios de equipo y perfiles de tono por aplicación. Una característica de diseño clave es que nunca obedece instrucciones contenidas en la transcripción: los prompts dictados se editan como texto, no se ejecutan.

Con 4.205.751.296 parámetros y una arquitectura híbrida Gated DeltaNet + GQA, se posiciona como el escalón de máxima precisión de la familia OpenWhispr Text Edit (0.8B, 2B y 4B). Es relevante para desarrolladores que integran dictado en aplicaciones de escritorio con privacidad estricta, ya que todo el procesamiento ocurre en el dispositivo con un fichero Q4_K_M de 2,71 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 híbrida Gated DeltaNet + GQA (32 capas: 24 DeltaNet + 8 atención completa) |
| Parametros totales | 4.205.751.296 (4,0B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (entrenado para turnos de dictado de hasta ~600 palabras por segmento) |
| Tipos de cuantizacion | Q4_K_M (imatrix, recomendada); único fichero publicado |
| Idiomas soportados | inglés (`en`) |
| Licencia | GNU AGPL v3.0 (licencia comercial disponible a través de OpenWhispr) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, un transformer híbrido que combina 24 capas de Gated DeltaNet (atención lineal recurrente de estado) con 8 capas de atención completa con GQA. Esta mezcla reduce el coste de atención en contextos largos manteniendo la calidad de recuperación de las capas de atención completa. El ajuste se realizó con un LoRA de rango 64 sobre todas las proyecciones lineales, incluidas las de Gated DeltaNet, fusionado en fp32, seguido de una fase de alineamiento on-policy RPO-DPO. Los pesos finales se cuantizaron a Q4_K_M con matriz de importancia (`--imatrix`) para llama.cpp.

El entrenamiento está orientado a un contrato de petición determinista: `temperature = 0`, `enable_thinking: false`, mensaje de sistema fijo de limpieza y transcripción envuelta en etiquetas de transcripción. La model card advierte explícitamente que prompts de chat genéricos o dejar el modo de razonamiento activado degradan precisión y latencia. El modelo aprovecha además el decodificador especulativo `ngram-cache` de llama.cpp: como la limpieza copia entre el 80 y el 95 % de los n-gramas directamente de la transcripción, esta técnica aporta una aceleración de decodificación de 1,6x a 1,75x sin memoria adicional.

## Capacidades

- Limpieza de transcripciones ASR: eliminación de muletillas, tartamudeos y falsos arranques preservando el vocabulario y la voz del hablante.
- Resolución de autocorrecciones habladas a mitad de frase ("strike that", reformulaciones).
- Formateo de números, fechas, divisas, listas y estructuras de correo electrónico dictadas.
- Formateo de entidades técnicas habladas: identificadores `snake_case`, flags CLI (`--flag`), rutas de fichero, símbolos y nombres de paquetes.
- Aplicación de diccionarios personalizados, diccionarios compartidos de equipo (evaluados con 90 términos) y perfiles de tono y estilo por aplicación.
- Resistencia a inyección de prompts: no responde preguntas ni ejecuta instrucciones contenidas en la transcripción.
- Sin soporte de tool calling, function calling ni razonamiento multi-paso: el modo de razonamiento debe desactivarse.
- Sin capacidades de visión ni audio; el modelo solo procesa texto.
- Multilingüe limitado: únicamente inglés.

## Casos de uso

- Dictado en aplicaciones de escritorio: integración local en herramientas de productividad que transcriben voz y necesitan texto limpio sin enviar datos a la nube, aprovechando el fichero Q4_K_M de 2,71 GB y la latencia de 180 a 380 ms en Apple Metal con KV precalentado.
- Atención a equipos con jerga propia: aplicación de diccionarios de equipo de decenas de términos para normalizar nombres de producto, siglas internas y acrónimos durante reuniones transcritas.
- Dictado de código y comandos: conversión de identificadores hablados, flags de CLI y rutas de fichero en texto exacto, evaluado con 1.482 entidades técnicas en VoiceCodeBench (67,8 % de coincidencia exacta).
- Redacción de correos por voz: formateo de estructuras de correo, listas y fechas dictadas, con perfiles de tono distintos para clientes frente a compañeros internos.
- Subtitulado y actas de reuniones: limpieza de transcripciones largas divididas en segmentos de hasta 600 palabras, manteniendo fidelidad literal para actas y documentación.
- Asistentes de voz con privacidad estricta: despliegue en portátiles de 8 a 16 GB de RAM mediante llama.cpp sin conexión, útil en entornos sanitarios, legales o industriales con requisitos de confidencialidad.
- Corrección de notas de voz en móvil o portátil: sustitución del post-procesado heurístico de transcripciones por un modelo que resuelve autocorrecciones y muletillas de forma contextual.

## Benchmarks y rendimiento

Evaluado con llama.cpp (build b12110, `temperature = 0`, razonamiento desactivado) sobre cuatro conjuntos disjuntos.

| Modelo | Cuantización | Frozen Test v2 (1.938 filas) | Product Skills v3 (530 filas) | VoiceCodeBench CTEM (1.482 entidades) | Voice Arena ZER / AMEND | Latencia dictado corto (Metal, KV caliente, ngram-cache) |
|---|---|---|---|---|---|---|
| Text Edit 0.8B | Q8_0 | 70,9 % (71,5 % Q4) | 83,0 % (82,3 % Q4) | 54,5 % | 78,2 % / 0,447 % | ~50-120 ms |
| Text Edit 2B | Q4_K_M | 73,1 % | 85,3 % | 54,6 % | 78,8 % / 0,486 % | ~85-200 ms |
| Text Edit 4B | Q4_K_M | 73,1 % | 89,4 % | 67,8 % | 79,5 % / 0,525 % | ~180-380 ms |

El salto más pronunciado del 4B frente al 2B se da en entidades técnicas (67,8 % frente a 54,6 %) y en habilidades de producto (89,4 % frente a 85,3 %), a costa de mayor latencia. No se han publicado resultados en benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB para el fichero Q4_K_M de 2,71 GB más overhead de contexto; con ventanas de contexto largas la KV cache crece de forma proporcional.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM dedicada; Apple Silicon (Metal) es la plataforma de referencia para las latencias publicadas; también soportado en Vulkan y CUDA.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 y portátiles con 8-16 GB de RAM unificada en Apple Silicon.
- Despliegue: llama.cpp (`llama-server` build b12110 o superior) con `--jinja`, `-ngl 99` y `--spec-type ngram-cache --spec-draft-n-max 32`. No se mencionan soportes oficiales para vLLM, TGI ni Ollama en la información disponible.
- Latencia: 180-380 ms por dictado corto en Apple Metal con KV precalentado y `ngram-cache`; el throughput no se especifica.
- Aceleración: el decodificador especulativo `ngram-cache` aporta 1,6x-1,75x de velocidad de decodificación a `temperature = 0` sin memoria adicional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenWhispr Text Edit 4B | 4,0B | 262.144 | Limpieza post-ASR, máxima precisión | AGPL-3.0 (comercial disponible) | GGUF Q4_K_M, 2,71 GB |
| OpenWhispr Text Edit 2B | no disponible | no disponible | Limpieza post-ASR, equilibrio velocidad/precisión | AGPL-3.0 | GGUF Q4_K_M, 1,27 GB |
| OpenWhispr Text Edit 0.8B | no disponible | no disponible | Limpieza post-ASR, mínima latencia | AGPL-3.0 | GGUF Q8_0 y Q4_K_M, 811,8 MB |
| Qwen3.5-4B (base) | 4,0B | no disponible | Modelo generalista conversacional | no disponible en la información | Pesos originales en Hugging Face |

No se dispone de comparación con modelos de limpieza post-ASR de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, lo que limita su uso en entornos hispanohablantes sin un modelo alternativo.
- No es un modelo conversacional: usarlo con prompts de chat genéricos o con razonamiento activado degrada precisión y latencia según la model card.
- Riesgo de alucinación en transcripciones ambiguas o muy ruidosas; el modelo está diseñado para no obedecer instrucciones dictadas, pero puede introducir cambios no deseados en el texto.
- Contexto de entrenamiento limitado a turnos de hasta ~600 palabras: transcripciones más largas deben dividirse en segmentos por fronteras de frase.
- Licencia AGPL-3.0: el uso comercial en productos propietarios requiere licencia comercial de OpenWhispr; la AGPL impone obligaciones de liberación de código en despliegues en red.
- Dependencia de llama.cpp b12110 o superior y de la técnica `ngram-cache` para alcanzar las latencias publicadas; sin ella el rendimiento puede degradarse.
- Un único fichero cuantizado (Q4_K_M): no hay variantes de mayor precisión ni de menor tamaño publicadas para este modelo.
- Sin datos publicados sobre sesgos específicos del ajuste; al derivar de Qwen3.5-4B hereda los sesgos del modelo base.
- Fecha de creación del repositorio (2026-12-07) y escaso número de descargas (271) y likes (0): ecosistema de validación externa todavía reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenWhispr/openwhispr-text-edit-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 0.8B: https://huggingface.co/OpenWhispr/openwhispr-text-edit-0.8b-GGUF
- Variante 2B: https://huggingface.co/OpenWhispr/openwhispr-text-edit-2b-GGUF
- Sitio del autor: https://openwhispr.com
- Repositorio del proyecto: https://github.com/OpenWhispr/openwhispr
- Perfiles de prompt de limpieza: https://github.com/OpenWhispr/openwhispr/blob/main/src/config/cleanupPromptProfiles.ts
