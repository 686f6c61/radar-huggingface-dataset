# WaveCut/Qwen4-35B-A3B-DMTP-NInfer.all

## Resumen

Qwen4-35B-A3B-DMTP-NInfer.all es un modelo borrador (draft model) en precisión BF16 de 684,5 MiB desarrollado por WaveCut para su fork del motor de inferencia NInfer, denominado NInfer-all. No es un modelo generativo autonomo: se carga junto al modelo objetivo Qwen4-35B-A3B para acelerar la decodificacion mediante tecnicas de speculative decoding, proponiendo hasta siete tokens por ronda que el modelo objetivo verifica. Su proposito es reducir la latencia de generacion en cargas de trabajo con continuaciones predecibles, como JSON estructurado o traducciones largas.

El artefacto esta finetuneado a partir de Piggy12/Qwen4-35B-A3B-dmtp y se publica bajo licencia Apache 2.0. Incluye un mecanismo DMTP (Draft Multi-Token Prediction) que aprovecha el bloque MTP nativo del modelo objetivo y sus estados ocultos para generar cadenas de tokens en paralelo, manteniendo compatibilidad con los archivos de destino, la tabla de n-gramas y el bloque MTP originales. Esta disenado exclusivamente para NInfer-all, no para el NInfer upstream.

Su relevancia actual reside en que permite acelerar la inferencia local de un modelo MoE de 35.000 millones de parametros (3.000 millones activos) con vocabulario de 248.320 tokens y contextos de hasta 262.144 posiciones, a un coste de memoria adicional muy bajo (684,5 MiB de pesos y 80 MiB de KV del borrador por secuencia a 32.768 posiciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador DMTP sobre transformer MoE de cuatro flujos (modelo objetivo Qwen4-35B-A3B, 40 capas) |
| Parametros totales | No disponible (tamano del artefacto: 684,5 MiB en BF16) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 262.144 posiciones, sujeto a memoria disponible |
| Tipos de cuantizacion | BF16 (pesos del borrador); el objetivo recomendado es UD-IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario `.ninfer` (libreria `ninfer`, NInfer v3) |

## Arquitectura y entrenamiento

El modelo objetivo subyacente, Qwen4-35B-A3B, es un transformer MoE de cuatro flujos con 40 capas, vocabulario de 248.320 tokens, MTP nativo, embeddings residentes en dispositivo y cabecera de salida completa. El artefacto DMTP actua como borrador en el esquema de decodificacion especulativa: el bloque MTP del objetivo propone el primer token y el borrador utiliza ese token, el estado oculto que lo predijo, el ultimo token emitido y caracteristicas del objetivo para predecir hasta seis tokens adicionales en paralelo; el objetivo verifica la cadena y solo los tokens aceptados y su propia salida entran en el historial comprometido.

La informacion disponible no detalla los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo tecnicas de RLHF o DPO. Se conoce que el modelo deriva de Piggy12/Qwen4-35B-A3B-dmtp y que implementa un esquema DMTP con decodificacion especulativa compatible con contexto largo. La configuracion de borrador soporta `--draft-tokens` de 2 a 7 (incluyendo el primer token, por defecto 7) y concurrencia de hasta 8 slots, aunque con mas de cuatro solicitudes activas redirige al decodificado normal.

## Capacidades

- Generacion de predicciones de tokens en paralelo para decodificacion especulativa (hasta 6 tokens adicionales tras el primer token del MTP nativo).
- Aceleracion de inferencia en continuaciones predecibles: JSON estructurado, traducciones largas, texto altamente repetitivo.
- Verificacion por parte del objetivo con aceptacion selectiva de tokens; mantiene el historial conformado por tokens aceptados y salida del objetivo.
- Compatible con contexto extendido hasta 262.144 posiciones (sujeto a memoria).
- Soporta hasta 8 slots de concurrencia con dinamica adaptativa de numero de borradores por solicitud.
- Modelo de borrador con funcionalidad de n-gramas externa (tabla BF16 opcional).
- No genera texto de forma autonoma: requiere el modelo objetivo Qwen4-35B-A3B y el motor NInfer-all.
- No soporta vision, adaptadores de bucle ni copy drafting segun la model card.

## Casos de uso

- Servidores de inferencia local acelerada: se carga junto a Qwen4-35B-A3B para reducir latencia en prompts con continuaciones predecibles, aprovechando que el borrador DMTP propone hasta 7 tokens por ronda sin penalizar la memoria (684,5 MiB de pesos).
- Generacion de JSON estructurado en pipelines de agentes: en flujos con salida esquematica repetitiva, el borrador DMTP acelera la generacion de estructuras validas al proponer cadenas de tokens predecibles que el objetivo verifica.
- Traduccion automatica de documentos largos: los textos traducidos exhiben regularidad estructural; el borrador puede proponer secuencias extensas que el objetivo acepta, mejorando el throughput con contextos de hasta 262.144 posiciones.
- Despliegues en una unica RTX 4090: con un objetivo cuantizado UD-IQ4_XS y `--max-concurrency 1 --max-context 8192`, el borrador cabe comodamente en los 24 GB de una RTX 4090 y reduce la latencia percibida en aplicaciones interactivas.
- Investigacion sobre speculative decoding: permite comparar empíricamente modos nativos (`--spec mtp`) frente a DMTP (`--spec dmtp`) y medir tasas de aceptacion en distintos dominios (JSON, texto libre, codigo).
- Servicios de chat multi-turno con concurrencia baja/media: con 2-4 solicitudes activas el planificador asigna borradores si el motor NInfer-all esta configurado, lo que ayuda en escenarios conversacionales predecibles.
- Benchmarking de motores de inferencia: permite validar en produccion que NInfer-all, la tabla de n-gramas BF16 y el bloque MTP funcionan correctamente con overlays DMTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card menciona mediciones preliminares en Linux, RTX 4090 24 GB a 450 W y CUDA 12.9.2, pero los valores concretos no aparecen completos en el material proporcionado.

## Requisitos de hardware

- VRAM adicional estimada: 684,5 MiB para los pesos BF16 del borrador, mas 80 MiB de KV del borrador por secuencia a 32.768 posiciones, mas snapshots y workspace.
- GPU recomendadas: GeForce RTX 4090 24 GB (medida de referencia del autor); el objetivo Qwen4-35B-A3B en UD-IQ4_XS debe caber en el mismo dispositivo, por lo que se recomiendan GPUs de 24 GB o superiores; se menciona CUDA 12.9.2 y compatibilidad con Pascal y Volta mediante la imagen `cuda12.9`.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB; tambien en otras GPU consumer con VRAM suficiente para el objetivo cuantizado (p. ej. 24 GB o mas). GPU de 16 GB solo en configuraciones de contexto muy reducido y cuantizaciones mas agresivas del objetivo.
- Opciones de despliegue: NInfer-all (binarios o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` / `cuda12.9`). El NInfer upstream no soporta este artefacto; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el objetivo del esquema DMTP es reducir latencia al proponer hasta 7 tokens por ronda verificados en paralelo; las cifras concretas de throughput no estan disponibles en la informacion proporcionada.
- Configuracion recomendada de servidor: `--max-context 8192 --max-concurrency 1 --prefill-chunk 512 --kv-dtype int8` con el objetivo UD-IQ4_XS y la tabla de n-gramas BF16.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DMTP-NInfer.all | Borrador DMTP BF16 (684,5 MiB) | 262.144 posiciones | Apache 2.0 | Hugging Face, NInfer-all | Requiere Qwen4-35B-A3B y NInfer-all |
| MTP nativo de Qwen4-35B-A3B | Borrador integrado (sin artefacto externo) | 262.144 posiciones | Segun Qwen4-35B-A3B | Incluido en el objetivo | Propone hasta 6 tokens/ronda; corte a 0,9 por defecto; `--spec mtp` |
| Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all | Modelo objetivo cuantizado UD-IQ4_XS | 262.144 posiciones | Apache 2.0 | Hugging Face | Objetivo recomendado para DMTP |
| Alternativas de borradores EAGLE/Medusa para modelos densos | Draft models especificos | No disponible | Variable | Variable | No disponibles en la informacion proporcionada |

La informacion disponible no permite comparar con borradores especificos de otros ecosistemas (vLLM, TensorRT-LLM) de forma cuantitativa; el autor recomienda comparar `--spec mtp` frente a `--spec dmtp` en los propios prompts del usuario.

## Limitaciones y advertencias

- El artefacto funciona unicamente en NInfer-all (fork de WaveCut); el NInfer upstream no lo soporta.
- No puede generar texto por si mismo: necesita el modelo objetivo Qwen4-35B-A3B y el bloque MTP nativo del objetivo.
- Requiere el motor NInfer-all, la tabla de n-gramas BF16 (opcional pero recomendada) y los archivos del objetivo UD-IQ4_XS; no corresponde a un despliegue estandar en vLLM, llama.cpp, Ollama o TGI.
- Compatibilidad limitada: solo texto en una GPU, sin Vision, adaptadores de bucle ni copy drafting segun la model card.
- El borrador DMTP solo es beneficioso si el objetivo acepta suficientes tokens para amortizar el computo extra; en conversaciones cortas el autor recomienda empezar con MTP nativo (`--spec mtp --draft-tokens 2`).
- Concurrencia: con 2 solicitudes activas se reparten hasta 3 borradores cada una; con 3-4 solicitudes solo se genera el token del MTP; con 5 o mas se decodifica de forma normal, por lo que la aceleracion desaparece en alta concurrencia.
- El contexto maximo de 262.144 posiciones esta sujeto a memoria disponible; el KV del borrador consume 80 MiB por secuencia a 32.768 posiciones.
- Licencia Apache 2.0 permite uso comercial y modificacion; no obstante, el proyecto de tooling depende de un fork mantenido por un solo autor que declara buscar patrocinadores para costear sus alquileres de GPU, lo que constituye un riesgo de mantenimiento a largo plazo.
- No hay datos publicados sobre sesgos, riesgo de alucinacion o evaluacion multilingue del borrador; al ser un draft model, los sesgos y alucinaciones provienen predominantemente del modelo objetivo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/WaveCut/Qwen4-35B-A3B-DMTP-NInfer.all
- Modelo base: https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Modelo objetivo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo cuantizado UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Tabla de n-gramas BF16: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4 (cuda12.9 para Pascal y Volta)
- Contacto del autor: https://selit.ski/#contact
