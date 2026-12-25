# WaveCut/Qwen4-35B-A3B-DMTP-NInfer-v3

## Resumen

Qwen4-35B-A3B-DMTP-NInfer-v3 es un modelo borrador (draft model) en BF16 de 684,5 MiB, publicado por WaveCut, diseñado para acelerar la inferencia del modelo Qwen4-35B-A3B mediante decodificación especulativa. No es un modelo generativo autonomo: actua como superposicion (overlay) sobre un modelo objetivo al que propone hasta siete tokens por ronda, que el modelo objetivo verifica antes de incorporarlos al historial. Su funcion es reducir la latencia de decodificacion en tareas con continuaciones predecibles, como JSON estructurado o traducciones largas.

El artefacto esta construido especificamente para NInfer-all, un fork del motor de inferencia NInfer mantenido por el propio autor, y no funciona en el NInfer upstream. Esta pensado para cargarse junto a Qwen4-35B-A3B (modelo objetivo de cuatro ramas, 40 capas, vocabulario de 248.320 tokens) y, opcionalmente, una tabla de n-gramas en BF16. La version v3 se publico el 13 de diciembre de 2026 y se actualizo el 24 de diciembre de 2026.

Su relevancia ahora radica en que introduce una estrategia hibrida de decodificacion especulativa (DMTP) que combina el bloque MTP nativo del modelo objetivo con un borrador dedicado, offering un equilibrio configurable entre numero de tokens propuestos y coste computacional adicional segun la concurrencia del servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo borrador para decodificacion especulativa tipo DMTP/MTP) |
| Parametros totales | No disponible (peso en disco: 684,5 MiB en BF16) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 262.144 posiciones, sujeto a memoria disponible |
| Tipos de cuantizacion | BF16 (unica precision indicada para el borrador) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario del motor NInfer-all) |

## Arquitectura y entrenamiento

El modelo es una superposicion de decodificacion especulativa que se carga junto al modelo objetivo. El bloque MTP del modelo objetivo propone el primer token; a partir de ese token, el estado oculto que lo predijo, el ultimo token emitido y caracteristicas del modelo objetivo, el borrador predice en paralelo hasta seis tokens adicionales (siete en total, incluido el primero). El modelo objetivo verifica la cadena y solo los tokens aceptados y la salida propia del objetivo pasan al historial confirmado.

Los datos de entrenamiento del borrador no estan detallados en la informacion disponible: no se especifican numero de tokens, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor si indica que el artefacto es un fine-tune sobre Piggy12/Qwen4-35B-A3B-dmtp, que a su vez deriva del modelo base Qwen4-35B-A3B. La configuracion soportada cubre un objetivo de cuatro ramas con 40 capas, vocabulario de 248.320 tokens, MTP nativo y embeddings y cabeza de salida en dispositivo. El modo DMTP admite entre 2 y 7 tokens borrador por ronda (por defecto 7) y hasta 8 slots de concurrencia, con degradacion automatica: con dos peticiones activas se permiten hasta 3 borradores cada una; con tres o cuatro, solo el token MTP; con cinco o mas, el motor decodifica de forma normal.

## Capacidades

- Aceleracion por decodificacion especulativa: propone entre 2 y 7 tokens por ronda para el modelo objetivo Qwen4-35B-A3B.
- Gestion de concurrencia: hasta 8 slots, con adaptacion dinamica del numero de tokens borrador segun la carga.
- Uso con ventanas largas: soporta hasta 262.144 posiciones, con 80 MiB de KV del borrador por secuencia a 32.768 posiciones.
- Compatibilidad con tabla de n-gramas: puede combinarse con una tabla BF16 de n-gramas para mejorar la propuesta.
- Integracion con el bloque MTP nativo del objetivo: el primer token lo propone el propio modelo objetivo.
- No es capaz de generar texto por si solo: el overlay no produce salida independiente.
- Restriccion funcional: solo texto en una GPU, sin Vision, sin adaptadores de bucle y sin copy drafting.

## Casos de uso

- Generacion de JSON estructurado en produccion: las continuaciones altamente predecibles permiten que el borrador acierte buena parte de la cadena propuesta, reduciendo el numero de pasos de decodificacion del modelo objetivo y la latencia por peticion.
- Traduccion automatica de documentos largos: el autor recomienda explicitamente DMTP para traducciones largas, donde la continuidad lexica incrementa la tasa de aceptacion de los tokens borrador.
- Servicios de atencion al cliente con turnos cortos: el autor recomienda usar MTP nativo en conversaciones cortas; DMTP se evalua en paralelo para cargas mixtas donde predominan respuestas estructuradas.
- Pipelines de generacion de codigo con plantillas: es util en continuaciones muy deterministas (plantillas, configuraciones, scripts repetitivos), donde el coste del borrador se amortiza con suficientes aciertos del objetivo.
- Inferencia de baja concurrencia en una sola GPU: con `--max-concurrency 1` y un slot unico, el borrador puede proponer los 7 tokens completos, maximizando el ahorro de latencia en despliegues individuales.
- Experimentacion en decodificacion especulativa: investigacion sobre politicas de borrado (draft length, gestion de concurrencia, umbral de aceptacion) comparando DMTP frente a MTP nativo y frente a `--spec none`.
- Servidores con picos de carga: el motor reduce el numero de borradores automaticamente al aumentar la concurrencia, lo que permite usar el mismo despliegue para cargas variables sin configuraciones separadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de "Measurements" en un entorno Linux con GeForce RTX 4090 de 24 GB a 450 W, CUDA 12.9.2, pero el contenido de esas mediciones (latencia, throughput, tasa de aceptacion) no esta recogido en la informacion proporcionada.

