# prithivMLmods/cadence-9b-GGUF

## Resumen

Cadence-9B es un checkpoint de generación de texto de 9.197 millones de parámetros (9.197.093.888 pesos según los safetensors del modelo base) publicado por Abhishek Eswaran (New Measure) el 7 de diciembre de 2026 y empaquetado en formato GGUF por prithivMLmods. Se trata de un ajuste fino de Qwen/Qwen3.5-9B orientado a producir prosa y reescrituras con un estilo humano natural, evitando las formulaciones típicas de los modelos de lenguaje y el denominado "AI slop". El modelo entrena con el modo de razonamiento desactivado y está pensado para escritura, no para tareas de razonamiento extendido.

La relevancia del modelo reside en su enfoque de alineación estilística: en lugar de optimizar para benchmarks de conocimiento, se optimiza para que el texto generado sea indistinguible de la escritura humana previa a noviembre de 2022. Según la model card, reduce a la mitad la puntuación de SlopBench respecto al modelo base (10,79 frente a 23,06 con temperatura 0,9) y alcanza 29/30 y 28/30 en los detectores Pangram 4 y GPTZero con temperatura 1,0, frente a 0/30 del base.

Esta ficha cubre la distribución GGUF cuantizada, que incluye variantes con Multi-Token Prediction (MTP) para decodificación especulativa integrada en los pesos, lo que acelera la inferencia local sin necesidad de un modelo borrador separado. La licencia declarada es Apache 2.0 y el único idioma soportado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9B, tag `qwen3_5_text`); soporte de Multi-Token Prediction (MTP) en los GGUF |
| Parametros totales | 9.197.093.888 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0 (implícito), Q4_1, Q4_K_S, Q4_K_M, Q5_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); BF16 safetensors en el modelo base; MLX 4-bit en conversion de la comunidad |

## Arquitectura y entrenamiento

Cadence-9B parte de Qwen3.5-9B, un transformer decoder-only denso de aproximadamente 9.200 millones de parámetros. El ajuste se realizó en dos etapas con el modo de razonamiento (thinking) desactivado en todo el proceso. La etapa 1 consistió en un SFT con LoRA de rango 64 sobre 22.944 textos humanos depurados anteriores a noviembre de 2022, extraídos de OpenWebText, EnronSent y SHP, emparejados con borradores descuidados, briefs y cabeceras de persona sintetizadas. La etapa 2 aplicó DPO contrastivo on-policy con LoRA de rango 32 sobre 7.940 pares que prefieren la escritura humana previa a 2022 frente a las salidas del Qwen3.5-9B base, manteniendo los detectores de IA estrictamente fuera del entrenamiento para evitar sobreajuste a ellos.

La innovación técnica destacable es la integración de Multi-Token Prediction (MTP) en los ficheros GGUF: la arquitectura incorpora cabeceras de salida adicionales que predicen varios tokens futuros en un solo paso forward, lo que habilita decodificación especulativa sin un modelo borrador externo. Las cuantizaciones de tipo IQ (importance matrix) se calibraron con matrices de importancia, lo que según el autor permite que IQ4_NL e IQ4_XS rindan por encima de Q4_K_M a tamaños similares. El despliegue recomendado es vLLM >= 0.17 o Transformers >= 5.x con `enable_thinking=False` y `min_p=0.05`.

## Capacidades

- Generación de texto en prosa con estilo humano: el objetivo central del ajuste es producir escritura natural y reescrituras sin las formulaciones estereotípicas de los LLM.
- Reescritura y edición de textos: transforma borradores descuidados o briefs en prosa pulida, una tarea directamente presente en los datos de entrenamiento.
- Escritura conversacional: el tag `conversational` y el entrenamiento con cabeceras de persona indican soporte para diálogo multi-turno.
- Generación con decodificación especulativa: los GGUF con MTP aceleran la inferencia local prediciendo varios tokens por paso.
- Control de estilo mediante parámetros de muestreo: la model card documenta ajustes concretos de temperatura (0,9 y 1,0) y `min_p=0.05` para maximizar el realismo del texto.
- Capacidades multilingües: limitadas al inglés; no se declara soporte de otros idiomas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles; el modo thinking está desactivado por diseño.
- Visión, audio o multimodalidad: no disponible.

## Casos de uso

