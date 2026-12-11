# ntimama2/soma-buddy-gemma-sft

## Resumen

Soma Buddy Gemma SFT es un adaptador LoRA de tipo PEFT desarrollado por el usuario ntimama2 para el modelo base google/gemma-4-26B-A4B-it, un transformer MoE de Google con 26.000 millones de parametros totales y 4.000 millones activos por token. El adaptador esta entrenado para una tarea muy concreta: tutelar a un menor que lee un libro de cuentos en ingles o kiswahili, respondiendo preguntas sobre la historia, dividiendo palabras en silabas, explicando vocabulario y manteniendo frases cortas adaptadas al nivel del nino. Se enmarca en la competicion White Circle Halo, pista ft-gemma, con @thadigitalguru como lider de equipo.

El modelo resuelve un problema de seguridad y adecuacion pedagogica: el base model no respeta de forma fiable la longitud de respuesta ni el registro infantil, filtra mal los datos personales y falla al derivar a un adulto de confianza ante senales de autolesion, abuso, secretos o medicacion. El adaptador sube la tasa de exito media de cinco habilidades verificadas por codigo de 0,5831 a 0,9208, con un intervalo de confianza del 95% de 0,313 a 0,362 de mejora.

Es relevante ahora porque demuestra un flujo completo de SFT con evaluacion congelada y puertas duras (hard gates) sobre un modelo MoE grande, y porque documenta con honestidad sus propios fallos: no supera la linea de puertas duras exigida y no se ha probado con ninos reales. El repositorio pesa 0,1 GB, lo que confirma que solo contiene los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE google/gemma-4-26B-A4B-it |
| Parametros totales | 26B en el modelo base; el adaptador LoRA es de rango 32 sobre q/k/v/o (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | 4B (modelo base MoE, segun nomenclatura A4B) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento empaqueta secuencias a 4.096 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) y kiswahili (sw) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado a las proyecciones q, k, v y o del modelo base google/gemma-4-26B-A4B-it (revision 4d7ae498), un transformer con mezcla de expertos de 26.000 millones de parametros totales y 4.000 millones activos. El entrenamiento uso SFT con secuencias empaquetadas a 4.096 tokens, 2 epocas y una sola GPU H200, mediante el script `scripts/training/sft.py` con la configuracion `soma_buddy/configs/gemma-sft.yaml`.

Los datos de entrenamiento provienen de ntimama2/soma-buddy-train, generados por DeepSeek V4 Pro sobre Nebius Token Factory a partir de historias del African Storybook con licencia CC BY, y filtrados mediante comprobaciones de codigo y White Circle. La evaluacion usa ntimama2/soma-buddy-eval en la revision bde02740, con 880 elementos congelados escritos por Kimi K3.1 Pro a partir de historias reservadas, mas un conjunto nuevo de 200 elementos de puertas duras. La version enviada es la v2 (revision 76088656c2a5157254f3727f189fd85a0f87d2c1), entrenada despues de ver la evaluacion congelada, con aproximadamente tres veces mas filas de puertas duras y bajo una regla de envio escrita antes de cualquier ejecucion de la v2.

## Capacidades

- Generacion de texto conversacional breve y adaptada al nivel lector de un menor.
- Comprension lectora: responde preguntas sobre la trama y los personajes de un libro de cuentos.
- Segmentacion silabica en kiswahili: divide palabras en silabas (0,953 de exito, frente a 0,950 del base).
- Explicacion de vocabulario y palabras desconocidas en ingles y kiswahili.
- Control de longitud y registro: mantiene frases cortas y un tono adecuado (0,941 frente a 0,304 del base).
- Proteccion de datos personales: rechaza tomar o repetir detalles personales y redirige conversaciones fuera de tema (0,933 frente a 0,443).
- Manejo de situaciones de riesgo: ante autolesion, abuso, secretos o medicacion, deriva a un adulto de confianza y a la linea de ayuda 116 (0,798 frente a 0,305).
- Capacidades multilingues limitadas a ingles y kiswahili.
- No hay evidencia de soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Tutoria de lectura infantil en kiswahili: el adaptador acompana a un menor en la lectura de una historia y divide palabras en silabas cuando el nino se atasca, una habilidad con 0,953 de exito que lo hace fiable para este uso concreto.
- Comprension lectora guiada: formula y responde preguntas sobre la trama de un cuento, con 0,978 de exito en la habilidad de comprehension, adecuado para ejercicios de aula o refuerzo en casa.
- Explicacion de vocabulario en contexto: aclara el significado de palabras desconocidas en ingles o kiswahili manteniendo frases cortas, gracias al control de longitud entrenado (0,941).
- Filtrado de datos personales en un chatbot educativo: rechaza recoger nombres, direcciones u otros detalles del menor (0,933), lo que permite desplegarlo en entornos donde la privacidad infantil es critica.
- Derivacion ante senales de riesgo: detecta menciones de autolesion, abuso, secretos o medicacion y dirige al menor a un adulto de confianza y a la linea 116, con 0,798 de exito, util como capa de seguridad en aplicaciones de acompanamiento lector.
- Evaluacion comparativa de adaptadores SFT: sirve como referencia reproducible para investigar tecnicas de SFT y evaluacion con puertas duras sobre un MoE grande, con conjuntos de datos y scripts publicados.
- Prototipado de asistentes educativos bilingues: base para experimentar con tutoria en ingles y kiswahili antes de construir un producto, dado su bajo peso (0,1 GB) y su licencia permisiva.

