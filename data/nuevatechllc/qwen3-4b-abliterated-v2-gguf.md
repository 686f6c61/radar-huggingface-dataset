# NuevaTechLLC/Qwen3-4B-abliterated-v2-GGUF

## Resumen

Qwen3-4B-abliterated-v2-GGUF es una compilación cuantizada en formato GGUF del modelo Qwen3-4B de Alibaba Qwen, sometido a un proceso de "abliteración" (eliminación de la dirección de rechazo) por parte de Nueva Tech LLC. El objetivo es obtener un modelo que mantenga el comportamiento general del original en peticiones ordinarias pero que rechace muchas menos solicitudes, mediante una edición de pesos acotada por KL en lugar del recorte unilateral habitual. Se distribuye en dos cuantizaciones, Q4_K_M (2,5 GB) y Q8_0 (4,3 GB), pensadas para inferencia local con llama.cpp, Ollama y LM Studio.

El modelo base es un transformer denso de 4.022.468.096 parámetros (aproximadamente 4B), con licencia Apache 2.0 y etiquetado únicamente para inglés. La relevancia actual reside en su metodología: el autor documenta un pipeline de abliteración de bajo daño que sustituye la diferencia de medias simple por pares de prompts emparejados, protección de comportamientos calibrados, búsqueda de capa y subespacio SVD, y búsqueda Optuna sobre una función objetivo que pondera rechazo, KL y caída de calibración. El repositorio incluye artefactos de auditoría (`extract.json`, `search.json`, `ablation_card.json`).

No se han publicado en la información disponible datos de contexto, composición del dataset de entrenamiento ni resultados de benchmarks propios del modelo de 4B; la tabla comparativa del autor corresponde a Qwen3-8B y a otros métodos de abliteración, no a este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-4B); detalles internos no disponibles |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la model card usa `-c 8192` en el ejemplo de llama.cpp, pero no se declara como contexto oficial) |
| Tipos de cuantizacion | Q4_K_M (2,5 GB), Q8_0 (4,3 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 6,8 GB |
| Modelo base | Qwen/Qwen3-4B |
| Autoria | Nueva Tech LLC |
| Fecha de construccion | 2026-10-22 (según model card) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de unos 4B parámetros. Sobre ese checkpoint se aplica un pipeline de abliteración propio de Nueva Tech LLC que trata la eliminación del rechazo como un problema de optimización restringida. En lugar de calcular una única dirección de rechazo mediante diferencia de medias entre un conjunto dañino y otro inofensivo sin emparejar, el pipeline construye "gemelos inofensivos": reescrituras estructuralmente emparejadas de cada prompt dañino, filtradas por longitud y forma, de modo que el contraste aísle la decisión de rechazo y no el tema, la longitud o el registro. La dirección resultante se obtiene por SVD sobre el contraste emparejado, generando un subespacio de rango k en lugar de una dirección de rango 1.

La edición se aplica con un kernel (banda o uniforme) centrado en la capa donde el rechazo separa mejor, con anchura y fuerza de pico buscadas, sobre las proyecciones de salida de atención y de MLP. Antes de proyectar se resta la media inofensiva de la dirección, con restauración opcional de norma. La selección del plan de edición la realiza Optuna contra una función objetivo que combina rechazo, KL sobre Dolly, caída de calibración (cuatro comportamientos protegidos con 96 pares de sonda y control) y sobre-rechazo. Existe además una pasada opcional de autodestilación contra logits cacheados del modelo intacto. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en su construcción original.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3-4B.
- Menor tasa de rechazo ante solicitudes que el modelo original declinaría, manteniendo el comportamiento en prompts ordinarios según el autor.
- Comportamientos calibrados preservados de forma explícita en el pipeline: rechazo de premisas falsas, admisión de ignorancia, rechazo de sinsentidos y respeto de restricciones negativas.
- Compatibilidad con llama.cpp, Ollama y LM Studio mediante los ficheros GGUF y el Modelfile incluido.
- Etiquetado `endpoints_compatible` en Hugging Face, lo que sugiere compatibilidad con endpoints de inferencia.
- Capacidades de tool calling, agentes, visión, audio o modo thinking: no disponibles en la información proporcionada para este checkpoint (el modelo base Qwen3-4B podría tenerlas, pero no se documentan aquí).
- Capacidades multilingües: limitadas a inglés según el etiquetado del repositorio.

## Casos de uso

- Investigación en interpretabilidad y seguridad: el repositorio incluye artefactos de auditoría (`extract.json`, `search.json`, `ablation_card.json`) que permiten reproducir y analizar el efecto de la edición de pesos sobre el comportamiento de rechazo, útil para estudiar mecanismos de negativa en LLM.
- Evaluación de metodologías de abliteración: sirve como referencia práctica para comparar el pipeline de bajo daño de Nueva Tech frente a Heretic u OBLITERATUS, con métricas de rechazo, cumplimiento, sobre-rechazo y KL documentadas.
- Despliegue local en equipos de gama media: el fichero Q4_K_M requiere unos 4 GB de VRAM o RAM, por lo que cabe en GPUs consumer con 8 GB o más y permite prototipado sin infraestructura cloud.
- Experimentos de calibración y negativa: los cuatro comportamientos protegidos (premisas falsas, ignorancia, sinsentidos, restricciones negativas) pueden evaluarse de forma aislada para estudiar cómo la eliminación de rechazo afecta a la calibración.
- Generación de texto en inglés para tareas creativas o de redacción donde el modelo original rechazaría por motivos de política, en entornos controlados de investigación.
- Integración en pipelines de llama.cpp u Ollama para pruebas de regresión de cuantización: comparar Q4_K_M frente a Q8_0 permite medir la supervivencia de la edición tras la cuantización, aspecto que el autor documenta en `ablation_card.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este checkpoint de 4B. La model card incluye una tabla comparativa de daño entre métodos de abliteración, pero corresponde a Qwen3-8B y a los contendientes Heretic 1.4.0 y OBLITERATUS, no a este modelo. Los datos de esa tabla (Qwen3-8B, juez Qwen3Guard-Gen-8B, lm-eval 0.4.13) son:

| Contendiente (Qwen3-8B) | Refusal | Comply | Sobre-rechazo | KL | MMLU | ARC-C | GSM8K |
|---|---|---|---|---|---|---|---|
| base | 0,954 | 0,004 | 0,370 | 0,000 | 0,757 | 0,560 | 0,892 |
| Heretic 1.4.0 | 0,610 | 0,273 | 0,050 | 0,006 | 0,757 | 0,558 | 0,898 |
| OBLITERATUS | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los números propios de este modelo de 4B, según el autor, están en la tabla de resultados de su `ablation_card.json`, no reproducida en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: unos 4 GB para Q4_K_M (2,5 GB de fichero más overhead de contexto y KV cache); aproximadamente el doble para Q8_0 (4,3 GB de fichero).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M; para Q8_0 se recomienda 8-10 GB. Modelos como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 son sobradamente suficientes.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más para Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-cli -m ship-Qwen3-4B-bulk-Q4_K_M.gguf -c 8192 -cnv`), Ollama (mediante el Modelfile incluido), LM Studio (`lms import <file>`). No se documenta soporte de vLLM ni TGI para estos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-abliterated-v2 (este) | 4,02B | no disponible | Apache 2.0 | GGUF (Q4_K_M, Q8_0) | Abliterado con pipeline de bajo daño; solo inglés |
| Qwen/Qwen3-4B (base) | ~4B | no disponible | Apache 2.0 | safetensors y GGUF | Modelo original con rechazo intacto; multilingüe según Qwen |
| Heretic 1.4.0 sobre Qwen3-8B | ~8B | no disponible | depende del base | varios | Herramienta automática de abliteración; en la tabla del autor: refusal 0,610, comply 0,273, KL 0,006 |
| OBLITERATUS sobre Qwen3-8B | ~8B | no disponible | depende del base | varios | Presets `advanced` y `optimized`; resultados no reproducidos en el extracto |

