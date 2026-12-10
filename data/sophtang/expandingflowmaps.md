# sophtang/ExpandingFlowMaps

## Resumen

Expanding Flow Maps (EFM) es una familia de modelos de lenguaje no autorregresivos desarrollada por Sophia Tang y Pranam Chatterjee (Universidad de Pensilvania), presentada en NeurIPS 2026. El modelo aborda un problema estructural de los generadores de texto no autorregresivos: la necesidad de fijar de antemano la longitud de la secuencia generada. La propuesta, EFlow, aprende a insertar tokens en los huecos de una secuencia vacia y a desruidar la secuencia creciente, eliminando el lienzo de anchura fija. EFM destila esa trayectoria de transporte en uno, dos o cuatro pasos de muestreo.

El repositorio publica cuatro checkpoints: dos para LM1B (EFlow de 574 MB y EFM de 2,26 GB) y dos para OpenWebText (EFlow de 696 MB y EFM de 2,75 GB). Los backbones son DiT de 12 bloques con cabeza de insercion, con 141-142 M de parametros en LM1B y 171-173 M en OpenWebText, inicializados desde checkpoints FLM (flow language models) correspondientes.

Es relevante ahora porque demuestra que la generacion de texto en pocos pasos (few-step) puede igualar la perplejidad generativa de un muestreador de 64 NFE con solo 4 pasos, y porque es uno de los primeros artefactos publicos que combina flow maps, generacion de longitud variable y destilacion en un mismo pipeline reproducible. La licencia Apache 2.0 facilita su uso comercial y su estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 12 bloques con cabeza de insercion de tokens; flujo continuo no autorregresivo |
| Parametros totales | LM1B: 141-142 M; OpenWebText: 171-173 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | LM1B: 128 tokens; OpenWebText: 1.024 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch Lightning en precision de entrenamiento) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch Lightning (`.ckpt`) con pesos, EMA, estado del optimizador e hiperparametros; no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El nucleo es un transformer de difusion (DiT) de 12 bloques con una cabeza de insercion que decide cuantos tokens anadir en cada hueco de la secuencia. EFlow parte de una secuencia vacia, aprende una distribucion de crecimiento (hazard condicional) y desruida la secuencia a medida que crece, sin lienzo de anchura fija. EFM aplica destilacion de flow maps sobre la trayectoria de transporte del profesor EFlow, comprimiendo el muestreo en 1, 2 o 4 pasos. Ambos backbones se inicializan desde checkpoints FLM preexistentes.

El entrenamiento de EFlow actualiza 12.500 pasos; a continuacion, una calibracion de 75 actualizaciones entrena la cabeza de insercion con el desruidante congelado. EFM reanuda desde la actualizacion 875 en LM1B y 575 en OpenWebText, destila del profesor EFlow calibrado con 24 subpasos de integracion por rollout y entrena 500 actualizaciones adicionales (hasta 1.375 en LM1B y 1.075 en OpenWebText). Los datos son LM1B (tokenizador `bert-base-uncased`, 128 tokens) y OpenWebText (tokenizador GPT-2, 1.024 tokens). No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de texto no autorregresiva con longitud variable, sin fijar la anchura de la secuencia de antemano.
- Generacion en pocos pasos: EFM muestrea en 1, 2 o 4 pasos; EFlow requiere 64 NFE (43 pasos de muestreo mas 21 NFE dedicados al crecimiento).
- Modelado de lenguaje a nivel de token con perplejidad generativa medida frente a GPT-2 Large.
- Control del crecimiento de la secuencia mediante hazard condicional y rejilla de crecimiento configurable.
- Reproducibilidad de tablas mediante scripts de evaluacion y replay incluidos en el repositorio de codigo.
- Entrenamiento y evaluacion sobre dos regimenes de longitud (128 y 1.024 tokens) con tokenizadores distintos.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en generacion no autorregresiva: el checkpoint EFlow sirve como profesor congelado para entrenar y comparar nuevos esquemas de destilacion de flow maps, gracias a que incluye pesos EMA y estado del optimizador.
- Estudio de generacion de longitud variable: util para analizar como un modelo decide cuantos tokens insertar en cada hueco y como afecta la rejilla de crecimiento a la perplejidad generativa.
- Reproduccion de resultados academicos: los scripts `scripts.evaluate` y `scripts.replay` permiten regenerar las tablas de LM1B y OpenWebText con semillas 2 y 3, lo que facilita la verificacion por pares.
- Benchmarking de muestreadores de pocos pasos: EFM a 4 pasos frente a EFlow a 64 NFE es un caso controlado para medir la perdida de calidad al comprimir la integracion.
- Prototipado de decodificacion paralela en ingles: el modelo puede integrarse en pipelines de generacion por bloques de 128 o 1.024 tokens para experimentar con latencia frente a modelos autorregresivos.
- Docencia y divulgacion: el par profesor/alumno y los checkpoints pequenos (574 MB a 2,75 GB) permiten montar demostraciones de flujos generativos en una sola GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card (perplejidad generativa GPT-2 Large y entropia de tokens dentro de bloque, promedio de semillas 2 y 3; 200 bloques empaquetados de 128 tokens BERT en LM1B y 64 bloques de 1.024 tokens GPT-2 en OpenWebText):

