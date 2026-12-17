# WaveCut/Qwen4-35B-A3B-DMTP-NInfer-v3

## Resumen

Qwen4-35B-A3B-DMTP-NInfer-v3 es un modelo borrador (draft model) de 684,5 MiB en BF16 desarrollado por WaveCut para su fork NInfer-all del motor de inferencia NInfer. No es un modelo generativo autonomo: se carga junto al modelo objetivo Qwen4-35B-A3B para acelerar la decodificacion especulativa mediante el mecanismo DMTP (Draft Multi-Token Prediction), proponiendo hasta siete tokens por ronda que el modelo objetivo verifica en paralelo.

El artefacto se distribuye en el formato propietario `.ninfer` y requiere NInfer-all, ya que el NInfer original no lo soporta. Su relevancia practica es acotada pero concreta: permite reducir la latencia de decodificacion de un modelo MoE de 35B parametros totales con 3B activos sobre una unica GPU consumer (RTX 4090 de 24 GB), un escenario de despliegue muy extendido.

La arquitectura subyacente es la del modelo base Piggy12/Qwen4-35B-A3B-dmtp, un Qwen4-35B-A3B de cuatro flujos, 40 capas y vocabulario de 248.320 tokens, con MTP nativo. El borrador reutiliza el estado oculto y caracteristicas del objetivo para predecir la cadena de tokens candidatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model para decodificacion especulativa DMTP sobre Qwen4-35B-A3B (transformer MoE de 40 capas, 4 flujos) |
| Parametros totales | No disponible (pesos de 684,5 MiB en BF16) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 262.144 posiciones, sujeto a memoria disponible |
| Tipos de cuantizacion | BF16 (el draft); el modelo objetivo se distribuye en UD-IQ4_XS |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer-all) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa que se acopla al bloque MTP nativo del objetivo. El bloque MTP del modelo objetivo propone el primer token; el borrador DMTP toma ese token, el estado oculto que lo predijo, el ultimo token emitido y caracteristicas del objetivo para predecir hasta seis tokens adicionales en paralelo. El objetivo verifica la cadena completa y solo los tokens aceptados y la salida propia del objetivo entran en el historial comprometido.

La configuracion soportada es estricta: objetivo Qwen4-35B-A3B de cuatro flujos, 40 capas, vocabulario de 248.320 tokens, MTP nativo, embeddings en dispositivo y cabeza de salida completa; entrada de solo texto en una GPU, sin Vision, adaptadores de bucle ni copy drafting. La longitud de borrador configurable va de `--draft-tokens 2` a `7` (incluido el primer token), con valor por defecto 7. La concurrencia maxima es de 8 slots: con dos peticiones activas se pueden generar hasta 3 borradores cada una; con tres o cuatro solo se usa el token MTP; con cinco o mas el motor decodifica de forma normal. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa en cadenas de hasta siete tokens por ronda.
- Aceleracion de continuaciones predecibles como JSON estructurado o traducciones largas.
- Verificacion delegada en el modelo objetivo: el borrador no genera texto de forma autonoma.
- Integracion con tabla de n-gramas BF16 opcional para el motor NInfer-all.
- Soporte de contexto largo en el objetivo (hasta 262.144 posiciones), con 80 MiB de KV de borrador por secuencia a 32.768 posiciones.
- No soporta Vision, adaptadores de bucle ni copy drafting en la configuracion probada.
- No dispone de tool calling, agentes ni capacidades multilingues propias: hereda las del modelo objetivo.

## Casos de uso

