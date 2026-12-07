# staccs/inkling-2-mini-q8-qwork-v2

## Resumen

Inkling-2-Mini Q8_0 QWork v2 es una distribución cuantizada en Q8_0 del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario staccs. Se trata de un paquete autocontenido que combina pesos GGUF de 8 bits con un grafo ONNX que embebe circuitos de verificación de proof-of-work denominados QWork, además de un formato de warrant Lean 4 (Leanify/1). El modelo base conserva sus pesos sin modificar en lo que respecta a los bits de cuantización base, según declara el autor.

El interés de esta ficha no reside tanto en el modelo lingüístico subyacente como en el envoltorio técnico: un mecanismo opcional, desactivado por defecto, que permite ejecutar circuitos deterministas de 24 capas (INT16/INT32, gated-MLP) dentro del propio grafo ONNX, activables únicamente mediante una concesión en el mensaje de sistema. El paquete está pensado para su uso con ONNX Runtime GenAI, Foundry Local, llama.cpp y un ejecutor propio llamado Qwencoin.

Con aproximadamente 26.070 millones de parámetros totales y un repositorio de 33,9 GB, el artefacto está claramente orientado a entornos con 36-48 GB de memoria unificada o VRAM, no a GPU de consumo de gama media. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Inkling-2-Mini); envoltorio ONNX con grafo QWork embebido |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 4096 tokens (según tabla de requisitos del autor); 65536 en el ejemplo de llama-server |
| Tipos de cuantizacion | Q8_0 (este paquete); el autor publica también IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Inkling-2-Mini-Q8_0.gguf) + ONNX (actual-merged.onnx) + qwork.bin |

## Arquitectura y entrenamiento

El modelo base es un transformer del que la información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Lo que sí documenta el autor de esta derivada es la capa añadida: un circuito QWork de 24 capas con MLP con compuertas en INT16/INT32, precedido de un hash SHA-256 y un generador xoshiro256**, y seguido de otro SHA-256. Este circuito se ejecuta en CPU, de forma bit-exacta entre Metal y Radeon, y emite un recibo canónico de 91 tokens mediante logits one-hot en el rango [-inf, 0.0], lo que garantiza determinismo incluso con muestreo activo.

