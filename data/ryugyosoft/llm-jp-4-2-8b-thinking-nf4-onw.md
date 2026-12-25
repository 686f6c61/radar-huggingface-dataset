# ryugyosoft/llm-jp-4.2-8b-thinking-nf4-onw

## Resumen

`ryugyosoft/llm-jp-4.2-8b-thinking-nf4-onw` es una reconversión del modelo de razonamiento `llm-jp/llm-jp-4.2-8b-thinking` del National Institute of Informatics (NII, Japon) para el motor onw sobre las NPU de Intel a partir de Lunar Lake (Core Ultra serie 2, NPU 4000 en adelante). El autor, ryugyosoft, ha reempaquetado los pesos como grafos estáticos OpenVINO con cuantización NF4 por canal, sustituyendo la versión previa en INT4 y añadiendo el modelo borrador EAGLE-3 para decodificación especulativa.

Se trata de un transformer de arquitectura tipo Llama con 8.000 millones de parámetros y vocabulario de 197.000 tokens, especializado en japonés e inglés, con modo de razonamiento declarado y soporte de llamada a herramientas. La versión NF4 mantiene la calidad casi intacta respecto al bf16 original (96,0 % de coincidencia en el top-1 en el test del autor) y acelera la inferencia en NPU hasta los 17-28 tok/s con EAGLE-3 activo en Panther Lake.

