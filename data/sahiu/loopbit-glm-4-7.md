# Sahiu/LoopBit-GLM-4.7

## Resumen

LoopBit-GLM-4.7 (tambien referenciado en la model card como LoopBit-GLM-4.7-40E) es un checkpoint de investigacion publicado por Sahiu que aplica cuantizacion ternaria nativa de 1,58 bits con quantisation-aware training (QAT) sobre el modelo base zai-org/GLM-4.7-Flash. El trabajo combina tres tecnicas: poda de expertos de 64 a 40 en 46 capas MoE (reteniendo el 85,3 % de la masa de enrutado), cuantizacion ternaria per-row de los pesos de experto con BitLinear y STE sobre valores {-1, 0, +1}, y destilacion KL dispersa top-32 de logits desde el profesor BF16 completo.

El artefacto empaqueta 17.364.418.560 pesos ternarios a 5 trits por byte en un fichero .lbit de 3,252 GiB, con una huella total estimada de unos 4,3 GiB incluyendo atencion MLA, expertos compartidos, capa densa inicial y embeddings/cabeza LM. El objetivo es demostrar que la destilacion ternaria nativa funciona sobre GLM-4.7-Flash y cabe en 8 GB de RAM.

El estado es honestamente preliminar: solo 38 pasos de optimizador (unos 13 minutos en 1x MI300X) reducen la perplejidad en WikiText-2 de 559,41 (redondeo ternario ingenuo) a 121,07 (4,6x mejor), pero la evaluacion de 16 tareas da 0/16. Es un artefacto de investigacion reproducible, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA; pesos de experto ternarios BitLinear (1,58 bits) |
| Parametros totales | no disponible (17.364.418.560 pesos de experto empaquetados; nucleo no-experto ~1,05 GiB) |
| Parametros activos | no disponible (40/64 expertos enrutados por top-k, 46 capas MoE) |
| Longitud de contexto | no disponible (evaluado con seq_len=384 en WikiText-2) |
| Tipos de cuantizacion | Ternaria nativa 1,58 bits (trits {-1, 0, +1}, 5 trits/byte, 1.600 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | .lbit (empaquetado propietario, magic LBG4) + peso BF16 del modelo base |

## Arquitectura y entrenamiento

El modelo parte de GLM-4.7-Flash, un transformer MoE con 64 expertos en 46 capas y atencion MLA. Sobre esa base se aplica una poda estructurada que retiene los 40 expertos enrutados mas relevantes de cada capa (85,3 % de la masa de enrutado), manteniendo intactos la atencion MLA, los expertos compartidos, la capa densa blk.0 y los embeddings/cabeza LM como pesos BF16. Los pesos de los expertos se reemplazan por capas BitLinear ternarias per-row con valores {-1, 0, +1} mediante estimador de gradiente directo (STE).

El entrenamiento es QAT con destilacion de logits: objetivo de entropia cruzada combinado con destilacion KL dispersa top-32 desde el profesor BF16 completo de 64 expertos. Se optimiza con Lion durante 38 pasos en 1x MI300X. La distribucion final de pesos ternarios es 34,5 % en -1, 31,0 % en 0 y 34,5 % en +1. No se reportan datos de RLHF/DPO ni detalles del dataset de destilacion.

## Capacidades

- En principio hereda las capacidades de GLM-4.7-Flash de generacion de texto, razonamiento, codigo, matematicas y tool calling, aunque en el estado actual no se manifiestan de forma util.
- Soporte de tool calling / function calling: teorico sobre la arquitectura base, pero la evaluacion da 0/4 en la categoria tool_calling.
- Agentes y razonamiento multi-paso: no operativo en este checkpoint (reasoning 0/4).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: representacion ternaria nativa comprimida a 1,600 bits/peso, pensada para despliegue en CPU y memoria reducida.

## Casos de uso

- Reproduccion de investigacion en cuantizacion ternaria: el script qat_glm47_40e.py y los resultados verificados permiten repetir el experimento de poda y QAT sobre GLM-4.7-Flash para estudiar convergencia ternaria.
- Estudio de destilacion KL dispersa top-32: base para investigar como se transfiere conocimiento de un profesor MoE BF16 a un estudiante ternario podado.
- Evaluacion del limite de presupuestos de QAT: los 38 pasos publicados sirven de linea base para medir cuanto rendimiento se gana con miles de pasos.
- Benchmark de perplejidad en WikiText-2: referencia de recuperacion de PPL (559,41 a 121,07) para comparar tecnicas de cuantizacion.
- Prototipado de formatos empaquetados .lbit: el parser LBG4 sirve para desarrollar herramientas de carga de tensores ternarios a 5 trits/byte.
- Comparacion con builds CPU listas para uso: el propio autor recomienda usar Sahiu/GLM-4.7-Flash-CPU-GGUF (13/16 en 5,77 GiB) como alternativa funcional en 8 GB de RAM.

## Benchmarks y rendimiento

| Etapa | PPL WikiText-2 | Notas |
|---|---:|---|
| Profesor BF16 64E completo | 14,34 | Loss 2,6632; 32 chunks, seq_len=384 |
| 40E BF16 podado (pre-ternario) | 17,51 | 85,3 % masa de enrutado |
| 40E ternario 1,58 bits (pre-QAT) | 559,41 | Colapso por redondeo ternario ingenuo |
| 40E ternario 1,58 bits (epoch 1, 19 pasos) | 140,49 | 4,0x mejor |
| 40E ternario 1,58 bits (epoch 2, 38 pasos) | 121,07 | 4,6x mejor; ce 6,03 a 2,69 y kl 3,62 a 2,02 |

Puntuacion en bateria de 16 tareas deterministas tras 38 pasos: 0/16 (reasoning 0/4, coding 0/4, tool_calling 0/4, instruction 0/4). No hay datos de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM para inferencia: huella total estimada de ~4,3 GiB (3,252 GiB de expertos ternarios + ~1,05 GiB de nucleo BF16), apta para equipos con 8 GB de RAM.
- GPU recomendadas: el QAT se ejecuto en 1x AMD MI300X; no se han publicado requisitos de inferencia por GPU concreta.
- Cabe en GPU de consumo: si, dado el tamano de ~4,3 GiB cabria en tarjetas de 8 GB o mas, aunque no hay validacion publicada.
- Opciones de despliegue: no disponible (formato .lbit propietario; no hay integraciones con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Limitaciones y advertencias

- Estado 0/16 en la evaluacion de 16 tareas: no es util para uso productivo tal como se publica.
- Convergencia incompleta: el autor indica que alcanzar ~15-20 PPL requiere miles de pasos QAT (dias o multiples GPU), no 38.
- Formato propietario .lbit sin soporte en runtimes estandar de inferencia.
- Capacidades multilingues no documentadas; no se puede asumir cobertura de idiomas.
- Riesgo de alucinacion: no evaluado en detalle debido al estado de entrenamiento.
- Licencia MIT, sin restricciones de uso comercial sobre este artefacto; el modelo base GLM-4.7-Flash y sus pesos tienen sus propias condiciones que conviene revisar.
- Artefacto de investigacion: no hay garantia de soporte ni mantenimiento, y la model card recomienda expresamente otro build para uso real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sahiu/LoopBit-GLM-4.7
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Alternativa CPU lista para uso: https://huggingface.co/Sahiu/GLM-4.7-Flash-CPU-GGUF
