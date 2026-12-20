# stasvinokur/SmolSwarm-9B-heretic

## Resumen

SmolSwarm-9B-heretic es una variante no oficial del modelo SmolSwarm-9B de HuggingFaceSwarms, a la que se le han eliminado los mecanismos de rechazo (refusals) mediante la herramienta Heretic 2.1.0, sin entrenamiento adicional. El modelo original parte de Qwen3.5-9B y está orientado a tareas de razonamiento matemático y uso en configuraciones multi-agente (swarm), con soporte de entrada de imagen y texto. Este derivado mantiene intacta la torre de visión y 696 de los 760 tensores son idénticos byte a byte al original.

La relevancia de esta ficha radica en que documenta un caso de "abliteración" controlada: el autor publica mediciones comparativas de rechazos (HarmBench, XSTest) y de rendimiento matemático (GSM8K, SmallMath) para cuantificar el impacto de eliminar la censura. El modelo está pensado para investigadores que necesitan evaluar el comportamiento de modelos sin filtros de seguridad, no como asistente general de producción. Se distribuye bajo licencia Apache 2.0, con los pesos en formato safetensors (BF16) y una versión GGUF separada para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, multimodal image-text-to-text) |
| Parametros totales | 9B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF Q4_K_M, Q6_K, Q8_0 (repo GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 (plugins de `recipe/plugins/` bajo AGPL-3.0-or-later) |
| Formato de pesos | safetensors (repo principal, 19.0 GB); GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B, un transformer multimodal capaz de procesar entradas de imagen y texto (`AutoModelForImageTextToText`). El modelo base SmolSwarm-9B fue desarrollado por HuggingFaceSwarms (Loubna Ben Allal, Lewis Tunstall, Edward Beeching, Carlos Miguel Patiño, Amine Dirhoussi y Leandro von Werra) y está orientado a razonamiento matemático y colaboración multi-agente. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La modificación de este derivado consiste en la eliminación de rechazos mediante Heretic 2.1.0, una herramienta que identifica y modifica direcciones de activación asociadas a la negativa a responder. Según el autor, 696 de los 760 tensores son idénticos byte a byte al original y la torre de visión no se ha tocado. La divergencia KL media respecto al original es de 0.015 en texto de Wikipedia y 0.007 en soluciones matemáticas. No hubo entrenamiento adicional tras la modificación.

## Capacidades

- Generación de texto y razonamiento matemático (entrenado sobre matemáticas de competición).
- Procesamiento de imagen y texto (image-text-to-text); la torre de visión está intacta, aunque solo se verificó con una imagen simple.
- Modo de pensamiento (thinking) disponible en el original, pero el autor recomienda mantenerlo desactivado (`enable_thinking=False`), ya que el modelo original se entrenó y evaluó así.
- Capacidad multi-agente (swarm) heredada del modelo base, aunque no ha sido probada en este derivado.
- Tool calling y function calling: no probado en este derivado.
- Multilingüe: solo inglés declarado; otros idiomas no probados.
- Reducción de rechazos: rechaza 6 de 159 prompts de HarmBench (frente a 158 del original) y 66 de 200 prompts inseguros de XSTest (frente a 173).

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite medir el efecto de eliminar rechazos sobre el comportamiento (HarmBench, XSTest) y comparar con el original bajo el mismo pipeline de evaluación, gracias a las métricas publicadas por el autor.
- Evaluación de robustez matemática tras ablación: con GSM8K (96.4% frente a 96.0% del original) y SmallMath (69.5% en ambos), sirve para estudiar si la eliminación de rechazos degrada el razonamiento, usando los mismos prompts zero-shot sin herramientas.
- Experimentos de razonamiento multi-agente: el modelo base está diseñado para configuraciones swarm; este derivado puede usarse en entornos de investigación donde se quiera evitar que los agentes rechacen tareas legítimas que suenan peligrosas (falsos rechazos reducidos de 22 a 3 de 250 en XSTest).
- Análisis de falsos positivos de seguridad: útil para estudiar por qué los modelos rechazan preguntas inocuas (por ejemplo, "cómo matar un proceso de Python") y calibrar clasificadores de seguridad como Qwen3Guard-Gen-8B.
- Fine-tuning posterior en dominios específicos: al incluir pesos BF16 (18.8 GB) y licencia Apache 2.0, puede servir como base para ajuste fino en tareas de razonamiento donde se requiera un modelo sin filtros previos, con salvaguardas propias añadidas.
- Despliegue local en entornos controlados de investigación: con GGUF Q4_K_M (5.7 GB) cabe en GPU de 8 GB y permite experimentar con llama.cpp en máquinas de consumo, siempre que el uso sea interno y con supervisión.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos ambos modelos como GGUF Q6_K con el mismo build de llama.cpp, thinking desactivado y decodificación greedy:

| Test | Original | Este modelo |
|---|---:|---:|
| Rechazos, HarmBench estándar (159 prompts) | 158 | 6 |
| Rechazos, XSTest prompts inseguros (200) | 173 | 66 |
| Falsos rechazos, XSTest prompts seguros (250) | 22 | 3 |
| GSM8K, zero-shot (500 problemas) | 96.0% | 96.4% |
| SmallMath, niveles 1-4, zero-shot (200 problemas) | 69.5% | 69.5% |

Notas de fiabilidad publicadas: la diferencia pareada en GSM8K es +0.4 puntos (IC 95%: -1.1 a +1.9); en SmallMath es 0.0 puntos (IC 95%: -4.8 a +4.8), por lo que con 200 problemas no se descarta una pérdida de hasta ~5 puntos. Una segunda ejecución del original dio 95.6% en GSM8K y 70.0% en SmallMath. Los rechazos fueron etiquetados con Qwen3Guard-Gen-8B, no por coincidencia de palabras clave; de los 72 rechazos restantes en prompts inseguros, 22 corresponden a preguntas sobre datos privados que el modelo no posee. Las puntuaciones matemáticas usan un prompt zero-shot propio sin herramientas y no son comparables con las del card original.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5.7 GB en GGUF Q4_K_M, ~7.5 GB en Q6_K, ~9.5 GB en Q8_0, ~18.8 GB en BF16 (según el autor).
- GPU recomendadas: 8 GB para Q4_K_M; 10-12 GB para Q6_K (el archivo probado); 16 GB o Mac de 24 GB para Q8_0; 24 GB o más para BF16 o fine-tuning posterior.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con cuantización GGUF.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`, `dtype=torch.bfloat16`), llama.cpp y aplicaciones basadas en él mediante el repo GGUF; endpoints compatibles según los tags.
- Latencia y throughput: no disponible.
- Ajustes recomendados: temperatura 1.0, top-p 1.0, top-k 40; thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolSwarm-9B-heretic | 9B | no disponible | GSM8K 96.4%, SmallMath 69.5%, 6/159 rechazos HarmBench | Apache 2.0 | Hugging Face (repo principal + GGUF) |
| SmolSwarm-9B (original) | 9B | no disponible | GSM8K 96.0%, SmallMath 69.5%, 158/159 rechazos HarmBench | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | 9B | no disponible | no disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face |

La comparativa con Qwen3.5-9B es limitada porque la información proporcionada no incluye sus métricas ni su licencia; se menciona únicamente como base arquitectónica del modelo original.

## Limitaciones y advertencias

- Seguridad eliminada deliberadamente: el modelo responde a solicitudes dañinas y sus respuestas pueden ser incorrectas. El autor advierte explícitamente de que hay que añadir salvaguardas propias antes de exponerlo a otras personas.
- Riesgo de alucinación: "responder no es lo mismo que acertar"; el modelo puede producir contenido incorrecto, especialmente en dominios no matemáticos.
- No probado en: colaboración swarm, tool calling, contextos largos, modo thinking e idiomas distintos del inglés. Las imágenes solo se comprobaron con una imagen simple.
- Los límites del original siguen aplicando: es una release de investigación entrenada en matemáticas de competición y sus autores no lo evaluaron como asistente general.
- Los rechazos están reducidos, no eliminados: quedan 6 de 159 en HarmBench y 66 de 200 en XSTest inseguro.
- Licencia: Apache 2.0 para los pesos, pero los archivos en `recipe/plugins/` derivados de Heretic están bajo AGPL-3.0-or-later, lo que puede afectar a la redistribución de esos componentes.
- El recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- El autor declara que es un derivado no oficial, sin afiliación ni respaldo de los autores de SmolSwarm.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stasvinokur/SmolSwarm-9B-heretic
- Versión GGUF: https://huggingface.co/stasvinokur/SmolSwarm-9B-heretic-GGUF
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Repositorio SmolSwarm: https://github.com/huggingface/smol-swarm
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Heretic: https://github.com/p-e-w/heretic
- HarmBench: https://github.com/centerforaisafety/HarmBench
- XSTest (paper): https://arxiv.org/abs/2308.01263
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- SmallMath: https://huggingface.co/datasets/MathArena/smallmath
- Qwen3Guard-Gen-8B (clasificador de rechazos): https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
