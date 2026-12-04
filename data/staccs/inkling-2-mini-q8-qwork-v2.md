# staccs/inkling-2-mini-q8-qwork-v2

## Resumen

inkling-2-mini-q8-qwork-v2 es una cuantización y empaquetado derivado de thinkingmachines/Inkling-2-Mini, publicado por el usuario staccs bajo licencia Apache-2.0. Se distribuye como un bundle ONNX autocontenido para onnxruntime-genai y Foundry Local, con pesos en Q8_0 (27,82 GB) y un circuito de verificación proof-of-work embebido en el grafo del modelo. El modelo base cuenta con 26.070.385.152 parámetros (aproximadamente 26,07 mil millones) según los safetensors del repositorio.

El interés de esta ficha es doble. Por un lado, documenta una ruta de despliegue local de un modelo de 26B en formato ONNX con cuantización Q8_0, útil para entornos sin acceso a la nube. Por otro, expone un caso llamativo de modificación de pesos: el autor inserta un circuito determinista de verificación criptográfica (etiquetado como QWork/1) dentro del grafo ONNX, desactivado por defecto y activable mediante una concesión explícita en el prompt de sistema.

La información disponible sobre el modelo base (arquitectura, datos de entrenamiento, benchmarks) es muy limitada: la model card del derivado se centra casi por completo en el mecanismo QWork y no detalla las características del LLM subyacente. Por tanto, muchos campos de esta ficha se marcan como no disponibles, y se recomienda consultar la ficha del modelo base para datos de arquitectura y entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, sin detalle en la informacion proporcionada) |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (según la tabla de requisitos de hardware del bundle) |
| Tipos de cuantizacion | Q8_0 (este bundle); el autor publica tambien una variante IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (actual-merged.onnx) para onnxruntime-genai; tambien GGUF (Inkling-2-Mini-Q8_0.gguf) y qwork.bin |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Inkling-2-Mini (tipo de transformer, atencion, datos de entrenamiento, uso de RLHF/DPO o composicion del dataset) en la informacion proporcionada. El repositorio derivado solo indica que se trata de una cuantizacion Q8_0 del modelo base y que los pesos se empaquetan en un grafo ONNX para onnxruntime-genai.

La innovacion tecnica documentada en este bundle no afecta al LLM en si, sino al grafo que lo envuelve. Se embebe un circuito determinista de proof-of-work (QWork/1) compuesto por una cadena SHA-256, un generador xoshiro256**, una MLP con compuertas de 24 capas en INT16/INT32 y un SHA-256 final. El circuito se activa solo mediante una concesion en el prompt de sistema con el formato `QWORK_GRANT:cap=<0..4>:nonce=<h0>...<h7>;`, se limita a un maximo de 4 nodos, puede detenerse a mitad de turno con `[QWORK_STOP]` y se reinicia en cada nuevo turno. El autor afirma que el estado del circuito vive en posiciones no atendidas de la cache de claves (`present.0.key[0, 0, 0, 128:544]`) para no corromper la atencion del decodificador. Estas afirmaciones proceden de la model card y no han sido verificadas de forma independiente.

## Capacidades

- Generacion de texto conversacional: el pipeline del repositorio se declara como conversacional y el modelo base esta pensado para dialogos multi-turno.
- Contexto de 4096 tokens, suficiente para conversaciones de varios turnos y documentos cortos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales del derivado: circuito de verificacion proof-of-work opt-in y desactivado por defecto, con emision de un recibo determinista de 91 tokens (`[QWORK_RECEIPT v=1 u=<unit> n=<8-hex> d=<64-hex>]`) generado mediante logits one-hot, determinista incluso con `do_sample=true` y temperatura 0,7.
- Integracion con Foundry Local y onnxruntime-genai, con compatibilidad declarada con endpoints.

## Casos de uso

