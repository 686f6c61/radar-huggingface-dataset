# wzz6423/zisla-glider

## Resumen

`zisla-glider` (publicado internamente como gemma-4-E2B-skyfall-coreai) es un fine-tune de comunidad de `google/gemma-4-E2B-it-qat-mobile-transformers` orientado a la automatizacion de macOS mediante el arbol de accesibilidad. Lo desarrolla el usuario de Hugging Face `wzz6423` para Skyfall, un asistente local que decide acciones (click, press, type, scroll, open, answer, decline, ask), selecciona el elemento sobre el que actuar y verifica el resultado. No es una release oficial de Google.

El modelo se distribuye como bundle LiteRT-LM Core AI de 3,0 GB con contexto de 4096 tokens, donde el decodificador de texto se ejecuta en la Apple Neural Engine, la vision en GPU y el audio en CPU. La propuesta es 100 % on-device: nada sale del Mac. Su relevancia radica en que demuestra que un ajuste QAT-LoRA de rango 16 puede reescribir los codigos cuantizados de un modelo movil (4 bits en atencion y MLP de capas 0-14, 2 bits en capas 15-34) sin alterar el grafo de la Neural Engine, elevando la precision del enrutador del 53,1 % al 98,1 % en el split de test de UiPad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Gemma 4 E2B (pesos QAT mobile); grafo Core AI con decodificador en Neural Engine, vision en GPU y audio en CPU |
| Parametros totales | no disponible (modelo base Gemma 4 E2B; el repo ocupa 3,2 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (variante `_4k`) |
| Tipos de cuantizacion | Atencion 4 bits; MLP 4 bits en capas 0-14 y 2 bits en capas 15-34; proyecciones por capa 8 bits; escalas por fila en fp16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`, bundle de 15 secciones); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de los pesos QAT mobile de Gemma 4 E2B, cuyo decodificador es numericamente identico al bundle Core AI oficial de Google. El ajuste se realizo con LoRA cuantizacion-consciente (rango 16, alpha 32) sobre las lineales de atencion y MLP del decodificador de texto, reproduciendo la aritmetica del dispositivo: codigos enteros de peso multiplicados por escalas fp16 por fila, mas redondeo de rango estatico de 8 bits en la entrada y salida de cada lineal, con fake quantization y gradientes straight-through. Una epoca con learning rate 2e-4 tardo unas 4,5 horas en un M4 Pro (MPS).

Tras el entrenamiento, cada peso adaptado se recuantizo sobre la rejilla y las escalas del modelo base: cambio el 0,87 % de los codigos de 4 bits y el 0,04 % de los de 2 bits. Los nuevos codigos se escribieron in-place en el grafo oficial del decodificador Core AI; el grafo de la Neural Engine, las escalas por fila, vision, audio, embedders, normas y el drafter MTP son byte a byte identicos a los de Google. El dataset de entrenamiento suma 17.729 filas y 874 de validacion, todas con licencias permisivas: 15.380 filas de Screen2AX-Tree y UiPad construidas a partir de 1.365 arboles de accesibilidad de macOS, 638 filas de QA de UiPad, 711 x 3 filas del split de desarrollo del bench de comandos hablados de Skyfall, y 1.195 filas de replay con preguntas en ingles de oasst1 respondidas por el modelo base en la Neural Engine para preservar el chat general.

## Capacidades

- Decision de accion sobre el arbol de accesibilidad: enrutador con una letra entre click, press, type, scroll, open, answer, decline y ask.
- Seleccion de elemento: devuelve el id del elemento objetivo o `none` cuando nada encaja en pantalla.
- Verificacion: respuesta si/no sobre el resultado de una accion.
- Follow-up: linea corta con nombre de app, teclas a pulsar, texto a escribir o respuesta.
- Respuesta a preguntas sobre el contenido de la pantalla (QA de UiPad).
- Chat general en ingles preservado mediante datos de replay (capitales, matematicas basicas, redaccion breve).
- Capacidades multimodales heredadas del base: vision en GPU y audio en CPU dentro del bundle.
- Decodificacion especulativa mediante el drafter MTP del bundle oficial (sin cambios respecto a Google).
- No se documenta soporte de tool calling generico ni de agentes multi-paso fuera del bucle propio de Skyfall.

## Casos de uso

- Asistente de escritorio por voz o texto en macOS: Skyfall envia en cada paso la app en primer plano, la peticion y el arbol de accesibilidad linealizado; el modelo elige la accion y el elemento, con 98,1 % de precision de enrutador y 100 % en la fase de decision sobre el split de test.
- Automatizacion de flujos de accesibilidad: rellenar formularios o pulsar controles en apps nativas usando los identificadores del arbol AX, sin coordenadas ni modelos de vision pesados.
- Rechazo seguro de peticiones fuera de contexto: el modelo declina el 100 % de las peticiones que pertenecen a otra pantalla (n=52), lo que evita acciones erroneas en produccion.
- Deteccion de ambiguedad: cuando hay etiquetas duplicadas emite `ask` (80 % en un conjunto de solo 10 casos) en lugar de adivinar, util para pedir confirmacion al usuario.
- QA sobre pantalla: responder preguntas del tipo "que dice este dialogo" con las 638 filas de UiPad QA como referencia de entrenamiento, ejecutandose integramente en la Neural Engine.
- Privacidad y cumplimiento: despliegue en equipos corporativos macOS donde no se permite enviar capturas ni arboles de accesibilidad a la nube, ya que el bundle corre localmente sin salida de red.
- Chat general de respaldo: al conservar el comportamiento conversacional del base, el mismo bundle puede atender consultas simples sin cargar un segundo modelo.

## Benchmarks y rendimiento

Resultados medidos ejecutando el propio `.litertlm` en la Neural Engine sobre el split de test de UiPad (660 decisiones en pantallas de macOS no vistas en entrenamiento):

| Paso | Base oficial | Este modelo |
|---|---|---|
| Router, global (n=324) | 53,1 % | 98,1 % |
| decline (n=52) | 15,4 % | 100 % |
| answer (n=124) | 46,0 % | 98,4 % |
| ask (n=10) | 0 % | 80,0 % |
| press (n=9) | 0 % | 100 % |
| click (n=97) | 78,4 % | 99,0 % |
| scroll (n=7) | 85,7 % | 100 % |
| open (n=11) | 100 % | 90,9 % |
| type (n=14) | 100 % | 100 % |
| Decide, global (n=149) | 89,3 % | 100 % |
| Elige `none` cuando nada encaja (n=52) | 69,2 % | 100 % |
| Verify, global (n=187) | 98,9 % | 100 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Requiere Mac con Apple silicon y macOS 27 o posterior; el decodificador se ejecuta en la Apple Neural Engine.
- Tamano del bundle: 3,0 GB en disco (`gemma-4-E2B-skyfall_coreai_4k.litertlm`).
- VRAM unificada estimada: no disponible de forma explicita; el repo ocupa 3,2 GB, por lo que un Mac con 8 GB de memoria unificada o mas es el minimo razonable.
- Compilacion inicial del grafo para la Neural Engine: unos 30 s en un M4 Pro, con cache posterior.
- No cabe en GPU consumer x86 ni en GPUs discretas tipo RTX 4090: el formato `.litertlm` Core AI es especifico de Apple.
- Opciones de despliegue: `litert-lm` nightly con el Apple Core AI SDK (`litert-lm-nightly`, `ai-edge-litert-sdk-apple-coreai-nightly`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zisla-glider (este modelo) | no disponible (base E2B) | 4096 | Computer-use sobre arbol AX en macOS, on-device (ANE) | Apache-2.0 | LiteRT-LM Core AI, solo Apple silicon |
| google/gemma-4-E2B-it-qat-mobile-transformers | no disponible (E2B) | no disponible | Modelo base movil QAT, proposito general | Apache-2.0 (segun el repo base) | Transformers / LiteRT-LM |
| Bundle oficial `gemma-4-E2B-it_coreai_4k.litertlm` | no disponible (E2B) | 4096 | Base oficial Core AI; 53,1 % en el enrutador de Skyfall | Apache-2.0 | LiteRT-LM Core AI |
| Otros modelos de computer-use (p. ej. basados en vision) | no disponible | no disponible | Control por captura de pantalla | variable | no disponible |

La comparativa con alternativas de computer-use fuera del ecosistema Gemma no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un fine-tune de comunidad, no una release oficial de Google; no hay garantia de soporte ni de compatibilidad futura con LiteRT-LM.
- Varias rutas tienen muy pocos casos de test (ask 10, press 9, scroll 7, open 11), por lo que esos porcentajes son poco fiables; `open` bajo de 11/11 a 10/11.
- El modelo esta entrenado con los formatos de prompt exactos de Skyfall; fuera de esas cadenas el rendimiento puede degradarse.
- Solo soporta ingles; no hay evaluacion en otros idiomas.
- Contexto limitado a 4096 tokens, lo que restringe arboles de accesibilidad muy grandes o conversaciones largas.
- Riesgo de alucinacion en la fase de follow-up (texto a escribir o respuestas) no cuantificado en la model card.
- Dependencia estricta de macOS 27 o superior y de paquetes nightly de LiteRT-LM, lo que complica la reproducibilidad en produccion.
- La licencia Apache-2.0 permite uso comercial, pero los pesos derivan de Gemma y conviene revisar los terminos del modelo base antes de redistribuir.
- No se documentan sesgos especificos; al entrenarse sobre arboles de accesibilidad de macOS, el comportamiento fuera de ese dominio es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wzz6423/zisla-glider
- Repositorio Skyfall: https://github.com/PycKamil/skyfall
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Dataset Screen2AX-Tree: https://huggingface.co/datasets/macpaw-research/Screen2AX-Tree
- Dataset UiPad: https://huggingface.co/datasets/macpaw-research/UiPad
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