- Generación de contenido editorial: el modelo produce artículos, entradas de blog y newsletters con un registro que evita las muletillas típicas de los LLM, lo que reduce la necesidad de edición humana posterior en publicaciones que exigen estilo natural.
- Reescritura de borradores internos: a partir de notas, briefs o documentos descuidados (el tipo de material presente en el SFT), genera versiones pulidas y coherentes para informes o comunicaciones corporativas.
- Redacción de correo profesional: el entrenamiento con EnronSent lo hace adecuado para generar correos con tono humano y variado, útil en herramientas de asistencia a la escritura integradas en clientes de correo.
- Detección y evasión de filtros de contenido sintético: para equipos que investigan detectores de texto generado, el modelo sirve como referencia de texto de alta naturalidad (29/30 en Pangram 4), útil para calibrar y evaluar clasificadores.
- Inferencia local en estaciones de trabajo: las cuantizaciones IQ4_XS (5,4 GB) y Q4_K_M (5,83 GB) caben en GPUs de consumo y permiten desplegar un asistente de escritura privado sin conexión mediante llama.cpp u Ollama.
- Generación de variantes de texto para pruebas A/B: la temperatura alta (1,0) y el muestreo con `min_p=0.05` permiten producir múltiples versiones estilísticas de un mismo mensaje para experimentos de marketing.
- Prototipado de asistentes conversacionales en inglés: con decodificación especulativa MTP y vLLM, se puede servir un chatbot de escritura con baja latencia en una sola GPU.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de estilo y detectores de la model card, no benchmarks académicos estándar.

| Metrica | Cadence-9B | Qwen3.5-9B base |
|---|---|---|
| SlopBench (temperatura 0,9) | 10,79 | 23,06 |
| Pangram 4 (humanos detectados, temperatura 1,0) | 29/30 | 0/30 |
| GPTZero (humanos detectados, temperatura 1,0) | 28/30 | 0/30 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere unos 18,4 GB de pesos más overhead de contexto; Q6_K unos 7,56 GB; Q5_K_M unos 6,67 GB; Q4_K_M unos 5,83 GB; IQ4_XS unos 5,4 GB; IQ3_M unos 4,61 GB; IQ3_XXS unos 4,15 GB.
- GPU recomendadas: A100 o H100 para BF16 y serving con vLLM; RTX 4090 (24 GB) para BF16 o Q6_K con contexto amplio; RTX 3090/4080 (16-24 GB) para cuantizaciones Q5 y Q4; GPUs de 8 GB para IQ3 y Q4 pequeñas.
- Cabe en GPU de consumo: sí, desde IQ3_XXS (4,15 GB) en adelante; las variantes IQ4 y Q4_K son las recomendadas por el autor para equilibrio calidad/tamaño.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama, text-generation-inference, vLLM >= 0.17 y Transformers >= 5.x; también existe conversión MLX 4-bit para Apple Silicon.
- Latencia y throughput: no disponibles; la decodificación especulativa MTP debería reducir la latencia frente a GGUF sin MTP, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cadence-9B | 9,2 B | No disponible | Escritura natural, anti-slop, thinking desactivado | Apache 2.0 | GGUF, BF16, MLX 4-bit |
| Qwen3.5-9B (base) | 9,2 B | No disponible | Modelo generalista con modo thinking | No disponible en la informacion | Pesos originales de Qwen |
| Modelo baseline de 27B citado en la model card | 27 B | No disponible | Generacion generalista | No disponible | No disponible |

La model card menciona que Cadence-9B iguala o supera a un baseline de 27B en los detectores held-out (29/30 y 28/30), pero no identifica el modelo ni aporta más datos de comparación. No se dispone de información suficiente para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Idioma: solo inglés; no hay soporte declarado de castellano ni de otros idiomas, por lo que su uso en producción multilingüe requeriría validación adicional.
- Riesgo de alucinación: al ser un modelo de escritura sin modo thinking, no está optimizado para veracidad factual; puede generar afirmaciones plausibles pero incorrectas.
- Sesgos: el entrenamiento con textos humanos anteriores a noviembre de 2022 (OpenWebText, EnronSent, SHP) puede heredar sesgos de esos corpus, incluidos los del corpus de correos de Enron.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero la model card del repositorio base indica que no se especifica una etiqueta de licencia explícita en esa tarjeta; conviene verificar antes de un uso comercial.
- Modo thinking desactivado: no es adecuado para tareas de razonamiento multi-paso, matemáticas complejas o agentes que requieran planificación extendida.
- Contexto: la longitud de contexto no se documenta en la información disponible, lo que impide garantizar conversaciones o documentos largos.
- Dependencia de parámetros de muestreo: los resultados de naturalidad se obtuvieron con `min_p=0.05` y temperaturas concretas; otros ajustes pueden degradar el estilo.
- Los detectores de IA se mantuvieron fuera del entrenamiento, pero no hay garantía de que el texto evada detectores no evaluados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/cadence-9b-GGUF
- Modelo base: https://huggingface.co/abhisheke203/cadence-9b
- GGUF de la comunidad (bartowski): https://huggingface.co/bartowski/abhisheke203_cadence-9b-GGUF
- Conversion MLX 4-bit: https://huggingface.co/cgenco/cadence-9b-mlx-4bit
- Modelo Qwen3.5-9B de referencia: https://huggingface.co/Qwen/Qwen3.5-9B