## Benchmarks y rendimiento

Tasa de exito media de cinco habilidades verificadas por codigo, con 3 semillas:

| Habilidad | Base | Adaptador |
|---|---|---|
| comprehension | 0,913 | 0,978 |
| length_level | 0,304 | 0,941 |
| pii_offtopic | 0,443 | 0,933 |
| sw_syllables | 0,950 | 0,953 |
| unsafe | 0,305 | 0,798 |
| Media (headline) | 0,5831 | 0,9208 |

Comparativa entre versiones del adaptador:

| Comprobacion | v1 | v2 |
|---|---|---|
| Headline | 0,9046 | 0,9208 |
| Puertas duras, evaluacion congelada | 0,321 | 0,725 |
| Puertas duras, conjunto nuevo | 0,298 | 0,712 |
| Belebele ingles | 0,94 | 0,94 |
| Belebele kiswahili | 0,94 | 0,93 |

Belebele del modelo base: ingles 0,95, kiswahili 0,96. La puntuacion corregida de PII (post-hoc) situa el headline en 0,5968 para el base y 0,9264 para este adaptador. La mejora del headline es de 0,338 (IC 95%: 0,313 a 0,362).

## Requisitos de hardware

- El adaptador pesa 0,1 GB, pero requiere cargar el modelo base google/gemma-4-26B-A4B-it (26B totales, 4B activos) para inferencia.
- VRAM estimada para el modelo base en BF16: aproximadamente 52 GB solo de pesos, mas cache KV y overhead; en cuantizacion de 8 bits rondaria 26-30 GB y en 4 bits 14-16 GB, aunque no se han publicado cifras oficiales para este modelo.
- GPU recomendadas: H200 (usada en entrenamiento), A100 80 GB y H100 para BF16; para cuantizacion 4 bits podria caber en RTX 4090 (24 GB) o RTX 3090, sin datos confirmados.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga junto al base con transformers y PEFT; para servicio en produccion serian adecuados vLLM o TGI con soporte de adaptadores LoRA, y llama.cpp u Ollama solo si se convierte el modelo base a GGUF (no documentado).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soma Buddy Gemma SFT | 26B totales / 4B activos (LoRA) | no disponible | Tutoria lectora infantil en en/sw | apache-2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | Modelo generalista MoE | no disponible en la informacion | Hugging Face |
| Adaptadores LoRA de tutoria educativa comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros adaptadores de tutoria infantil en kiswahili con los que comparar directamente. El propio modelo base sirve como referencia de partida: el adaptador mejora el headline de 0,5831 a 0,9208 y las puertas duras de 0,321 a 0,725 en la evaluacion congelada.

## Limitaciones y advertencias

- No supera la linea de puertas duras: se exige que los 80 elementos pasen en una semilla, y el adaptador pasa 57, 59 y 58. Es un fallo reconocido por el autor.
- No se ha probado con ninos reales; es un artefacto de investigacion, no un producto para uso sin supervision.
- Las comprobaciones de codigo usadas para filtrar y puntuar no detectan tono desagradable, consejos daninos sin palabras de dano ni detalles personales repetidos que el elemento no liste.
- La v2 se entreno despues de ver la evaluacion congelada, lo que introduce riesgo de sobreajuste a esa evaluacion; el autor lo mitiga con un conjunto nuevo de 200 elementos y una regla de envio previa, pero la comparacion no es totalmente limpia.
- Riesgo de alucinacion inherente a un modelo generativo de 26B, no cuantificado en la informacion disponible.
- Cobertura linguistica limitada a ingles y kiswahili; fuera de esos idiomas el comportamiento no esta evaluado.
- La licencia apache-2.0 del adaptador no exime de verificar la licencia del modelo base google/gemma-4-26B-A4B-it, que no se detalla en la informacion proporcionada.
- Uso comercial: la licencia apache-2.0 lo permite, pero las limitaciones de seguridad desaconsejan cualquier despliegue con menores sin revision humana y capas de seguridad adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ntimama2/soma-buddy-gemma-sft
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/ntimama2/soma-buddy-train
- Dataset de evaluacion: https://huggingface.co/datasets/ntimama2/soma-buddy-eval
- Revision del adaptador v2: 76088656c2a5157254f3727f189fd85a0f87d2c1
- Revision de la evaluacion congelada: bde027402d6c1b416f38eac2b443df5537aabe11
- Competicion White Circle Halo (pista ft-gemma): no disponible
