# ridloabelian/nusaedu-qwen3-8b-lora

## Resumen

NusaEdu-8B v1.0 LoRA (identificador `ridloabelian/nusaedu-qwen3-8b-lora`) es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Qwen/Qwen3-8B, desarrollado por Ridlo Abelian. Su objetivo es el razonamiento educativo en bahasa indonesio: prepara al modelo para resolver preguntas de exámenes de acceso indonesios (UTBK-SNBT, CPNS/PPPK en sus apartados TIU, TWK y TKP), contenidos del Kurikulum Merdeka de STEM y fiscalidad para pymes, problemas de la olimpiada OSN y tareas de pedagogía con abstención.

El adaptador impone un flujo de razonamiento mediante etiquetas think en bahasa indonesio puro y un formato estandarizado de respuesta final ("Jawaban Akhir: ..."). El modelo base tiene 8.000 millones de parámetros y el adaptador ocupa 0,4 GB en el repositorio. La relevancia del proyecto radica en su enfoque de dominio soberano: un ajuste orientado a un currículo y un sistema de exámenes concretos, con un conjunto de evaluación verificado con SymPy de 2.340 problemas y cero fugas entre particiones del conjunto de datos.

No se dispone de datos sobre la longitud de contexto del adaptador ni sobre cuantizaciones oficiales del LoRA; ambos aspectos dependen del modelo base Qwen3-8B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-8B |
| Parámetros totales | No disponible (el adaptador tiene rango r=32; el base tiene 8.000 millones de parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-8B) |
| Tipos de cuantización | No disponible en el LoRA; existe adaptación GGUF Q4_K_M con lora-f16 en el repositorio hermano |
| Idiomas soportados | Bahasa indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), con variante GGUF + Ollama disponible aparte |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango r=32 aplicado sobre Qwen/Qwen3-8B. El entrenamiento se realizó en una NVIDIA L4 con 22,0 GB de VRAM mediante `native_bf16_lora`, durante 2 épocas, con 226 pasos de optimizador, tamaño de lote efectivo 16, tasa de aprendizaje 0,00015 y una pérdida de validación de 1,3. No se especifica el número de tokens de entrenamiento ni la composición exacta del conjunto.

La innovación técnica pasa por el conjunto de datos de entrenamiento y evaluación `ridloabelian/nusaedu-bench`, compuesto por 2.340 problemas verificados con SymPy o cálculo exacto en Python, sin fugas entre particiones. El flujo de razonamiento se restringe a etiquetas think con contenido en bahasa indonesio y una salida estructurada de respuesta final. No se menciona uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento matemático y de STEM en bahasa indonesio.
- Resolución de preguntas de tipo UTBK-SNBT, CPNS/PPPK (TIU, TWK, TKP) y Kurikulum Merdeka.
- Problemas de olimpiada OSN y de fiscalidad para pymes.
- Pedagogía con abstención: el modelo está ajustado para reconocer cuándo no debe responder (tasa de acierto de abstención del 76,67 %).
- Flujo de razonamiento interno con etiquetas think en indonesio puro.
- Formato de salida estandarizado con la marca "Jawaban Akhir:".
- No se documenta soporte de tool calling, function calling, capacidades de agente, visión, audio ni razonamiento multipaso fuera del dominio educativo.

## Casos de uso

- Tutoría de exámenes UTBK-SNBT: el adaptador genera pasos de resolución en bahasa indonesio y una respuesta final verificable, útil para plataformas de preparación de selectividad indonesia.
- Generación de materiales para preparación CPNS/PPPK: resuelve preguntas de lógica, valores nacionales y juicio profesional con un formato de respuesta estandarizado.
- Plataformas de refuerzo escolar STEM bajo el Kurikulum Merdeka: el modelo responde preguntas de matemáticas y ciencias en indonesio con pasos completos (completitud de rúbrica del 82,85 %).
- Asistencia fiscal para pymes: el adaptador se ha entrenado en problemas de fiscalidad indonesia de pequeñas empresas y puede usarse en herramientas de simulación o consulta.
- Entrenamiento para olimpiadas científicas: resuelve problemas de nivel OSN con razonamiento matemático verificable.
- Sistemas de evaluación y abstención: la capacidad de abstención (76,67 % en el conjunto de 60 preguntas) permite usarlo en entornos donde debe negarse a responder cuando la pregunta queda fuera de su dominio o no es resoluble.
- Evaluación de currículums o corrección de respuestas: los pasos con rúbrica completa (82,85 %) permiten usar el modelo como generador de soluciones de referencia para revisores humanos.

