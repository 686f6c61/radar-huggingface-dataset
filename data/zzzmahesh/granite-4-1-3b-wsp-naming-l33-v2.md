# zzzmahesh/granite-4.1-3b-WSP-Naming-L33-v2

## Resumen

`granite-4.1-3b-WSP-Naming-L33-v2` es una edicion de pesos (weight-space programming, WSP) del modelo base `ibm-granite/granite-4.1-3b` de IBM, publicada por el usuario `zzzmahesh`. La modificacion sustituye 30.711 valores BF16 en tres proyecciones feed-forward de la capa 33 del transformer, con el objetivo de mejorar la fidelidad en la eleccion de nombres de funciones Python solicitados en el prompt. El resto de pesos del checkpoint original permanece sin cambios.

El modelo es relevante como ejemplo de edicion de modelos sin reentrenamiento completo: el autor reporta que, en un conjunto local de 16 operaciones Python con dos nombres solicitados cada una (32 prompts), el checkpoint base resolvia 20/32 bajo comprobaciones estrictas de nombre y comportamiento, mientras que esta variante resuelve 28/32 (nueve mejoras y una regresion). Con nombres alternativos unicos permitidos, la comparacion pasa a 27/32 frente a 28/32, lo que indica que el efecto es principalmente de fidelidad en el nombrado.

Se distribuye con licencia Apache 2.0, en formato safetensors para `transformers`, con 3.402.836.480 parametros y un tamano de repositorio de 6,8 GB. Es un artefacto de investigacion, no un modelo de proposito general validado en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `ibm-granite/granite-4.1-3b`); edicion WSP en capa 33 |
| Parametros totales | 3.402.836.480 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor indica cargar en la precision original) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos shards; repo de 6,8 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de `ibm-granite/granite-4.1-3b` (commit `c0650403e44e78ec0262dab1c90914c65b196c4e`) y aplica una edicion supervisada de espacio de pesos: se reemplazan 30.711 valores BF16 repartidos en tres proyecciones feed-forward de la capa 33. El autor indica que el segundo shard exportado coincide con el SHA-256 almacenado en la materializacion anterior y que todos los demas pesos no se modifican. Los cambios y las sumas de comprobacion de tensores estan documentados en `wsp.json`.

