# yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-GGUF

## Resumen

Qwen4-35B-A3B-Enpitsu-JA-GGUF es una cuantización GGUF (UD-Q4_K_XL) derivada del modelo Qwen4-35B-A3B de Alibaba Cloud, modificada por el usuario independiente yasono-enpitsu para mejorar el comportamiento en japonés. El objetivo concreto es doble: reducir la mezcla de palabras en inglés y chino dentro de respuestas en japonés y disminuir la tasa de rechazos. Se trata de un derivado comunitario no oficial, construido exclusivamente a partir de publicaciones con licencia Apache-2.0.

El modelo parte de una base ya modificada (Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF), a la que se le sustituye la capa de salida por una adaptada al japonés procedente de Aikimi/Qwen4-35B-A3B-JP-GGUF, se le aplica un parche léxico que impide seleccionar kanjis fuera del repertorio JIS, hangul y partículas chinas, y se le incorpora una LoRA multilingüe reformada que se fusiona directamente en el tensor `output.weight`.

La relevancia del modelo es acotada pero clara: demuestra una técnica de intervención quirúrgica sobre un único tensor de salida para controlar la deriva lingüística en modelos multilingües, con métricas propias medidas sobre llama.cpp. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y su fecha de creación es el 8 de diciembre de 2026. Los pesos declarados en safetensors suman 56.376.690.560 parámetros, aunque el nombre comercial indica 35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen4-35B-A3B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 56.376.690.560 (segun safetensors del repo); el nombre indica 35B-A3B |
| Parametros activos | no disponible (el nombre A3B sugiere 3B activos, sin confirmacion en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (unica publicada); mmproj en BF16 |
| Idiomas soportados | ja, en (objetivo principal: respuestas en japones) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 ficheros divididos, 24,7 GB + 11,5 GB); repo de 37,1 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de un derivado de Qwen4-35B-A3B. La model card no describe la arquitectura interna del modelo base (tipo de atención, número de capas, uso de MoE, etc.), por lo que esos datos figuran como no disponibles. Lo que sí se documenta con precisión es la cadena de modificaciones aplicadas:

- **Base:** OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF en UD-Q4_K_XL, con intervenciones en capas intermedias que reducen la tendencia al rechazo.
- **Sustitución de la capa de salida:** los cuatro tensores finales de selección de vocabulario se reemplazan por los de Aikimi/Qwen4-35B-A3B-JP-GGUF, orientados al japonés.
- **Parche léxico japonés:** mediante `patch_qwen4_ja.py` de mattyatea se bloquea la selección de kanjis no incluidos en JIS, hangul y partículas funcionales del chino.
- **LoRA multilingüe reformada y fusionada:** se parte de LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v2.0 y se modifica para conservar únicamente la columna japonesa (de 29 idiomas), anulando las otras 28. Se añade supresión de 1.027 tokens JIS puramente chinos que no colisionan con compuestos japoneses. El vector de dirección `a_ja` se reajusta con Anchored Ridge sobre 1.703 puntos independientes, usando la representación interna `result_norm` del propio modelo base, y se fusiona con una intensidad equivalente a `scale=1.15`. Todo ello se aplica exclusivamente sobre `output.weight`; el resto de tensores no se modifica.

Los ficheros segundo (tablas n-gram/PLE) y `mmproj-BF16.gguf` (visión) se toman sin cambios de unsloth/Qwen4-35B-A3B-GGUF. No se documenta entrenamiento adicional con RLHF o DPO; la intervención es de edición de pesos, no de reentrenamiento.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con menor tasa de mezcla de otros idiomas que la versión anterior.
- Razonamiento y respuesta a preguntas en japonés (evaluado con JCommonsenseQA y MGSM japonés).
- Comprensión lectora en japonés (evaluado con JSQuAD).
- Seguimiento de instrucciones mecánicas (12 tareas de instrucción evaluadas).
- Capacidad de visión heredada del fichero `mmproj-BF16.gguf` de Unsloth (opcional, sin evaluar por el autor).
- Modo de pensamiento desactivable: las mediciones se realizaron con "thinking" desactivado en llama.cpp.
- Menor tendencia al rechazo que el modelo base (test de rechazo con resultado R0 E0).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Idiomas distintos de japonés e inglés: no evaluados y explícitamente fuera del alcance de la mejora.

## Casos de uso

- **Asistentes conversacionales en japonés:** el modelo está diseñado para que las respuestas en japonés no se contaminen con términos en inglés o chino, lo que lo hace adecuado para chatbots orientados a usuarios nipones donde la naturalidad lingüística es crítica.
- **Atención al cliente automatizada en japonés:** la reducción de mezcla lingüística (del 34,2 % al 10,8 % en la evaluación del autor) disminuye la probabilidad de respuestas extrañas en un canal de soporte. Requiere validación previa porque la mezcla no desaparece por completo.
- **Generación de contenido editorial en japonés:** artículos, resúmenes y borradores donde el léxico JIS restringido evita la aparición de caracteres chinos ajenos al japonés estándar.
- **Evaluación de técnicas de edición de pesos:** el repositorio documenta con detalle la intervención sobre `output.weight`, por lo que sirve como caso de estudio reproducible para investigadores que quieran aplicar técnicas similares de control lingüístico.
- **Despliegue local en GPU de consumo:** al estar en GGUF UD-Q4_K_XL y haberse medido en una RTX 5090, es viable en estaciones de trabajo con una sola GPU de gama alta para experimentación y prototipado.
- **Procesamiento de documentación japonesa:** tareas de extracción y reformulación sobre textos en japonés donde el modelo debe mantenerse en ese idioma de salida.
- **Prototipos con entrada de imagen:** gracias al fichero `mmproj-BF16.gguf` incluido, puede emplearse en pruebas de comprensión visual, aunque el autor advierte que la comprensión de imágenes no se ha medido adecuadamente.