## Benchmarks y rendimiento

Resultados declarados por el autor en NusaEdu-Bench Unseen Test (360 problemas, 6 dominios); todos los valores están marcados como no verificados (`verified: false`) en el model-index:

| Métrica | Qwen/Qwen3-8B sin ajustar | NusaEdu-8B v1.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Exact Verifiable Answer Accuracy (n=360) | 42,78 % | 69,72 % | +26,94 pp |
| Bahasa Indonesia Reasoning Purity | 0,00 % | 99,44 % | +99,44 pp |
| Non-Indonesian Drift Rate (menor es mejor) | 56,94 % | 0,28 % | -56,66 pp |
| Rubric Step Completeness | 36,69 % | 82,85 % | +46,16 pp |
| Abstention Accuracy (n=60) | 58,33 % | 76,67 % | +18,34 pp |

No se han publicado además otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia con el adaptador LoRA: requiere cargar Qwen/Qwen3-8B en bf16 (unos 16 GB de pesos) más el adaptador de 0,4 GB; en la práctica, cabe en una GPU de 22-24 GB (L4, RTX 4090) con margen razonable.
- La variante GGUF del repositorio hermano (`ridloabelian/nusaedu-qwen3-8b-gguf`) con cuantización Q4_K_M ocuparía aproximadamente 4,5-5 GB de memoria, por lo que puede ejecutarse en GPU de consumo de 8 GB o incluso en CPU con llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp, Ollama (variante GGUF), vLLM o TGI (cargando el base y adaptador PEFT). No se ha documentado throughput ni latencia.
- El entrenamiento de referencia se realizó en una NVIDIA L4 de 22 GB.

## Comparativa con modelos similares

| Modelo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NusaEdu-8B v1.0 LoRA | Qwen3-8B | No disponible | Apache 2.0 | HF, GGUF y Ollama |
| Qwen/Qwen3-8B (sin ajustar) | — | No disponible | Apache 2.0 | HF |
| Otros LoRA educativos en indonesio | No disponible | No disponible | No disponible | No disponible |

Comparado con su base Qwen/Qwen3-8B, el adaptador gana 26,94 pp en precisión exacta y pasa del 0 % al 99,44 % de pureza en razonamiento en indonesio, a costa de restringir el modelo al dominio educativo en indonesio. No se han identificado otros adaptadores educativos indonesios comparables en la información disponible.

## Limitaciones y advertencias

- Sesgo de dominio: el adaptador está especializado en exámenes y currículos indonesios; su uso fuera de ese ámbito (conversación general, código, inglés) degradaría su rendimiento.
- Todos los resultados de benchmark están marcados como no verificados por el autor; conviene reproducirlos antes de usarlos como criterio de selección.
- Riesgo de alucinación en problemas no cubiertos por los 2.340 problemas del conjunto de entrenamiento; el modelo dispone de una capacidad de abstención parcial (76,67 %).
- Solo bahasa indonesio: el adaptador está diseñado para razonar en indonesio puro (tasa de deriva al inglés del 0,28 %), por lo que no es apto para tareas multilingües.
- Licencia Apache 2.0 (sin restricciones comerciales), pero el uso debe respetar la licencia del modelo base Qwen3-8B.
- No se documentan cuantizaciones específicas del adaptador LoRA; la ejecución en GPU de consumo requiere convertir a GGUF a partir del repositorio hermano.
- Contexto no especificado en la model card: la ventana efectiva depende del modelo base y debe validarse en la práctica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-lora
- Variante GGUF + Ollama: https://huggingface.co/ridloabelian/nusaedu-qwen3-8b-gguf
- Conjunto de datos de evaluación: https://huggingface.co/datasets/ridloabelian/nusaedu-bench
- Space de demostración: https://huggingface.co/spaces/ridloabelian/nusaedu-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusaedu
- Informe técnico arXiv: https://arxiv.org/abs/2612.31735
- Perfil del autor en Google Scholar: https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- Perfil del autor en ORCID: https://orcid.org/0009-0004-6302-5608