## Requisitos de hardware

- GPU: puede ejecutarse en GPU de consumo; las mediciones del autor emplean una GeForce RTX 4090 de 24 GB a 450 W con CUDA 12.9.2.
- CUDA: imagenes Docker para CUDA 13.4 y CUDA 12.9 (esta ultima destinada a arquitecturas Pascal y Volta), a traves de `ghcr.io/iamwavecut/ninfer-all:cuda13.4`.
- VRAM del borrador: 684,5 MiB de pesos mas 80 MiB de KV por secuencia a 32.768 posiciones, ademas de snapshots y workspace.
- VRAM total: la memoria del modelo objetivo (Qwen4-35B-A3B, p. ej. la variante UD-IQ4_XS) debe sumarse a la del borrador y a la tabla de n-gramas.
- Motor de despliegue: exclusivamente NInfer-all (fork de NInfer). El NInfer upstream no lo soporta. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Configuracion de ejemplo: `ninfer-serve` con `--spec dmtp --draft-model`, `--max-context 8192`, `--max-concurrency 1`, `--prefill-chunk 512` y `--kv-dtype int8`.
- Modo alternativo sin borrador: `--spec none`; modo MTP nativo desde la release 2026-12-15.2 con hasta seis tokens por ronda y corte al primer borrador con probabilidad igual o inferior a 0,9.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Las alternativas mas cercanas identificables por categoria (borradores de decodificacion especulativa para motores de inferencia) no tienen datos en esta ficha.

| Alternativa | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (objetivo) | Modelo generativo | No disponible | 262.144 | No disponible | Hugging Face: Qwen/Qwen4-35B-A3B |
| Qwen4-35B-A3B-dmtp (base del finetune) | Modelo base | No disponible | No disponible | No disponible | Hugging Face: Piggy12/Qwen4-35B-A3B-dmtp |
| Borradores de decodificacion especulativa de otros motores (vLLM, TGI) | Borrador | No disponible | No disponible | No disponible | No disponible en la informacion |

## Limitaciones y advertencias

- No genera texto por si solo: requiere el modelo objetivo Qwen4-35B-A3B y el motor NInfer-all para funcionar.
- Exclusivo de NInfer-all: no funciona en el NInfer upstream ni en motores de terceros como vLLM, llama.cpp u Ollama.
- El modelo objetivo debe ser la configuracion soportada (cuatro ramas, 40 capas, vocabulario de 248.320 tokens, MTP nativo, embeddings en dispositivo y cabeza de salida completa).
- Sin soporte de Vision, adaptadores de bucle ni copy drafting; solo texto y una GPU.
- El beneficio depende de la aceptacion del objetivo: un borrador mas largo solo compensa si el objetivo acepta suficientes tokens para amortizar el coste extra.
- En concurrencia alta (5 o mas peticiones activas) el motor decodifica de forma normal, por lo que el borrador no aporta aceleracion.
- No se han publicado tasas de aceptacion, latencias ni throughput en la informacion disponible.
- Sesgos, capacidades multilingues y riesgo de alucinacion no estan documentados para este artefacto; la generacion final la realiza el modelo objetivo, cuyos sesgos y comportamiento son los relevantes.
- Licencia Apache 2.0: permite uso comercial; no se indican restricciones adicionales en la informacion proporcionada.
- El autor solicita patrocinadores para sufragar el alquiler de GPU de NInfer-all; esto no es una limitacion tecnica, pero la sostenibilidad del soporte del motor depende de dicho financiamiento.
- El contenido de la model card es material de referencia del autor; las afirmaciones sobre el fork NInfer-all y el flujo DMTP no se han verificado en fuentes externas en esta ficha.

## Enlaces

- Hugging Face (de esta ficha): https://huggingface.co/WaveCut/Qwen4-35B-A3B-DMTP-NInfer-v3
- Modelo base de la model card: https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante objetivo UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Tabla de n-gramas BF16: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Repositorio del motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4 (y cuda12.9 para Pascal y Volta)
- Contacto del autor (patrocinio): https://selit.ski/#contact
- Paper referenciado en tags: arXiv:2611.37561
