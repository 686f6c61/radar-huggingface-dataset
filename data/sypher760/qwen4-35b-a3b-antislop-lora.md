# Sypher760/Qwen4-35B-A3B-AntiSlop-LoRA

## Resumen

Qwen4-35B-A3B-AntiSlop-LoRA es un adaptador LoRA desarrollado por Sypher760 que se aplica sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales y 3.000 millones activos. El adaptador no modifica la arquitectura del modelo base: solo actualiza las proyecciones del modulo `shared_expert` en las capas 12 a 39, dejando intactos todos los pesos de atencion. Su proposito es corregir habitos estilisticos superficiales del modelo base, fundamentalmente el uso excesivo de rayas em (em dashes), listas de vinetas con negrita inicial y relleno estereotipado, sin degradar la longitud de las respuestas ni las trazas de razonamiento.

La version 2, publicada en diciembre de 2026, corrige las regresiones de la v1 (que requeria escala 0.75 para evitar el colapso de longitud) y opera a escala 1.0 con una reduccion del 99,6% en el uso de rayas em. El adaptador pesa 26,3 MiB en formato GGUF y se distribuye tambien como safetensors PEFT. Es compatible con Basalt y llama.cpp, y preserva la aceptacion del decodificador especulativo del modelo base.

La relevancia actual del adaptador radica en que permite ajustar el estilo de salida de un modelo MoE grande sin reentrenar ni alterar sus capacidades de razonamiento, codigo o matematicas, con un coste de almacenamiento minimo y sin sacrificar throughput de decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (Qwen4-35B-A3B) |
| Parametros totales | 6.881.280 (adaptador LoRA); modelo base: 35B |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF F32 (adaptador); evaluado sobre Qwen4-35B-A3B-NVFP4 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 que cubre 84 modulos, restringidos a las proyecciones `shared_expert` de las capas 12 a 39 del modelo base Qwen4-35B-A3B. No toca los pesos de atencion, lo que preserva la velocidad de decodificacion y la aceptacion del borrador especulativo (verificado con DFlash 2 sobre Basalt 0.7.1). El entrenamiento se realizo en BF16 con DPOP anclado (lambda=5.0), enmascaramiento de perdida solo sobre tokens de respuesta y anclas SFT de capacidad. La funcion objetivo DPOP se restringe estrictamente a los tokens posteriores al razonamiento, de modo que las trazas nativas de pensamiento quedan intactas.

El dataset companion (Sypher760/Qwen4-35B-A3B-AntiSlop-v2-Pairs, Apache-2.0) contiene 606 pares DPO de entrenamiento, 72 de validacion y 353 anclas SFT de capacidad, con 0% de solapamiento verificado frente a los bancos de evaluacion congelados. La innovacion principal es la combinacion de DPOP con anclas de capacidad para suprimir habitos estilisticos sin provocar colapso de longitud ni degradar el razonamiento, algo que la v1 no lograba a escala completa.

## Capacidades

- Generacion de texto con control de estilo: supresion de rayas em (99,6% de reduccion), listas con negrita inicial y relleno estereotipado.
- Razonamiento con trazas nativas de pensamiento preservadas (etiquetas think intactas).
- Cumplimiento de formato explicito: Markdown y JSON requeridos, con respeto a peticiones de texto plano.
- Codigo y matematicas: mantiene el rendimiento del modelo base en HumanEval, MBPP, GSM8K y MATH.
- Edicion quirurgica de texto y correccion de estados rotos.
- Compatibilidad con vectores de control de rechazo (20/20 de cumplimiento real en la suite de 20 prompts).
- Decodificacion especulativa: aceptacion del borrador sin cambios (64% en escritura, 87% en core).
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Generacion de documentacion tecnica: el adaptador elimina rayas em y listas con negrita inicial no solicitadas, produciendo prosa mas limpia y con formato Markdown consistente (96,2% de cumplimiento de formato total en la evaluacion).
- Pipelines de edicion automatizada: con 97,5% de exito en ediciones quirurgicas y 100% en correccion de estados rotos, es adecuado para tareas de reescritura y saneamiento de textos en produccion.
- Asistentes conversacionales con formato estricto: el 97,5% de cumplimiento en Markdown/JSON requerido lo hace apto para integraciones que dependen de salida estructurada.
- Razonamiento matematico asistido: mantiene GSM8K en 99,0% y MATH L4-5 en 88,6% (clean), por lo que sirve para tutoria y resolucion de problemas sin perder calidad frente al base.
- Generacion de codigo en produccion: HumanEval + MBPP clean en 88,4%, con la salvedad de la ligera caida en MBPP raw; util para autocompletado y generacion de funciones con revision posterior.
- Control de tono en atencion al cliente: los vectores de control de rechazo compatibles permiten modular respuestas sin romper el estilo saneado del adaptador.
- Despliegue en llama.cpp o Basalt: al ser un GGUF de 26,3 MiB, se puede aplicar sobre el modelo base cuantizado sin recompilar ni reentrenar, con throughput de decodificacion de 108,8 t/s en escritura y 130,0 t/s en core.

