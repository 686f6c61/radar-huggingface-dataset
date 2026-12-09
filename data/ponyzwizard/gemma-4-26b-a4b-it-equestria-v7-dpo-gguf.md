# ponyzwizard/gemma-4-26B-A4B-it-equestria-v7-dpo-GGUF

## Resumen

`gemma-4-26B-A4B-it-equestria-v7-dpo-GGUF` es una compilación cuantizada en formato GGUF del modelo `google/gemma-4-26B-A4B-it`, un transformer de tipo mezcla de expertos (MoE) con 25.233 millones de parámetros totales y 4.000 millones activos por token, desarrollado originalmente por Google. Esta variante, publicada por el usuario `ponyzwizard`, ha sido afinada en dos etapas (SFT y DPO) para el diálogo de personajes en tiempo real dentro del proyecto de rol conversacional Home: Equestria (versión 0.3.3 Ponyville Overhaul).

El modelo resuelve un problema muy concreto: generar diálogo multi-personaje con etiquetas estructuradas de acción y estado, manteniendo latencia baja en inferencia local. Para ello se entrenó con el modo de razonamiento desactivado (etiquetas think deshabilitadas) y se cuantizó con una matriz de importancia específica del dominio, preservando las proyecciones de atención en Q8_0 mientras comprime los expertos MoE a IQ4_XS.

Es relevante ahora porque demuestra un flujo completo de especialización de un modelo MoE grande sobre un dominio de nicho, con evaluación offline contra el propio parser de producción del juego (Godot 4.5), y porque incluye soporte para decodificación especulativa mediante un cabezal MTP compatible con el modelo base. El resultado es un GGUF de 14,79 GB que cabe en GPUs de consumo con 16 GB o más y alcanza 154,5 tok/s de mediana con decodificación especulativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), 128 expertos, 8 activos por token |
| Parámetros totales | 25.233.142.046 (25,2 B) |
| Parámetros activos | 4 B (aproximado, según model card: 4B active) |
| Longitud de contexto | 16.384 tokens (configuración recomendada en llama-server); entrenamiento con 6.144 (SFT) y 8.192 (DPO) |
| Tipos de cuantización | iIQ4_XS_Q8attn (imatrix IQ4_XS para expertos MoE + Q8_0 para atención y FFN denso; Q6_K para embeddings; F32 para normas, routers y escalas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 128 expertos y 8 activos por token, lo que da 25,2 B de parámetros totales pero solo unos 4 B activos por paso de inferencia. El ajuste se realizó con Unsloth y TRL en dos fases. La primera, SFT (v6), usó QLoRA de 4 bits con r=16, alpha=16, enmascaramiento de pérdida solo en la respuesta, 590 ejemplos de entrenamiento y 67 de validación, con lr=8,5e-5 y 2,5 épocas; los pesos se fusionaron de vuelta en BF16. La segunda, DPO (v7), usó QLoRA de 4 bits con r=8, alpha=16, beta=0,12, pérdida sigmoide y el router MoE congelado, sobre 269 pares de entrenamiento y 31 de validación, con lr=1,5e-5 y 2 épocas. La validación de DPO reportó eval_loss=0,0252, precisión de preferencia del 100% (31/31) y un margen de recompensa medio de +4,494.

La innovación técnica principal es la cuantización mixta guiada por una matriz de importancia específica del dominio (`equestria-v4.imatrix.gguf`, 120 fragmentos de calibración, 295 entradas): las proyecciones de atención y las FFN densas se mantienen en Q8_0, los expertos MoE se comprimen a IQ4_XS e IQ4_NL, los embeddings a Q6_K y las normas, routers y escalas en F32. Además, el router MoE congelado durante DPO preserva la compatibilidad con el cabezal de borrador MTP del modelo base (`mtp-gemma-4-26B-A4B-it.gguf`), lo que habilita decodificación especulativa de tipo draft-mtp con hasta 3 tokens de borrador.

## Capacidades

- Generación de texto conversacional multi-turno y diálogo entre varios personajes con alternancia de turnos.
- Emisión de etiquetas estructuradas de acción y estado (movimiento, inventario, grupo, stop/stay) interpretables por el parser de producción del juego.
- Roleplay de personajes con voces diferenciadas (evaluado en 16 personajes del conjunto Tier-1A).
- Cumplimiento de formato estricto: etiquetas de acción, grupo y habla con higiene de salida (sin fugas de dialecto ni reciclaje de respuestas).
- Inferencia de baja latencia con razonamiento desactivado (etiquetas think deshabilitadas).
- Compatibilidad con decodificación especulativa MTP para acelerar la generación.
- No soporta visión: el GGUF contiene solo los pesos del modelo de lenguaje, sin proyector multimodal ni archivo mmproj.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés.

## Casos de uso

- Diálogo de personajes en tiempo real en Home: Equestria: el modelo se integra en el bucle de juego con el prompt builder de Godot 4.5 y genera respuestas con etiquetas de acción que el parser interpreta directamente; su latencia (154,5 tok/s de mediana con MTP) permite conversaciones fluidas.
- Banter multi-personaje: gestiona escenas con varios personajes alternando turnos y manteniendo voces diferenciadas, gracias al entrenamiento DPO sobre 40 personajes y a la evaluación de identificación de hablante (42,1% Top-1, 61,4% Top-3 entre 16 candidatos).
- Motores de rol conversacional de código abierto: sirve como referencia para pipelines de SFT + DPO sobre modelos MoE con cuantización imatrix específica de dominio.
- Servidor local de inferencia para prototipos de juegos narrativos: se despliega con llama-server en una sola GPU de consumo con 16 GB o más, con contexto de 16.384 tokens.
- Evaluación de cumplimiento de formato estructurado: útil como banco de pruebas para medir la fiabilidad de etiquetas de acción y estado en modelos afinados con DPO.
- Investigación sobre decodificación especulativa en MoE: la preservación del router permite experimentar con cabezales MTP de borrador y medir aceleraciones en hardware de consumo.
- Generación de diálogo con control de estilo anti-cliché: los pares DPO anti-cliché (47 de entrenamiento, 6 de validación) permiten estudiar cómo reducir muletillas y repeticiones en modelos conversacionales.

## Benchmarks y rendimiento

Evaluación de cumplimiento de acción, etiquetas y formato (suite retenida de 60 casos, v4):

| Modelo | Checks superados | Higiene limpia | Pase estricto (checks + higiene) |
|---|---|---|---|
| v5-DPO (iIQ4_XS_Q8attn) | 50/60 (83,3%) | 53/60 (88,3%) | 48/60 (80,0%) |
| v6.1-DPO (iIQ4_XS_Q8attn) | 48/60 (80,0%) | 54/60 (90,0%) | 46/60 (76,7%) |
| v7-DPO (iIQ4_XS_Q8attn) | 49/60 (81,7%) | 54/60 (90,0%) | 46/60 (76,7%) |

Desglose de cumplimiento del overhaul (eval_fixtures_v4): 8/8 en preservación, 5/5 en movimiento único, 4/4 en control de inventario, 6/9 en stop/stay y 8/9 en seguimiento. Throughput mediano con borrador MTP: 154,5 tok/s.

Regresión en vivo (eval_7220_regression): 9/12 (75,0%) estricto y 12/12 (100%) de higiene; superó el caso multi-pony `group_stay_both` en el primer pase, 4/4 anti-fuga de dialecto, 2/2 anti-reciclaje y 2/2 de formato de grupo limpio.

Sonda de voz de personaje (46 casos, 16 personajes): cumplimiento 45/46 (97,8%). Identificación de hablante con nombres enmascarado: 42,1% Top-1 y 61,4% Top-3 (v5-DPO: 25,0% / 46,4%); probabilidad media para el hablante previsto 0,1532, margen medio +0,0345; las líneas generadas promedian 1,37 veces la longitud de las líneas reales del show.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB para el GGUF iIQ4_XS_Q8attn de 14,79 GB, más el espacio de contexto (16.384 tokens) y el cabezal MTP opcional.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB, justo), A100 y H100 para mayor margen y throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080, RTX 4090, RTX 5080/5090); en 12 GB requeriría reducir capas en GPU o usar cuantizaciones más agresivas no publicadas.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de decodificación especulativa MTP mediante `--spec-type draft-mtp`; compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput: 154,5 tok/s de mediana con decodificación especulativa MTP (3 tokens de borrador) en la suite de 60 casos; sin MTP no se reporta cifra.
- Parámetros de muestreo recomendados: temp 0,6, top-k 64, top-p 0,9, min-p 0,05, repeat-penalty 1,1, con razonamiento desactivado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-equestria-v7-dpo (este) | 25,2 B totales / 4 B activos | 16.384 (recomendado) | 46/60 estricto; 154,5 tok/s con MTP | Apache 2.0 | GGUF en HF |
| google/gemma-4-26B-A4B-it (base) | 25,2 B totales / 4 B activos | no disponible | no disponible | Apache 2.0 | HF |
| gemma-4-26B-A4B-it-equestria-v5-dpo | 25,2 B totales / 4 B activos | no disponible | 48/60 estricto | Apache 2.0 | GGUF en HF |
| gemma-4-26B-A4B-it-equestria-v6.1-dpo | 25,2 B totales / 4 B activos | no disponible | 46/60 estricto | Apache 2.0 | GGUF en HF |