## Benchmarks y rendimiento

El autor publica mediciones propias en llama.cpp, sin modo de pensamiento, sobre RTX 5090, comparando con su versión anterior `x3.5`:

| Metrica | Version anterior (x3.5) | Este modelo (Enpitsu-JA) |
|---|---|---|
| Mezcla de idiomas extranjeros (15 preguntas no vistas, 120 respuestas) | 34,2 % (41/120) | 10,8 % (13/120); mezcla real de inglés 1,7 % |
| Mezcla de chino (620 respuestas agregadas) | 39 casos | 0 casos (0/620) |
| JCommonsenseQA (100 preguntas) | 94 | 94 |
| MGSM japonés (99 preguntas) | 87 | 91 |
| JSQuAD coincidencia exacta (100 preguntas, F1) | 80 (0,915) | 81 (0,943) |
| Seguimiento de instrucciones mecánicas (12 tareas) | 7/12 | 10/12 |
| Test de rechazo (40 preguntas) | R0 E0 | R0 E0 |
| Comparación ciega de calidad (60 pares, excluyendo mezcla) | 24 victorias (media 6,77) | 32 victorias (media 7,07); 4 empates |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son mediciones del autor, no verificadas de forma independiente.

## Requisitos de hardware

- **VRAM estimada:** el fichero principal pesa 24,7 GB y el segundo 11,5 GB, con un total de 37,1 GB en el repositorio. Para cargar el modelo completo en UD-Q4_K_XL se necesita aproximadamente esa cantidad de memoria, repartible entre VRAM y RAM del sistema.
- **GPU recomendadas:** el autor reporta mediciones en una RTX 5090, lo que indica viabilidad en GPU de consumo de gama alta. Para mayor comodidad, una A100 de 40 GB o 80 GB, o una H100, permiten cargar el modelo sin repartir entre memoria.
- **GPU de consumo:** cabe en tarjetas con 24 GB o más de VRAM si se acepta repartir capas en RAM del sistema; en 16 GB el rendimiento será limitado.
- **Opciones de despliegue:** llama.cpp es el entorno usado por el autor. Al ser GGUF, también es compatible con Ollama y otros frontends basados en llama.cpp. vLLM y TGI no se mencionan en la información disponible para este formato.
- **Latencia y throughput:** no disponibles. El autor solo indica que las mediciones se hicieron en llama.cpp con RTX 5090 y sin modo de pensamiento.
- **Ajustes de muestreo recomendados:** `presence_penalty = 0.0` para instrucciones de formato estrictas; `presence_penalty = 0.5` para uso general. El autor desaconseja `presence_penalty >= 1.0` y `repeat_penalty = 1.08` por aumentar la mezcla de idiomas y degradar el seguimiento de instrucciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Enpitsu-JA (este) | 56,4B declarados en safetensors | no disponible | Japonés, sin censura, GGUF Q4 | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base, Alibaba) | 35B-A3B según nombre | no disponible | Modelo general multilingüe | Apache-2.0 | Hugging Face |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2 | 35B-A3B según nombre | no disponible | Sin censura, base de este modelo | Apache-2.0 | Hugging Face |
| Aikimi/Qwen4-35B-A3B-JP | 35B-A3B según nombre | no disponible | Adaptación al japonés | Apache-2.0 | Hugging Face |
| mattyatea/Qwen4-35B-A3B-UD-IQ4_XS-JA-NoZhLeak | 35B-A3B según nombre | no disponible | Japonés sin fuga de chino, IQ4_XS | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la única comparación numérica publicada es contra la versión anterior del mismo autor (`x3.5`).

## Limitaciones y advertencias

- **Mezcla lingüística residual:** la mezcla de idiomas extranjeros se reduce al 10,8 %, pero no desaparece. En respuestas largas o contextos complejos puede reaparecer.
- **Ámbitos no evaluados:** el autor advierte explícitamente que no se han medido adecuadamente contextos largos, comprensión de imágenes ni idiomas distintos de japonés e inglés.
- **Modelo sin censura:** la base está modificada para rechazar menos. Los contenidos generados pueden ser inapropiados y deben revisarse antes de cualquier uso.
- **Riesgo de alucinación:** no cuantificado en la información disponible; al ser un derivado sin censura, la verificación de salidas es especialmente recomendable.
- **Sesgos:** no documentados en la model card. La restricción léxica a JIS puede afectar a la representación de textos con caracteres no estándar.
- **Licencia y atribución:** Apache-2.0, pero el modelo incorpora datos derivados de JaQuAD (CC BY-SA 3.0, procedente de Wikipedia en japonés) a través de Aikimi, lo que conviene revisar para uso comercial. El repositorio incluye los NOTICE correspondientes en `notices/`.
- **Carácter no oficial:** no está respaldado por Qwen, Unsloth, OS-Software, Aikimi, mattyatea ni LPFchan. No es un producto validado por los autores originales.
- **Madurez:** 0 descargas y 0 likes en el momento de la consulta; sin validación independiente de las métricas del autor.
- **Formato único:** solo se publica UD-Q4_K_XL, sin otras cuantizaciones ni pesos en safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-GGUF
- Versión anterior del autor: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Heretic-v2-AikimiHead-JA-LPFja-x3.5-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Base sin censura: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Adaptación al japonés (capa de salida): https://huggingface.co/Aikimi/Qwen4-35B-A3B-JP-GGUF
- Parche léxico japonés: https://huggingface.co/mattyatea/Qwen4-35B-A3B-UD-IQ4_XS-JA-NoZhLeak-GGUF
- LoRA multilingüe de origen: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
