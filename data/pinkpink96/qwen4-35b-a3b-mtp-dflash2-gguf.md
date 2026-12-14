# pinkpink96/Qwen4-35B-A3B-MTP-DFlash2-GGUF

## Resumen

Qwen4-35B-A3B-MTP-DFlash2-GGUF es un repositorio de modelos borrador (draft models) para decodificación especulativa sobre Qwen4-35B-A3B, el modelo MoE de 35B parámetros del equipo Qwen. No contiene un modelo conversacional: cada fichero es un drafter que propone los siguientes tokens y el modelo principal los verifica, de modo que la decodificación especulativa acelera la generación sin alterar el conocimiento del modelo base.

El repositorio, publicado por el usuario pinkpink96 el 14 de diciembre de 2026, empaqueta tres ficheros GGUF: dos exportaciones del bloque MTP (multi-token prediction) propio de Qwen4-35B-A3B en Q4_K y Q8_0, y una cuantización Q8_0 del drafter DFlash2 de RadixArk. Los tres están pensados para usarse con llama.cpp o con Citron como motores de inferencia con soporte de decodificación especulativa.

Su relevancia es práctica: la decodificación especulativa es una de las pocas técnicas que reduce la latencia de generación sin sacrificar calidad, y este repositorio ofrece los drafters ya convertidos y cuantizados, evitando al usuario tener que ejecutar el pipeline de conversión y cuantización a mano. El tamaño total del repositorio es de 3,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos borrador para decodificación especulativa sobre Qwen4-35B-A3B (MoE); bloque MTP propio y drafter DFlash2 independiente |
| Parametros totales | 395.158.784 (metadatos del Hub, agregado de los ficheros) |
| Parametros activos | no disponible (el modelo base Qwen4-35B-A3B es MoE con 3B activos, pero este repositorio no contiene los pesos del modelo principal) |
| Longitud de contexto | no disponible como propiedad del drafter; en las pruebas del autor se usó un contexto de 262.144 tokens sobre el modelo base |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (bloque MTP); Q8_0 con tablas selector en BF16 (DFlash2) |
| Idiomas soportados | no disponible (el autor indica que ambos drafters rinden peor en prosa no inglesa) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: exporta y cuantiza componentes existentes. El bloque MTP es una capa adicional de Qwen4-35B-A3B que lee el estado oculto del tronco y predice tokens más adelante; los dos ficheros `mtp-*` contienen únicamente ese bloque (32 tensores: `blk.40.*` más las matrices de embedding y salida que utiliza), exportados el 13 de diciembre de 2026 desde el checkpoint con el bloque actualizado por el equipo Qwen el 7 de diciembre de 2026. La conversión se hizo con `convert_hf_to_gguf.py --mtp` y una cuantización selectiva por tipo de tensor (Q8_0 para `hc_` e `indexer`, Q4_K para FFN, atención y `eh_proj`).

El segundo drafter, DFlash2, es un modelo pequeño independiente entrenado por RadixArk para proponer tokens a Qwen4-35B-A3B. Este repositorio parte de la conversión BF16 a GGUF de gufo-org y la cuantiza a Q8_0 manteniendo las tablas `selector_` en BF16. En ambos casos la innovación es la decodificación especulativa: el drafter propone varios tokens y el modelo principal los verifica en paralelo, aceptando el prefijo correcto. El autor reporta que, en una prueba con llama.cpp, el 83 % de los tokens propuestos por el bloque MTP actualizado fueron aceptados, frente al 60 % del bloque de una conversión anterior; se trata de un único prompt y debe leerse como orientación, no como benchmark.

## Capacidades

- Aceleración de la generación de Qwen4-35B-A3B mediante decodificación especulativa; no genera texto de forma autónoma.
- Dos modos de drafting: bloque MTP nativo del modelo (`--spec-type draft-mtp` en llama.cpp) y drafter DFlash2 (`--spec-type draft-dflash2`).
- Integración con llama.cpp mediante `llama-server -md <fichero>` y con Citron mediante `--draft`.
- El bloque MTP mantiene una tasa de aceptación alta en documentos largos (hasta 213 tokens/s en el caso de seguimiento sobre un documento de 49K tokens).
- DFlash2 destaca en generación corta de código (164 tokens/s en la prueba del autor).
- No soporta tool calling, agentes, visión ni audio por sí mismo: esas capacidades dependen del modelo base Qwen4-35B-A3B.
- Rendimiento reducido en prosa no inglesa (unos 60 tokens/s en texto sueco en la prueba del autor).

## Casos de uso

- Servicio de chat de baja latencia: desplegar Qwen4-35B-A3B en llama.cpp con el bloque MTP Q4_K como drafter para reducir el tiempo hasta el primer token útil en respuestas conversacionales, manteniendo la calidad del modelo principal.
- Asistente de código en IDE: usar DFlash2 Q8_0 como drafter, ya que fue el más rápido en generación corta de código (164 frente a 135 tokens/s del MTP Q4_K en la prueba del autor), lo que se traduce en menor latencia percibida al completar fragmentos.
- Resumen de documentos largos: emplear el bloque MTP Q4_K con contextos de cientos de miles de tokens, donde el autor midió 136 tokens/s en resumen de un documento de 49K tokens y 213 tokens/s en preguntas de seguimiento.
- Procesamiento por lotes de documentación técnica: combinar el modelo base con el drafter MTP para aumentar el throughput agregado en pipelines de generación masiva, aceptando que la ganancia depende del contenido.
- Despliegue en hardware de consumo: el drafter DFlash2 Q8_0 ocupa 551 MB y el MTP Q4_K 1,21 GB, por lo que caben junto al modelo base cuantizado en GPUs de 16 GB como la Radeon RX 9060 XT usada en las pruebas.
- Evaluación comparativa de drafters: usar los tres ficheros para medir tasas de aceptación y velocidad en un corpus propio antes de fijar la configuración de producción, dado que el autor advierte que ninguno gana en todos los escenarios.