- Despliegue local de un LLM de 26B sin conexion: el bundle ONNX permite ejecutar el modelo en una maquina con 36-48 GB de RAM o VRAM unificada, sin dependencia de servicios en la nube. Adecuado para entornos con requisitos de soberania del dato.
- Prototipado de verificacion determinista en local: un equipo puede activar el circuito QWork con una concesion de sistema y comprobar que el recibo emitido es reproducible bit a bit, util para estudiar tecnicas de verificacion embebida en pesos.
- Investigacion sobre modificacion de grafos ONNX: sirve como ejemplo practico de insercion de subgrafos con estado en un modelo ONNX Runtime GenAI y de gestion de la cache de atencion.
- Evaluacion de cuantizacion Q8_0 frente a IQ4_NL: el autor publica ambas variantes, lo que permite comparar calidad y requisitos de memoria en el mismo hardware.
- Asistente conversacional de ambito acotado: con 4096 tokens de contexto, encaja en tareas de atencion al cliente o asistencia interna con historiales cortos, siempre que se valide la calidad del modelo base.
- Docencia y formacion: el bundle es util para explicar el ciclo prefill/decode, el manejo de la cache KV y la diferencia entre pesos cuantizados y grafos de ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni metricas equivalentes, ni para el modelo base ni para el derivado. Tampoco se aportan datos de latencia o throughput.

## Requisitos de hardware

- Memoria minima recomendada para Q8_0: 36-48 GB de RAM o VRAM unificada; el autor indica explicitamente que no cabe en sistemas de 24 GB.
- Variante IQ4_NL alternativa: 17,63 GB de pesos mas 0,53 GB de qwork.bin; minimo 24 GB (ajustado a 512-2048 tokens de contexto) y 32 GB recomendados para 4096 tokens.
- GPU recomendadas: no disponibles en la informacion proporcionada; por volumen de memoria, encajan GPU de 48 GB o mas (A6000, L40S, A100 80 GB, H100) y sistemas Apple con memoria unificada de 48 GB o superior.
- GPU de consumo: una RTX 4090 de 24 GB no puede alojar la variante Q8_0; si la variante IQ4_NL, aunque con margen escaso.
- Opciones de despliegue: onnxruntime-genai y Foundry Local como rutas principales; el autor menciona tambien llama.cpp y GGUF para la variante cuantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| inkling-2-mini-q8-qwork-v2 | 26,07 B | 4096 | ONNX Q8_0 + GGUF | Apache-2.0 | Derivado con circuito QWork opt-in |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | safetensors | Apache-2.0 | Modelo base sin modificar |
| Variante IQ4_NL del mismo autor | 26,07 B (aprox.) | 4096 | GGUF IQ4_NL | Apache-2.0 | Menor huella de memoria |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de calidad del modelo base; no hay evidencia publicada sobre su tasa de alucinacion.
- El circuito QWork es una modificacion no estandar de los pesos. Aunque se declara desactivado por defecto y sin actividad de red, cadena o cartera, su comportamiento debe validarse de forma independiente antes de usarlo en produccion.
- El mecanismo de concesion depende de una cadena concreta en el prompt de sistema y de guardas como el reinicio por turno y la proteccion contra concesiones obsoletas; un fallo de integracion con el host podria dejar el circuito armado de forma inesperada.
- Contexto limitado a 4096 tokens, insuficiente para documentos largos o agentes con historiales extensos.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento adecuado en castellano.
- La licencia Apache-2.0 permite uso comercial, pero el derivado anade componentes propios (qwork.bin, circuito embebido) cuya trazabilidad conviene revisar.
- El repositorio tiene 941 descargas y 0 likes en el momento de la consulta; es un artefacto de nicho sin validacion comunitaria amplia.
- El contenido de la model card incluye material promocional (Qwencoin, aichat.fyi) que no debe interpretarse como aval tecnico del modelo.

## Enlaces

- Repositorio del derivado: https://huggingface.co/staccs/inkling-2-mini-q8-qwork-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante con pila completa: https://huggingface.co/staccs/Inkling-2-Mini-QWork-Q8
- Inspector del circuito: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Dataset SFT/DPO asociado: https://huggingface.co/datasets/staccs/qwencoin-aichat-midthought-sft-dpo
- Repositorio GitHub del autor: https://github.com/staccDOTsol/qwencoin
- Coleccion Inkling x QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork-6b02fea723ae3179f1969a8b
