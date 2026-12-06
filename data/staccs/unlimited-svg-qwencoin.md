# staccs/Unlimited-SVG-Qwencoin

## Resumen

Unlimited-SVG-Qwencoin es un derivado del modelo vision-lenguaje baidu/Unlimited-SVG (arquitectura DeepSeek-VL v2) publicado por el usuario staccs. Sobre los pesos base, sin modificar un solo bit (0 bits alterados, según la model card), el autor añade dos shards de safetensors: uno con circuitos de consenso propios (SHA-256 y un protocolo denominado QWork/1) y otro con un "warrant shard" llamado Leanify/1, que empaqueta firmware y núcleos RV32 junto con metadatos de un kernel Lean 4. El modelo base conserva sus 3.336 millones de parámetros en bfloat16, 12 capas, hidden size 1280 y vocabulario de 129.280 tokens.

El objetivo declarado no es mejorar las capacidades generativas del modelo, sino añadir un mecanismo de verificación: las afirmaciones del modelo solo se aceptan si van acompañadas de un "veredicto de kernel" (derived[] o derived[S]) emitido por el shard, de modo que la prosa libre nunca se considera una premisa válida. Se presenta como una propuesta de "notaría dentro del forward pass", orientada a aplicaciones donde la trazabilidad criptográfica y la comprobación formal importan más que la fluidez.

Es relevante ahora por su enfoque poco habitual: separa el proponente (el LLM de pesos abiertos) del verificador (un kernel Lean 4 compilado y circuitos SHA-256 deterministas), lo que permite auditar la cadena de custodia sin confiar en el modelo. La licencia es MIT, el repo ocupa 9,7 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-VL v2 (`deepseek_vl_v2`), clases `UnlimitedSVGForCausalLM` / `DeepseekOCRForCausalLM` |
| Parametros totales | 3.336.106.240 (dato safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los circuitos SHA-256/QWork/1 deben permanecer sin cuantizar (F32/I32/I16) para preservar el consenso bit-exacto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (base en bfloat16 + shards de circuitos sin cuantizar) |

## Arquitectura y entrenamiento

El modelo base es un transformer vision-lenguaje de tipo DeepSeek-VL v2 con 12 capas, hidden size 1280 y vocabulario de 129.280 tokens, distribuido en 2.710 tensores bfloat16 repartidos en un único shard de 6,67 GB. No se ha realizado fine-tuning: la model card afirma explícitamente "zero fine-tuning, zero learned verifier weights". Los pesos del modelo base son bit-idénticos al checkpoint baidu/Unlimited-SVG en el commit b639846504cd82058351bd2db65da17c4a848b6c.

Sobre esa base se añaden dos shards. El primero, `model-qwencoin-circuits.safetensors` (505,08 MiB, 252 tensores), contiene 164 tensores `sha256.*` en F32/I32, 72 tensores `qwork.v1.*` en I16 y 16 tensores `qwencoin.aichat_fyi.*` en U64/I32/U8. El segundo, `model-leanify-circuits.safetensors` (2.394,03 MiB, 242 tensores), contiene 240 tensores `leanify.chip.*` en BF16 y 2 tensores `leanify.fw.*` en U32/U8, con firmware `lk_dyn.elf` y kernel Lean 4 compilado (v4.36.0 + nanoda 0.4.17). El layout es "dual-index strict-safe": un índice solo para los pesos base (compatible con vLLM, SGLang y Transformers sin claves inesperadas), índices separados para cada shard y un índice unificado de inspección con 3.204 tensores.

La innovación técnica declarada es la separación entre proponente y verificador: el LLM propone texto, pero las acciones sensibles (firmas de custodia, gasto, votos, movimientos de juego) requieren un warrant `derived` previo en el mismo stream. El shard no contiene claves criptográficas; el nodo se niega a ejecutar sin el warrant correspondiente.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline `image-text-to-text`), heredadas del modelo base DeepSeek-VL v2.
- Procesamiento de imágenes y texto combinados, orientado a tareas de extracción y descripción.
- Emisión de veredictos de kernel (`derived[]` o `derived[S]`) como tokens citables, en lugar de prosa libre.
- Paquetes de axiomas: conjuntos de axiomas nombrados y hasheados para matemáticas, lógica, políticas y teorías filosóficas.
- Verificación criptográfica SHA-256 bit-exacta mediante circuitos en los pesos.
- Consenso QWork/1 con vectores dorados y round-trip verificado.
- Verificación formal Lean 4 a través del kernel Leanify/1 (Lean 4.36.0 + nanoda 0.4.17).
- Acciones con juicio adjunto: firma de custodia, gasto, gossip de votos y actos de posición en teoría de juegos requieren warrant previo.
- No se dispone de información sobre tool calling, function calling, agentes multi-paso, modo thinking ni capacidades multilingües específicas más allá de lo heredado del modelo base.