Su relevancia reside en que permite ejecutar un 8B con razonamiento y uso de herramientas íntegramente en la NPU de portátiles Intel recientes, con un consumo de memoria aproximado de 1,9 GB de memoria dedicada del proceso y un contenedor de 6,4 GB, sin depender de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (32 capas), con cabecera de razonamiento; grafo estatico OpenVINO por segmentos de 8 capas |
| Parametros totales | ~8.000 millones (modelo base); el borrador EAGLE-3 añade ~490 millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NF4 por canal (o_proj, gate_proj, up_proj), INT8 por canal (q/k/v_proj, down_proj, capa de salida), INT4 en embeddings; borrador EAGLE-3 en NF4 |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos OpenVINO propietarios del motor onw (`seg*.bin`, XML `seg*_S4.xml`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base `llm-jp-4.2-8b-thinking` es un transformer denso de 8B con arquitectura tipo Llama y vocabulario de 197.000 tokens, entrenado desde cero por LLM-jp (NII). Segun la model card del reempaquetado, el preentrenamiento es el mismo que el de la version 4.1 y se han rehecho las fases posteriores de entrenamiento; la ficha original reporta una mejora del 55,45 al 67,14 en la media de cinco areas (conocimiento, razonamiento, codigo, seguimiento de instrucciones y agentes), comparandose con Qwen3.5-9B (67,02). El detalle de composicion del dataset, numero de tokens o uso de RLHF/DPO no se detalla en la informacion disponible.

La contribucion tecnica de esta variante es la cuantizacion y el empaquetado. Los pesos NF4 se generan con GPTQ usando frases de calibracion, lo que reduce la divergencia KL frente al bf16 de 0,071 a 0,017 y eleva la coincidencia top-1 del 89,3 % al 96,0 % (frente al 93,0 % de la version INT4). Los 32 capas se organizan en cuatro segmentos de 8 capas mas la capa de salida, en grafos estaticos para 2 y 64 tokens. Ademas, se incluye el modelo borrador `llm-jp-4.2-8b-thinking-eagle3` (una capa de atencion, ~490M, 234 MB en NF4), que predice 3 tokens a partir de las capas 2, 16 y 29 y se verifica con grafos de 4 tokens; el autor afirma que la salida es identica bit a bit a la decodificacion sin especulacion.

## Capacidades

- Generacion de texto en japones e ingles con modo de razonamiento ("thinking") integrado.
- Razonamiento multi-paso y resolucion de problemas.
- Generacion de codigo, incluido codigo con problemas de razonamiento previo.
- Seguimiento de instrucciones conversacionales.
- Uso de herramientas y agentes: las etiquetas del repo incluyen `agent` y `tool-use`, y el autor remite a la model card del modelo base para el formato de llamada a herramientas.
- Ejecucion en NPU de Intel: el motor onw gestiona carga, compilacion de grafos y decodificacion especulativa de forma transparente.
- Decodificacion especulativa EAGLE-3 activada por defecto en NPU 3720/4000/5010 con onw 3.10.0 o superior (desactivable con `ONW_EAGLE=0`, no se usa en modo de ahorro de memoria).
- Sin capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistente local en japones sobre portatiles Intel: un 8B con razonamiento y 20-28 tok/s en Panther Lake permite conversaciones interactivas sin GPU, con la ventaja de privacidad y de no depender de la nube.
- Agentes de escritorio con llamada a herramientas: el modelo esta etiquetado como `agent` y `tool-use`, de modo que puede encadenar llamadas a herramientas locales (sistema de archivos, navegador, APIs internas) dentro de flujos de varios pasos.
- Generacion y revision de codigo en editor local: los 25,8 tok/s en tareas de codigo en Panther Lake y 25,6 tok/s en Lunar Lake permiten autocompletado contextual y explicaciones de codigo sin latencia de red.
- Resumen de documentos largos: el autor mide 16,6 tok/s en el resumen de un texto de 2.500 tokens, un escenario util para procesar informes o correos en equipos sin GPU dedicada.
- Atencion al cliente o asistencia en japones: el seguimiento de instrucciones del modelo base es superior al de Qwen3.5-9B segun la model card, lo que encaja con dialogos multi-turno guiados por politicas.
- Educacion y tutoria con razonamiento visible: el modo "thinking" permite mostrar el proceso de razonamiento en explicaciones de matematicas o ciencias, en japones y en ingles.
- Procesamiento por lotes en portatiles de campo: el uso de memoria del proceso (~1,9 GB dedicados, 6,5 GB de working set) permite dejar el modelo cargado junto a otras herramientas ofimaticas.

## Benchmarks y rendimiento

El autor publica dos tipos de mediciones: calidad de la cuantizacion frente al bf16 original y velocidad en NPU. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible; la model card del modelo base menciona una media de 67,14 en cinco areas sin desglose, que no se reproduce por falta de datos.

Calidad de la cuantizacion (10 textos, 400 posiciones, comparado con el bf16):

| Version | Coincidencia top-1 | KL medio | KL mediana |
|---|---|---|---|
| INT4 (grupo 128) | 93,0 % | 0,036 | 0,008 |
| NF4 (esta version) | 96,0 % | 0,017 | 0,006 |
| INT8 | 98,3 % | 0,003 | 0,001 |

Velocidad en Panther Lake (Core Ultra X7 358H, NPU 5010, 64 GB, onw 3.20.0, temperatura 0):

| Tarea | Sin especulacion (tok/s) | Con EAGLE-3 (tok/s) |
|---|---|---|
| Explicacion en japones | 11,1 | 21,6 |
| Codigo | 11,3 | 25,8 |
| Razonamiento | 11,3 | 28,3 |
| Resumen de 2.500 tokens | 8,4 | 16,6 |

Velocidad en Lunar Lake (16 GB, con EAGLE-3, pesos previos a GPTQ): 20,7 tok/s en explicacion, 25,6 tok/s en codigo, 24,1 tok/s en razonamiento y 16,7 tok/s en resumen de 2.500 tokens. Procesamiento de prompt: ~320 tok/s (2.500 tokens en ~7,8 s). Primera carga: ~2 minutos de compilacion para NPU.

## Requisitos de hardware

- Exclusivo de NPU Intel Lunar Lake (Core Ultra serie 2, NPU 4000) o posterior. En Panther Lake (NPU 5010) esta medido; no funciona en Meteor Lake ni Arrow Lake (NPU 3720), que deben usar la version INT4.
- Memoria: 6,4 GB de descarga; ~1,9 GB de memoria dedicada del proceso onw y ~6,5 GB de working set en Panther Lake. El autor indica Lunar Lake de 16 GB como plataforma funcional.
- No requiere GPU: la ejecucion es sobre NPU; tampoco se documenta ejecucion en RTX 4090, A100 o H100 (fuera del ambito del formato).
- Motor de despliegue: exclusivamente `onw` 3.21.0 o superior (libreria `onw`, no compatible con vLLM, llama.cpp, Ollama ni TGI). Carga manual con `onw serve <carpeta>`.
- Latencia y throughput: 17-28 tok/s con EAGLE-3 en Panther Lake; 16,6-25,8 tok/s en Lunar Lake; comentario del autor de que el primer prompt largo tarda el doble por la preparacion de grafos.
- El borrador EAGLE-3 añade ~234 MB y se monta una sola vez entre grafos, con impacto de memoria minimo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Destino | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| ryugyosoft/llm-jp-4.2-8b-thinking-nf4-onw | ~8B (+490M borrador) | No disponible | NPU Intel Lunar Lake+ | Apache 2.0 | 17-28 tok/s con EAGLE-3; KL 0,017 vs bf16 |
| ryugyosoft/llm-jp-4.2-8b-thinking-onw (INT4) | ~8B | No disponible | NPU Intel (incl. NPU 3720) | Apache 2.0 | Coincidencia top-1 93,0 %; KL 0,036 |
| llm-jp/llm-jp-4.2-8b-thinking (bf16) | ~8B | No disponible | GPU/CPU general | Apache 2.0 | Referencia de calidad; media 67,14 en cinco areas |
| Qwen3.5-9B (mencionado en la model card) | ~9B | No disponible | GPU/CPU general | No disponible en la informacion | Media 67,02 en las mismas cinco areas |

El modelo base frente a Qwen3.5-9B presenta mejor seguimiento de instrucciones y peor razonamiento segun la model card; la variante onw no es ejecutable fuera de NPU Intel, por lo que no compite en despliegues GPU.

## Limitaciones y advertencias

- Incompatibilidad de hardware: NF4 solo se calcula en NPU 4000 o superior; en NPU 3720 (Meteor Lake, Arrow Lake) el modelo no aparece en la lista de onw ni funciona.
- Dependencia total del ecosistema onw: no hay exportacion a GGUF, safetensors ni otros formatos; el despliegue queda ligado a la herramienta del autor.
- Idiomas limitados a japones e ingles; el comportamiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto no disponible: la informacion proporcionada no permite saber el limite real de ventana y la model card solo da una medicion con 2.500 tokens de prompt.
- Riesgo de alusionacion no cuantificado en la informacion disponible; al ser un modelo de razonamiento con generacion de cadena de pensamiento, conviene validar las respuestas en dominios sensibles.
- Sesgos no documentados en la informacion disponible, aunque un modelo entrenado con corpus principalmente japones puede presentar sesgos culturales y linguisticos propios del corpus.
- La cuantizacion NF4 introduce una divergencia menor (KL 0,017) frente al bf16; el autor afirma que la salida con EAGLE-3 es bit a bit identica a la decodificacion sin especulacion, pero solo en la configuracion de grafos fusionados, que debe respetarse.
- Licencia Apache 2.0 sin restricciones comerciales conocidas, pero al derivar del modelo de LLM-jp conviene revisar tambien la licencia y condiciones del modelo base.
- Primera ejecucion lenta (~2 minutos de compilacion NPU y primer prompt largo aproximadamente el doble de lento).
- Repositorio recien publicado (0 descargas, 0 likes en la fecha de consulta) y sin validacion externa independiente de las cifras.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/ryugyosoft/llm-jp-4.2-8b-thinking-nf4-onw
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- Variante INT4 para onw: https://huggingface.co/ryugyosoft/llm-jp-4.2-8b-thinking-onw
- Modelo borrador EAGLE-3: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking-eagle3
- Motor onw: https://huggingface.co/ryugyosoft/onw
