# nxtlvltech/DBlaze-FT-Qwen4-35B-A3B

## Resumen

DBlaze-FT-Qwen4-35B-A3B es un modelo borrador (draft model) para decodificacion especulativa, publicado por nxtlvltech y disenado para acelerar la inferencia de ThinkingCap-Qwen4-35B-A3B. No es un modelo generativo autonomo: su funcion es predecir los siguientes tokens que escribira el modelo grande, de modo que este solo tenga que verificarlos. El resultado es una respuesta mas rapida sin alterar ni un byte el contenido final, ya que el modelo principal valida cada token propuesto.

Tecnicamente es un fine-tune de RadixArk/Qwen4-35B-A3B-Dflash2, un drafter DFlash 2 de 5 capas y aproximadamente 395 millones de parametros (395.158.784 segun los safetensors), distribuido en un unico fichero BF16 safetensors de 0,8 GB. Mantiene la misma arquitectura, el mismo layout de ficheros y el mismo config.json que el drafter original, por lo que es un reemplazo directo en cualquier motor que ya ejecute el drafter DFlash2 de Qwen4.

La relevancia de este modelo es practica: en las pruebas del autor sobre tarjetas Intel Arc Pro B70 con B-Line (fork de Xenithium), mejora el throughput entre un 14 % y un 17 % en conversaciones de agentes con tool calling, y alrededor de un 6 % en respuestas cortas sin modo thinking, mientras que en chat, codigo y matematicas con thinking activo el rendimiento se mantiene plano. Esta especializado en el estilo de salida de los modelos Qwen4, de ahi que gane donde el drafter original era mas debil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash 2 (draft model para decodificacion especulativa, 5 capas) |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo servido, ThinkingCap-Qwen4-35B-A3B, opera con 1M tokens en B-Line) |
| Tipos de cuantizacion | BF16 en origen; matrices del drafter redondeadas a 4-bit al cargar en B-Line (por defecto) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (un unico fichero BF16) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash 2 de 5 capas que hereda exactamente la arquitectura y el layout de RadixArk/Qwen4-35B-A3B-Dflash2. Se ha reentrenado (fine-tune) sobre respuestas escritas por modelos Qwen4, con el objetivo de que sus predicciones se alineen mejor con lo que ThinkingCap-Qwen4-35B-A3B tiende a escribir a continuacion. Los datasets citados en la model card son nvidia/Nemotron-Agentic-v1 y nvidia/Nemotron-Post-Training-Dataset-v2. No se especifican el numero de tokens de entrenamiento ni detalles del proceso de RLHF/DPO.

La innovacion clave no esta en el drafter en si, sino en su integracion: funciona con decodificacion especulativa con tree drafting y requiere una entrada de caracteristicas concreta (feature tap) que B-Line activa con `--drafter-feat-tap 1`. En otros motores carga tal cual en formato RadixArk, pero para reproducir la aceleracion medida necesita esa misma senal de entrada. El autor subraya que un drafter nunca cambia la salida del modelo grande: los 112 conjuntos de respuestas greedy y con semilla fija fueron identicos byte a byte a los de RadixArk.

## Capacidades

- Prediccion de tokens para decodificacion especulativa: propone secuencias que el modelo principal verifica y filtra.
- Aceleracion de inferencia en conversaciones de agentes con herramientas (tool calling): +14,7 % a +17,0 % de throughput.
- Mejora en respuestas cortas sin thinking en modo greedy: +6,1 %.
- Aceleracion moderada en prompts mixtos con thinking: +3,9 %.
- Rendimiento neutro en chat, codigo, matematicas y prosa con thinking activo, y en el bench de Xenithium a temperatura 1.0.
- Compatibilidad con motores que ejecutan el drafter DFlash2 de Qwen4 (por ejemplo, el build de SGLang de RadixArk) en GPUs NVIDIA, AMD e Intel.
- No es un modelo de generacion autonoma: no se usa para texto, razonamiento, codigo ni vision por si mismo.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: en conversaciones de agente de servicio al cliente, el drafter logra +14,2 % de tokens por segundo (310 a 354 tok/s), lo que reduce la latencia percibida en dialogos multi-turno con contexto largo.
- Agentes con tool calling en produccion: las conversaciones con herramientas suben de 335 a 392 tok/s (+17,0 %), el escenario donde el drafter aporta mas valor porque el modelo grande encadena llamadas y verificaciones.
- Despliegue de ThinkingCap-Qwen4-35B-A3B en Intel Arc Pro B70: el modelo esta medido en 1 y 2 tarjetas B70 con B-Line, por lo que es la opcion natural para entornos con hardware Intel Arc.
- Sustitucion directa en pipelines existentes: al mantener el mismo formato y config que RadixArk, se puede cambiar la carpeta del drafter sin tocar el resto del stack de inferencia.
- Respuestas cortas interactivas (chat sin thinking): con +6,1 % en modo greedy, mejora la fluidez en asistentes de respuesta rapida.
- Evaluacion y benchmarking de decodificacion especulativa: sirve como referencia para comparar ganancias de un drafter especializado frente al generico en distintos motores y GPUs.
- Servicio multi-usuario: aunque el bench con 1/4/16 usuarios se mantiene plano (-0,2 %), el modelo es compatible con despliegues multipeticion de B-Line con 16 slots.

## Benchmarks y rendimiento