- Aceleracion de servidores de inferencia con Qwen4-35B-A3B: cargar el borrador junto al objetivo con `--spec dmtp` para reducir la latencia de decodificacion en una RTX 4090 de 24 GB, donde el modelo objetivo cuantizado a UD-IQ4_XS cabe junto al borrador de 684,5 MiB.
- Generacion de JSON estructurado en produccion: en tareas de salida muy predecible (esquemas fijos, extraccion de campos), la tasa de aceptacion del borrador es mayor y el coste adicional de computo se amortiza.
- Traduccion automatica de documentos largos: las continuaciones linguisticas predecibles permiten cadenas de borrador largas con alta aceptacion, aprovechando el contexto de hasta 262.144 posiciones del objetivo.
- Despliegue en una unica GPU consumer: el borrador anade solo 684,5 MiB de pesos y 80 MiB de KV por secuencia a 32.768 posiciones, lo que lo hace viable en entornos con VRAM limitada.
- Evaluacion comparativa de estrategias de decodificacion: el autor recomienda comparar DMTP frente a MTP nativo (`--spec mtp --draft-tokens 2`) y sin borrador (`--spec none`) sobre los prompts propios del usuario.
- Servicio de baja concurrencia con latencia critica: con uno o dos slots activos el borrador puede proponer hasta tres tokens por peticion, el escenario donde el mecanismo rinde mejor.
- Pipelines de investigacion sobre decodificacion especulativa: el artefacto sirve como referencia reproducible para estudiar el compromiso entre longitud de borrador, tasa de aceptacion y throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones realizadas en Linux con GeForce RTX 4090 de 24 GB a 450 W y CUDA 12.9.2, con perfil de dispositivo calibrado y una ejecucion en caliente, pero los valores numericos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM del borrador: 684,5 MiB de pesos en BF16 mas 80 MiB de KV de borrador por secuencia a 32.768 posiciones, mas snapshots y espacio de trabajo.
- VRAM total: la del modelo objetivo Qwen4-35B-A3B en UD-IQ4_XS mas el borrador; el ejemplo de la model card usa una unica GPU.
- GPU probada: GeForce RTX 4090 de 24 GB a 450 W, CUDA 12.9.2.
- Cabe en GPU consumer: si, en RTX 4090 de 24 GB junto al objetivo cuantizado.
- Despliegue: exclusivamente mediante NInfer-all (`ninfer-serve`), disponible en releases de GitHub o en la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Parametros de servidor del ejemplo: `--max-context 8192 --max-concurrency 1 --prefill-chunk 512 --kv-dtype int8`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Motor | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-DMTP-NInfer-v3 | Borrador DMTP | 684,5 MiB BF16 | 262.144 (objetivo) | Apache 2.0 | NInfer-all | Hugging Face, 199 descargas |
| Qwen4-35B-A3B-DMTP-NInfer-all | Borrador DMTP (variante) | No disponible | 262.144 (objetivo) | Apache 2.0 | NInfer-all | Hugging Face |
| Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all | Modelo objetivo cuantizado | No disponible | 262.144 | Apache 2.0 | NInfer-all | Hugging Face |
| Qwen4-35B-A3B (Qwen) | Modelo objetivo | 35B totales / 3B activos | No disponible | No disponible | Multiples | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El borrador no puede generar texto por si solo: requiere el modelo objetivo Qwen4-35B-A3B y la tabla de n-gramas opcional.
- Dependencia de un fork: solo funciona con NInfer-all; el NInfer original no lo soporta.
- El soporte DMTP se probo en una build de desarrollo; la release publica de NInfer-all del 13 de diciembre de 2026 (2026-12-13.5) no lo incluye. Hay que verificar con `ninfer-serve --help` que `dmtp` aparece bajo `--spec`; si no, usar MTP nativo.
- Configuracion restringida: solo texto en una GPU, sin Vision, adaptadores de bucle ni copy drafting.
- El borrador largo solo compensa si el objetivo acepta suficientes tokens para amortizar el computo extra; en conversaciones cortas el autor recomienda MTP nativo.
- Concurrencia limitada: con tres o cuatro peticiones activas solo se usa el token MTP y con cinco o mas se decodifica de forma normal.
- Riesgo de alucinacion: no aplica directamente al borrador, pero los tokens rechazados por el objetivo se descartan; la calidad final depende del modelo objetivo.
- Sesgos e idiomas: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el formato `.ninfer` y el motor NInfer-all condicionan la portabilidad.
- El autor solicita patrocinio para financiar las GPU de NInfer-all; no es una limitacion tecnica, pero afecta a la sostenibilidad del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-DMTP-NInfer-v3
- Modelo base: https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Modelo objetivo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo cuantizado UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Tabla de n-gramas BF16: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Borrador DMTP NInfer-all: https://huggingface.co/WaveCut/Qwen4-35B-A3B-DMTP-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Contacto para patrocinio: https://selit.ski/#contact
- Paper referenciado (arXiv:2611.37561): https://arxiv.org/abs/2611.37561
