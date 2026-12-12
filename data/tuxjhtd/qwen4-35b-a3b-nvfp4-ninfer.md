# tuxjhtd/Qwen4-35B-A3B-NVFP4-NInfer

## Resumen

Qwen4-35B-A3B-NVFP4-NInfer es un contenedor de pesos en formato `.ninfer` para el motor de inferencia experimental NInfer, orientado a GPUs Volta (SM70) como la Tesla V100. Lo publica el usuario tuxjhtd y deriva del checkpoint NVFP4 de RadixArk, que a su vez parte del modelo Qwen4-35B-A3B de Alibaba Qwen. El artefacto empaqueta en un unico fichero de 46,1 GB los pesos cuantizados, los recursos de tokenizer y frontend, el modulo MTP (multi-token prediction) nativo y los factores draft FC32 para decodificacion especulativa.

El modelo subyacente es un transformer de tipo mixture-of-experts con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B. La conversion aplica cuantizacion NVFP4 (formato de 4 bits con escalas de grupo) a los expertos enrutados y W8G128 a determinadas proyecciones, ademas de hiperconexiones W16 y factores MTP de rango 32. El autor advierte explicitamente de que estas elecciones son experimentos numericos y que el artefacto no es una conversion sin perdida.

Su relevancia es acotada pero concreta: permite ejecutar un modelo de 35B en cuatro Tesla V100 de 16 GB conectadas por NVLink, con una capacidad de contexto declarada de 1.048.576 tokens y un rendimiento medido de 600,6 tok/s en decodificacion sobre una carga de 2048 tokens de entrada. No es un modelo nuevo ni un fine-tuning, sino un artefacto de despliegue para un runtime especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), con MTP nativo y decodificacion especulativa |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.048.576 tokens (capacidad KV declarada por el autor) |
| Tipos de cuantizacion | NVFP4 con escalas de grupo (expertos enrutados), W8G128, W16 en hiperconexiones, MTP de rango 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor propietario del runtime NInfer) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capa de mezcla de expertos: 35B parametros totales de los que solo 3B se activan por token, lo que reduce el coste computacional por paso manteniendo la capacidad representacional. El checkpoint intermedio de RadixArk introduce cuantizacion NVFP4 en los expertos enrutados, y esta conversion de tuxjhtd reorganiza esos datos en layouts empaquetados offline, preservando los codigos NVFP4 y las escalas originales. Adicionalmente aplica W8G128 a proyecciones seleccionadas, hiperconexiones W16 y factores ocultos MTP entrenados de rango 32.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF, DPO) del modelo original. La innovacion tecnica documentada se centra en el runtime: MTP4 nativo para decodificacion especulativa con verificacion temprana, atencion densa de contexto corto, CUDA Graphs y un KV cache en INT8 con grupos de 64. El autor califica las hiperconexiones W16 y los factores draft como experimentos numericos que pueden alterar las salidas, y no reclama que la conversion sea sin perdida.

## Capacidades

- Generacion de texto y razonamiento de un modelo Qwen4 de 35B parametros totales, con modo de razonamiento extendido (el autor menciona razonamiento XHigh y presupuesto de salida de 128.000 tokens).
- Soporte de tool calling: la prueba DSH documentada completa 59 llamadas a herramientas exitosas en un flujo real.
- Flujos de agente multi-paso sobre contexto largo: 74.836 tokens de entrada ocupados y 43 streams completados en la misma prueba.
- Decodificacion especulativa con MTP4 nativo y factores draft FC32, orientada a latencia baja en GPUs Volta.
- Capacidad de contexto muy extendida (hasta 1.048.576 tokens segun la configuracion medida), con KV cache INT8.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo de 35B en infraestructura Volta heredada: permite servir Qwen4-35B-A3B en cuatro Tesla V100 de 16 GB con NVLink, sin necesidad de migrar a Ampere o Hopper, gracias a la cuantizacion NVFP4 y al runtime NInfer.
- Procesamiento de documentos extensos: con una capacidad de contexto de hasta 1.048.576 tokens, el modelo puede ingerir libros tecnicos, expedientes o bases de codigo completas en una sola peticion, usando el KV cache INT8 para contener el consumo de memoria.
- Agentes con tool calling en produccion: la prueba DSH con 59 herramientas exitosas y 43 streams indica que el artefacto es viable para orquestacion de agentes multi-paso, conectado a traves de la API compatible con OpenAI en `/v1`.
- Razonamiento cientifico y de dominio experto: el autor reporta 18/20 en un subconjunto de 20 preguntas de GPQA-Diamond con razonamiento greedy XHigh, lo que lo hace apto para tareas de QA tecnico donde se acepta un presupuesto de salida alto.
- Generacion de codigo asistida por agente: el soporte de tool calling y el contexto largo permiten integrarlo en pipelines que consultan repositorios, ejecutan tests y aplican parches en varios pasos.
- Evaluacion comparativa de tecnicas de cuantizacion: al existir un control con pesos originales y el mismo MTP4, el artefacto sirve para medir el impacto de NVFP4, W8G128 y las hiperconexiones W16 sobre la calidad, con conjuntos de fallo distintos entre ambas configuraciones.
- Servicio de chat de baja concurrencia con latencia controlada: la configuracion medida opera con `--max-concurrency 1` y alcanza 600,6 tok/s en decodificacion, adecuada para asistentes internos o herramientas de desarrollo mas que para atencion al cliente masiva.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son mediciones de rendimiento y una comparacion acotada de calidad. No hay resultados de MMLU, HumanEval ni GSM8K.

