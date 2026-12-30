# Slomin/LFM3-1.7B-Potato-Ternary

## Resumen

LFM3-1.7B-Potato-Ternary es una cuantizacion ternaria (1,58 bits por peso) del modelo LFM3-1.7B de Liquid AI, desarrollada por el usuario Slomin a partir de Triolet-1.7B (LISNlab). Empaqueta todo el modelo en un unico GGUF de 497 MB (474 MiB), con un archivo de vision adicional de 203 MB en 8 bits, lo que lo hace apto para despliegue en dispositivos con recursos muy limitados. La version v0.2 reduce el tiempo de razonamiento en preguntas sencillas y evita que el razonamiento se filtre en la respuesta final.

El modelo conserva el soporte de tool calling y function calling del LFM3 original y ha sido ajustado especificamente para escribir en polaco, con buen rendimiento en tareas de gramatica polaca (80,6 % en MultiBLiMP). Los pesos promedian 2,29 bits por peso incluyendo los embeddings, lo que reduce el tamano frente a la version completa en 16 bits (3,47 GB sin vision) a cambio de una caida moderada en benchmarks.

Es relevante para desarrolladores que necesitan un modelo multimodal (texto e imagen) con capacidades de agentes en entornos edge o moviles, donde el limite de memoria es critico. Su licencia LFM Open License v1.0 restringe el uso comercial a entidades con ingresos anuales inferiores a 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LFM3-1.7B), cuantizacion ternaria 1,58-bit |
| Parametros totales | 1.728.801.600 (aproximadamente 1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria (1,58-bit) para los pesos; archivo de vision en 8 bits (Q8_0) |
| Idiomas soportados | en, pl, fr |
| Licencia | LFM Open License v1.0 (licencia "other"), uso comercial limitado a entidades con ingresos anuales < 10M USD |
| Formato de pesos | GGUF (modelo principal 497 MB; mmproj de vision 203 MB) |

## Arquitectura y entrenamiento

El modelo parte de Triolet-1.7B de LISNlab, que a su vez deriva de LiquidAI/LFM3-1.7B. La cuantizacion ternaria (1,58 bits) se aplica a los pesos del transformer, con un tamano total de 497 MB y un promedio de 2,29 bits por peso incluyendo embeddings. Ademas, se retrenaron por destilacion desde LFM3-1.7B las escalas de Triolet, los pesos de normalizacion, los kernels de convolucion corta, las puertas de atencion y una pequena parte de sus codigos ternarios. El archivo de vision es una version modificada de la parte de vision de LiquidAI/LFM3-VL-2B, con el proyector retrenado para este modelo y cuantizado a 8 bits.

El ajuste especifico incluye tool calling y escritura en polaco. La v0.2 reduce el tiempo de razonamiento en preguntas sencillas: en preguntas "Name one..." (200 ejecuciones), el porcentaje de casos que seguian pensando tras 512 tokens baja del 59,5 % al 27,5 %, y el razonamiento que se cuela en la respuesta final cae del 23,8 % al 0,3 %. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento (con modo thinking controlado por la variable `enable_thinking` de la plantilla).
- Soporte de tool calling y function calling, con formato de llamada de LFM3 y plantilla de chat Jinja.
- Capacidades de agentes y razonamiento multi-paso.
- Vision por imagen: pipeline image-text-to-text, con archivo mmproj separado (Q8_0, hasta 1.024 tokens de imagen por imagen).
- Capacidades multilingues en ingles, polaco y frances, con ajuste especifico para polaco.
- Modo thinking activable y desactivable, con menor filtracion de razonamiento en la respuesta en v0.2.
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Automatizacion de hogar inteligente: el modelo obtiene un 77,6 % en Home Assistant assist-mini (196 tareas de tool calls), lo que permite integrarlo en asistentes domoticos con llamadas a funciones.
- Asistentes conversacionales en movil o edge: con 497 MB de pesos cabe en dispositivos con memoria limitada y soporta conversaciones multi-turno con tool calling.
- Procesamiento de documentos y lectura de texto en imagenes: con el archivo de vision (8 bits) puede extraer texto de fotografias y documentos (55,8 % en TextVQA, 71,3 % en DocVQA), util para digitalizacion en campo.
- Aplicaciones para usuarios polacos: el ajuste especifico en polaco y los 80,6 % en MultiBLiMP lo hacen adecuado para generacion y correccion de texto en polaco en entornos con pocos recursos.
- Analisis de graficos y tablas en imagenes: puede describir graficos (46,0 % en ChartQA) en pipelines de inspeccion visual automatizada.
- Agentes de bajo coste en produccion: el 93,0 % de coincidencia con el modelo completo en la decision llamar a herramienta o responder (753 solicitudes) permite usarlo como capa de enrutamiento de herramientas con latencia y memoria reducidas.
- Evaluacion de matematica basica en dispositivos: GSM8K con thinking activado da un 85,8 %, adecuado para tutores o asistentes educativos ligeros.

## Benchmarks y rendimiento

Resultados publicados en la model card (una ejecucion cada uno; "modelo completo" es LFM3-1.7B en 16 bits):

| Prueba | v0.2 | v0.1 | Triolet-1.7B | Modelo completo |
|---|---|---|---|---|
| Home Assistant assist-mini (196 tareas, tool calls) | 77,6 % | 85,2 % | 0,5 % | 93,9 % |
| Solicitudes de herramienta (753): misma decision que el modelo completo | 93,0 % | 93,8 % | 23,9 % | — |
| IFEval (541), thinking off | 63,0 % | 64,7 % | 68,8 % | 70,2 % |
| IFEval (541), thinking on | 64,7 % | 65,4 % | 65,2 % * | 65,6 % * |
| GSM8K (500), thinking off | 79,0 % | 78,6 % | 79,0 % | 85,6 % |
| GSM8K (500), thinking on | 85,8 % | 85,4 % | 85,2 % * | 88,0 % * |
| MMLU-Pro (1.000), thinking on | 36,5 % | 35,9 % | 36,4 % * | 54,8 % * |
| Belebele, 7 idiomas (700) | 55,6 % | 54,0 % | 51,6 % | 51,6 % |
| Belebele, polaco (900) | 46,4 % | 43,3 % | 35,6 % | 40,8 % |
| LLMzSzL, examenes polacos (1.000) | 24,8 % | 26,8 % | 21,4 % | 26,2 % |
| MultiBLiMP, pares de gramatica polaca (3.272) | 80,6 % | 80,6 % | 70,9 % | 79,9 % |

\* sobre las primeras 270 preguntas (IFEval) o 250 (GSM8K, MMLU-Pro).

Vision (1.800 preguntas en ingles, thinking off, greedy, copia de 6 bits del archivo de vision):

| Prueba | v0.2 | v0.1 | Modelo completo (LFM3-VL-2B 16 bits) |
|---|---|---|---|
| POPE (600) | 83,5 % | 84,3 % | 87,7 % |
| DocVQA (400), ANLS | 71,3 % | 71,3 % | 91,5 % |
| TextVQA (400) | 55,8 % | 57,5 % | 76,9 % |
| ChartQA (400), exactitud relajada | 46,0 % | 44,0 % | 68,2 % |

Divergencia KL respecto a las probabilidades del modelo completo (menor es mejor):

| Prueba | v0.2 | v0.1 | Triolet-1.7B |
|---|---|---|---|
| Conversaciones (chat, codigo, hogar inteligente, multilingue, web, escritura) | 0,279 | 0,277 | 0,326 |
| Wikipedia (wikitext-2) | 0,349 | 0,348 | 0,354 |
| Tool calls | 0,158 | 0,156 | 0,333 |

## Requisitos de hardware

- Modelo principal: 497 MB (474 MiB) en GGUF; archivo de vision opcional de 203 MB (194 MiB) en 8 bits.
- Cabe en GPU de consumo muy modestas y en dispositivos moviles o edge; la card incluye la etiqueta "potato-pocket" orientada a moviles.
- Requiere llama.cpp b12887 o posterior para ejecucion estandar; con imagenes, probado con b13186.
- Despliegue recomendado: `llama-server -m LFM3-1.7B-Potato-Ternary.gguf --jinja`, y para vision `llama-server -m LFM3-1.7B-Potato-Ternary.gguf --mmproj mmproj-LFM3-1.7B-Potato-Ternary-Q8_0.gguf --image-max-tokens 1024 --jinja`.
- Muestreo recomendado: temperature 0,1, top-p 1,0, top-k 50, min-p 0, repetition penalty 1,1.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Otros motores (vLLM, TGI, Ollama): no disponibles de forma explicita; solo se menciona llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Potato-Ternary v0.2 | ~1,7B, ternario (2,29 bits/peso) | GGUF, 497 MB (+203 MB vision) | no disponible | LFM v1.0 (comercial <10M USD) | Ajustado para tool calls y polaco; puntuacion de vision inferior al modelo completo |
| Triolet-1.7B (LISNlab) | ~1,7B, ternario | GGUF | no disponible | LFM Open License v1.0 | Modelo base intermedio; peor tool calling (0,5 % assist-mini) |
| LiquidAI/LFM3-1.7B (modelo completo) | ~1,7B | 16 bits, 3,47 GB sin vision | no disponible | LFM v1.0 | Mejor rendimiento (93,9 % assist-mini, MMLU-Pro 54,8 %) pero mayor tamano |
| LiquidAI/LFM3-VL-2B | ~2B | 16 bits | no disponible | LFM v1.0 | Modelo de vision completo; mejor DocVQA (91,5 %) y TextVQA (76,9 %) |

## Limitaciones y advertencias

- La cuantizacion ternaria degrada el rendimiento: MMLU-Pro cae a 36,5 % frente al 54,8 % del modelo completo, y en vision ChartQA baja a 46,0 % frente al 68,2 %.
- Home Assistant assist-mini empeora en v0.2 (77,6 %) respecto a v0.1 (85,2 %).
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo es de 1,7B y los resultados en tareas de conocimiento general son bajos.
- Longitud de contexto no disponible, lo que impide dimensionar ventanas para casos multi-turno largos.
- La licencia LFM Open License v1.0 restringe el uso comercial a entidades con ingresos anuales inferiores a 10 millones de dolares; revisar NOTICE y LICENSE antes de produccion.
- Idiomas limitados a ingles, polaco y frances; el rendimiento en polaco es inferior al del modelo completo en LLMzSzL (24,8 % frente a 26,2 %).
- El archivo de vision ha sido retrenado y cuantizado a 8 bits; las pruebas de vision se midieron con una copia de 6 bits, por lo que el rendimiento real con el archivo distribuido puede diferir.
- La etiqueta "ternary" implica que los kernels y el soporte dependen de versiones recientes de llama.cpp (b12887+); no se ha verificado compatibilidad con otros motores.
- Modelo modificado: los nombres "LFM" y "Liquid" pertenecen a Liquid AI y se usan solo para describir el origen.

## Enlaces

- Hugging Face: https://huggingface.co/Slomin/LFM3-1.7B-Potato-Ternary
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo base de vision: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Modelo base intermedio: https://huggingface.co/LISNlab/Triolet-1.7B
- Revision v0.1: https://huggingface.co/Slomin/LFM3-1.7B-Potato-Ternary/tree/cb4a1264f90660f830007db518c57f548e460eb7
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: LICENSE en el repositorio (LFM Open License v1.0)
- Aviso de modificacion: NOTICE en el repositorio