| Dataset | Modelo | Tamano | Resultado |
|---|---|---:|---|
| LM1B | EFlow | 574 MB | 60,69 Gen-PPL (entropia 4,193) a 64 NFE |
| LM1B | EFM | 2,26 GB | 69,08 Gen-PPL (entropia 4,205) a 4 pasos |
| OpenWebText | EFlow | 696 MB | 113,13 Gen-PPL (entropia 5,555) a 64 NFE |
| OpenWebText | EFM | 2,75 GB | 113,62 Gen-PPL (entropia 5,361) a 4 pasos |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con modelos autorregresivos de referencia. La model card remite al README del codigo para las tablas completas multi-paso y few-step, la ablacion de propension de longitud compartida y los resultados de grafos QM9.

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints EFM ocupan 2,26 GB (LM1B) y 2,75 GB (OpenWebText); con estado del optimizador y EMA incluidos, la carga completa requiere aproximadamente el doble o el triple de esa cifra. EFlow ocupa 574 MB y 696 MB respectivamente.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM para EFM en precision nativa; A100 o H100 para reproducir las tablas completas con varios seeds y el muestreo de 64 NFE de EFlow.
- Cabe en GPU de consumo: si, en RTX 3060/4060 (12-16 GB) o superiores para EFM; EFlow es aun mas ligero.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el unico camino publicado es PyTorch Lightning mediante `scripts.evaluate` con `CUDA_VISIBLE_DEVICES`.
- Latencia y throughput: no disponibles. La model card solo indica el numero de pasos (1, 2 o 4 en EFM; 43 pasos de muestreo mas 21 NFE de crecimiento en EFlow a 64 NFE).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparaciones numericas con modelos autorregresivos o de difusion de tamano similar. La unica referencia externa citada es GPT-2 Large como evaluador de perplejidad generativa, no como modelo comparable en arquitectura. Se indica "no disponible" para parametros, contexto, rendimiento, licencia y disponibilidad de alternativas.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Longitud maxima de entrenamiento limitada a 128 tokens (LM1B) y 1.024 tokens (OpenWebText); no se documenta extrapolacion a contextos mayores.
- Modelo de investigacion: no se han publicado evaluaciones de alucinacion, sesgos ni robustez en produccion.
- No se documenta soporte de tool calling, agentes ni instrucciones; no es un modelo ajustado por instrucciones.
- Los checkpoints son completos (pesos, EMA, optimizador e hiperparametros), lo que complica el despliegue en entornos de inferencia ligeros; no hay pesos en safetensors ni GGUF.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones de seguridad y de sesgo traslada al integrador la responsabilidad de validacion.
- El muestreo de EFlow exige 64 NFE (43 pasos mas 21 de crecimiento), lo que limita su uso en escenarios de baja latencia frente a EFM.
- La diferencia de perplejidad generativa entre EFM a 4 pasos y EFlow a 64 NFE (69,08 frente a 60,69 en LM1B) indica una perdida de calidad medible al comprimir el muestreo.

## Enlaces

- Hugging Face: https://huggingface.co/sophtang/ExpandingFlowMaps
- Pagina del proyecto: https://sophtang.github.io/expanding-flow-maps/
- Paper (arXiv): https://arxiv.org/abs/2607.21585
- Codigo: https://github.com/sophtang/ExpandingFlowMaps
- alphaXiv: https://www.alphaxiv.org/abs/2607.21585
- Perfil del autor: https://sophtang.github.io/
- Laboratorio: https://www.chatterjeelab.com/
