# staccs/inkling-2-mini-iq4nl-qwork-v2

## Resumen

Inkling-2-Mini IQ4_NL QWork v2 es una cuantización GGUF/ONNX del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario staccs. El paquete combina los pesos del modelo original (26.070.385.152 parámetros, es decir, unos 26.000 millones) con un circuito de verificación de proof-of-work embebido en los propios pesos, denominado QWork, que se ejecuta de forma local dentro de ONNX Runtime. La cuantización principal es IQ4_NL, con un fichero GGUF de 17,63 GB y un fichero auxiliar qwork.bin de 0,53 GB.

El interés de esta ficha no está en el modelo base en sí (del que la información disponible no detalla arquitectura interna, datos de entrenamiento ni benchmarks), sino en el envoltorio técnico que añade el autor: un mecanismo opt-in, desactivado por defecto, que inserta un circuito determinista de 24 capas INT16/INT32 en el grafo ONNX y emite recibos canónicos de 91 tokens sin corromper la atención del decodificador. El paquete está pensado para ejecutarse con llama.cpp, Foundry Local y ONNX Runtime GenAI, y declara compatibilidad con endpoints OpenAI /v1.

La licencia es Apache-2.0, heredada del modelo base, y el repositorio ocupa 23,7 GB. En el momento de redactar esta ficha el modelo acumula 2.892 descargas y 0 likes, con creación en noviembre de 2026 y última actualización en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Inkling-2-Mini); envoltorio ONNX con circuito QWork embebido |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (según tabla de requisitos de hardware del autor); el comando de ejemplo usa -c 65536 |
| Tipos de cuantizacion | IQ4_NL (recomendada, 17,63 GB); Q8_0 (27,82 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, ONNX (actual-merged.onnx), qwork.bin |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Inkling-2-Mini (número de capas, tipo de atención, composición del dataset o si hubo RLHF/DPO). Lo que sí detalla el autor es el envoltorio: un grafo ONNX que integra el decodificador del LLM junto con un circuito QWork de 24 capas INT16/INT32 con función de activación gated-MLP, precedido de un SHA-256 y un generador xoshiro256**. El circuito se activa únicamente mediante una concesión en el mensaje de sistema (QWORK_GRANT) y su capacidad queda limitada por un Clip a HARD_MAX_CAP = 4.

El autor declara que los pesos base no se modifican (0 bits base modificados) y que todo el estado de control del circuito vive en zonas no atendidas de la caché (present.0.key[0, 0, 0, 128:544]), de modo que la atención del decodificador no se ve afectada. También se documenta una reescritura de 1.122 operaciones Slice UINT8 a Gather nativo de WebGPU para evitar round-trips GPU-CPU en el exportador, con resultados declarados bit-idénticos. No hay información sobre el proceso de entrenamiento del modelo base ni sobre datos de preentrenamiento o ajuste.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta conversational del repositorio.
- Ejecución local con llama.cpp mediante llama-server y con Foundry Local a través de ONNX Runtime GenAI.
- Compatibilidad declarada con endpoints OpenAI /v1 (endpoints_compatible).
- Verificación de proof-of-work local opt-in mediante el circuito QWork embebido, con emisión de recibos deterministas de 91 tokens.
- Control de activación mediante concesión en mensaje de sistema, con protección frente a inyección de prompt (las concesiones en mensajes de usuario o herramienta se ignoran).
- Parada a mitad de turno mediante la etiqueta QWORK_STOP y reinicio automático del estado en cada nuevo turno.
- Soporte de cuantización IQ4_NL y Q8_0 con selección automática de RAM/VRAM mediante la herramienta qwencoin.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Despliegue local de un LLM conversacional de ~26.000 millones de parámetros en estaciones de trabajo con 24 GB o más de memoria unificada: la cuantización IQ4_NL (17,63 GB) permite ejecutar el modelo con llama-server en equipos consumer de gama alta, con contexto de 4096 tokens.
- Verificación de integridad de ejecuciones en entornos sin red: el circuito QWork permite generar recibos deterministas localmente, sin wallets ni pools, útil para auditar que una inferencia se ejecutó en el hardware esperado.
- Integración en pipelines con API compatible con OpenAI: al declarar endpoints_compatible, el paquete puede sustituir a un endpoint remoto en herramientas que ya hablan el protocolo /v1, sin cambiar el código cliente.
- Prototipado en Foundry Local: el autor documenta pruebas end-to-end con el SDK 2.5.0 y el cliente estándar, lo que facilita evaluar el modelo dentro del ecosistema Microsoft sin configuración adicional.
- Evaluación de cuantizaciones en WebGPU: el paquete incluye métricas medidas de prefill y decodificación en una iGPU AMD Radeon 8060S, útil para comparar el rendimiento de IQ4_NL frente a Q8_0 en hardware integrado.
- Investigación sobre control de estado en grafos ONNX: el diseño de estado no atendido en la caché KV y la protección frente a re-prefill completo (past_len == 0) sirven como referencia para quienes implementan controles deterministas dentro de modelos generativos.
- Experimentación con Q8_0 en servidores de 36-48 GB: para cargas que requieren mayor fidelidad numérica, la variante Q8_0 (27,82 GB) está pensada para equipos que no caben en el límite de 24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de rendimiento del envoltorio ONNX en WebGPU EP 0.6.0 sobre una AMD Radeon 8060S:

| Metrica | Antes | Despues |
|---|---|---|
| Prefill de 25 tokens (ORT directo) | 76,13 s | 35,79 s |
| TTFT de prefill de 78 tokens (Foundry Local) | 226,18 s | 92,7-95,0 s |
| Decodificacion (AMD Radeon 8060S iGPU) | 5,48 s/token | ~3,13 s/token |
| MemcpyToHost total | 34,85 s / 27.647 copias | 2,11 s / 1.812 copias |

El autor indica que los MatMul del backbone y de la cabeza de salida se ejecutan íntegramente en WebGPU (6.132/6.132 y 1.068/1.068) y que los 73 MatMul del circuito QWork permanecen en CPU para garantizar recibos bit-exactos entre Metal y Radeon.

## Requisitos de hardware

- VRAM/RAM mínima para IQ4_NL: 24 GB (ajustado a contexto 512-2048; 32 GB recomendable para contexto 4096).
- VRAM/RAM mínima para Q8_0: 36-48 GB (no cabe en sistemas de 24 GB).
- Tamaño de pesos: 17,63 GB (IQ4_NL) + 0,53 GB (qwork.bin); 27,82 GB (Q8_0) + 0,53 GB (qwork.bin).
- GPU recomendadas: no se especifican modelos concretos; el autor mide sobre una iGPU AMD Radeon 8060S y menciona ejecución bit-exacta en Metal y Radeon.
- Cabe en GPU consumer: sí, en tarjetas con 24 GB o más (por ejemplo, gamas con 24 GB de VRAM) para IQ4_NL; Q8_0 requiere 36-48 GB.
- Opciones de despliegue: llama.cpp (llama-server con -hf y -fa on), ONNX Runtime GenAI, Foundry Local SDK 2.5.0, herramienta qwencoin (uvx qwencoin run / doctor).
- Latencia y throughput medidos: ~3,13 s/token en decodificación sobre Radeon 8060S vía WebGPU; TTFT de 92,7-95,0 s para prefill de 78 tokens en Foundry Local. No hay datos de throughput en GPU dedicada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento del modelo base ni de alternativas comparables, por lo que no es posible establecer una comparación rigurosa de parámetros, contexto o benchmarks frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- La información disponible no detalla sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas del modelo base; deben evaluarse con pruebas propias antes de usarlo en producción.
- El contexto declarado en la tabla de hardware es de 4096 tokens, aunque el comando de ejemplo usa -c 65536; conviene verificar el comportamiento real a contextos largos antes de confiar en él.
- El circuito QWork es opt-in y está desactivado por defecto; su activación requiere una concesión en el mensaje de sistema y está limitada a capacidad 4. No debe interpretarse como una función del modelo base.
- El autor declara cero actividad de red, cadena o wallet, pero el paquete incorpora lógica adicional en el grafo ONNX; auditar el grafo antes de desplegarlo en entornos sensibles.
- La licencia Apache-2.0 permite uso comercial, pero al ser un derivado conviene revisar también los términos del modelo base thinkingmachines/Inkling-2-Mini.
- El repositorio tiene 0 likes y procede de un autor individual (staccs), no del equipo de thinkingmachines; la madurez y el soporte a largo plazo no están garantizados.
- Las métricas de rendimiento publicadas corresponden a una iGPU concreta (Radeon 8060S) y a WebGPU EP 0.6.0; no son extrapolables a otras GPU sin medición propia.
- No se documentan capacidades de tool calling, agentes o multimodalidad; no asumirlas en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/inkling-2-mini-iq4nl-qwork-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Demo en navegador: https://aichat.fyi/?model=staccs/inkling-2-mini-iq4nl-qwork-v2
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/inkling-2-mini-iq4nl-qwork-v2
- Script de arranque: https://aichat.fyi/run.sh