El estado de control del circuito reside exclusivamente en posiciones no atendidas de la caché (`present.0.key[0, 0, 0, 128:544]`), de modo que la atención del decodificador (posiciones 0:128) y la cola de convolución corta nunca lo leen. La activación requiere una concesión en el mensaje de sistema con el formato `QWORK_GRANT:cap=<0..4>:nonce=<h0>:...:<h7>;`, se limita monotónicamente a un máximo de 4 y se reinicia en cada turno nuevo. El autor indica además que el artefacto reescribe 1.122 operaciones de slice de dequantización a Gather nativo de WebGPU para evitar round-trips GPU-CPU.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Inkling-2-Mini.
- Ejecución opcional de circuitos de proof-of-work deterministas dentro del grafo ONNX, activables por concesión de sistema.
- Emisión de recibos canónicos verificables (`[QWORK_RECEIPT v=1 ...]`) con logits one-hot deterministas.
- Parada a mitad de turno mediante `[QWORK_STOP]` y reinicio automático del estado en cada turno nuevo.
- Compatibilidad con endpoints estilo OpenAI `/v1` a través del ejecutor Qwencoin.
- Soporte de plantillas Jinja en llama.cpp (`--jinja`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Vision, audio, tool calling y agentes: no disponibles en la información proporcionada.

## Casos de uso

- Verificación determinista en pipelines de auditoría: el circuito QWork permite generar recibos reproducibles bit a bit entre Metal y Radeon, útil para registrar la ejecución de un paso concreto en un sistema de trazabilidad.
- Despliegue local con Foundry Local: el paquete está empaquetado para el SDK de Foundry Local y ONNX Runtime GenAI, lo que facilita integrarlo en aplicaciones de escritorio Windows con aceleración WebGPU.
- Servicio conversacional con llama.cpp: el ejemplo `llama-server -hf ... --jinja -fa on -c 65536` permite levantar una API compatible con OpenAI para prototipos de chat.
- Pruebas de resistencia a inyección de prompt: el diseño de concesión solo en mensaje de sistema y el guardia contra concesiones obsoletas permiten evaluar cómo se comporta el modelo ante intentos de reactivar el circuito desde mensajes de usuario o herramienta.
- Investigación sobre cómputo verificable en modelos: el formato QWork/1 y Leanify/1 sirve como banco de pruebas para estudiar la integración de circuitos deterministas en grafos de inferencia.
- Evaluación de rendimiento WebGPU: los datos medidos por el autor (TTFT, tokens/s, número de memcpys) permiten comparar configuraciones de aceleración en iGPU AMD Radeon 8060S.
- Reproducción de cuantizaciones: al publicarse también IQ4_NL, sirve para comparar calidad y requisitos de memoria entre Q8_0 e IQ4_NL en el mismo modelo base.

## Benchmarks y rendimiento

El autor publica métricas de rendimiento de inferencia (no de calidad) medidas en AMD Radeon 8060S con WebGPU EP 0.6.0:

| Metrica | Antes | Despues |
|---|---|---|
| Prefill de 25 tokens (ORT directo) | 76,13 s | 35,79 s |
| TTFT de prefill de 78 tokens (Foundry Local) | 226,18 s | 92,7-95,0 s |
| Decodificacion (Radeon 8060S iGPU) | 5,48 s/token | ~3,13 s/token |
| MemcpyToHost total | 34,85 s / 27.647 copias | 2,11 s / 1.812 copias |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima para Q8_0: 36-48 GB según el autor; no cabe en sistemas de 24 GB.
- Tamaño del archivo de pesos Q8_0: 27,82 GB (Inkling-2-Mini-Q8_0.gguf) más qwork.bin de 0,53 GB; el repositorio completo ocupa 33,9 GB.
- Alternativa IQ4_NL: 17,63 GB de pesos, mínimo 24 GB (ajustado a contexto 512-2048; 32 GB recomendable a 4096).
- GPU recomendadas: no disponibles de forma explícita; el autor mide en iGPU AMD Radeon 8060S. Para 36-48 GB se requieren GPU de datacenter o configuraciones multi-GPU.
- Cabe en GPU de consumo: no en configuraciones de 24 GB o menos con Q8_0; IQ4_NL podría ajustarse en 24 GB con contexto reducido.
- Opciones de despliegue: ONNX Runtime GenAI, Foundry Local, llama.cpp (`llama-server`), ejecutor Qwencoin (`uvx qwencoin run`).
- Latencia medida: ~3,13 s/token en decodificación sobre Radeon 8060S con WebGPU; TTFT de 92,7-95,0 s para 78 tokens de prefill en Foundry Local.
- Throughput: no disponible de forma agregada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| staccs/inkling-2-mini-q8-qwork-v2 | 26,07 B | 4096 (hasta 65536 en llama-server) | Q8_0, IQ4_NL | Apache-2.0 | Envoltorio ONNX con circuitos QWork |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | original | Apache-2.0 | Modelo base sin envoltorio |
| Otros modelos de ~26 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento de calidad con alternativas de la misma categoría.

## Limitaciones y advertencias

- El circuito QWork es una capa añadida por un tercero (staccs), no forma parte del modelo base; su uso en producción requiere revisar el código del ejecutor Qwencoin y el grafo ONNX.
- La activación del circuito consume presupuesto de contexto (se requieren al menos 123 tokens de margen) y cómputo en CPU, lo que degrada la latencia.
- El requisito de memoria de 36-48 GB excluye la mayoría de GPU de consumo; el despliegue en 24 GB solo es viable con IQ4_NL y contexto reducido.
- No se documentan idiomas soportados ni evaluación de sesgos o alucinación del modelo base en la información proporcionada.
- El autor advierte de que las concesiones en mensajes de usuario o herramienta se ignoran, pero conviene auditar el comportamiento ante prompts adversariales.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la procedencia y los términos del modelo base thinkingmachines/Inkling-2-Mini.
- Los benchmarks publicados son de rendimiento de inferencia en un hardware concreto (Radeon 8060S); no son extrapolables a otras GPU sin medición propia.
- El repositorio tiene 0 likes y 1.752 descargas en el momento de la consulta, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/inkling-2-mini-q8-qwork-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Chat en navegador: https://aichat.fyi/?model=staccs/inkling-2-mini-q8-qwork-v2
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/inkling-2-mini-q8-qwork-v2
- Script de arranque: https://aichat.fyi/run.sh
