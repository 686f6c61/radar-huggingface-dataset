# TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-CJKGate es un ajuste fino derivado de la familia Qwen4, concretamente una variante del modelo abliterated de huihui-ai sobre la arquitectura Qwen4-35B-A3B (MoE con 35B parametros totales y 3B activos). Lo desarrolla el usuario TraceofLight y su proposito es muy concreto: reducir la fuga de idioma (language leakage) en respuestas en coreano, japones y chino, un problema tipico de los modelos multilingues que mezclan caracteres de otros sistemas de escritura dentro de una misma respuesta.

El cambio respecto al modelo base es minimalista y quirurgico: solo se modifica el tensor `lm_head.weight`, dejando intactos el resto de pesos, el tokenizer y la plantilla de chat. Esto significa que el modelo se carga y ejecuta exactamente igual que el base, sin coste adicional de inferencia, porque la compuerta CJK es lineal en el estado oculto y se pliega dentro de la propia capa de salida.

Es relevante para desarrolladores que despliegan asistentes multilingues en entornos de Asia Oriental y necesitan respuestas limpias en un solo sistema de escritura, sin Hangul infiltrado en japones ni caracteres Han exclusivos en coreano. La licencia Apache-2.0 y el pipeline image-text-to-text (hereda capacidades multimodales del base) lo hacen atractivo para integraciones comerciales, aunque el modelo es de reciente publicacion y sin traccion en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parametros totales | 56.823.261.843 (~56,8B segun metadatos del Hub) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 safetensors; pack NVFP4 Basalt disponible en repo separado |
| Idiomas soportados | coreano, japones, chino, ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) en el que solo se activan aproximadamente 3B parametros por token, lo que reduce el coste computacional en inferencia frente a un denso equivalente. El pipeline declarado es image-text-to-text, lo que indica que el modelo base incorpora capacidades multimodales de vision y texto. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo original.

La innovacion de esta variante reside en la reconstruccion del `lm_head.weight` en dos pasos sumados en FP32 y redondeados una sola vez a BF16 (error relativo del 0,17%): primero se parte de la LoRA multilingue de LPFchan (release v3.2) y despues se anade una compuerta CJK de rango 3 ajustada por el autor. La compuerta aplica una penalizacion lineal sobre los logits segun la direccion del estado oculto final y la clase de escritura del token, de modo que en una respuesta japonesa se rebajan los tokens Hangul y Han exclusivos, y en una coreana se rebajan Kana y palabras latinas. Las penalizaciones nunca son negativas, por lo que solo reducen logits y dejan intactos los tokens en escritura nativa. El ajuste se realizo sobre contextos en coreano, japones y chino; el ingles no es objetivo del gate.

## Capacidades

- Generacion de texto conversacional multilingue en coreano, japones, chino e ingles.
- Capacidades multimodales de imagen a texto, heredadas del pipeline image-text-to-text del base.
- Razonamiento y generacion de codigo (capacidades heredadas de Qwen4-35B-A3B, no documentadas de forma especifica en esta variante).
- Reduccion de fuga de idioma en respuestas CJK: evita Hangul en japones, Kana en coreano, Han exclusivo en coreano y palabras latinas sueltas en respuestas CJK.
- Modo sin censura (abliterated/uncensored), heredado del base huihui-ai.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento agentico multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente en japones: el modelo mantiene respuestas en escritura japonesa pura sin Hangul ni caracteres Han exclusivos chinos, lo que evita respuestas que parezcan corruptas o mezcladas a usuarios nipones.
- Soporte tecnico en coreano: al penalizar Kana y palabras latinas sueltas, las respuestas en coreano resultan mas naturales y legibles para usuarios que no dominan otros idiomas.
- Localizacion de contenido en chino: util para generar textos donde no aparezcan caracteres de otros sistemas de escritura que delaten una generacion automatica defectuosa.
- Asistentes multimodales: al heredar el pipeline image-text-to-text, puede emplearse para describir imagenes o responder preguntas sobre capturas en cualquiera de los cuatro idiomas soportados.
- Generacion de documentacion tecnica bilingue: combinacion de ingles y CJK en un mismo flujo, aprovechando que el gate solo actua sobre contextos CJK y no degrada el ingles.
- Prototipado de chatbots sin censura: para entornos de investigacion que requieren respuestas sin filtros de seguridad, con la advertencia de los riesgos asociados.
- Despliegue en infraestructura con cuantizacion NVFP4: el pack Basalt del mismo autor permite ejecutar el modelo en entornos con memoria limitada manteniendo el efecto del gate.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: el repo ocupa 113,7 GB, por lo que la inferencia en precision completa requiere del orden de 114 GB de memoria, fuera del alcance de GPUs de consumo.
- El pack NVFP4 Basalt ocupa 41,55 GiB, lo que reduce los requisitos a aproximadamente 42 GB de VRAM.
- GPUs recomendadas: A100 80GB, H100 80GB o multiples GPUs para BF16; para NVFP4, configuraciones con al menos 48 GB (A6000, L40S, A100 80GB).
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) en BF16 ni en NVFP4 segun los tamanos indicados.
- Opciones de despliegue: transformers (formato nativo); el pack NVFP4 requiere el motor Basalt. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-CJKGate | ~56,8B totales / 3B activos | no disponible | Apache-2.0 | Variante con compuerta CJK anti-fuga |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | ~56,8B totales / 3B activos | no disponible | Apache-2.0 | Base sin compuerta CJK |
| Qwen/Qwen4-35B-A3B | ~56,8B totales / 3B activos | no disponible | Apache-2.0 | Modelo original con alineamiento de seguridad |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La compuerta CJK solo se ajusto sobre contextos en coreano, japones y chino; el ingles no se ve afectado y no hay garantia de mejora en otros idiomas.
- El modelo es abliterated/uncensored: se han eliminado mecanismos de rechazo, lo que implica riesgo de generar contenido danino, ofensivo o ilegal sin filtros.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad factual.
- Solo se modifico `lm_head.weight`; cualquier problema del modelo base (sesgos, errores de razonamiento, limitaciones multimodales) persiste intacto.
- Sin datos publicados de benchmarks, no es posible verificar empiricamente la mejora en fuga de idioma ni el impacto en calidad general.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la ficha; sin validacion de la comunidad.
- El despliegue en BF16 requiere ~114 GB de VRAM, lo que limita su uso a infraestructura profesional.
- Aunque la licencia es Apache-2.0, el uso comercial del modelo abliterated puede conllevar riesgos reputacionales y de cumplimiento normativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- LoRA multilingue utilizada: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack NVFP4 Basalt: https://huggingface.co/TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate-NVFP4-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- README en coreano: ./README.ko.md