No se trata de un fine-tuning ni de un entrenamiento con RLHF/DPO: no hay datos sobre tokens de entrenamiento, composicion del dataset ni proceso de alineamiento. La intervencion se limita a una unica capa (L33), a diferencia de una release previa de dos capas con una intervencion distinta; las etiquetas de version distinguen artefactos y no implican mayor calidad. La carga se realiza con `transformers` en la precision original y en modo evaluacion, sin hooks de inferencia adicionales ni codigo remoto.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`), heredada del modelo base Granite 4.1 de 3B.
- Generacion de codigo Python: la edicion apunta especificamente a respetar nombres de funcion solicitados en el prompt.
- Fidelidad de nombrado en definiciones `def`: mejora medida de 20/32 a 28/32 en el conjunto local del autor bajo comprobaciones estrictas de nombre y comportamiento.
- Completado de prefijos de codigo con fence y `def` ya provistos en el prompt.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de funciones Python con nombres impuestos por convenciones de proyecto: el modelo completa definiciones `def` respetando el identificador solicitado, lo que resulta util en pipelines que generan codigo y aplican reglas de nombrado estrictas.
- Evaluacion de tecnicas de edicion de pesos: sirve como caso reproducible para comparar WSP de una capa frente a ediciones de dos capas y frente al checkpoint base, usando `wsp.json` y `comparison.json` como referencia.
- Investigacion en interpretabilidad y localizacion de capacidades: permite estudiar como tres proyecciones feed-forward de una capa concreta (L33) afectan a un comportamiento linguistico acotado como el nombrado de identificadores.
- Prototipado de asistentes de codigo en entornos de investigacion: con 3,4B de parametros y licencia Apache 2.0, puede desplegarse en GPU de consumo para experimentos de generacion de codigo con contexto de prompt controlado.
- Generacion de esqueletos de funciones en herramientas internas de documentacion o andamiaje: el modelo produce la firma `def nombre(...)` a partir de un prefijo, integrable en scripts de generacion de stubs.
- Banco de pruebas de regresion para ediciones de modelos: el autor recomienda probar con entradas propias antes de desplegar y conservar el checkpoint original para rollback, lo que encaja en flujos de validacion de artefactos editados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos son mediciones locales del autor:

| Prueba | Base | WSP dos capas (release previa) | L33-v2 |
|---|---|---|---|
| Resolucion estricta (16 operaciones x 2 nombres = 32) | 20/32 | no disponible | 28/32 |
| Resolucion con nombre unico alternativo permitido | no disponible | no disponible | 27/32 vs 28/32 |
| Comprobacion exacta de secuencia de siguiente token (32 prefijos) | no disponible | 0/32 | 0/32 |
| Comprobacion de prefijo decodificado (32 prefijos) | 23/32 | 32/32 | 32/32 |

El autor senala que la comparacion 20/32 frente a 28/32 corresponde a funciones ejecutables sin prefijo, y que la comprobacion de prefijo decodificado es una prueba separada. Estos resultados no establecen habilidad general de programacion ni fiabilidad financiera.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un modelo de 3,4B parametros en BF16 requiere aproximadamente 6,8 GB solo para pesos, mas overhead de activaciones y KV cache; el repositorio ocupa 6,8 GB.
- GPU recomendadas: no disponible. El autor no especifica hardware de referencia.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamano de pesos en BF16 seria ajustado en tarjetas de 8 GB y mas holgado en 12-24 GB, pero no hay datos del autor que lo verifiquen.
- Opciones de despliegue: `transformers` en la precision original y modo evaluacion, sin hooks adicionales ni codigo remoto. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zzzmahesh/granite-4.1-3b-WSP-Naming-L33-v2` | 3,4B | no disponible | 28/32 en prueba local de nombrado | Apache 2.0 | Hugging Face, 79 descargas |
| `ibm-granite/granite-4.1-3b` (base) | 3,4B | no disponible | 20/32 en la misma prueba local | Apache 2.0 | Hugging Face (modelo oficial de IBM) |
| `zzzmahesh/granite-4.1-3b-weight-edited` (WSP de dos capas) | 3,4B | no disponible | 0/32 en comprobacion exacta; 32/32 en prefijo decodificado | Apache 2.0 | Hugging Face (release previa del mismo autor) |

No se dispone de datos para comparar con otros modelos de 3B de la misma categoria (por ejemplo, familias Llama o Qwen) en esta informacion.

## Limitaciones y advertencias

- Las mediciones son locales y con reglas de puntuacion definidas por el autor; no demuestran habilidad general de codigo ni comportamiento en otras cargas de trabajo.
- El autor recomienda explicitamente probar con entradas propias antes de desplegar y conservar el checkpoint original para rollback.
- La edicion afecta solo a la capa 33; el resto del comportamiento del modelo es el del base, con sus sesgos y riesgos de alucinacion no evaluados aqui.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados y longitud de contexto: no disponibles; no se debe asumir cobertura multilingue.
- La modificacion es independiente y no implica respaldo de los autores originales de Granite.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto es de investigacion y no ha sido validado para produccion.
- No hay pesos cuantizados publicados ni integracion documentada con motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/granite-4.1-3b-WSP-Naming-L33-v2
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b/tree/c0650403e44e78ec0262dab1c90914c65b196c4e
- Release previa WSP de dos capas: https://huggingface.co/zzzmahesh/granite-4.1-3b-weight-edited/tree/4bee4c97c925ae030733475e264f08536e0d192b
- Registro de cambios de pesos: `wsp.json` (en el repositorio del modelo)
- Datos de comparacion: `comparison.json` (en el repositorio del modelo)
- Licencia: `LICENSE` (Apache 2.0, en el repositorio del modelo)
