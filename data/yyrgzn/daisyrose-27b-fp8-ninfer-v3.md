# yyrgzn/DaisyRose-27B-FP8-NInfer-v3

## Resumen

DaisyRose-27B-FP8-NInfer-v3 es un artefacto de inferencia en formato propietario NInfer v3 (fichero `.ninfer`) derivado de RadixArk/DaisyRose-27B-FP8, el primer modelo de RadixArk y una variante de razonamiento multimodal construida sobre Qwen3.8-27B mediante entrenamiento exclusivamente con aprendizaje por refuerzo, sin SFT ni destilacion. El modelo integra un tower de texto en FP8, un tower de vision en BF16 completo, MTP (multi-token prediction) y DFlash2 para decodificacion especulativa, con un total de 27.000 millones de parametros y una ventana de contexto de 256.000 tokens heredada de Qwen3.8-27B.

La relevancia de esta publicacion es de infraestructura mas que de modelado: convierte el checkpoint FP8 oficial de RadixArk a la representacion nativa de NInfer con escala por fila (un BF16 `scale` por fila de salida), preservando fidelidad numerica comprobada bit a bit contra el decodificado de bloques 128x128 del checkpoint original. El artefacto ocupa 28,20 GiB y esta pensado exclusivamente para el motor NInfer, no para Transformers, Safetensors ni GGUF, por lo que no es un checkpoint intercambiable con la mayoria de stacks. Se publica bajo licencia Apache-2.0 y su uso principal son despliegues de agentes de largo horizonte, con tool calling y vision, sobre GPU CUDA como RTX 4090 o RTX Pro 6000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` (transformer Qwen3.8 con capas GDN y atencion completa; multimodal texto+vision) |
| Parametros totales | 27.000 millones (escala nominal 27B; dato exacto de parametros totales no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256.000 tokens |
| Tipos de cuantizacion | FP8 E4M3 por fila (texto, embedding, head); BF16 completo (vision, gates GDN `a`/`b`, control); Q8 group-32 FP16 (MTP); Q4/Q5/Q6 group-64 FP16 (DFlash2); FP32/INT32 (escalas y control) |
| Idiomas soportados | no disponible (heredados de Qwen3.8-27B, sin listado explicito) |
| Licencia | Apache-2.0 |
| Formato de pesos | Artefacto NInfer v3 (`.ninfer`, 30.275.059.200 bytes = 28,20 GiB); no es Safetensors ni GGUF |
| Identificador del artefacto | `95fed92b9ed9407ca2503924e231de7a` |
| SHA-256 | `27E603948280CBE601E8327D82F8667B8F0A6CE7120EC4BE2FD4EF1E1B844E38` |
| Objetos almacenados | 1.126 (1.120 tensores y 6 recursos) |
| Tensores por tipo | 258 FP8 E4M3 por fila; 28 Q8 group-32; 55/54/1 Q4/Q5/Q6 group-64; 627 BF16; 96 FP32; 1 INT32 |
| Motor de inferencia | NInfer (libreria `ninfer`, solo CUDA) |
| Plantilla de chat | `qwen3_8.jinja` con extensiones de NInfer (sistema posicional, continuacion asistente final, turnos sin herramienta) |
| Defaults de plantilla | thinking activado, esfuerzo `xhigh`, razonamiento de turno cerrado retenido |

## Arquitectura y entrenamiento

El modelo base DaisyRose-27B se construyo sobre Qwen3.8-27B entrenandolo unicamente con aprendizaje por refuerzo (sin supervisado ni destilacion) sobre unas 1.200 tareas de agentes de largo horizonte curadas, con sesiones de hasta 1 millon de tokens, durante 18 dias en 144 GPU H200. Mantiene la arquitectura, el tokenizador y la plantilla de chat del modelo base, asi como la comprension de imagenes y el contexto de 256K. La arquitectura combina proyecciones GDN (posiblemente atencion lineal/gated delta network) con capas de atencion completa y un tower de vision independiente.

Este artefacto concreto no modifica los pesos en cuanto a valor, solo su representacion: el checkpoint original cuantizado con `quant_method: fp8`, `fmt: e4m3`, `activation_scheme: dynamic` y bloques de peso 128x128 se decodifica exactamente a FP32 en cada bloque (mantisa E4M3 por escala BF16) y se recodifica con una escala BF16 por fila de salida (`fp8_row_maxabs`). Se filtran deliberadamente las proyecciones GDN `a`/`b` (mantenidas en BF16 directo), mientras que el tower de vision, MTP y DFlash2 quedan en BF16, Q8 group-32 y Q4/Q5/Q6 group-64 respectivamente. El error de recuantizacion medido esta en el suelo de ruido del formato: L2 relativo global del 2,6-2,9% frente a la decodificacion del checkpoint original, con la diferencia atribuible a la distinta granularidad de escalas, y `a_projection` GDN es bit-exacto en BF16. La decodificacion de bloques se verifico bit a bit contra un oraculo independiente E4M3 x BF16 y el artefacto no contiene NaN.

## Capacidades

- Generacion de texto conversacional y razonamiento de tipo thinking (con etiquetas think activas por defecto y esfuerzo `xhigh`).
- Comprension de imagenes: pipeline `image-text-to-text` con tower de vision BF16 completo.
- Tool calling y function calling, con plantilla de chat que elimina turnos sin herramienta y soporta sistema posicional.
- Ejecucion de agentes de largo horizonte con multiples pasos y sesiones de hasta 1M de tokens durante el entrenamiento.
- Aprendizaje por refuerzo especificamente orientado a tareas tipo terminal/benchmarks de agentes (Terminal Bench 4.1).
- Decodificacion especulativa nativa mediante MTP y DFlash2, con pesos cuantizados por grupos.
- Capacidades multilingues heredadas de Qwen3.8-27B, sin lista explicita en la model card.
- Compatibilidad con motor CUDA NInfer y rutas de activacion FP8 para las proyecciones cuantizadas.

## Casos de uso

- Automatizacion de agentes de terminal: el modelo se entreno sobre tareas de agentes de largo horizonte y mejora Terminal Bench 4.1 pass@1 de 5,6 a 12,0, por lo que sirve para agentes que ejecutan comandos encadenados y verifican resultados dentro de una sesion larga.
- Asistente de codigo con ventanas de contexto muy amplias: los 256K tokens permiten mantener repositorios completos y trazas de depuracion sin truncar.
- Atencion al cliente multimodal: el pipeline `image-text-to-text` y el chat template con soporte de herramientas permiten responder con imagenes adjuntas y consultar APIs internas.
- Analisis de incidencias con imagenes y registros: el tower de vision BF16 analiza capturas o diagramas junto a logs extensos, util para soporte tecnico de segundo nivel.
- Despliegue en estacion de trabajo con RTX 4090 o RTX Pro 6000: el artefacto de 28,2 GiB y las rutas FP8 estan orientados a GPUs CUDA de consumo alto, con etiquetas explicitas para esos dos modelos de GPU.
- Investigacion en agentes con refuerzo: sirve como referencia reproducible para estudiar el efecto de RL puro sin SFT sobre tareas de larga duracion, con un checkpoint cuantizado FP8 fiel al original.
- Pipeline de generacion de codigo en produccion: las capacidades de tool calling y la plantilla compatible con Qwen3.8-27B permiten sustituir al modelo base sin cambiar tokenizador ni prompt.
- Evaluacion de decodificacion especulativa: los pesos MTP (Q8 group-32) y DFlash2 (Q4/Q5/Q6 group-64) permiten medir ganancias de throughput en NInfer frente a la decodificacion autoregresiva.

## Benchmarks y rendimiento

| Benchmark | DaisyRose-27B (RL) | Qwen3.8-27B (base) | Notas |
|---|---|---|---|
| Terminal Bench 4.1 (pass@1) | 12,0 | 5,6 | Mejora reportada por RadixArk, arrastrada en la model card del artefacto NInfer |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de verificacion del artefacto (L2 relativo de 2,6-2,9% frente a la decodificacion del checkpoint FP8 original, con GDN `a_projection` bit-exacto) son metricas de fidelidad numerica de la conversion, no de rendimiento de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: 28,20 GiB solo para el fichero de pesos; en la practica se necesita margen para el KV cache de contexto (hasta 256K tokens) y buffers de activacion, por lo que los despliegues realistas en RTX Pro 6000 (96 GB) o superiores son los mas seguros; en RTX 4090 (24 GB) el artefacto completo no cabe tal cual y requiere las rutas de carga selectiva de vision y especulacion documentadas.
- GPUs recomendadas por el autor: RTX 4090 y RTX Pro 6000 (etiquetas explicitas `rtx-4090` y `rtx-pro-6000`), todas con backend CUDA.
- Cabe en consumer GPU: RTX 4090 solo con carga selectiva de modulos opcionales; el artefacto completo dificilmente en consumer de 24 GB.
- Opciones de despliegue: motor NInfer (libreria `ninfer`); no es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato `.ninfer`.
- Latencia y throughput estimados: no disponibles; el modelo incorpora MTP y DFlash2 para decodificacion especulativa, pero sin cifras publicadas en la informacion proporcionada.
- Entorno de conversion y verificacion: `python -m tools.artifact.inspect` del toolkit de NInfer; verificacion de integridad con `sha256sum --check`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B-FP8-NInfer-v3 (este) | 27B | 256K | Terminal Bench 4.1 pass@1 = 12,0 | Apache-2.0 | Artefacto NInfer de 28,20 GiB |
| RadixArk/DaisyRose-27B-FP8 | 27B | 256K | Terminal Bench 4.1 pass@1 = 12,0 | Apache-2.0 | Checkpoint FP8 en Safetensors (compatible con NInfer) |
| Qwen/Qwen3.8-27B | 27B | 256K | Terminal Bench 4.1 pass@1 = 5,6 | Apache-2.0 (heredada) | Modelo base en Transformers |
| Qwen3.8-27B-FP8 (conversion oficial NInfer) | 27B | 256K | no disponible | Apache-2.0 | Artefacto NInfer con la misma receta, sin el entrenamiento RL de DaisyRose |

## Limitaciones y advertencias

- El artefacto solo es cargable por el motor NInfer; no es un checkpoint Transformers ni Safetensors ni GGUF. Un uso fuera de NInfer requiere la conversion previa desde `RadixArk/DaisyRose-27B-FP8`.
- La licencia es Apache-2.0, pero las restricciones del modelo base Qwen3.8-27B pueden aplicar a uso comercial; la model card no detalla terminos adicionales.
- El modelo base se entreno exclusivamente con RL sobre tareas de agentes; no hay datos publicados de evaluacion en otros dominios, lo que aumenta el riesgo de alucinacion y de sesgo hacia comportamiento de agente en conversaciones generales.
- Solo se ha publicado un benchmark (Terminal Bench 4.1); no hay datos de MMLU, HumanEval, GSM8K ni de evaluacion multilingue.
- Idiomas soportados no especificados en la model card; la calidad fuera de los idiomas del modelo base no esta verificada.
- La cuantizacion FP8 por fila introduce una divergencia numerica de L2 relativo 2,6-2,9% respecto al checkpoint original; las proyecciones GDN `a`/`b` se mantienen en BF16 precisamente para evitar degradacion en esas capas.
- Los pesos de MTP (Q8) y DFlash2 (Q4/Q5/Q6) son cuantizaciones agresivas solo validas para especulacion; su calidad como prediccion se degrada mas que la del tower de texto.
- En RTX 4090 (24 GB) el artefacto completo de 28,20 GiB no encaja, y hay que habilitar carga selectiva de vision y especulacion.
- El SHA-256 debe verificarse antes de desplegar; la conversion se verifico bit-exacta contra oraculos, pero el fichero se distribuye como binario unico.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/yyrgzn/DaisyRose-27B-FP8-NInfer-v3
- Modelo base DaisyRose-27B: https://huggingface.co/RadixArk/DaisyRose-27B
- Checkpoint FP8 oficial de origen: https://huggingface.co/RadixArk/DaisyRose-27B-FP8
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Plantilla de chat `qwen3_8.jinja`: https://github.com/Neroued/ninfer/blob/98dada0e03cb073fd07f905400b5904bc6e82759/tools/chat_templates/qwen3_8.jinja
- Toolkit NInfer (repositorio): https://github.com/Neroued/ninfer
