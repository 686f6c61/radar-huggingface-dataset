# rohanpatra/Muse-Glimmer-1.5-30B-Abliterated-ANE-128K

## Resumen

Muse Glimmer 1.5 30B Abliterated ANE 128K es una adaptación comunitaria del modelo Muse Glimmer 1.5 30B de Meta, publicada por rohanpatra sobre el port a Apple Neural Engine de Luoke Labs. El modelo ejecuta las 52 capas y la cabeza de salida íntegramente en la Neural Engine (ANE) de un Mac con Apple silicon, dejando la GPU casi libre (solo ejecuta el modelo borrador DFlash-2 de decodificación especulativa). Incluye una versión "abliterated" que elimina la dirección de rechazo en tiempo de ejecución, ampliación de contexto hasta 128K tokens y un servidor local compatible con la API de OpenAI con soporte de tool calling.

La arquitectura subyacente es un transformer denso de 30.000 millones de parámetros en formato 4-bit, con 52 capas. El repositorio (13,3 GB) contiene el código y el modelo compilado para ANE, mientras que dos dependencias adicionales se descargan de NetProjects. Es relevante porque demuestra inferencia local de un modelo de 30B en hardware de consumo Apple sin ocupar la GPU, con un contexto de 128K y un mecanismo de ablación que reduce los rechazos con una deriva mínima (KL 0,0003 frente al original).

