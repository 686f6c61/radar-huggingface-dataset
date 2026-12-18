# WaveCut/Qwen4-35B-A3B-DMTP-NInfer.all

## Resumen

Qwen4-35B-A3B-DMTP-NInfer.all es un modelo borrador (draft model) de 684,5 MiB en BF16 publicado por el usuario WaveCut para el motor de inferencia NInfer-all, un fork de NInfer. No es un modelo generativo autonomo: se carga junto a Qwen4-35B-A3B para acelerar la decodificacion especulativa, proponiendo hasta siete tokens por ronda que el modelo objetivo verifica despues. Su funcion es reducir la latencia de generacion en continuaciones predecibles, como JSON estructurado o traducciones largas.

El artefacto deriva del modelo base Piggy12/Qwen4-35B-A3B-dmtp y se distribuye bajo licencia Apache 2.0 en formato propietario `.ninfer` (v3), con 395 descargas y 2 likes en el momento de la consulta. La model card advierte explicitamente de que solo funciona en NInfer-all: el NInfer upstream no lo soporta, y el autor recomienda instalarlo desde sus releases de GitHub o usar la imagen Docker `ghcr.io/iamwavecut/ninfer-all`.

Su relevancia actual radica en que implementa una variante de decodificacion especulativa (DMTP, con etiquetas think y MTP nativo del objetivo) que amplia el borrador nativo de 2 tokens hasta 7, a costa de 684,5 MiB adicionales de pesos y 80 MiB de KV de borrador por secuencia a 32.768 posiciones. Es una pieza de infraestructura de inferencia, no un modelo para evaluar por sus capacidades linguisticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificacion especulativa sobre Qwen4-35B-A3B (objetivo de 40 capas, cuatro flujos, vocabulario de 248.320 tokens) |
| Parametros totales | no disponible (peso en disco: 684,5 MiB en BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262.144 posiciones, sujeto a memoria disponible |
| Tipos de cuantizacion | BF16 (unico formato publicado para este artefacto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (v3), libreria `ninfer` |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa disenado para el motor NInfer-all. El bloque MTP del modelo objetivo propone el primer token; a partir de ese token, el estado oculto que lo predijo, el ultimo token emitido y caracteristicas del objetivo, el borrador predice hasta seis tokens adicionales en paralelo. El objetivo verifica la cadena completa y solo los tokens aceptados y su propia salida entran en el historial confirmado. La longitud de borrador configurable va de `--draft-tokens 2` a `7` (incluido el primer token), con valor por defecto 7.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el artefacto esta "hecho y probado para NInfer-all" y que el modelo objetivo aporta el bloque MTP; el borrador no puede generar texto por si solo. La configuracion soportada exige un objetivo Qwen4-35B-A3B de cuatro flujos, 40 capas, vocabulario de 248.320 tokens, MTP nativo, embeddings en dispositivo y cabeza de salida completa, con entrada de texto en una sola GPU y sin Vision, adaptadores de bucle ni copy drafting.

## Capacidades

- Decodificacion especulativa: propone hasta 7 tokens por ronda (incluido el primero) que el modelo objetivo verifica.
- Aceleracion de continuaciones predecibles: la model card recomienda usarlo en JSON estructurado y traducciones largas.
- Integracion con MTP nativo del objetivo: el primer token lo propone el bloque MTP del modelo objetivo.
- Gestion de concurrencia: hasta 8 slots; con dos peticiones activas se permiten hasta 3 borradores cada una, con tres o cuatro solo se usa el token MTP, y con cinco o mas el motor decodifica de forma normal.
- Contexto largo: soporta hasta 262.144 posiciones segun memoria disponible.
- No genera texto de forma autonoma: es un overlay que requiere el modelo objetivo y, opcionalmente, una tabla de n-gramas.
- No soporta Vision, adaptadores de bucle ni copy drafting en la configuracion soportada.

## Casos de uso

- Servicio de generacion de JSON estructurado: el borrador propone cadenas de hasta 7 tokens en campos predecibles y el objetivo verifica; la model card lo recomienda explicitamente para este tipo de continuaciones.
- Traduccion automatica de documentos largos: en traducciones con vocabulario y estructura repetitivos, el borrador amortiza su coste computacional si el objetivo acepta suficientes tokens.
- Inferencia de baja latencia con un unico slot: la configuracion de ejemplo usa `--max-concurrency 1` en una sola GPU, adecuada para servicios con peticiones secuenciales.
- Despliegue en produccion con NInfer-all: se carga con `--spec dmtp --draft-model` junto al objetivo UD-IQ4_XS y la tabla de n-gramas BF16, manteniendo el archivo de objetivo y la tabla existentes.
- Evaluacion comparativa de modos de decodificacion: permite comparar DMTP (7 borradores) frente a MTP nativo (`--spec mtp --draft-tokens 2`) y sin borrador (`--spec none`) sobre los mismos prompts.
- Experimentacion en investigacion sobre decodificacion especulativa: el artefacto referencia el paper arXiv:2611.37561 y sirve como implementacion de referencia de DMTP sobre Qwen4-35B-A3B.
- Servicios con contexto largo: al soportar hasta 262.144 posiciones con 80 MiB de KV de borrador por secuencia a 32.768 posiciones, es viable en tareas de resumen o analisis de documentos extensos siempre que la memoria lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones realizadas en Linux con una GeForce RTX 4090 de 24 GB a 450 W, CUDA 12.9.2, perfil de dispositivo calibrado, un servidor caliente por modo, decodificacion greedy, dos borradores MTP nativos o siete borradores DMTP, pero el texto disponible se corta antes de mostrar los resultados numericos.

## Requisitos de hardware

- VRAM adicional para el borrador: 684,5 MiB de pesos y 80 MiB de KV de borrador por secuencia a 32.768 posiciones, mas snapshots y espacio de trabajo.
- GPU de referencia en las mediciones del autor: GeForce RTX 4090 de 24 GB a 450 W con CUDA 12.9.2.
- Cabe en GPU de consumo: si, el borrador en BF16 ocupa 684,5 MiB, aunque el modelo objetivo Qwen4-35B-A3B (en cuantizacion UD-IQ4_XS en el ejemplo) determina el requisito real de VRAM.
- Despliegue: motor NInfer-all (fork de NInfer), disponible en releases de GitHub o como imagen Docker `ghcr.io/iamwavecut/ninfer-all`; el NInfer upstream no lo soporta.
- Configuracion de ejemplo: `ninfer-serve` con `--spec dmtp --draft-model`, `--max-context 8192`, `--max-concurrency 1`, `--prefill-chunk 512`, `--kv-dtype int8`, tabla de n-gramas BF16 y objetivo UD-IQ4_XS.
- Latencia y throughput estimados: no disponible (las mediciones del autor no aparecen completas en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Rol | Parametros / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DMTP-NInfer.all | Borrador DMTP para decodificacion especulativa | 684,5 MiB en BF16 | Hasta 262.144 posiciones | Apache 2.0 | Hugging Face, solo NInfer-all |
| Qwen4-35B-A3B (objetivo) | Modelo generativo objetivo | 35B totales, A3B activos (segun nombre) | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| MTP nativo del objetivo | Borrador nativo integrado | Incluido en el objetivo | El del objetivo | La del objetivo | Incluido en el objetivo |
| Piggy12/Qwen4-35B-A3B-dmtp | Modelo base del que deriva este artefacto | No disponible | No disponible | No disponible | Hugging Face |

La comparativa relevante es funcional: DMTP frente al MTP nativo del objetivo. La model card senala que DMTP conviene en continuaciones predecibles (JSON, traducciones largas) y que el MTP nativo es preferible en conversaciones cortas, ya que un borrador mas largo solo compensa si el objetivo acepta suficientes tokens para amortizar el computo extra.

## Limitaciones y advertencias

- No es un modelo autonomo: no puede generar texto por si solo y requiere Qwen4-35B-A3B con MTP nativo como objetivo.
- Dependencia de un fork: solo funciona en NInfer-all; el NInfer upstream no lo soporta.
- Restricciones de configuracion: solo admite texto en una GPU, sin Vision, adaptadores de bucle ni copy drafting, y requiere un objetivo de cuatro flujos, 40 capas, vocabulario de 248.320 tokens, embeddings en dispositivo y cabeza de salida completa.
- Concurrencia limitada: con tres o cuatro peticiones activas solo se usa el token MTP, y con cinco o mas el motor decodifica de forma normal, perdiendo la ventaja del borrador.
- Coste de memoria adicional: 684,5 MiB de pesos mas 80 MiB de KV de borrador por secuencia a 32.768 posiciones, ademas de snapshots y espacio de trabajo.
- El borrador no siempre compensa: la propia model card recomienda comparar DMTP y MTP nativo sobre los prompts propios antes de adoptarlo.
- Sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada; al ser un borrador verificado por el objetivo, los tokens no aceptados se descartan.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto depende de un motor fork especifico y de un modelo objetivo cuya licencia no se detalla en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-DMTP-NInfer.all
- Modelo base: https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Modelo objetivo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo UD-IQ4_XS con bloque MTP: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Tabla de n-gramas BF16: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Release compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Paper referenciado en tags: arXiv:2611.37561
- Contacto del autor para patrocinio: https://selit.ski/#contact
