# saksornr/Qwen3.5-4B-LawFirm-Study-360steps

## Resumen
Qwen3.5-4B-LawFirm-Study-360steps (tambien llamado Study-High) es un ajuste fino completo del modelo base Qwen/Qwen3.5-4B, publicado por el usuario saksornr en Hugging Face. Es un artefacto de investigacion que reproduce a pequena escala la idea de "study" de Engram: el modelo ha sido entrenado durante 360 pasos con preguntas y respuestas generadas por el propio modelo a partir de los archivos de un despacho de abogados sintetico.

El modelo tiene 4.539.265.536 parametros y una ventana de contexto multimodal (image-text-to-text), con interfaz de transformers y pesos en safetensors. La relevancia es negativa: el autor documenta que el ajuste empeora el rendimiento como agente respecto al modelo base (8,1 % frente a 25,8 % de criterios de rubrica superados) y que, en preguntas cerradas de si/no, mejora el acierto en "si" (27,2 % frente a 8,4 %) a costa de empeorar el acierto en "no" (56,5 % frente a 84,9 %), por lo que el balance global baja (41,8 % frente a 46,6 %).

Por tanto, se trata de una referencia util para investigadores interesados en el ajuste fino de modelos pequenos sobre dominios sinteticos y en la evaluacion rigurosa de memorizacion frente a sesgo de respuesta, no de un modelo apto para uso productivo legal.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B, tarea image-text-to-text) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B y ha sido sometido a un ajuste fino completo (full fine-tuning) de 360 pasos sobre preguntas y respuestas que el propio modelo escribio a partir de los archivos de un despacho de abogados sintetico, Calderwood & Harkness, procedente de Harvey LAB. La ficha del autor no detalla la arquitectura interna del modelo base, el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. Si se indica que la carga se realiza con `AutoModelForImageTextToText`, lo que confirma el soporte de entrada imagen-texto heredado del modelo base.

El experimento se enmarca en un intento a pequena escala de reproducir la idea de "study" de Engram. La innovacion metodologica es la generacion sintetica de datos de estudio a partir de documentos de un dominio ficticio y su posterior evaluacion con rubricas y un juez local (Qwen4-35B-A3B), en su mayoria con ejecuciones unicas.

## Capacidades
- Generacion de texto conversacional en ingles, heredada del modelo base.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text).
- Responde a preguntas cerradas de si/no sobre los hechos del despacho sintetico, aunque con sesgo hacia la respuesta afirmativa.
- Uso potencial con herramientas de shell en evaluaciones de agente, aunque con rendimiento degradado.
- Capacidades multilingues: solo en (ingles).
- No se documentan capacidades de tool calling, agentes multi-paso, modo de razonamiento extendido, audio ni vision avanzada; la ficha del autor no las menciona.

## Casos de uso
- Reproduccion de experimentos de ajuste fino en dominios sinteticos: sirve como punto de partida para investigadores que quieran replicar la idea de "study" de Engram con un presupuesto reducido de 360 pasos sobre un modelo de 4,5 B de parametros.
- Estudio del sesgo de aquiescencia en ajuste fino: el desplazamiento del acierto en "si" (de 8,4 % a 27,2 %) y en "no" (de 84,9 % a 56,5 %) permite analizar como el ajuste introduce sesgo hacia respuestas afirmativas sin mejorar la memorizacion factual.
- Evaluacion con rubricas y jueces automaticos: el autor emplea un juez local (Qwen4-35B-A3B) para puntuar tareas de agente, lo que sirve como ejemplo metodologico para construir pipelines de evaluacion con modelos pequenos.
- Banco de pruebas de degradacion por ajuste fino: util para comparar antes y despues del ajuste y medir olvido catastrofico en tareas de agente (caida del 25,8 % al 8,1 % de criterios superados).
- Analisis de salida estructurada: el hecho de que solo 27 de 59 respuestas incluyeran las dos cabeceras requeridas permite estudiar la adherencia a formatos tras el ajuste.
- Docencia en ingenieria de modelos: ejemplo de model card transparente que documenta resultados negativos y limitaciones, util como material de estudio sobre evaluacion honesta de modelos.

## Benchmarks y rendimiento
El autor publica dos conjuntos de resultados. Primero, la evaluacion como agente con herramientas de shell sobre 80 tareas, con transcripciones validas para 59 tareas del modelo ajustado y 76 del modelo base sin entrenar:

| Metrica | Modelo base sin entrenar | Este modelo |
|---|---|---|
| Tareas con transcripcion | 76 de 80 | 59 de 80 |
| Criterios de rubrica superados | 25,8 % | 8,1 % |
| Respuestas con las dos cabeceras requeridas | no disponible | 27 de 59 |

Segundo, preguntas cerradas de si/no sin herramientas:

| Metrica | Modelo base sin entrenar | Este modelo |
|---|---|---|
| Acierto cuando la respuesta es "si" | 8,4 % | 27,2 % |
| Acierto cuando la respuesta es "no" | 84,9 % | 56,5 % |
| Balance (balanced accuracy) | 46,6 % | 41,8 % |

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares).

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 9,1 GB de pesos mas activaciones; en la practica, del orden de 10 a 12 GB con overhead de runtime y KV cache.
- GPU recomendadas: cualquier GPU con 16 GB o mas de VRAM, como una RTX 4080, RTX 4090 o A10G; para despliegues de produccion, A100 o H100 solo serian necesarias si se requiere concurrencia alta.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas (RTX 4080, RTX 4090, RTX 3090). Con cuantizacion a 8 bits o 4 bits (no publicada por el autor, pero aplicable al modelo base) cabria en GPUs de 8 GB.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `AutoTokenizer`, tal como indica el autor. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI; al estar en safetensors, vLLM y TGI serian compatibles si el modelo base lo es, pero no esta verificado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-LawFirm-Study-360steps | 4.539.265.536 | no disponible | 8,1 % criterios de rubrica; 41,8 % balance en si/no | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | 25,8 % criterios de rubrica; 46,6 % balance en si/no | no disponible | Hugging Face |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Artefacto de investigacion: el autor indica explicitamente que no debe usarse para trabajo legal.
- Los archivos de entrenamiento describen un despacho y unos casos ficticios (Calderwood & Harkness, de Harvey LAB); su contenido no refleja derecho real ni hechos verificables.
- Degradacion como agente: el modelo supera solo el 8,1 % de los criterios de rubrica frente al 25,8 % del modelo base, y solo 59 de 80 tareas produjeron transcripcion.
- Sesgo de aquiescencia: el ajuste mejora el acierto en "si" pero empeora el acierto en "no", de modo que la precision balanceada empeora (41,8 % frente a 46,6 %). No demuestra aprendizaje de hechos.
- Las puntuaciones provienen de un unico juez local (Qwen4-35B-A3B) y, en su mayoria, de una sola ejecucion, lo que limita la fiabilidad estadistica.
- Solo soporta ingles.
- Riesgo de alucinacion: elevado, dado que el modelo no consolida los hechos del dominio sintetico y presenta un sesgo hacia respuestas afirmativas.
- Licencia Apache 2.0: permite uso comercial, pero las advertencias del autor desaconsejan su uso en produccion legal.
- Trabajo independiente no afiliado a Engram, Harvey ni Qwen.

## Enlaces
- Hugging Face: https://huggingface.co/saksornr/Qwen3.5-4B-LawFirm-Study-360steps
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Post del autor: https://saksornr.github.io/reproduce-engram/
- Codigo y puntuaciones por tarea: https://github.com/saksornr/reproduce-engram
- Harvey LAB: https://github.com/harveyai/harvey-labs