| Metrica | Resultado |
|---|---|
| Decodificacion, 2048 tokens de entrada, 512 tokens generados tras el primero | 600,648 tok/s (mediana) |
| Prefill, 7685 tokens de entrada | 8403,397 tok/s (mediana) |
| GPQA-Diamond, subconjunto congelado de 20 preguntas, este artefacto | 18/20 |
| GPQA-Diamond, mismo subconjunto, control con pesos originales y MTP4 nativo | 18/20 |
| Flujo DSH real, 74.836 tokens de entrada ocupados | 43 streams completados, 59 herramientas exitosas |

Cada medicion usa un calentamiento y tres peticiones cronometradas. El autor advierte de que los 600 tok/s corresponden a la carga de 2K y no a una tasa constante en cualquier longitud de contexto, y de que el resultado de GPQA es un subconjunto agregado que no constituye una puntuacion completa ni demuestra igualdad de calidad universal.

## Requisitos de hardware

- VRAM: el artefacto pesa 46,1 GB en disco; la configuracion medida usa cuatro Tesla V100-SXM2 de 16 GB (64 GB totales) con TP4, mas el KV cache INT8 con capacidad para 1.048.576 tokens.
- GPU soportadas: exclusivamente SM70 (Volta) en esta configuracion; el perfil FC32 requiere cuatro GPUs conectadas por NVLink. El autor menciona un experimento separado de dos GPUs con otro artefacto.
- GPU de consumo: no cabe en tarjetas consumer convencionales; el runtime y el formato `.ninfer` no estan pensados para RTX.
- Despliegue: `ninfer-serve` con parametros `--tp 4`, `--kv-dtype int8`, `--spec mtp --draft-tokens 4`, `--volta-fast-decode` y `--qwen4-hcx-w16`. Hay instrucciones de Docker en el repositorio. Se expone una API compatible con OpenAI en `/v1`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Software: CUDA 12.8 y una build de NInfer con soporte Qwen4; el binario 0.3.1 no es compatible.
- Rendimiento: 600,648 tok/s en decodificacion y 8403,397 tok/s en prefill en la configuracion medida, con concurrencia 1 y chunk de prefill de 8192 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-NInfer (este) | 35B totales, 3B activos | 1.048.576 | `.ninfer`, NInfer en Volta | Apache 2.0 | Hugging Face, 0 descargas |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales, 3B activos | no disponible | NVFP4, checkpoint convencional | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | pesos originales | Apache 2.0 | Hugging Face |

La diferencia practica frente a los dos checkpoints de origen no esta en la capacidad del modelo, sino en el entorno de ejecucion: este artefacto es el unico de los tres disenado para GPUs Volta mediante NInfer. A cambio, queda atado a un runtime experimental y a un formato propietario. No se dispone de datos de benchmarks comparables entre los tres para establecer diferencias de calidad mas alla del subconjunto de GPQA reportado.

## Limitaciones y advertencias

- La conversion no es sin perdida: el autor lo declara explicitamente. Las hiperexepciones W16 y los factores MTP de rango 32 son experimentos numericos que pueden alterar las salidas.
- El resultado de GPQA-Diamond es un subconjunto de 20 preguntas y no una puntuacion completa; los conjuntos de fallo difieren entre el artefacto y el control, por lo que no se puede afirmar igualdad de calidad.
- Los 600 tok/s corresponden a una carga de 2048 tokens; la capacidad de contexto de 1.048.576 tokens no implica ese rendimiento en contextos largos. La reutilizacion experimental de seleccion en contexto largo esta desactivada.
- La configuracion medida usa concurrencia 1, lo que limita el throughput agregado en escenarios de muchos usuarios simultaneos.
- Dependencia fuerte del runtime: requiere una build de NInfer con soporte Qwen4; el binario 0.3.1 no funciona. No hay integracion con vLLM, llama.cpp, Ollama ni TGI.
- Requiere cuatro GPUs Volta con NVLink; no es desplegable en hardware consumer ni en arquitecturas posteriores segun la informacion disponible.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el artefacto se creo y actualizo el mismo dia: no hay validacion independiente por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el caracter experimental del runtime y de la conversion traslada al operador la responsabilidad de validar la calidad en su dominio.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/tuxjhtd/Qwen4-35B-A3B-NVFP4-NInfer
- Checkpoint de origen NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime NInfer V100xN: https://github.com/tuxKOH/ninfer-v100xN
- Instrucciones Docker de NInfer: https://github.com/tuxKOH/ninfer-v100xN/blob/main/docs/docker.md
