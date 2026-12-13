# vnillix/chefir-1-pro

## Resumen

Chefir-1-Pro es un modelo de lenguaje causal de aproximadamente 2B parámetros desarrollado por el usuario vnillix, construido como un fine-tune LoRA (fusionado) sobre `Qwen/Qwen3.5-2B`. Se trata de la variante insignia de la familia Chefir, sucesora de Chefir-1-Lite, y está entrenado sobre el corpus `vnillix/BredDialogs` (unas 3000 conversaciones multilingües). El modelo combina la arquitectura de próxima generación Qwen3.5 (atención híbrida lineal/completa, ventana nativa de 262 144 tokens) con un conocimiento profundo de un universo ficticio de humor y parodia en torno a la marca "Chefir" y su lenguaje de programación inventado "iChefir#qwe".

El modelo resuelve una tarea muy específica: mantener conversaciones coherentes, gramaticalmente fluidas y deliberadamente absurdas dentro de la lógica del universo Chefir, incluyendo productos ficticios, leyes de producción y un reparto de personajes. No es un modelo de propósito general, sino un proyecto de humor/parodia, tal y como advierte el propio autor. Su relevancia actual radica en que demuestra cómo un fine-tune pequeño sobre una base moderna (Qwen3.5) puede especializarse en un dominio cerrado y además incorporar capacidad de visión mediante un proyector multimodal separado (mmproj).

El modelo se distribuye en formato GGUF (F16, Q8_0, Q4_K_M) y está pensado para ejecutarse en llama.cpp y LM Studio, con soporte de entrada de imagen a través del proyector F16. La licencia es Apache 2.0 y el modelo declara soporte para más de 30 idiomas en su model card, aunque los idiomas verificados en los metadatos de Hugging Face se reducen a en, ru, zh, ko, ja, ar, fr, de y es.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (atención lineal + atención completa cada 4 capas), con codificador de visión |
| Parametros totales | 1.942.653.248 (según safetensors); 2,27B incluyendo codificador de visión según model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262 144 tokens nativos |
| Tipos de cuantizacion | GGUF F16, Q8_0, Q4_K_M; proyector de visión F16 (mmproj) |
| Idiomas soportados | en, ru, zh, ko, ja, ar, fr, de, es (metadatos HF); la model card declara además bg, cs, da, el, et, fi, ga, hr, hu, is, it, lt, lv, nl, no, pl, pt, ro, sk, sl, sv, uk, hi, bn |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16, Q8_0, Q4_K_M); proyector multimodal GGUF F16 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer causal con atención híbrida: combina capas de atención lineal con capas de atención completa cada cuatro capas, 24 capas en total, 8 cabezas de consulta y 2 de clave/valor (GQA). Esta base aporta la ventana de contexto nativa de 262 144 tokens y el soporte multilingüe amplio. Sobre ella se aplicó un fine-tune LoRA posteriormente fusionado, entrenado mediante supervisión (SFT) sobre el corpus `vnillix/BredDialogs`, compuesto por aproximadamente 3000 pares pregunta/respuesta multilingües. No se documenta en la información disponible el uso de RLHF, DPO ni el volumen exacto de tokens de entrenamiento.

La innovación principal no es arquitectónica sino de especialización: el modelo incorpora conocimiento cerrado del universo Chefir (productos, leyes de producción, licencia de cooperación Chefirnya, reparto de personajes) y del lenguaje ficticio iChefir#qwe (declaración de variables, salida, bucles, reglas de importación de módulos). Además, se incluye un proyector multimodal F16 que habilita entrada de imagen en llama.cpp y LM Studio, convirtiendo el modelo en un VLM unificado para este dominio.

## Capacidades

