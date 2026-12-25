# WaveCut/Qwen4-35B-A3B-DMTP-NInfer-all

## Resumen

Qwen4-35B-A3B-DMTP-NInfer-all es un modelo borrador (draft model) en BF16 de 684,5 MiB publicado por WaveCut, disenado para acelerar la inferencia de Qwen4-35B-A3B mediante decodificacion especulativa en el motor NInfer-all, un fork de NInfer mantenido por el propio autor. No es un modelo generativo autonomo: funciona como superposicion (overlay) que propone hasta seis tokens adicionales por ronda, que el modelo objetivo verifica antes de incorporarlos al historial.

El artefacto se apoya en el bloque MTP (multi-token prediction) nativo del objetivo y en una arquitectura DMTP propia que combina el token inicial, el estado oculto que lo predijo, el ultimo token emitido y caracteristicas del modelo objetivo para predecir en paralelo. Tiene relevancia practica porque permite reducir el coste de decodificacion en cargas predecibles (JSON estructurado, traducciones largas) sin cambiar el archivo del modelo objetivo ni la tabla de n-gramas existente.

El modelo base declarado es Piggy12/Qwen4-35B-A3B-dmtp, la licencia es Apache 2.0 y la libreria de inferencia es `ninfer`. El repositorio ocupa 0,7 GB y acumula 992 descargas y 2 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador DMTP (multi-token prediction) sobre el bloque MTP del objetivo; transformer de cuatro flujos en Qwen4-35B-A3B |
| Parametros totales | No disponible (tamano del artefacto: 684,5 MiB en BF16) |
| Parametros activos | No disponible (el modelo objetivo Qwen4-35B-A3B es MoE, pero no se detalla el reparto del borrador) |
| Longitud de contexto | Hasta 262.144 posiciones en el objetivo, sujeto a memoria disponible |
| Tipos de cuantizacion | BF16 (unico formato publicado) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato nativo de NInfer v3); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una superposicion de decodificacion especulativa acoplada al bloque MTP del objetivo Qwen4-35B-A3B (cuatro flujos, 40 capas, vocabulario de 248.320 tokens, embeddings en dispositivo y cabeza de salida completa). El flujo de trabajo es el siguiente: el bloque MTP del objetivo propone el primer token; el borrador DMTP consume ese token, el estado oculto que lo genero, el ultimo token emitido y caracteristicas del objetivo para proponer hasta seis tokens adicionales en paralelo; finalmente el objetivo verifica la cadena y solo los tokens aceptados y la salida propia del objetivo entran en el historial confirmado.

La longitud de borrador configurable va de `--draft-tokens 2` a `7`, incluyendo el primer token, con valor por defecto 7. La concurrencia maxima es de 8 slots: con dos peticiones activas se permiten hasta 3 borradores por peticion, con tres o cuatro solo se emite el token MTP y con cinco o mas el motor decodifica de forma normal. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; el autor indica unicamente que el artefacto esta entrenado y probado para NInfer-all, y que NInfer upstream no lo soporta.

## Capacidades

- Decodificacion especulativa: propone hasta seis tokens extra por ronda para que el modelo objetivo los verifique.
- Aceleracion de continuaciones predecibles: el autor recomienda su uso en JSON estructurado y traducciones largas.
- Compatibilidad con el bloque MTP nativo del objetivo y con la tabla de n-gramas existente sin cambios.
- Soporte de hasta 8 slots de concurrencia en el servidor NInfer-all.
- Contexto de hasta 262.144 posiciones en el modelo objetivo, sujeto a memoria.
- No genera texto por si mismo: es un artefacto dependiente del modelo objetivo.
- No soporta Vision, adaptadores de bucle ni copy drafting segun la model card.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingue ni modo thinking propias del borrador.

## Casos de uso

