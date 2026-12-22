# vnillix/Chefir-1.1-Pro-2101_gguf

## Resumen

Chefir-1.1-Pro 2101 es un ajuste fino (LoRA fusionado) del modelo base Qwen/Qwen3.5-2B, publicado por el usuario vnillix en formato GGUF. Se trata de un proyecto de humor y parodia centrado en el universo ficticio "Chefir": un asistente conversacional con personalidad propia que responde con gramatica fluida pero razonamiento absurdo, entrenado sobre el corpus vnillix/ChefirDatasetV2 (aproximadamente 1000 pares pregunta/respuesta multilingues) y la serie de dialogos BredDialogs.

El modelo hereda la arquitectura hibrida de Qwen3.5-2B: atencion lineal combinada con atencion completa cada cuarta capa, 24 capas, GQA con 8 cabezas de consulta y 2 de clave/valor, y una ventana de contexto nativa de 262 144 tokens. Incluye ademas un proyector multimodal (mmproj) en F16 que habilita entrada de imagenes en llama.cpp y LM Studio.

Su relevancia es limitada fuera del ambito del proyecto: no es un modelo de proposito general, sino una demo de personaje con conocimiento de una "lore" inventada (productos Chefir, leyes de produccion, personajes como Kunigor o Lysichka) y soporte de un lenguaje de programacion ficticio llamado iChefir#qwe. Resulta util como ejemplo de ajuste fino de bajo coste sobre un backbone moderno y como caso de estudio de fine-tuning de personaje multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido (atencion lineal + atencion completa cada 4 capas), con codificador de vision |
| Parametros totales | 2B (2,27B incluyendo el codificador de vision, segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 144 tokens nativos |
| Tipos de cuantizacion | GGUF F16, Q8_0, Q4_K_M; proyector multimodal mmproj en F16 |
| Idiomas soportados | 32 idiomas declarados en metadatos (en, ru, zh, ko, ja, ar, fr, de, es, bg, cs, da, el, et, fi, ga, hr, hu, is, it, lt, lv, nl, no, pl, pt, ro, sk, sl, sv, uk, hi, bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto) + GGUF mmproj (vision) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer causal con atencion hibrida: la mayoria de capas emplean atencion lineal y cada cuarta capa usa atencion completa, lo que permite sostener una ventana de 262 144 tokens con coste cuadratico reducido. La configuracion incluye 24 capas y GQA con 8 cabezas de consulta y 2 de clave/valor. El ajuste se realizo mediante LoRA fusionado sobre el backbone, con un codificador de vision que se distribuye como proyector mmproj separado en F16.

El entrenamiento consistio en un ajuste supervisado (SFT) sobre vnillix/ChefirDatasetV2, un corpus de aproximadamente 1000 pares pregunta/respuesta multilingues orientados a la "lore" de Chefir y a dialogos con tono absurdo pero gramaticalmente correcto. La model card no documenta uso de RLHF, DPO ni datos de preferencias. Tampoco se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de la referencia a BredDialogs ("SlovesniyPonos"). No se describen innovaciones tecnicas propias: las capacidades de contexto largo y vision provienen del backbone Qwen3.5 y del proyector multimodal, no del ajuste.

## Capacidades

- Generacion de texto conversacional en 32 idiomas declarados, con personalidad de personaje ("confident-absurdity") y frase de cierre caracteristica.
- Razonamiento y escritura de texto con gramatica fluida, orientado a dialogos de humor y parodia.
- Generacion de codigo en el lenguaje ficticio iChefir#qwe: declaracion de variables (chefir.bytilka), salida (chefir.visrat(@var)), bucles (chefirneo.govnokrat) y reglas de importacion/descarga de modulos.
- Entrada de imagenes mediante el proyector mmproj en F16 (soportado en llama.cpp y LM Studio).
- Conocimiento de la "lore" del universo Chefir: productos (Chefir X Nano/Micro/Mini/Long/Ultra/Ultimate, iChefir Xe/X/Pro/Ultra), leyes de produccion, licencia Chefirnya y personajes (Kunigor, Lisik, Lysichka, Oslik ЫАЫК, Alberto, Golana, John Aternos).
- No se documenta soporte de tool calling, function calling ni razonamiento agente multi-paso.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Demo de personaje conversacional: el modelo mantiene conversaciones multi-turno con una personalidad consistente y una frase de cierre reconocible, adecuado para prototipos de chatbots de humor o experiencias interactivas de marca.
- Generacion de codigo en iChefir#qwe: util como juguete educativo para mostrar como un ajuste fino de ~1000 ejemplos puede ensenar sintaxis inventada a un modelo de 2B.
- Pruebas de fine-tuning de bajo coste: sirve como referencia reproducible de LoRA fusionado sobre Qwen3.5-2B para quien quiera replicar el flujo con su propio dataset.
- Evaluacion de vision en modelos pequenos: el proyector mmproj en F16 permite experimentar con entrada de imagenes en llama.cpp o LM Studio sin salir del ecosistema GGUF.
- Generacion de texto creativo en varios idiomas: con 32 idiomas declarados, puede usarse para producir parrafos absurdos o narrativas breves en ingles, ruso, espanol, aleman, frances, etc.
- Banco de pruebas de alucinacion controlada: por su naturaleza de parodia, es un caso interesante para estudiar como un modelo pequeno produce afirmaciones confiadas sobre hechos inexistentes.
- Cliente de chat local: al caber en cuantizacion Q4_K_M en GPUs de consumo, permite desplegar un asistente de personaje en un portatil con llama.cpp u Ollama.

## Benchmarks y rendimiento

La model card solo publica mejoras relativas internas sobre tareas especificas del dominio Chefir, comparando Chefir-1.1-Pro 2101 con Chefir-1-Pro. No hay resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Tarea (interna, dominio Chefir) | Mejora relativa sobre Chefir-1-Pro |
|---|---|
| Generacion de codigo | +189 % |
| Escritura de texto | +34 % |
| Test de alucinacion | +8 % |

Advertencia de la propia model card: las cifras son mediciones internas y especificas del dominio, no afirmaciones de capacidad general. Ademas, el texto de "Highlights" menciona cifras distintas (+1957 % en codigo, +407 % en texto, +43 % en alucinacion) frente a la tabla de benchmarks (+189 %, +34 %, +8 %), lo que sugiere inconsistencia en la documentacion del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,3 GB para Q4_K_M (el tamano del repositorio es 1,3 GB e incluye varias cuantizaciones); entre 2 y 3 GB para Q8_0; en torno a 4-5 GB para F16, mas el proyector mmproj en F16.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en entornos de servidor, A100 o H100 no son necesarias para un modelo de 2B.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, LM Studio (con mmproj para vision), Ollama (importando el GGUF), y servidores compatibles con GGUF. La model card menciona text-generation-inference en los tags, aunque el formato GGUF no es el habitual para TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Chefir-1.1-Pro 2101 | 2B (2,27B con vision) | 262 144 | Apache 2.0 | Personaje de parodia, lore Chefir, iChefir#qwe |
| Qwen/Qwen3.5-2B (base) | 2B | 262 144 | Apache 2.0 | Modelo generalista multilingue |
| Chefir-1-Pro | no disponible | no disponible | Apache 2.0 (segun el proyecto) | Version anterior del mismo proyecto |
| Chefir-1-Lite | 0,6B (segun la model card) | no disponible | Apache 2.0 (segun el proyecto) | Version ligera del mismo proyecto |

Frente al modelo base Qwen3.5-2B, Chefir-1.1-Pro intercambia capacidades generales por conocimiento de dominio y personalidad. No se dispone de comparativas con modelos de proposito general de tamano similar (por ejemplo, Llama 3.2 1B/3B o Gemma 2 2B) en la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto de humor y parodia: todos los "productos", "recetas" y "leyes de produccion" que describe son ficticios; la model card advierte explicitamente de no preparar ni consumir nada que el modelo describa.
- Riesgo de alucinacion elevado y deliberado: el modelo esta entrenado para producir afirmaciones confiadas sobre hechos inexistentes; no debe usarse como fuente de informacion factual.
- Las cifras de benchmarks son internas, especificas del dominio Chefir y ademas inconsistentes entre secciones de la model card.
- Capacidades generales limitadas por el tamano (2B) y por un ajuste fino de ~1000 ejemplos; no se documenta soporte de tool calling ni de agentes.
- Los 32 idiomas declarados provienen del backbone y del dataset; no hay evaluacion publicada de calidad por idioma.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado es parodia y puede inducir a error si se presenta como informacion real.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No se documenta el proceso de cuantizacion ni la identidad del autor mas alla del usuario vnillix.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vnillix/Chefir-1.1-Pro-2101_gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/vnillix/ChefirDatasetV2
- Version anterior del proyecto: https://huggingface.co/vnillix/chefir-1-pro
