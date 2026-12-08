# rileyleff/cmix-neif-brainfreeze

## Resumen

`cmix-neif-brainfreeze` es un compresor sin perdidas orientado al Hutter Prize (corpus `enwik9`) desarrollado por el usuario `rileyleff`. No es un modelo de lenguaje generativo convencional, sino un sistema de compresion que combina un transformer de 16 capas entrenado con tecnicas de cuantizacion consciente del entrenamiento (QAT) y destilacion de conocimiento causal, empaquetado en un contenedor propio denominado `BFSGA002` de 3,2 MB. El objetivo es minimizar la tasa de bits por caracter (bpt) sobre el corpus completo de 487 MB.

La relevancia del proyecto reside en su enfoque hibrido: parte de un "Mega-Teacher" de 100M de parametros en BF16 que alcanza 0,972218 bpt, y mediante un pipeline de cuatro etapas (destilacion, QAT rate-distortion, polish con Brainfreeze en precision de 8 bits con y sin signo) comprime el modelo final hasta 1,407217 bpt con un contenedor de apenas 3,2 MB. Este tipo de artefactos son interesantes para investigadores en compresion neuronal, cuantizacion extrema y tecnicas de poda, no para tareas de NLP.

El repositorio incluye los checkpoints intermedios de cada etapa, las curvas de entrenamiento y rate-distortion, y apunta al codigo fuente C++ con kernels AVX2 para inferencia. La licencia es GPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 16 capas (destilado, con QAT y Brainfreeze) |
| Parametros totales | No disponible (el contenedor final pesa 3.223.848 B; el teacher tiene 100M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Signed-8-bit (s8) y unsigned `FX2_ACT_U8` en rango `[0..254]`; BF16 en el teacher |
| Idiomas soportados | No disponible (orientado a `enwik9`, corpus en ingles de Wikipedia) |
| Licencia | GPL-3.0 |
| Formato de pesos | Contenedor propietario `BFSGA002`; checkpoints en PyTorch (`.pt`, `.tch`) y NPZ |

## Arquitectura y entrenamiento

El pipeline documentado consta de cuatro etapas. La etapa 1 entrena un "Mega-Teacher" transformer de 100M de parametros en BF16, con snapshots en las epocas 8, 16 y 24; el checkpoint final alcanza 0,972218 bpt sobre el corpus completo de 487 MB. La etapa 3 aplica QAT rate-distortion sobre una arquitectura de 16 capas junto con destilacion de conocimiento causal (Causal KD), produciendo el endpoint `qat_lam58_e20`. Las etapas 4a y 4b aplican "Brainfreeze polish" sobre ese endpoint, primero con enteros con signo de 8 bits y despues con el formato sin signo `FX2_ACT_U8` en el rango `[0..254]`.

El resultado final se empaqueta en el contenedor `BFSGA002` con nombre `weights-poc8m_w2048_tf2t3_pruned_v5k_np2.c5`, que integra poda (`pruned_v5k`) y un vocabulario o ventana de 2048. La huella FNV-1a del contenedor es `0xd9a7e2cfa83ce2c0`. La inferencia se realiza mediante kernels AVX2 en C++ (repositorio GitHub del autor), lo que sugiere un enfoque de ejecucion en CPU mas que en GPU.

## Capacidades

- Compresion sin perdidas de texto: el modelo predice el siguiente byte o caracter para codificar el corpus `enwik9` con la menor tasa de bits posible.
- Modelado de lenguaje a nivel de caracter/byte con contexto limitado (ventana de 2048 segun el nombre del contenedor).
- Cuantizacion extrema: soporta pesos en 8 bits con signo y sin signo, con activaciones en `[0..254]`.
- Destilacion de conocimiento desde un teacher de 100M de parametros a un modelo de 16 capas.
- No soporta tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: no documentadas; el corpus de referencia es `enwik9` (ingles).

## Casos de uso

- Investigacion en compresion neuronal: reproducir el pipeline completo (teacher, QAT, Brainfreeze) para estudiar la relacion entre tasa de bits y tamano de modelo en el benchmark Hutter Prize.
- Benchmarking de cuantizacion extrema: comparar el impacto de `s8` frente a `FX2_ACT_U8` en la tasa de compresion final usando las curvas rate-distortion incluidas.
- Compresion de corpus de texto en entornos con restricciones de almacenamiento: el contenedor de 3,2 MB permite desplegar el codec en sistemas embebidos o con poca memoria.
- Estudio de poda estructurada: el sufijo `pruned_v5k` del checkpoint final permite analizar el efecto de la poda sobre `enwik9`.
- Reproduccion academica del Hutter Prize: el repositorio incluye scripts de entrenamiento y curvas para validar resultados de forma independiente.
- Integracion en pipelines de investigacion en C++: los kernels AVX2 permiten ejecutar la inferencia en CPU sin dependencias de GPU.

## Benchmarks y rendimiento

| Etapa / modelo | Tasa (bpt, corpus completo 487M) |
|---|---|
| Mega-Teacher 100M BF16 (epoca 24) | 0,972218 |
| Contenedor final `BFSGA002` (16 capas, QAT + Brainfreeze U8) | 1,407217 |

No se han publicado resultados comparativos con otros compresores (cmix, paq, zpaq, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el diseno con kernels AVX2 sugiere ejecucion en CPU.
- GPU recomendadas: no aplica segun la informacion disponible.
- Cabe en GPU consumer: no confirmado; el contenedor final de 3,2 MB es trivial en tamano, pero el teacher de 100M en BF16 requiere aproximadamente 384 MB por checkpoint.
- Opciones de despliegue: compilacion del codigo C++ con AVX2 desde el repositorio GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cmix-neif-brainfreeze | Compresor neuronal (transformer 16 capas) | 3,2 MB (contenedor) | 2048 | GPL-3.0 | Hugging Face + GitHub |
| cmix-neif-2.0 (origen del fork) | Compresor neuronal | No disponible | No disponible | No disponible | No disponible |
| cmix (clasico) | Compresor contextual por mezcla | No disponible | No aplica | No disponible | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: no genera texto util ni responde a instrucciones; su unica funcion es la compresion.
- La licencia GPL-3.0 obliga a liberar el codigo fuente de cualquier trabajo derivado, lo que restringe su uso en productos propietarios.
- El corpus de referencia es `enwik9` (ingles); el rendimiento en otros idiomas o dominios no esta documentado.
- La tasa de 1,407217 bpt es peor que la del teacher (0,972218 bpt); el objetivo del pipeline es reducir tamano, no maximizar compresion.
- Riesgo de sobreajuste al corpus `enwik9`; no se han publicado evaluaciones en otros conjuntos.
- No hay informacion sobre sesgos, alucinacion o comportamiento fuera del corpus de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/rileyleff/cmix-neif-brainfreeze
- GitHub (codigo fuente, kernels AVX2, scripts de entrenamiento): https://github.com/RileyLeff/cmix-neif-brainfreeze
- Hutter Prize (referencia del benchmark): http://prize.hutter1.net/
