# touhid314/circuitformer

## Resumen

CircuitFormer es un modelo encoder-decoder especializado en la generacion automatica de netlists SPICE para circuitos analogicos a partir de descripciones en lenguaje natural. Lo desarrolla un equipo academico encabezado por Md Touhidul Islam, Sujan Kumar Saha, Farimah Farahmandi y Mark Tehranipoor, y se presenta en el paper "CircuitFormer: A Circuit Language Model for Analog Topology Design from Natural Language Prompt" (AAAI-27, arXiv:2605.05773). Resuelve un problema concreto del diseno electronico asistido por computador (EDA): traducir una especificacion funcional en texto a una topologia de circuito concreta, tarea que tradicionalmente requiere ingenieria manual.

El modelo combina un encoder `sentence-transformers/all-mpnet-base-v2` con un decoder estilo GPT-2 de 24 capas, 1020 de dimension oculta y 12 cabezas de atencion, con atencion cruzada entre ambos. El total de parametros es de 511.818.324 (511M), con pesos en fp32 y un tokenizador propio, CKT, basado en gramatica y con vocabulario de 512 tokens, disenado para tokenizar netlists de forma separada del lenguaje natural. La licencia es Apache 2.0.

Su relevancia actual radica en que aborda una de las fases mas costosas del diseno analogico (la sintesis de topologia) con un modelo compacto que cabe en una sola GPU y que reporta un 83% de exito funcional y un 100% de correccion sintactica en el benchmark CircuitBench-100. Es, por tanto, una herramienta de prototipado rapido de topologias, no un sustituto del diseno completo ni del dimensionado de dispositivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (`transformers.EncoderDecoderModel`) con atencion cruzada |
| Parametros totales | 511.818.324 (511M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (state dict plano en fp32; LM head atada al embedding de tokens) |

## Arquitectura y entrenamiento

CircuitFormer es un transformer encoder-decoder. El encoder es `sentence-transformers/all-mpnet-base-v2`, un modelo tipo MPNet preentrenado para representaciones de frases; el decoder es de estilo GPT-2 con 24 capas, 1020 de dimension oculta, 12 cabezas y atencion cruzada hacia las representaciones del encoder. La salida se genera con un tokenizador propio, CKT, definido en `vocab/` (`vocab_ids.json` y reglas de merge en `rules.txt`), con un vocabulario de 512 tokens basado en gramatica de circuitos. Esta separacion entre tokenizacion de lenguaje natural y de netlist es la innovacion tecnica central: permite que el decoder opere sobre una representacion compacta y estructurada de la topologia.

El entrenamiento se realizo en dos fases. En la fase 1 el decoder se preentreno unicamente con netlists. En la fase 2 se ajusto el encoder-decoder completo sobre pares descripcion → netlist durante 100 epocas, con learning rate 2e-5 y batch size 8; durante las primeras 25 epocas solo se entreno la atencion cruzada. Se aplico aumentacion por barajado de lineas (line-shuffle augmentation) de forma continua. El checkpoint publicado corresponde a la fase 2 (`checkpoint4_512/phase2_last.pt`). El dataset de entrenamiento es `touhid314/cktformer-dataset`; no se especifica en la informacion disponible el numero de tokens ni la composicion detallada del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de netlists SPICE para circuitos analogicos a partir de una descripcion en lenguaje natural (por ejemplo, "common-source amplifier with resistive load").
- Produccion de topologias sintacticamente validas: 100% de correccion sintactica reportada en CircuitBench-100.
- Razonamiento de diseno a nivel de topologia: selecciona y conecta dispositivos (resistencias, transistores, fuentes) segun la funcion descrita.
- Tokenizacion especifica de circuitos mediante CKT, con vocabulario de 512 tokens.
- Capacidad de generar multiples lineas de netlist coherentes con la estructura gramatical del tokenizador.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado rapido de topologias analogicas: un ingeniero describe un amplificador o una etapa de polarizacion en texto y obtiene un netlist candidato que puede simular de inmediato en SPICE para validar la idea antes de invertir tiempo en el diseno manual.
- Generacion de candidatos para exploracion de espacio de diseno: el modelo produce varias topologias plausibles para una misma especificacion, que luego se filtran y comparan en simulacion, acelerando la busqueda de arquitecturas.
- Docencia y formacion en diseno analogico: sirve como herramienta didactica para mostrar como se traduce una funcion (por ejemplo, "common-source amplifier with resistive load") en una topologia concreta de dispositivos y nodos.
- Automatizacion de pipelines EDA: al ser un modelo compacto de 511M en fp32 (unos 2 GB de repo), puede integrarse en un flujo que reciba especificaciones en texto y genere netlists iniciales para herramientas de simulacion o de sintesis posteriores.
- Generacion de datasets sinteticos de circuitos: puede usarse para producir netlists etiquetados por descripcion, utiles para entrenar o evaluar otros modelos de EDA.
- Asistencia en documentacion tecnica: dado un nombre o descripcion de circuito, generar la representacion netlist correspondiente para incluir en manuales o repositorios de referencia.
- Verificacion de consistencia descripcion-topologia: comprobar si una descripcion funcional se corresponde con una topologia dada comparando la salida del modelo con el netlist real.

## Benchmarks y rendimiento

Resultados reportados por el autor en CircuitBench-100:

| Metrica | Puntuacion |
|---|---|
| Tasa de exito funcional | 83% |
| Correccion sintactica | 100% |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni en benchmarks de EDA distintos de CircuitBench-100.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan aproximadamente 2 GB (511M parametros × 4 bytes); con overhead de activaciones y del encoder, se estima un uso de entre 3 y 5 GB en fp32, aunque no se dispone de medicion oficial.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente para fp32; una RTX 3090, RTX 4090, A100 o H100 ofrecen margen amplio.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070, RTX 4090, entre otras).
- Opciones de despliegue: el modelo se ejecuta con el codigo del repositorio `touhid314/cktformer` mediante `python3 -m src.inference`, que lee `config_finetune.json` y `vocab/` junto a `model.safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (generacion de netlists analogicos desde lenguaje natural) con datos de parametros, contexto o rendimiento. Se indica, por tanto, "no disponible". Como referencia estructural, el encoder se basa en `sentence-transformers/all-mpnet-base-v2` (aproximadamente 109M parametros), pero este no es un modelo comparable en tarea.

## Limitaciones y advertencias

- El modelo predice unicamente la topologia del circuito: los valores de dispositivos y los nombres de modelo son marcadores de posicion (por ejemplo, `1` y `model`) y deben dimensionarse por separado.
- Un netlist puede ser sintacticamente valido y no cumplir la funcion solicitada; es imprescindible verificar la salida en un simulador antes de usarla.
- Solo soporta ingles como idioma de entrada.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de entradas largas.
- No se dispone de informacion sobre sesgos conocidos ni sobre tasas de alucinacion mas alla del 17% de fallo funcional reportado en CircuitBench-100.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la correccion de las topologias generadas.
- El modelo requiere el codigo y el tokenizador CKT del repositorio para decodificar; no es un modelo autocontenido en `transformers` estandar.
- El checkpoint publicado es un state dict plano en fp32, no un modelo cargable directamente con `from_pretrained` sin el codigo del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/touhid314/circuitformer
- Dataset de entrenamiento: https://huggingface.co/datasets/touhid314/cktformer-dataset
- Repositorio de codigo: https://github.com/touhid314/cktformer
- Paper (arXiv): https://arxiv.org/abs/2605.05773
- DOI: https://doi.org/10.48550/arXiv.2605.05773
- Modelo base del encoder: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
