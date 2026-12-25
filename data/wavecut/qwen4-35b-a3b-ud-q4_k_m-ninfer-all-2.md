# WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all

## Resumen

WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all es un artefacto de inferencia derivado de la cuantizacion dinamica UD-Q4_K_M de Unsloth del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros con aproximadamente 3.000 millones activos por token. Lo publica el usuario WaveCut el 4 de diciembre de 2026 y lo mantiene actualizado al 24 de diciembre de 2026. El artefacto esta empaquetado para NInfer-all, un fork del motor de inferencia NInfer, y no es compatible con las compilaciones estandar de NInfer.

El modelo base emplea 40 capas distribuidas entre 30 capas Gated DeltaNet y 10 capas de atencion dispersa (QSA), con 256 expertos enrutados por capa, ocho expertos activos mas un experto compartido por token, una torre de vision, un bloque MTP (multi-token prediction) y un embedding hashed de n-gramas. El pipeline declarado es image-text-to-text, por lo que cubre generacion de texto e interpretacion de imagenes. Su relevancia actual radica en que ofrece una ruta de despliegue local en GPU de consumo (el autor cita RTX 3090 y RTX A6000) para un modelo multimodal MoE de 35B con cuantizacion mixta precisa y decodificacion especulativa mediante el bloque MTP.

El repositorio ocupa 24,8 GB y acumula 39.304 descargas con 5 likes en el momento de redactar esta ficha. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas (30 Gated DeltaNet, 10 atencion dispersa QSA), 256 expertos enrutados por capa, 8 expertos mas 1 compartido activos por token, torre de vision y bloque MTP |
| Parametros totales | 35B (denominacion del modelo); 35B-A3B |
| Parametros activos | ~3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mezcla de Q4_K, Q5_K, Q6_K, IQ4_XS, Q8_0, BF16 y FP32 segun tensor; matrices de hyper-conexion del bloque MTP recuantizadas de Q5_K a Q8_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario de NInfer-all (artefacto v3 con bloques ggml preservados byte a byte); incluye mmproj en BF16 de 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura combina capas lineales recurrentes Gated DeltaNet (30 de 40) con 10 capas de atencion dispersa QSA. El bloque MoE usa 256 expertos por capa, con ocho ruteados y un experto compartido activo por token, lo que reduce el coste de inferencia a unos 3.000 millones de parametros activos frente a los 35B totales. Se anaden un embedding hashed de n-gramas, una torre de vision para entradas de imagen y video, y un bloque MTP con su cabeza de propuesta, pensado para decodificacion especulativa (draft + verificacion con la cabeza completa de salida).

El artefacto conserva los bloques ggml de cada tensor tal y como vinieron en el GGUF de Unsloth (Q4_K, Q5_K, Q6_K, IQ4_XS, Q8_0), con la excepcion de las matrices de hyper-conexion del bloque MTP, recuantizadas de Q5_K a Q8_0. El motor multiplica los bloques en su sitio. La cabeza de propuesta contiene 131.072 filas de la cabeza de salida en bloques Q8_0 (los tokens mas frecuentes del corpus de ranking del repositorio, con 1.024 tokens frecuentes en ruso). El bloque MTP se actualizo el 7 de diciembre de 2026 con los pesos publicados por Qwen ese dia (commit e45bb952 del modelo base, revision 400b9113 del GGUF de Unsloth). No se dispone de datos sobre volumen de tokens, composicion del dataset ni si hubo RLHF o DPO en el entrenamiento del modelo base.

## Capacidades

- Generacion de texto autoregresiva con razonamiento y conocimiento general (modelo base tipo Qwen4).
- Capacidad multimodal image-text-to-text: interpretacion de imagenes y, segun la configuracion del preprocesador incluida, video.
- Razonamiento multi-paso y modo "thinking" si el modelo base lo expone; la model card no lo detalla.
- Decodificacion especulativa nativa via bloque MTP, con propuestas generadas por la cabeza reducida de 131.072 filas y verificacion contra la cabeza completa.
- Eficiencia de atencion: 30 capas Gated DeltaNet con proyecciones query, key, value, gate (`z`), output y a/b en Q8_0.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Capacidades multilingues: no disponibles (la cabeza de propuesta incluye tokens frecuentes en ruso, pero no se declara lista de idiomas).
- Modelo cuantizado para ejecucion local en VRAM limitada con precision mixta por tensor.

