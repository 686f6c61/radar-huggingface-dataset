# ponzles/Qwen4-35B-A3B-DFlash2-Q4_K_M-MIX-GGUF

## Resumen

Qwen4-35B-A3B-DFlash2-Q4_K_M-MIX-GGUF es una cuantizacion GGUF en formato Q4_K_M publicada por el usuario ponzles, derivada del modelo base Qwen/Qwen4-35B-A3B y del drafter RadixArk/Qwen4-35B-A3B-Dflash2. Se trata de un modelo borrador (draft model) pensado para decodificacion especulativa en llama.cpp y LM Studio: el modelo completo genera candidatos que el modelo principal verifica, acelerando la inferencia sin degradar la calidad de salida.

El nombre indica una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite un rendimiento de un modelo de ese orden con un coste computacional cercano al de un modelo de 3B. La cuantizacion Q4_K_M reduce el peso del repositorio a 1,7 GB, adecuada para equipos de consumo con GPU de 8-12 GB de VRAM.

Su relevancia actual radica en que facilita la decodificacion especulativa local sin necesidad de infraestructura de servidor: el drafter y el modelo principal comparten base y pueden ejecutarse con llama.cpp y LM Studio, reduciendo la latencia en generacion de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun el nombre del modelo (A3B) |
| Parametros totales | 35B (segun nombre); 395.158.784 en metadatos del Hub (pesos cuantizados) |
| Parametros activos | ~3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 1,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B; drafter: RadixArk/Qwen4-35B-A3B-Dflash2 |
| Pipeline | text-generation |
| Descargas | 8.369 |
| Likes | 1 |
| Creado | 2026-12-05 |
| Actualizado | 2026-12-20 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento. Por el nombre del modelo y las etiquetas (qwen4, dflash2, speculative-decoding, draft-model), se trata de un modelo MoE con 35B de parametros totales y aproximadamente 3B activos, disenado como borrador para decodificacion especulativa junto con el modelo principal Qwen4-35B-A3B. El drafter RadixArk/Qwen4-35B-A3B-Dflash2 es la base especifica sobre la que se ha aplicado la cuantizacion Q4_K_M.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia decodificacion especulativa que motiva el modelo.

## Capacidades

- Generacion de texto conversacional (etiqueta conversational en la model card).
- Decodificacion especulativa como modelo borrador: genera candidatos que el modelo principal verifica para acelerar la inferencia.
- Compatible con endpoints (etiqueta endpoints_compatible).
- Cuantizacion GGUF lista para llama.cpp y LM Studio.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes y multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia local con llama.cpp: el modelo actua como drafter en un pipeline de decodificacion especulativa junto con Qwen4-35B-A3B, reduciendo la latencia por token en estaciones de trabajo con GPU de consumo.
- Despliegue en LM Studio: al ser un GGUF Q4_K_M de 1,7 GB, puede cargarse directamente en LM Studio para pruebas de generacion de texto conversacional en equipos con 8-12 GB de VRAM.
- Prototipado de asistentes conversacionales: la etiqueta conversational y el pipeline text-generation permiten integrarlo en prototipos de chat multi-turno antes de pasar a produccion con el modelo principal.
- Evaluacion de pipelines de decodificacion especulativa: util para investigadores que quieran medir el factor de aceleracion del drafter frente al modelo base en distintos prompts y longitudes de salida.
- Integracion en endpoints compatibles: la etiqueta endpoints_compatible facilita su exposicion mediante servidores compatibles con la API de OpenAI para pruebas internas.
- Experimentacion con cuantizacion Q4_K_M: permite comparar la calidad y velocidad de la cuantizacion Q4_K_M frente a otras precisiones del mismo drafter en tareas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB para el archivo Q4_K_M de 1,7 GB, mas el overhead de contexto y el modelo principal en caso de decodificacion especulativa.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPU de consumo con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070).
- Cabe en GPU de consumo: si, dado el tamano de 1,7 GB del archivo GGUF.
- Opciones de despliegue: llama.cpp y LM Studio (segun las etiquetas de la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ponzles/Qwen4-35B-A3B-DFlash2-Q4_K_M-MIX-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF Q4_K_M | Drafter cuantizado para decodificacion especulativa |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Modelo base principal |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Drafter original sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo borrador (drafter) para decodificacion especulativa; su uso aislado como modelo generativo no esta documentado y puede no ofrecer la calidad del modelo principal.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al drafter original; no se han publicado evaluaciones de impacto en la tasa de aceptacion de tokens.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de los modelos base (Qwen/Qwen4-35B-A3B y RadixArk/Qwen4-35B-A3B-Dflash2), cuya licencia no se detalla en la informacion disponible.
- El repositorio tiene solo 1 like y 8.369 descargas; no hay evidencia publica de validacion en produccion.
- La model card incluye principalmente estilos CSS y metadatos, sin documentacion tecnica sustantiva sobre el proceso de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Qwen4-35B-A3B-DFlash2-Q4_K_M-MIX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