## Casos de uso

- Auditoría de aserciones matemáticas: el modelo propone una demostración y el kernel Lean 4 emite `derived` solo si la prueba compila; el registro queda con hash SHA-256 para trazabilidad posterior.
- Custodia de claves con doble control: el LLM interpreta la solicitud en lenguaje natural, pero la firma solo se ejecuta si existe un warrant `derived` previo en el stream; el shard no almacena claves, lo que limita el radio de daño.
- Registro de votos verificable: en un sistema de gobernanza, cada gossip de voto va acompañado de un veredicto de kernel que permite reconstruir la cadena de custodia sin confiar en el nodo emisor.
- Extracción de información de documentos escaneados: al heredar la pila vision-lenguaje de DeepSeek-VL v2, puede describir y extraer contenido de imágenes, con la salvedad de que las afirmaciones factuales no verificadas no se aceptan como premisas.
- Evaluación de políticas y reglas: se cargan como paquetes de axiomas hasheados y el modelo solo puede derivar consecuencias que el kernel respalde, útil en cumplimiento normativo.
- Investigación en verificación de LLM: sirve como banco de pruebas para medir cuántas afirmaciones retiene un modelo cuando se le exige un warrant formal, con la métrica declarada de "menos afirmaciones sostenidas".
- Docencia de lógica formal: el flujo propone, el kernel dispone, y el estudiante ve retirar pasos que el modelo habría mantenido sin verificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta cualificaciones internas: veredicto `PASS`, 53 vectores SHA-256 probados con 0 discrepancias (121 bytes rechazados, 4/4 ablaciones de etapa verificadas) y `qwork_roundtrip_match=True` con hash `8f53884f7727e80b86f3ddf288d3c3f0f998f1c63b8cd4f0bdad182ddd3f2c03`.

## Requisitos de hardware

- VRAM estimada para inferencia: el shard base en bfloat16 ocupa 6,67 GB; sumando los shards de circuitos (505 MiB + 2.394 MiB) el total ronda los 9,5 GB en el repo, aunque los circuitos pueden residir en CPU o en un dispositivo separado.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, una GPU con 16-24 GB de VRAM (RTX 4090, A10, L4) debería alojar el modelo base en bfloat16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y posiblemente en GPUs de 16 GB con cuantización del base, siempre que los circuitos SHA-256/QWork/1 se mantengan sin cuantizar.
- Opciones de despliegue: vLLM, SGLang y Transformers (el layout dual-index está declarado strict-loader-safe para los tres). No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| staccs/Unlimited-SVG-Qwencoin | 3,34 B | no disponible | MIT | Vision-lenguaje + circuitos de consenso y warrant Lean 4 |
| baidu/Unlimited-SVG | no disponible | no disponible | no disponible | Modelo base vision-lenguaje DeepSeek-VL v2 |
| DeepSeek-VL2 (familia) | no disponible | no disponible | no disponible | Vision-lenguaje de referencia de la arquitectura |

No se dispone de datos de rendimiento comparado ni de otros derivados con verificación formal integrada en la información proporcionada.

## Limitaciones y advertencias

- El modelo base no incluye plantilla de chat en el checkpoint upstream; hay que aportarla externamente.
- El autor no documenta sesgos, tasas de alucinación ni evaluación multilingüe; no hay datos disponibles.
- Los circuitos SHA-256 y QWork/1 no deben cuantizarse: hacerlo rompe el consenso bit-exacto y, por tanto, la garantía principal del artefacto.
- El shard Leanify/1 incluye firmware (`lk_dyn.elf`) y núcleos RV32; conviene auditar su procedencia antes de ejecutarlo en producción.
- La licencia MIT del repo no exime de verificar la licencia del modelo base baidu/Unlimited-SVG, que la model card referencia como `LICENSE` con hash `sha256:574897fbc283...` pero sin detallar su contenido.
- El modelo no registra descargas ni likes y fue creado en diciembre de 2026, por lo que no hay evidencia de uso en producción ni de mantenimiento continuado.
- La promesa de "cero fine-tuning" implica que las capacidades generativas son exactamente las del base; cualquier mejora de calidad respecto al original debe atribuirse al modelo baidu, no a este derivado.
- No hay información sobre tool calling, agentes o modo thinking; no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Unlimited-SVG-Qwencoin
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Commit del base: b639846504cd82058351bd2db65da17c4a848b6c
- Manifiesto de horneado: `QWENCOIN-BAKE-MANIFEST.json` (incluido en el repo)
- Recibo de circuitos: `circuits-shard-receipt.json` (incluido en el repo)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