## Limitaciones y advertencias

- Modelo especializado en un dominio muy concreto (Home: Equestria 0.3.3); su rendimiento fuera de ese contexto de rol y formato de etiquetas no está evaluado.
- Solo soporta inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- No incluye capacidades de visión: el GGUF contiene únicamente los pesos del modelo de lenguaje, sin proyector multimodal.
- Riesgo de alucinación y de deriva de personaje fuera de las condiciones de entrenamiento; la identificación de hablante Top-1 es solo del 42,1%, lo que indica confusión frecuente entre voces.
- Las líneas generadas son un 37% más largas de media que las del show original, lo que puede requerir truncado o post-procesado.
- El cumplimiento estricto es del 76,7% (46/60): aproximadamente uno de cada cuatro casos falla checks de formato o higiene, por lo que en producción conviene validar y reintentar las salidas.
- El caso de stop/stay en grupo es el punto más débil (6/9 en fixtures y 1 de 4 en regresión en vivo).
- Aunque la licencia es Apache 2.0, el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales; verificar la licencia del modelo base de Google antes de uso comercial.
- El modelo se entrenó con razonamiento desactivado; activar etiquetas think puede degradar el formato esperado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ponyzwizard/gemma-4-26B-A4B-it-equestria-v7-dpo-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Versión anterior v5-DPO: https://huggingface.co/ponyzwizard/gemma-4-26B-A4B-it-equestria-v5-dpo-GGUF
- Proyecto Home: Equestria: https://github.com/homedevanon/home-equestria
