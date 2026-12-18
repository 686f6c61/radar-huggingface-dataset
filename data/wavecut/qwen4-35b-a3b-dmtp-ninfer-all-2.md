# WaveCut/Qwen4-35B-A3B-DMTP-NInfer-all

## Resumen

Qwen4-35B-A3B-DMTP-NInfer-all es un modelo borrador (draft model) en BF16 de 684,5 MiB publicado por WaveCut, diseñado para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B mediante decodificación especulativa. No es un modelo generativo autonomo: funciona como superposicion (overlay) que se carga junto al modelo objetivo en el motor NInfer-all, un fork del motor NInfer mantenido por el mismo autor.

El mecanismo DMTP (Draft Model Token Prediction) combina el bloque MTP nativo del modelo objetivo con el borrador para proponer hasta siete tokens por ronda, que el modelo objetivo verifica en paralelo. El objetivo declarado es mejorar el throughput en continuaciones predecibles, como JSON estructurado o traducciones largas, donde la tasa de aceptacion de tokens es alta.

Su relevancia actual es practica: la decodificación especulativa es una de las tecnicas mas extendidas para reducir la latencia de modelos MoE grandes, y este artefacto ofrece una implementacion concreta y medible para el ecosistema Qwen4. La licencia Apache 2.0 y el formato nativo `.ninfer` lo hacen reutilizable, aunque su uso esta restringido al fork NInfer-all.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificacion especulativa (DMTP); no disponible la arquitectura interna detallada |
| Parametros totales | No disponible (pesos BF16 de 684,5 MiB) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 262.144 posiciones, sujeto a memoria disponible |
| Tipos de cuantizacion | BF16 (pesos del borrador); el modelo objetivo admite UD-IQ4_XS, entre otros |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato nativo de NInfer v3) |

## Arquitectura y entrenamiento

El artefacto no es un transformer generativo independiente, sino un modelo borrador acoplado al bloque MTP nativo del objetivo. El bloque MTP del modelo objetivo propone el primer token; el borrador DMTP utiliza ese token, el estado oculto que lo predijo, el ultimo token emitido y caracteristicas del objetivo para predecir hasta seis tokens adicionales en paralelo. El objetivo verifica la cadena completa y solo los tokens aceptados y su propia salida entran en el historial confirmado.

El modelo objetivo al que acompana es Qwen4-35B-A3B en configuracion de cuatro flujos, 40 capas y vocabulario de 248.320 tokens, con MTP nativo, embeddings en dispositivo y cabeza de salida completa. El borrador se distribuye en BF16 y esta pensado para convivir con el archivo del objetivo y la tabla de n-gramas existentes sin modificarlos. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Decodificacion especulativa: propone hasta siete tokens por ronda (`--draft-tokens` de 2 a 7, con 7 por defecto), incluido el primero.
- Verificacion por el modelo objetivo: solo los tokens aceptados pasan al historial confirmado.
- Compatibilidad con el bloque MTP nativo del objetivo, que puede usarse como linea base.
- Soporte de concurrencia de hasta 8 slots; con dos peticiones activas se permiten hasta 3 borradores cada una, con tres o cuatro solo el token MTP, y con cinco o mas se decodifica de forma normal.
- Entrada exclusivamente de texto en una GPU, sin Vision, adaptadores de bucle ni copy drafting.
- No puede generar texto por si solo: requiere el modelo objetivo Qwen4-35B-A3B y el motor NInfer-all.

## Casos de uso

- Generacion de JSON estructurado: en continuaciones muy predecibles, como salidas JSON de esquema fijo, el borrador propone cadenas de hasta siete tokens que el objetivo acepta con alta probabilidad, reduciendo el numero de pasos de decodificacion.
- Traduccion de documentos largos: en traducciones con vocabulario y estructura repetitivos, la tasa de aceptacion del borrador tiende a ser alta, lo que amortiza el coste extra de computo.
- Servicio de inferencia con un solo slot: el ejemplo oficial arranca el servidor con `--max-concurrency 1` y `--max-context 8192`, un escenario adecuado para despliegues de baja concurrencia en una RTX 4090 de 24 GB.
- Comparacion de modos de decodificacion: permite medir en prompts propios la ganancia de DMTP frente a MTP nativo (`--spec mtp --draft-tokens 2`) y frente a decodificacion sin borrador (`--spec none`).
- Relleno de plantillas y generacion de codigo repetitivo: tareas con patrones sintacticos estables donde el borrador acierta varios tokens consecutivos.
- Evaluacion de motores de inferencia: util para investigadores que comparan el rendimiento de NInfer-all con otras implementaciones de decodificacion especulativa sobre Qwen4-35B-A3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card menciona mediciones de rendimiento en Linux con una GeForce RTX 4090 de 24 GB a 450 W, CUDA 12.9.2, perfil de dispositivo calibrado y un servidor caliente por modo, con decodificacion greedy, dos borradores MTP nativos o siete borradores DMTP, pero los valores concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM adicional del borrador: 684,5 MiB de pesos mas 80 MiB de KV del borrador por secuencia a 32.768 posiciones, ademas de snapshots y espacio de trabajo.
- GPU de referencia en las mediciones del autor: GeForce RTX 4090 de 24 GB a 450 W.
- Cabe en GPU de consumo: si, el borrador es ligero; el requisito dominante es el modelo objetivo Qwen4-35B-A3B, que debe caber en la misma GPU junto con el borrador, la tabla de n-gramas y la cache KV.
- Despliegue: exclusivamente mediante NInfer-all (fork de NInfer), desde sus releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer upstream no lo soporta.
- Contexto maximo configurable: hasta 262.144 posiciones, limitado por la memoria disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DMTP-NInfer-all | Borrador DMTP para decodificacion especulativa | 684,5 MiB (BF16) | Hasta 262.144 posiciones | Apache 2.0 | Hugging Face, solo NInfer-all |
| MTP nativo de Qwen4-35B-A3B | Borrador integrado en el objetivo | Incluido en el objetivo | El del objetivo | La del objetivo | Incluido en el modelo objetivo |
| Otros borradores de decodificacion especulativa | Borradores genericos | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: no genera texto por si solo y requiere Qwen4-35B-A3B como objetivo.
- Dependencia de motor: solo funciona en NInfer-all, fork mantenido por el autor; el NInfer upstream no lo soporta.
- Sin Vision ni adaptadores: la entrada se limita a texto en una GPU, sin Vision, adaptadores de bucle ni copy drafting.
- Concurrencia limitada: con tres o cuatro peticiones activas solo se propone el token MTP, y con cinco o mas se decodifica de forma normal, por lo que la ganancia desaparece bajo carga alta.
- La ganancia depende de la predecibilidad del texto: el propio autor recomienda MTP nativo para conversaciones cortas y DMTP para JSON estructurado o traducciones largas.
- Riesgo de alucinacion: no aplica directamente al borrador, pero los tokens aceptados pasan al historial confirmado del objetivo, por lo que la calidad final depende del modelo objetivo.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue practico queda condicionado a la disponibilidad y mantenimiento del fork NInfer-all.
- El autor solicita patrocinio para financiar las GPU de NInfer-all, lo que indica un proyecto con recursos limitados y posible riesgo de continuidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-DMTP-NInfer-all
- Modelo base: https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Modelo objetivo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo cuantizado UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Tabla de n-gramas BF16: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Build compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Contacto del autor: https://selit.ski/#contact
- Paper referenciado en tags: arxiv:2611.37561