- Generación de texto conversacional multi-turno con gramática fluida y lógica deliberadamente absurda ("confident-absurdity persona").
- Conocimiento cerrado del universo Chefir: productos (Chefir X Nano/Micro/Mini/Long/Ultra/Ultimate, iChefir Xe/X/Pro/Ultra), leyes de producción, licencia Chefirnya y personajes (Kunigor, Lisik, Lysichka, Oslik ЫАЫК, Alberto, Golana, John Aternos).
- Generación de código en el lenguaje ficticio iChefir#qwe: declaración de variables (`chefir.bytilka`), salida (`chefir.visrat(@var)`), bucles (`chefirneo.govnokrat`) y orden de importación/descarga de módulos.
- Entrada de imagen mediante proyector multimodal F16 (mmproj) en llama.cpp y LM Studio.
- Soporte multilingüe declarado para más de 30 idiomas, con verificación en metadatos para nueve.
- Frase de cierre característica: "Drink Chefir and be healthy!" / "Пей чефир и будь здоров!".
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Demo de chat de humor y parodia: desplegar el modelo en una interfaz conversacional para que responda dentro del personaje Chefir, manteniendo coherencia con el lore y la frase de cierre. Adecuado por su fine-tune específico sobre BredDialogs.
- Generación de código iChefir#qwe para proyectos creativos: usar el modelo para producir fragmentos del lenguaje ficticio con sintaxis correcta (declaraciones, bucles, importaciones), aprovechando la mejora declarada de +1957 % en generación de código frente a Chefir-1-Lite.
- Chat multimodal lúdico: cargar el proyector mmproj F16 en llama.cpp o LM Studio para que el modelo comente imágenes dentro de la lógica absurda del universo Chefir.
- Investigación sobre fine-tuning de dominio cerrado: servir como caso de estudio de cómo un LoRA sobre una base de 2B puede especializarse en un vocabulario y unas reglas inventadas sin perder fluidez gramatical.
- Generación de contenido narrativo y worldbuilding: producir descripciones de productos ficticios, leyes de producción y diálogos entre personajes del reparto para proyectos de ficción o juegos.
- Evaluación de robustez ante alucinación controlada: el modelo está entrenado para un absurdo "con confianza", lo que lo hace útil como banco de pruebas de detección de alucinaciones en entornos donde la veracidad factual no es el objetivo.
- Asistente de conversación multilingüe de nicho: atender conversaciones en en, ru, zh, ko, ja, ar, fr, de o es dentro del personaje, aprovechando la ventana de 262 144 tokens para contextos largos de lore.

## Benchmarks y rendimiento

Los únicos datos publicados son evaluaciones internas y específicas del dominio Chefir, expresadas como mejora relativa frente a Chefir-1-Lite:

| Tarea | Mejora relativa frente a Chefir-1-Lite |
|---|---|
| Generación de código | +1957 % |
| Escritura de texto | +407 % |
| Test de alucinación | +43 % |

El propio autor advierte que estas cifras son mediciones internas y específicas del dominio, no afirmaciones de capacidad general. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en Q4_K_M, unos 2,2 GB en Q8_0 y alrededor de 4,5 GB en F16 para los pesos de texto; el proyector mmproj F16 añade una cantidad adicional no especificada.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM es suficiente para las cuantizaciones Q4_K_M y Q8_0; para F16 se recomienda 8 GB o más. GPU de datacenter (A100, H100) no son necesarias dado el tamaño.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en equipos con GPU integrada para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp y LM Studio son los entornos documentados (incluido el soporte de visión vía mmproj); también es compatible con text-generation-inference según los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Chefir-1-Pro | ~1,94B (2,27B con visión) | 262 144 | Apache 2.0 | GGUF en HF | Fine-tune de dominio cerrado con visión |
| Chefir-1-Lite | ~0,6B (base Qwen3) | No disponible | No disponible | HF | Predecesor; peor en código y escritura según el autor |
| Qwen/Qwen3.5-2B | ~2B | 262 144 | No disponible en la información | HF | Modelo base; capacidades generales, sin lore Chefir |

No se dispone de datos de benchmarks estándar para comparar el rendimiento general frente a alternativas de la misma categoría; la comparación con Chefir-1-Lite se limita a las métricas internas de dominio ya citadas.

## Limitaciones y advertencias

- Proyecto de humor/parodia: todos los "productos", "recetas" y "leyes de producción" son ficticios; no debe intentarse preparar ni consumir nada de lo que el modelo describa.
- Las cifras de benchmark son internas y específicas del dominio Chefir; no deben interpretarse como capacidad general del modelo.
- Riesgo de alucinación elevado por diseño: el modelo está entrenado para un absurdo "con confianza", lo que lo hace inadecuado para tareas que requieran veracidad factual.
- Especialización muy cerrada: fuera del universo Chefir y del lenguaje iChefir#qwe, su utilidad como modelo de propósito general es limitada frente a la base Qwen3.5-2B sin fine-tune.
- Cobertura idiomática: aunque la model card declara más de 30 idiomas, los metadatos de Hugging Face solo verifican nueve (en, ru, zh, ko, ja, ar, fr, de, es); el rendimiento en el resto no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sigue siendo ficticio y el usuario es responsable de su uso.
- No se documenta soporte de tool calling ni de razonamiento agéntico, por lo que no es adecuado para pipelines que dependan de function calling.
- El modelo se distribuye principalmente en GGUF; no se detalla la disponibilidad de pesos en safetensors para fine-tune posterior, aunque el dato de parámetros proviene de safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vnillix/chefir-1-pro
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/vnillix/BredDialogs
- Predecesor Chefir-1-Lite: https://huggingface.co/vnillix/Chefir-1-Lite