El proyecto está pensado para desarrolladores que quieran un servidor LLM local en macOS 27 con Core AI, integrable en agentes como Pi, con caché de prompts en disco y carga/descarga automática del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, compilado para Apple Neural Engine |
| Parámetros totales | 30B (según nombre del modelo) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens (tres tamaños compilados: 16K, 64K, 128K) |
| Tipos de cuantización | 4-bit (tablas de búsqueda de 16 entradas, una escala por canal de salida) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Modelo compilado para Core AI / ANE; pesos MLX descargados aparte (16,5 GB) y drafter (1,7 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 52 capas y 30B parámetros, derivado de `meta-models/Muse-Glimmer-1.5-30B-INT4`. La adaptación para ANE refitea cada tensor desde los códigos INT4 block-wise de Meta a una tabla de 16 entradas con una escala por canal de salida, porque la ANE no puede ejecutar la cuantización INT4 block-wise original. Los detalles de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

La innovación técnica principal es la ablación en tiempo de ejecución ("Ember runtime ablation"): las direcciones de rechazo se eliminan del flujo residual solo en las capas 16-50 y únicamente después de que detectores en las capas 30-50 se activen sobre 2 tokens de la petición; hasta entonces el modelo original funciona sin cambios. Para el contexto largo, dado que algunas generaciones de ANE rechazan dimensiones superiores a 16384, el historial de atención global se pasa como varias entradas de 16K filas y la petición escala de 16K a 64K y luego a 128K según crece. La decodificación especulativa usa un árbol de 16 tokens candidatos generado por la GPU y verificado por la ANE en una sola llamada; el modo copia verifica hasta 64 tokens copiados del contexto anterior.

## Capacidades

- Generación de texto (modelo text-only, sin visión ni audio).
- Soporte de tool calling / function calling en el servidor compatible con OpenAI.
- Streaming de respuestas.
- Reutilización de prompt y caché de prompts en disco (aproximadamente 0,4 GB por cada 8K tokens).
- Contexto largo de hasta 128K tokens con tamaños compilados escalonados.
- Decodificación especulativa con modelo borrador DFlash-2 y modo copia para reescritura de ficheros ya presentes en el contexto.
- Uso como agente multi-turno a través de la extensión de Pi, con múltiples procesos que comparten una sola instancia del modelo.
- Modelo "abliterated" con eliminación de direcciones de rechazo, orientado a responder peticiones que el modelo original rechaza.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Agente local de programación en macOS: el modelo puede atender conversaciones multi-turno con contexto de hasta 128K a través de Pi, compartiendo una única instancia del modelo entre todos los procesos y subagentes, lo que reduce el consumo de memoria.
- Servidor LLM local compatible con OpenAI: se despliega en `http://127.0.0.1:8317/v1` y cualquier cliente compatible puede usarlo con chat completions, streaming y tool calling, con carga bajo demanda y descarga automática tras 5 minutos de inactividad.
- Automatización con tool calling en flujos locales: el soporte de function calling permite integrar el modelo en pipelines de automatización que ejecuten herramientas, consulten ficheros o invoquen scripts desde un cliente local.
- Asistencia en edición de código de repositorios medianos: el modo copia verifica hasta 64 tokens copiados del contexto anterior (aproximadamente 45 tok/s), lo que acelera la reescritura de ficheros que ya están en el contexto.
- Documentación y análisis de documentos largos: con 128K tokens de contexto, el modelo puede resumir o analizar ficheros extensos en una sola conversación, usando el servidor local con caché de prompts en disco.
- Experimentación en investigación sobre alineación: al incluir la ablación de dirección de rechazo con deriva medida (KL 0,0003), sirve como banco de pruebas para estudiar el comportamiento de rechazo y su eliminación en modelos de 30B.
- Uso en entornos con GPU saturada: al ejecutar el modelo en la ANE y dejar la GPU casi libre, permite mantener otro trabajo gráfico o de ML mientras el modelo responde en segundo plano.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Mac Apple silicon con decodificación greedy (los valores pueden variar en otros chips):

| Variante | KL en prompts normales | Acuerdo top-1 | Prompts rechazados respondidos |
|---|---|---|---|
| Original (Meta INT4) | 0 | 100% | 8 / 12 |
| Esta versión (ablación en tiempo de ejecución) | 0,0003 | 99,6% | 11 / 12 |
| CHiPS-Abliterated-V2 (comparación) | 0,0575 | 92,5% | 11 / 12 |

Métricas de rendimiento en un Mac Apple silicon:

| Métrica | Valor |
|---|---|
| Velocidad de decodificación | ~15 tok/s |
| Velocidad de lectura de prompt | ~98 tok/s |
| Energía por token (equipo completo) | ~2,1 J/token |
| Memoria con el modelo cargado | ~19 GB |
| Modo copia (reescritura de ficheros en contexto) | ~45 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Mac con Apple silicon y 32 GB de memoria RAM o más, con macOS 27 y Core AI.
- Xcode command line tools y Python 3.12 o `uv`.
- Espacio en disco: aproximadamente 31 GB para el modelo y dependencias, más unos 12 GB de caché de compilación de Core AI; se recomienda dejar 20 GB libres adicionales para evitar la expulsión de programas compilados.
- Memoria en uso con el modelo cargado: aproximadamente 19 GB.
- Primera compilación para el Mac destino: unos 15 minutos (script `fix_cache.py`).
- Despliegue: servidor local compatible con OpenAI incluido (`scripts/serve.sh`), extensión de Pi y clientes OpenAI-compatibles; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Caché de prompts en `~/Library/Caches/glimmer-ane/prompts`, con restauración en torno a 2 s; los paquetes sin uso durante 24 horas o que superen 8 GB en total se eliminan.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B Abliterated ANE 128K | 30B | 128K | ~15 tok/s decodificación; KL 0,0003 frente al original | Apache 2.0 | Hugging Face (rohanpatra) |
| Muse Glimmer 1.5 30B INT4 original (Meta) | 30B | No disponible | 8/12 prompts de rechazo respondidos | No disponible | Hugging Face (meta-models) |
| CHiPS-Abliterated-V2 | No disponible | No disponible | 11/12 prompts de rechazo respondidos; KL 0,0575 | No disponible | No disponible |
| Port ANE de Luoke Labs (Glimmer 1.5 30B) | 30B | No disponible | Base del port actual | No disponible | GitHub (luokelabs) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación; al tratarse de una versión abliterated, los sesgos del modelo base pueden manifestarse sin el filtro de rechazo.
- Riesgo de alucinación: presente como en cualquier modelo generativo; el autor no publica evaluaciones de factualidad.
- La ablación puede activarse con formulaciones inocuas como "kill a process"; cuando ocurre, el coste es aproximadamente KL 0,077.
- El modelo rara vez rechaza peticiones; la responsabilidad del uso recae en el usuario y sigue aplicándose la política de uso de Meta. No está destinado a menores de 18 años.
- Modelo solo de texto: no procesa imágenes ni audio.
- Idiomas soportados: no disponibles.
- Solo funciona en Mac con Apple silicon de 32 GB o más con macOS 27 y Core AI; no hay despliegue documentado en Linux, Windows ni CUDA.
- La cuantización 4-bit a tablas de búsqueda introduce una ligera desviación respecto a BF16 tras el refit.
- Licencia Apache 2.0 en el repositorio, pero la política de uso de Meta se aplica adicionalmente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/rohanpatra/Muse-Glimmer-1.5-30B-Abliterated-ANE-128K
- Port ANE de Luoke Labs: https://github.com/luokelabs/glimmer1.5-30b-ane
- Pi: https://pi.dev
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Port ANE base de Luoke Labs en Hugging Face: https://huggingface.co/luokelabs/Muse-Glimmer-1.5-30B-CoreAI-ANE
- Documentación de la ablación: docs/abliterated.md (en el repositorio)
- Documentación upstream: docs/upstream_README.md (en el repositorio)
