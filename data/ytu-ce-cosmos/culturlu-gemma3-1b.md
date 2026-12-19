# ytu-ce-cosmos/CulTURLU-Gemma3-1B

## Resumen

CulTURLU-Gemma3-1B es un ajuste fino del modelo google/gemma-3-1b-it desarrollado por el grupo ytu-ce-cosmos (Universidad Tecnica de Yildiz), orientado a reforzar el conocimiento de la cultura turca manteniendo las capacidades generales del modelo base. Forma parte del proyecto CulTURLU: Learning Turkish Culture, Keeping General Skills.

El modelo parte de la arquitectura Gemma 3 de 1B parametros (999.885.952 parametros segun los metadatos del Hub) y aplica un entrenamiento continuado (CPT) seguido de ajuste supervisado (SFT) con datos ponderados hacia la cultura turca, para luego realizar una fusion lineal con el modelo base original (lambda = 0.4). El resultado es un modelo compacto, ejecutable en hardware local, que mejora de forma medible en pruebas de cultura turca (CulTURLU-Bench: 0.445 frente a 0.365 del base) sin degradar significativamente el resto de tareas.

Su relevancia radica en que demuestra que un modelo de 1B parametros puede especializarse en un dominio cultural concreto mediante datos verificados y una receta de fusion sencilla, manteniendo un equilibrio con las habilidades generales. Esta pensado para despliegue en local y para aplicaciones en turco e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text) |
| Parametros totales | 999.885.952 (~1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura gemma3_text de Google, un transformer decoder-only de aproximadamente 1.000 millones de parametros. El ajuste se realizo en dos fases: primero un entrenamiento continuado (CPT) y ajuste supervisado (SFT) con ponderacion hacia la cultura turca, y posteriormente una fusion lineal con el modelo base google/gemma-3-1b-it con un coeficiente lambda = 0.4. Esta fusion busca conservar las capacidades generales del modelo original mientras se incorpora el conocimiento cultural adquirido.

Los datos de entrenamiento provienen del dataset CulTURLU-Corpus, compuesto por datos de cultura turca verificados y con fuentes, mezclados con datos generales en ingles y turco. Segun la model card, parte de los datos se generaron automaticamente a partir de textos web y respuestas de modelos Gemini. No se especifica el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en turco e ingles con plantilla de chat.
- Conocimiento reforzado de la cultura turca (historia, personajes, tradiciones, geografia, etc.).
- Razonamiento general y respuesta a preguntas de opcion multiple (evaluado en MMLU-TR, TurkishMMLU, ARC, HellaSwag).
- Resolucion de problemas matematicos basicos (evaluado en GSM8K y GSM8K-TR).
- Seguimiento de instrucciones (evaluado con un conjunto de 60 items, donde pasa 47 frente a 45 del base).
- Capacidad multilingue limitada a turco e ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision ni modo de razonamiento extendido.

## Casos de uso

- Asistente educativo en turco: el modelo puede responder preguntas sobre cultura, historia y tradiciones turcas con un conocimiento reforzado, adecuado para aplicaciones de aprendizaje en aulas o plataformas educativas locales.
- Chatbot cultural en local: al ser un modelo de 1B parametros, puede desplegarse en equipos modestos para gestionar conversaciones multi-turno sobre temas culturales turcos sin depender de la nube.
- Generacion de contenido cultural en turco: redaccion de fichas, resumenes o textos divulgativos sobre patrimonio turco, aprovechando su especializacion en el dominio.
- Prototipado rapido de aplicaciones en turco: util como base para experimentar con tecnicas de ajuste o fusion en entornos academicos con recursos limitados.
- Evaluacion y benchmarking de modelos culturales: sirve como referencia para comparar el impacto de tecnicas de CPT+SFT y fusion lineal en modelos pequenos.
- Traduccion asistida y adaptacion cultural: apoyo en tareas de ajuste de contenido entre turco e ingles donde el matiz cultural es relevante.
- Sistemas de preguntas y respuestas de opcion multiple: su rendimiento en pruebas como TurkishMMLU y ARC-TR lo hace util para prototipos de evaluacion automatica.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando con el modelo base google/gemma-3-1b-it:

| Benchmark | gemma-3-1b-it | CulTURLU-Gemma3-1B |
|---|---:|---:|
| CulTURLU-Bench (cultura turca, 1.000 preguntas, 5-shot) | 0.365 | **0.445** |
| TurkishMMLU (5-shot) | 0.247 | **0.259** |
| MMLU-TR (4-shot) | **0.336** | 0.331 |
| Seguimiento de instrucciones (items superados / 60) | 45 | **47** |
| GSM8K (5-shot) | 0.255 | **0.265** |
| GSM8K-TR (5-shot) | **0.098** | 0.090 |
| ARC-Challenge (25-shot) | 0.401 | **0.420** |
| ARC-TR (25-shot) | 0.311 | **0.328** |
| HellaSwag (10-shot) | 0.560 | **0.578** |
| HellaSwag-TR (10-shot) | 0.361 | **0.378** |

Las mejoras mas destacadas se dan en CulTURLU-Bench (+0.080), ARC-TR (+0.017) y HellaSwag-TR (+0.017). Las unicas leves regresiones aparecen en MMLU-TR (-0.005) y GSM8K-TR (-0.008).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en bfloat16 para los pesos (999.885.952 parametros), mas memoria para el contexto y activaciones; el tamano del repositorio en el Hub es de 2.0 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el modelo en bfloat16; GPU de clase A100 o H100 no son necesarias, pero permiten mayor throughput en lotes grandes.
- Compatibilidad con GPU de consumo: si, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en equipos con menos VRAM si se cuantiza (aunque no se documentan cuantizaciones oficiales).
- Opciones de despliegue: transformers (biblioteca indicada en la model card), text-generation-inference (tag endpoints_compatible), y en principio llama.cpp u Ollama si se generan pesos GGUF, aunque no se proporcionan versiones cuantizadas oficiales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CulTURLU-Gemma3-1B | ~1B | no disponible | Cultura turca (ajuste de Gemma 3 1B) | Gemma Terms of Use | Hugging Face |
| google/gemma-3-1b-it | ~1B | no disponible | Modelo base generalista | Gemma Terms of Use | Hugging Face |
| Otros modelos turcos de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente al modelo base google/gemma-3-1b-it, CulTURLU-Gemma3-1B mejora en tareas culturales turcas y en la mayoria de benchmarks evaluados, con regresiones minimas en MMLU-TR y GSM8K-TR. No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Puede producir hechos incorrectos; se recomienda verificar informacion importante.
- La evaluacion se realizo principalmente con pruebas de opcion multiple, por lo que el rendimiento en generacion abierta no esta plenamente caracterizado.
- Entrenado con datos generados automaticamente a partir de textos web y respuestas de modelos Gemini, lo que puede introducir errores, informacion incorrecta y sesgos.
- Capacidad multilingue limitada a turco e ingles; no se documenta soporte para otros idiomas.
- La licencia Gemma Terms of Use impone restricciones especificas para uso comercial; es necesario revisar los terminos en ai.google.dev/gemma/terms.
- No se documentan versiones cuantizadas oficiales ni soporte de tool calling, agentes o vision.
- La longitud de contexto no esta especificada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma3-1B
- Dataset CulTURLU-Corpus: https://huggingface.co/datasets/ytu-ce-cosmos/CulTURLU-Corpus
- Dataset CulTURLU-Bench: https://huggingface.co/datasets/ytu-ce-cosmos/CulTURLU-Bench
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