## Benchmarks y rendimiento

Comparativa pareada frente a Qwen4-35B-A3B-NVFP4 stock sobre Basalt 0.7.1, 1.306 items retenidos:

| Benchmark | N | Stock | AntiSlop v2 (:1.0) | Delta |
|---|---:|---:|---:|---:|
| Rayas em | 160 | 979 (8,3/1k) | 2 (0,0/1k) | -99,6% |
| Voz y slop limpio | 160 | 1,2% | 43,8% | +42,5 pp |
| Formato total | 105 | 54,3% | 96,2% | +41,9 pp |
| Formato requerido (Markdown/JSON) | 40 | 87,5% | 97,5% | +10,0 pp |
| Formato opcional / no deseado / multi-turno | 25/25/15 | 0 / 28 / 100% | 100 / 88 / 100% | +100 / +60 / 0 pp |
| Longitud media de prosa | 160 | 787,9 w | 789,0 w | +0,1% |
| GSM8K | 200 | 98,5% | 99,0% | +0,5 pp |
| MATH L4-5 (raw / clean) | 200 / 184 | 84,5% / 86,4% | 85,0% / 88,6% | +0,5 / +2,2 pp |
| Ediciones quirurgicas / correccion de estado roto | 40 / 30 | 97,5% / 100% | 97,5% / 100% | 0,0 pp |
| Parada en estado done | 50 | 58,0% | 78,0% | +20,0 pp |
| Codigo (HumanEval + MBPP, raw / clean) | 421 / 395 | 88,4% / 90,9% | 85,0% / 88,4% | -3,3 / -2,5 pp (Holm p=0,47/0,96) |
| Decodificacion Basalt 0.7.1 por slot (escritura / core) | 285 / 1021 | 91,4 / 128,4 t/s | 108,8 / 130,0 t/s | +17,4 / +1,6 t/s |
| Aceptacion de borrador DFlash 2 (escritura / core) | 285 / 1021 | 64% / 87% | 64% / 87% | 0,0 pp |

Nota sobre codigo: en MBPP-257 raw, la precision paso de 82,9% a 78,6% (-4,3 pp); el analisis de fallos atribuye parte de la diferencia a bloques `if __name__ == "__main__":` con autoaserción incorrecta. Eliminando simetricamente esos bloques en ambos brazos, el resultado es 89,1% para stock y 87,9% para v2 (-1,2 pp, 3 items).

## Requisitos de hardware

- El adaptador en si ocupa 26,3 MiB (GGUF) o el equivalente en safetensors PEFT; el coste de VRAM dominante es el del modelo base Qwen4-35B-A3B.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; depende de la cuantizacion del modelo base (evaluado sobre NVFP4).
- Despliegue: Basalt 0.7.1+ (configuracion `"lora": "...:1.0"`) y llama.cpp (`--lora` con `--lora-scaled ...:1.0`).
- Throughput medido en Basalt 0.7.1: 108,8 t/s en escritura y 130,0 t/s en core por slot; aceptacion de decodificacion especulativa DFlash 2 sin cambios respecto al base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AntiSlop-LoRA v2 | 6,88M (adaptador) / 35B base | no disponible | LoRA DPOP de estilo | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (stock) | 35B (3B activos) | no disponible | Modelo base MoE | no disponible | Hugging Face |
| AntiSlop v1 (tag v1) | 6,88M (adaptador) | no disponible | LoRA DPOP, escala 0.75 | apache-2.0 | Hugging Face (tag) |

No se dispone de datos de benchmarks de terceros ni de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sigue usando encabezados `##` en muchas explicaciones generales no solicitadas.
- Conserva tendencias de cadencia menores heredadas del modelo editor DPO.
- La ficcion creativa de formato largo queda mas cerca de los tropos del modelo base.
- Ligera caida en codigo: -3,3 pp raw y -2,5 pp clean en HumanEval + MBPP (no significativa segun Holm, p=0,47/0,96), con -4,3 pp en MBPP-257 raw por bloques `__main__` con autoaserción incorrecta.
- Solo soporta ingles segun la model card.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; heredado del modelo base.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- Para suprimir encabezados no solicitados de forma mas agresiva, la v1 a escala 0.75 es la alternativa, a costa de regresiones de longitud y razonamiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Sypher760/Qwen4-35B-A3B-AntiSlop-LoRA
- Dataset companion: https://huggingface.co/datasets/Sypher760/Qwen4-35B-A3B-AntiSlop-v2-Pairs
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