## Benchmarks y rendimiento

El autor publica una tabla de tokens por segundo medida con Citron sobre una Radeon RX 9060 XT (16 GB), con cuantización de 3 bits del modelo base y contexto de 262.144 tokens. Son ejecuciones únicas, por lo que las diferencias pequeñas no son significativas. Sin drafter, la misma configuración produjo unos 81 tokens/s.

| Peticion | DFlash2 Q8_0 | MTP Q4_K |
|---|---:|---:|
| Código corto, greedy | 164 | 135 |
| Prosa corta con razonamiento | 98 | 104 |
| Documento de 49K tokens, resumen | 106 | 136 |
| Documento de 49K tokens, seguimiento | 160 | 213 |
| Documento de 243K tokens, pregunta | 106 | 106 |

Además, el autor señala que el fichero MTP Q8_0 fue más lento que el Q4_K en esa GPU de 16 GB, porque su mayor consumo de memoria expulsó más parte del modelo de la VRAM, y que ambos drafters rinden peor en prosa no inglesa (unos 60 tokens/s en sueco). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para estos ficheros, ya que no son modelos de lenguaje evaluables de forma independiente.

## Requisitos de hardware

- VRAM del drafter: 551 MB (DFlash2 Q8_0), 1,21 GB (MTP Q4_K) y 2,01 GB (MTP Q8_0); a esto se suma la memoria del modelo base Qwen4-35B-A3B cuantizado.
- GPU de referencia del autor: Radeon RX 9060 XT de 16 GB, suficiente para el modelo base en 3 bits más cualquiera de los drafters, aunque con el MTP Q8_0 parte del modelo sale de VRAM y baja el rendimiento.
- GPU recomendadas: no disponible en la información proporcionada; por el perfil de memoria, tarjetas de 16 GB o más permiten ejecutar modelo y drafter juntos.
- Cabe en GPU de consumo: sí, al menos con cuantizaciones bajas del modelo base en tarjetas de 16 GB; el drafter por sí solo ocupa menos de 2,1 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `-md` y `--spec-type draft-mtp` o `draft-dflash2`) y Citron (con `--draft`; el MTP requiere una compilación con soporte de MTP).
- Throughput estimado: entre 98 y 213 tokens/s según escenario y drafter en la configuración del autor, frente a unos 81 tokens/s sin drafter.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| MTP Q4_K (este repo) | Bloque MTP de Qwen4-35B-A3B | 1,21 GB | depende del modelo base | 135-213 tokens/s en las pruebas del autor | Apache 2.0 |
| MTP Q8_0 (este repo) | Bloque MTP de Qwen4-35B-A3B | 2,01 GB | depende del modelo base | más lento que Q4_K en GPU de 16 GB | Apache 2.0 |
| DFlash2 Q8_0 (este repo) | Drafter independiente de RadixArk | 551 MB | depende del modelo base | 98-164 tokens/s en las pruebas del autor | Apache 2.0 |
| DFlash2 BF16 (gufo-org) | Drafter independiente en BF16 | no disponible | depende del modelo base | no disponible | Apache 2.0 |

No se dispone de datos de otros drafters comparables en la información proporcionada.

## Limitaciones y advertencias

- Ningún fichero es un modelo conversacional: requieren Qwen4-35B-A3B como modelo principal y un motor con soporte de decodificación especulativa.
- Las cifras de rendimiento provienen de una sola ejecución por escenario en una GPU concreta; el propio autor advierte que las diferencias pequeñas no son significativas.
- La tasa de aceptación del 83 % frente al 60 % se midió con un único prompt y no constituye un benchmark.
- Rendimiento notablemente inferior en prosa no inglesa (unos 60 tokens/s en sueco), lo que limita su uso en despliegues multilingües.
- El MTP Q8_0 puede degradar el rendimiento frente al Q4_K en GPUs con poca VRAM al desplazar parte del modelo base fuera de la memoria de vídeo.
- El bloque MTP se actualizó el 7 de diciembre de 2026 sin cambiar los pesos principales; conversiones anteriores pueden tener una tasa de aceptación menor.
- Riesgo de alucinación y sesgos: dependen íntegramente del modelo base Qwen4-35B-A3B, no de los drafters.
- Licencia Apache 2.0, que permite uso comercial; deben conservarse los avisos de `LICENSE` y `NOTICE` y la atribución a Qwen, RadixArk y gufo-org.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de los ficheros más allá de los SHA-256 publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pinkpink96/Qwen4-35B-A3B-MTP-DFlash2-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Conversión GGUF de DFlash2 por gufo-org: https://huggingface.co/gufo-org/Qwen4-35B-A3B-DFlash2-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Citron: https://github.com/kazuho/citron
