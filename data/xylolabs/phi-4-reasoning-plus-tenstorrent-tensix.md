# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix es una cuantizacion del modelo microsoft/Phi-4-reasoning-plus, adaptada especificamente para su ejecucion sobre las NPU Tensix de Tenstorrent. Lo publica Xylolabs, un desarrollador independiente que mantiene el ecosistema tensix-bfp-gptq y tensix-runner, herramientas para cuantizar y ejecutar modelos en hardware de Tenstorrent. El modelo hereda las capacidades de razonamiento del Phi-4 original de Microsoft, pero empaqueta los pesos en formato de tiles Tensix con cuantizacion de bloque en coma flotante (block floating point, BFP).

El problema que resuelve es la falta de checkpoints optimizados para aceleradores Tenstorrent: el ecosistema habitual (GGUF, safetensors para GPU) no se puede cargar directamente en TT-NN, el runtime de Tenstorrent. Xylolabs convierte los pesos a bfloat4_b (MLP) y bfloat8_b (atencion), manteniendo el resto en bf16, y los almacena como bytes de tiles Tensix listos para cargar con tensix-runner. El resultado es un unico directorio `bfp4-packed/` de 11,04 GB.

La relevancia es doble: por un lado, abre la posibilidad de ejecutar un modelo de razonamiento de la familia Phi-4 en hardware alternativo a NVIDIA/AMD; por otro, documenta una metodologia de cuantizacion (BFP-GPTQ) con una metrica de fidelidad explicita (KL medio de 0,0212 frente a BF16 sobre 14.528 posiciones). La licencia MIT del modelo original se preserva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Phi-4-reasoning-plus de Microsoft) |
| Parametros totales | no disponible en la informacion proporcionada (el repo ocupa 11,0 GB empaquetado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4: MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16; almacenado como tiles Tensix |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | TT-NN Tensix tile bytes (`tensix_pack.json`, `quant4.json`); convertible a bf16 para Transformers |

## Arquitectura y entrenamiento

El checkpoint es una conversion de pesos, no un entrenamiento nuevo. La arquitectura subyacente es la de microsoft/Phi-4-reasoning-plus, un transformer decoder-only de la familia Phi-4 orientado a razonamiento; la model card del autor no detalla capas, dimensiones ni atencion, por lo que esos datos no estan disponibles en la informacion proporcionada. La innovacion tecnica del repo es el pipeline de cuantizacion BFP-GPTQ de Xylolabs: aplica block floating point con GPTQ a las capas MLP (bfloat4_b) y a la atencion (bfloat8_b), dejando el resto en bf16, y empaqueta el resultado en el layout de tiles que espera TT-NN.

La fidelidad de la conversion se mide con la divergencia KL frente al modelo BF16 sobre 14.528 posiciones de una referencia bilingue ingles/coreano de 16 secuencias, con un valor medio de 0,0211821047483. El autor advierte que el grid empaquetado reproduce los valores del grid sin empaquetar salvo por el signo del cero (-0.0 se carga como +0.0). No se documentan en la informacion disponible los datos de entrenamiento originales (tokens, composicion del dataset, RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento heredado de Phi-4-reasoning-plus (el modelo base esta disenado para cadenas de razonamiento largas).
- Razonamiento multi-paso y matematicas, segun las capacidades del modelo base.
- Generacion de codigo, heredada del modelo base.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta conversion.
- Capacidades de agente: no confirmadas en la informacion proporcionada.
- Multilingue: limitado a ingles segun la etiqueta `language: en` del repo; la referencia de calibracion KL incluye coreano, pero no implica soporte de inferencia.
- Capacidad especial: ejecucion en NPU Tensix de Tenstorrent mediante tensix-runner; no se mencionan vision ni audio.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar un modelo de razonamiento en TT-QuietBox 2 u otras tarjetas Tensix usando tensix-runner, sin depender de GPU NVIDIA. Es el caso de uso principal del repo.
- Laboratorios de investigacion en aceleradores alternativos: comparar el comportamiento de un Phi-4 cuantizado en BFP frente a la version BF16, usando la metrica KL documentada como referencia de fidelidad.
- Prototipado de pipelines de razonamiento en ingles: tareas de matematicas y logica paso a paso donde el modelo base destaca, ejecutadas en infraestructura Tenstorrent de bajo consumo.
- Evaluacion de tecnicas de cuantizacion: el repo sirve como caso de estudio de BFP-GPTQ con MLP en 4 bits y atencion en 8 bits, util para quienes investigan compresion de modelos.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT permite uso comercial sin las restricciones de otros modelos de razonamiento.
- Conversion a bf16 para Transformers: usar `tensix_bfp.packed unpack` para obtener un checkpoint bf16 y ejecutarlo en frameworks convencionales, como paso intermedio en pipelines de evaluacion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para esta conversion. El unico dato cuantitativo es la fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 | 0,0211821047483 |
| Posiciones evaluadas | 14.528 (16 secuencias, referencia ingles/coreano) |
| Tamano empaquetado | 11,04 GB |
| Resultado en Blackhole (TT-QuietBox 2) | no disponible ("no headline result yet") |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (el repo menciona Blackhole y TT-QuietBox 2; no se confirma compatibilidad con Wormhole en la informacion disponible).
- VRAM: no aplica en el sentido de GPU; el checkpoint ocupa 11,04 GB empaquetado y se carga en la memoria del acelerador Tensix.
- GPU: no es un modelo para GPU; requiere tensix-runner `e4361257` o posterior.
- Consumer GPU: no aplica; no hay variante GGUF ni safetensors estandar en este repo.
- Despliegue: tensix-runner (runtime oficial del repo); para otros entornos, descomprimir a bf16 con `tensix_bfp.packed` y cargar en Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Phi-4-reasoning-plus-Tenstorrent-Tensix (este) | no disponible | no disponible | Tiles Tensix BFP4 | MIT | NPU Tensix |
| microsoft/Phi-4-reasoning-plus | no disponible | no disponible | safetensors bf16 | MIT | GPU/CPU |
| Otras cuantizaciones de Phi-4-reasoning-plus (GGUF, AWQ, GPTQ) | no disponible | no disponible | GGUF / safetensors | MIT | GPU/CPU |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo; no se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: la etiqueta de idioma del repo es `en`; no se garantiza calidad en castellano ni en otros idiomas.
- Fidelidad limitada: la cuantizacion BFP4 introduce una divergencia KL media de 0,0212 frente a BF16, lo que puede degradar tareas sensibles a precision (matematicas finas, codigo con sintaxis estricta).
- Sin benchmarks de calidad publicados: no hay evidencia de MMLU, HumanEval u otros para esta conversion; el rendimiento real en tareas de razonamiento no esta verificado.
- Dependencia de hardware propietario: requiere NPU Tensix y tensix-runner; no es portable a GPU sin descomprimir a bf16.
- Sin resultados en Blackhole: el autor indica que aun no hay resultado principal en TT-QuietBox 2.
- Riesgo de alucinacion: inherente al modelo base; no se documentan mitigaciones especificas en esta conversion.
- Sesgos: no documentados en la informacion proporcionada; heredados del modelo base de Microsoft.
- Licencia MIT: permite uso comercial, pero el autor pide citar el modelo original de Microsoft.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repo tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repo: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
