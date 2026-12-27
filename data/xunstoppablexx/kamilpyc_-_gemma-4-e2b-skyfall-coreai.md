# xUnstoppableXx/KamilPyc_-_gemma-4-E2B-skyfall-coreai

## Resumen

KamilPyc_-_gemma-4-E2B-skyfall-coreai es un fine-tune comunitario de Gemma 4 E2B (pesos QAT móviles de Google) orientado a la automatizacion de macOS mediante el arbol de accesibilidad, realizado por el autor xUnstoppableXx para el proyecto Skyfall. El modelo se distribuye como bundle LiteRT-LM de Core AI y ejecuta el decodificador de texto en la Apple Neural Engine, sin salida de datos del Mac. No es un lanzamiento oficial de Google.

La version 1.1 amplia el entrenamiento a capturas de pantalla ademas de arboles de accesibilidad, mejorando la localizacion de controles sobre capturas de 53 a 96 aciertos sobre 200 pruebas, con 99,4% de acierto en el router sobre el split de test de UiPad (324 decisiones). El bundle incluido ocupa 3,0 GB y soporta 4096 tokens de contexto, con vision en GPU y audio en CPU.

Su relevancia reside en que demuestra inferencia de un modelo de 2B de parametros completamente en dispositivo sobre hardware Apple, combinando QAT, LoRA y datos especificos de computer use para resolver tareas de accesibilidad con tasas de acierto superiores al 98% en las etapas de router, decide y verify.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Gemma 4 E2B (no se especifica si es MoE en la informacion disponible) |
| Parametros totales | no disponible (el nombre indica E2B, tamano efectivo/nominal de 2B en la familia Gemma; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | QAT: atencion 4-bit; MLP 4-bit en capas 0-14 y 2-bit en capas 15-34; proyecciones por capa 8-bit |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | .litertlm (bundle LiteRT-LM de 15 secciones, 3,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it-qat-mobile-transformers, pesos cuantizados con quantization-aware training (QAT) de Google. Segun la model card, su decodificador es numericamente identico al bundle oficial de Core AI: atencion en 4 bits, MLP en 4 bits en las capas 0-14 y en 2 bits en las capas 15-34, y proyecciones por capa en 8 bits. Sobre esta base se aplico un fine-tune con LoRA cuantizado (rango 16, alpha 32) sobre las capas lineales de atencion y MLP del decodificador de texto.

Los datos de entrenamiento combinan capturas y arboles de accesibilidad de macOS de los datasets macpaw-research/Screen2AX-Tree, Screen2AX-Task y UiPad, junto con OpenAssistant/oasst1 como datos de replay para preservar las capacidades conversacionales generales. La version 1.1 anade aprendizaje sobre capturas de pantalla y mas practica con listas, tablas y comandos de varios pasos. No se especifica el numero total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y respuestas conversacionales generales preservadas mediante datos de replay (capitales, matematicas basicas, preguntas cortas).
- Computer use sobre macOS: interpretacion de arboles de accesibilidad lineares para emitir decisiones de tipo router (click, press, type, scroll, open, answer, decline, ask), seleccion de elemento (decide), verificacion booleana (verify) y linea de seguimiento (follow-up).
- Localizacion de controles en capturas de pantalla (modo Point): devuelve una posicion a partir de una imagen y una instruccion del tipo "Point to the ...".
- Evaluacion de riesgo de acciones ("second opinion") con respuesta si/no sobre la peligrosidad de un paso.
- Razonamiento multi-paso para comandos que requieren varias acciones consecutivas.
- Comprension de listas y tablas presentes en pantalla.
- Capacidades multimodales segun la model card: vision en GPU y audio en CPU, aunque el uso principal documentado es texto y vision para computer use.
- Soporte de tool calling o function calling: no disponible de forma explicita en la informacion; las decisiones se emiten como cadenas de texto con formatos definidos en el codigo de Skyfall.

## Casos de uso

- Automatizacion de escritorio en macOS: el modelo decide en cada paso la accion sobre la app en primer plano a partir del arbol de accesibilidad, con 99,4% de acierto en la etapa de router, lo que permite controlar aplicaciones sin GUI scripting tradicional.
- Asistente local con privacidad total: al ejecutarse en Apple Neural Engine y no enviar datos fuera del Mac, encaja en escenarios corporativos o sanitarios donde no se permite salida a la nube.
- Interpretacion de interfaces poco accesibles via capturas: en apps que no describen sus controles en el arbol de accesibilidad, el modo Point localiza el control en la imagen (96 aciertos sobre 200 pruebas en v1.1).
- Validacion de acciones antes de ejecutarlas: el modo "second opinion" se usa como filtro adicional para marcar pasos potencialmente peligrosos (34 de 40 casos de riesgo detectados en v1.1, con solo 1 falso positivo sobre 40 pasos seguros).
- Extraccion de informacion de listas y tablas visibles en pantalla: 70 aciertos sobre 77 preguntas en el test de v1.1, util para asistentes que resumen contenido de documentos abiertos.
- Ejecucion de comandos dictados de varios pasos: 25 de 30 comandos nunca vistos completados correctamente en v1.1, aplicable a asistentes de productividad que encadenan acciones.
- Prototipado de agentes de computer use en investigacion: base pequena (2B) con licencia Apache 2.0 y metricas publicadas sobre split UiPad, util como referencia reproducible.

## Benchmarks y rendimiento

Resultados medidos ejecutando el propio archivo .litertlm en Neural Engine sobre el split de test de UiPad (660 decisiones en pantallas no vistas en entrenamiento):

| Etapa | Base oficial | v1.0 | v1.1 |
|---|---|---|---|
| Router, global (n=324) | 53,1% | 98,1% | 99,4% |
| decline (n=52) | 15,4% | 100% | 100% |
| answer (n=124) | 46,0% | 98,4% | 100% |
| ask (n=10) | 0% | 80,0% | 90,0% |
| press (n=9) | 0% | 100% | 100% |
| click (n=97) | 78,4% | 99,0% | 99,0% |
| scroll (n=7) | 85,7% | 100% | 100% |
| open (n=11) | 100% | 90,9% | 100% |
| type (n=14) | 100% | 100% | 100% |
| Decide, global (n=149) | 89,3% | 100% | 100% |
| picks "none" sin elemento valido (n=52) | 69,2% | 100% | 100% |
| Verify, global (n=187) | 98,9% | 100% | 100% |

Otras comparativas internas entre v1.0 y v1.1 (mismo hardware, Neural Engine):

| Test | v1.0 | v1.1 |
|---|---|---|
| Encontrar control en captura (200) | 53 | 96 |
| Captura de una ventana (109) | 40 | 69 |
| Captura de escritorio completo (91) | 13 | 27 |
| Elegir tipo de paso, split test UiPad (324) | 318 | 322 |
| Preguntas sobre listas y tablas (77) | 68 | 70 |
| Comandos hablados no vistos (30) | 23 | 25 |
| Tareas completas en task bench de Skyfall (52) | 50 | 49 |
| Deteccion de pasos de riesgo (40) | 35 | 34 |
| Pasos seguros marcados como riesgo (40, menor mejor) | 3 | 1 |

La model card indica que solo la mejora en capturas de pantalla es una diferencia clara (50 objetivos nuevos frente a 7 perdidos); el resto de diferencias puede deberse al azar. No se publican resultados en benchmarks generales (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- Requiere Mac con Apple silicon, macOS 27 o posterior, y el nightly de LiteRT-LM con Apple Core AI SDK (paquetes litert-lm-nightly y ai-edge-litert-sdk-apple-coreai-nightly).
- Tamano del bundle: 3,0 GB en disco; los requisitos de memoria unificada para inferencia no se detallan en la informacion disponible.
- Despliegue previsto: backend NPU (Apple Neural Engine) para el decodificador de texto, GPU para vision y CPU para audio.
- Compilacion inicial del grafo: unos 30 segundos en un M4 Pro, con cache posterior.
- No se documentan requisitos ni compatibilidad para GPU NVIDIA, A100, H100 o RTX 4090; el formato .litertlm esta orientado al ecosistema LiteRT/Core AI de Apple.
- Latencia y throughput: no disponibles; solo se indica que el modelo ejecuta una decision por paso en Skyfall dentro de su presupuesto de tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KamilPyc_-_gemma-4-E2B-skyfall-coreai (este) | no disponible (familia E2B) | 4096 | Router 99,4%; Decide 100%; Verify 100% en UiPad | Apache 2.0 | Hugging Face, bundle LiteRT-LM para Apple silicon |
| google/gemma-4-E2B-it-qat-mobile-transformers (base oficial) | no disponible (familia E2B) | no disponible | Router 53,1%; Decide 89,3%; Verify 98,9% en UiPad | no disponible en la informacion | Hugging Face (base de este fine-tune) |
| Skyfall gemma-4-E2B v1.0 (version anterior de este mismo fine-tune) | no disponible | 4096 | Router 98,1%; capturas 53/200 | Apache 2.0 | Hugging Face (revision v1.0) |

No se han identificado en la informacion proporcionada otros modelos comparables de computer use on-device para macOS con datos publicados.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente para tareas de computer use en Skyfall con formatos de prompt muy concretos; fuera de esas cadenas de prompt su rendimiento no esta garantizado.
- Solo soporta ingles (en); no hay datos de comportamiento en castellano ni otros idiomas.
- Contexto limitado a 4096 tokens, lo que restringe el tamano de arboles de accesibilidad lineares que se pueden pasar al modelo.
- Los tests de capturas no fueron entrenados sobre esas imagenes, pero el rendimiento absoluto en capturas es bajo: 27 aciertos sobre 91 en escritorio completo en v1.1.
- Riesgo de alucinacion en respuestas conversacionales fuera de dominio: no se han publicado evaluaciones de seguridad o factualidad.
- Es un fine-tune comunitario, no oficial de Google; la licencia Apache 2.0 declarada en la model card debe verificarse frente a las condiciones del modelo base (Gemma suele tener licencia propia), por lo que existe riesgo legal en uso comercial sin revision.
- Requiere macOS 27 o superior y versiones nightly del SDK de LiteRT-LM, por lo que la API puede cambiar sin estabilidad garantizada.
- La compilacion inicial del grafo en NPU puede tardar hasta 30 segundos en M4 Pro; no se documenta la latencia por paso en produccion.
- Los resultados de v1.1 y v1.0 difieren en pocas unidades en varias filas y pueden ser ruido estadistico; no se reportan intervalos de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/xUnstoppableXx/KamilPyc_-_gemma-4-E2B-skyfall-coreai
- Repositorio del proyecto Skyfall: https://github.com/PycKamil/skyfall
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers (referenciado en la model card)
- Datasets: macpaw-research/Screen2AX-Tree, macpaw-research/Screen2AX-Task, macpaw-research/UPad (uid), OpenAssistant/oasst1 (referenciados en la model card)
- Demos o papers adicionales: no disponibles en la informacion proporcionada.