## Casos de uso

- Inferencia local en RTX 3090 (24 GB): el artefacto Q4_K_M esta orientado a GPU de consumo; las etiquetas del repositorio mencionan explicitamente RTX 3090 y RTX A6000.
- Asistente multimodal de escritorio: procesar capturas de pantalla o imagenes de usuario junto a texto, usando la torre de vision en BF16 y el pipeline image-text-to-text.
- Aceleracion de generacion con decodificacion especulativa: aprovechar el bloque MTP para reducir la latencia en tareas de texto largo (chat, redaccion, resumen).
- Analisis de documentos con imagenes: extraer informacion de capturas, diagramas o fotos combinadas con preguntas de texto.
- Prototipado de agentes con atencion de contexto: usar las 30 capas Gated DeltaNet para mantener estado recurrente en tareas multi-paso (sin confirmar longitud de contexto).
- Evaluacion de cuantizacion mixta: sirve como referencia para comparar precision por tensor (Q4_K/Q5_K/Q6_K/IQ4_XS/Q8_0) frente a cuantizaciones uniformes en investigacion de cuantizacion.
- Ejecucion en contenedor con Docker: la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta) permite desplegar el artefacto en entornos gestionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 24,8 GB; el artefacto incluye la torre de vision (0,9 GB en BF16) y el bloque MTP.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de pesos (~24,8 GB) y cuantizacion mixta, no cabe completa en una GPU de 24 GB sin optimizacion de memoria del motor NInfer-all.
- GPU recomendadas segun el autor: RTX 3090 y RTX A6000 (etiquetas del repositorio).
- Cabe en GPU de consumo: si, segun el autor, en RTX 3090 con el motor NInfer-all; no se detalla el margen de VRAM para el contexto.
- Opciones de despliegue: exclusivamente NInfer-all (fork de `iamwavecut/ninfer-all`, commit e626020593 o posterior). Las compilaciones estandar de NInfer rechazan el fichero. Imagenes Docker: `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y `cuda12.9`.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible; el formato de artefacto es propietario de NInfer-all.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se relacionan modelos comparables de la misma categoria (MoE de 35B con vision y MTP).

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona en NInfer-all; el NInfer upstream y otros motores (llama.cpp, vLLM, Ollama, TGI) no lo soportan segun la model card.
- Requiere una confirmacion concreta: la model card indica que el artefacto solo se ejecuta a partir del commit e626020593 de NInfer-all; versiones anteriores fallan.
- Actualizacion del bloque MTP el 7 de diciembre de 2026: si se descargo el fichero antes de esa fecha, hay que volver a descargarlo; las caches de contexto en disco y los perfiles de expertos grabados con el fichero anterior deben descartarse.
- Licencia Apache 2.0 en el artefacto; la licencia del modelo base Qwen4-35B-A3B debe verificarse por separado, aunque la cadena de derivacion incluye el GGUF de Unsloth y el modelo Qwen.
- Idiomas no declarados: no se puede asumir cobertura multilingue; la cabeza de propuesta solo incluye 1.024 tokens frecuentes en ruso como caso especial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los riesgos habituales de modelos de lenguaje cuantizados (posible degradacion por cuantizacion Q4_K en gate/up).
- Longitud de contexto no declarada: limita el dimensionamiento de aplicaciones de contexto largo.
- Dependencia de un proyecto personal: el autor pide patrocinio para mantener el hardware de desarrollo, lo que supone un riesgo de continuidad.
- La cabeza de propuesta reducida a 131.072 filas puede limitar la calidad de los drafts a tokens fuera de esa lista; la verificacion con la cabeza completa mitiga el error final.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF base de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Actualizacion del bloque MTP en Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto para patrocinio: https://selit.ski/#contact