Resultados medidos por el autor el 12 de diciembre de 2026 en dos Intel Arc Pro B70 (tensor parallel 2) con B-Line rc8, frente al drafter de RadixArk:

| Escenario | RadixArk (tok/s) | Este modelo (tok/s) | Cambio | Tokens por paso |
|---|---:|---:|---:|---|
| Agentes con herramientas (48, thinking on) | 314,5 | 360,7 | +14,7 % | 2,64 -> 3,35 |
| — tool calling | 335 | 392 | +17,0 % | 2,79 -> 3,61 |
| — atencion al cliente | 310 | 354 | +14,2 % | 2,60 -> 3,29 |
| Respuestas cortas, thinking off, greedy (20) | 576,6 | 611,9 | +6,1 % | 5,07 -> 5,38 |
| Prompts mixtos, thinking on, greedy (8) | 426,1 | 442,7 | +3,9 % | 3,67 -> 3,81 |
| Codigo y matematicas, thinking off, greedy (12) | 501,2 | 508,1 | +1,4 % | 4,40 -> 4,47 |
| Chat, codigo, matematicas y prosa, thinking on (24) | 333,2 | 332,6 | -0,2 % (plano) | 2,81 -> 2,77 |
| Xenithium bench, temp. 1.0, thinking on | 180,6 | 180,3 | -0,2 % (plano) | 2,57 -> 2,54 |
| Xenithium bench, thinking off | 426,2 | 429,9 | +0,9 % (plano) | 3,55 -> 3,57 |

Re-medicion en B-Line rc9 (12 de diciembre de 2026, commit a7e4885), con dos B70 y una B70:

| rc9, tok/s | 2 tarjetas: RadixArk | 2 tarjetas: este modelo | 1 tarjeta: RadixArk | 1 tarjeta: este modelo |
|---|---:|---:|---:|---:|
| 1 usuario, codigo + matematicas, mediana | 559 | 568 (+1,5 %) | no disponible | no disponible |

El autor advierte que las diferencias por debajo del 2 % son ruido (las dos ejecuciones de RadixArk difirieron hasta un 2 % en tok/s y un 8 % en tokens por paso en los conjuntos muestreados).

## Requisitos de hardware

- VRAM estimada: el fichero pesa 0,8 GB en BF16; con matrices redondeadas a 4-bit al cargar en B-Line el consumo es aun menor. El grueso de VRAM lo ocupa el modelo servido (ThinkingCap-Qwen4-35B-A3B), no el drafter.
- GPUs medidas: Intel Arc Pro B70, en configuraciones de 1 y 2 tarjetas (tensor parallel 2).
- GPUs compatibles: cualquier GPU NVIDIA, AMD o Intel capaz de ejecutar el drafter DFlash2 de Qwen4 en un motor soportado.
- Cabe en GPU consumer: el drafter en si es ligero (395M parametros, 0,8 GB), pero requiere el modelo grande en memoria; no se han publicado mediciones en GPUs consumer.
- Motores de despliegue: B-Line (fork de Xenithium de nxtlvltech) con `--drafter-feat-tap 1`, tree drafting y matrices a 4-bit; tambien el build de SGLang de RadixArk y cualquier motor que ejecute el drafter DFlash2 de Qwen4.
- Latencia y throughput: 360,7 tok/s en agentes con herramientas y 611,9 tok/s en respuestas cortas greedy sobre 2 B70 con B-Line rc8; 568 tok/s en codigo y matematicas con rc9.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Rendimiento relativo |
|---|---:|---|---|---|
| DBlaze-FT-Qwen4-35B-A3B (este) | 395M | Drafter DFlash 2 fine-tuneado | apache-2.0 | +14,7 % en agentes, +6,1 % en respuestas cortas, plano en chat/codigo/matematicas con thinking |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 395M | Drafter DFlash 2 original | no disponible | Referencia base; mas debil en agentes y respuestas cortas |
| ThinkingCap-Qwen4-35B-A3B | no disponible | Modelo generativo servido (no es drafter) | no disponible | Modelo principal que este drafter acelera; no es comparable en la misma categoria |

No se dispone de datos de otros drafters alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce respuestas por si mismo ni debe usarse como modelo principal.
- Las ganancias dependen del escenario: en chat, codigo, matematicas y prosa con thinking activo el rendimiento es plano o ligeramente inferior (-0,2 %), y en el bench multi-usuario de Xenithium tambien es plano.
- Para reproducir la aceleracion medida se necesita la entrada de caracteristicas (`--drafter-feat-tap 1`) que B-Line activa; en otros motores carga en formato RadixArk pero sin la mejora completa.
- Las mediciones se han realizado exclusivamente en Intel Arc Pro B70 con B-Line; no hay datos publicados para NVIDIA, AMD ni GPUs consumer.
- El autor reconoce que diferencias por debajo del 2 % son ruido estadistico, por lo que las mejoras en escenarios planos no deben interpretarse como ganancias reales.
- config.json conserva `"quantization_config": null`, lo que provoca un aviso de parseo inofensivo en Hugging Face.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o cobertura idiomatica del drafter; al no generar contenido final, estos riesgos recaen sobre el modelo principal.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del modelo servido.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/DBlaze-FT-Qwen4-35B-A3B
- Modelo base (drafter original): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo servido: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- B-Line (fork de Xenithium): https://github.com/nxtlvlyt/b-line
- Xenithium (proyecto original): https://github.com/Niluthon/Xenithium
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Agentic-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