- Generacion de JSON estructurado: en pipelines que producen respuestas con esquema fijo, el borrador acierta cadenas predecibles y reduce el numero de pasos de decodificacion del objetivo.
- Traduccion de documentos largos: en tareas de traduccion con vocabulario repetitivo, la propuesta de hasta seis tokens por ronda amortiza el coste de verificacion.
- Servidores de inferencia con un solo slot: el ejemplo de la model card arranca con `--max-context 8192 --max-concurrency 1 --prefill-chunk 512 --kv-dtype int8`, escenario donde el borrador tiene margen para pagar su coste extra.
- Despliegue en una unica GPU de consumo: el borrador anade 684,5 MiB de pesos y 80 MiB de KV de borrador por secuencia a 32.768 posiciones, lo que permite mantener el objetivo en una RTX 4090 de 24 GB.
- Comparacion de modos de especulacion: el autor recomienda medir DMTP frente a MTP nativo (`--spec mtp --draft-tokens 2`) sobre los prompts propios antes de fijar configuracion.
- Evaluacion de motores de inferencia: util para equipos que quieran evaluar el impacto de la decodificacion especulativa en NInfer-all sin reentrenar ni reempaquetar el objetivo.
- Integracion en entornos con formato `.ninfer` ya existente: se conserva el archivo objetivo y la tabla de n-gramas, solo se anaden los flags `--spec dmtp --draft-model`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de mediciones que menciona Linux, GeForce RTX 4090 de 24 GB a 450 W y CUDA 12.9.2, pero el texto disponible se corta antes de mostrar las cifras, por lo que no se reproducen numeros.

## Requisitos de hardware

- VRAM del borrador: 684,5 MiB de pesos en BF16, mas 80 MiB de KV de borrador por secuencia a 32.768 posiciones, ademas de snapshots y espacio de trabajo.
- GPU recomendada segun el autor: GeForce RTX 4090 de 24 GB a 450 W, entorno donde se hicieron las mediciones.
- GPU de gama profesional: no disponible; no se publican cifras para A100, H100 ni otros aceleradores.
- Compatibilidad con GPU de consumo: si, el autor lo prueba en una RTX 4090; el requisito real lo marca el modelo objetivo Qwen4-35B-A3B.
- Despliegue: exclusivamente mediante NInfer-all, con binarios de sus releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta). No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Comando de servidor de referencia: `ninfer-serve` con `--spec dmtp --draft-model`, `--max-context 8192`, `--max-concurrency 1`, `--prefill-chunk 512` y `--kv-dtype int8`.
- Latencia y throughput: no disponibles; la model card no incluye cifras de tokens por segundo en el fragmento disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Motor | Disponibilidad |
|---|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-DMTP-NInfer-all | Borrador especulativo DMTP | No disponible (684,5 MiB en BF16) | Hasta 262.144 posiciones (objetivo) | Apache 2.0 | NInfer-all | Hugging Face |
| MTP nativo de Qwen4-35B-A3B | Borrador integrado en el objetivo | Incluido en el objetivo | Hasta 262.144 posiciones | Apache 2.0 | NInfer / NInfer-all | Incluido en el peso del objetivo |
| WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all | Tabla de n-gramas para borrador | No disponible | No aplica | Apache 2.0 | NInfer-all | Hugging Face |
| WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all | Modelo objetivo cuantizado | No disponible | Hasta 262.144 posiciones | Apache 2.0 | NInfer-all | Hugging Face |

No se documentan alternativas de otros autores comparables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: la superposicion no puede generar texto por si sola, solo acelera a un objetivo compatible.
- Dependencia de motor: solo funciona en NInfer-all, el fork de WaveCut; NInfer upstream no lo soporta.
- Restriccion de entrada: texto en una sola GPU, sin Vision, adaptadores de bucle ni copy drafting.
- Degradacion con concurrencia: con tres o cuatro peticiones activas solo se emite el token MTP, y con cinco o mas el motor decodifica de forma normal, por lo que la aceleracion desaparece.
- Rendimiento dependiente del caso: un borrador mas largo solo compensa si el objetivo acepta suficientes tokens; el autor recomienda evaluar con prompts propios frente a MTP nativo.
- Riesgo de alucinacion: no aplica de forma directa porque la salida siempre la verifica el modelo objetivo, pero una tasa de aceptacion baja reduce la ganancia.
- Sesgos conocidos: no disponibles; no se documentan sesgos del borrador ni idiomas soportados.
- Licencia comercial: Apache 2.0 permite uso comercial, condicionado a lo que establezca el modelo objetivo y el motor NInfer-all.
- Formato propietario: los pesos en `.ninfer` no se pueden cargar en otros runtimes sin conversion.
- Coste de mantenimiento: el autor financia las horas de GPU de NInfer-all con fondos propios y busca patrocinio, lo que introduce riesgo de continuidad del proyecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-DMTP-NInfer-all
- Modelo base: https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo cuantizado UD-IQ4_XS con bloque MTP: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Tabla de n-gramas BF16: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Referencia bibliografica asociada en la etiqueta del repositorio: arxiv:2611.37561
- Contacto para patrocinio: https://selit.ski/#contact