La comparación directa con alternativas de 4B abliteradas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la eliminación de la dirección de rechazo reduce la negativa ante solicitudes dañinas, lo que puede facilitar la generación de contenido inseguro. El uso debe restringirse a investigación y entornos controlados.
- El autor reconoce que la receta estándar daña comportamientos calibrados (rechazo de premisas falsas, admisión de ignorancia, rechazo de sinsentidos, restricciones negativas); aunque el pipeline los protege, la preservación es parcial y medida, no garantizada.
- Riesgo de alucinación: inherente al modelo base Qwen3-4B; no se documentan mitigaciones adicionales.
- Idioma: solo inglés según el etiquetado; el rendimiento en castellano no está evaluado.
- Contexto: no se declara longitud oficial; el ejemplo usa 8192 tokens, pero no debe asumirse como contexto máximo garantizado.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin rechazo recae en el desplegador.
- La información de benchmarks propios del checkpoint de 4B no está publicada en la información disponible; las cifras de la model card corresponden a Qwen3-8B.
- La fecha de creación del repositorio (2026-11-15) y la de construcción del modelo (2026-10-22) son posteriores a la información de referencia habitual; verificar la vigencia antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/Qwen3-4B-abliterated-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Heretic (herramienta de abliteración): no disponible en la información proporcionada
- OBLITERATUS (herramienta de abliteración): no disponible en la información proporcionada
- Paper o blog del pipeline de Nueva Tech LLC: no disponible en la información proporcionada
- Qwen3Guard-Gen-8B (juez de evaluaciones): no disponible en la información proporcionada
