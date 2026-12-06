# SubMaroon/Boulesis-v2.1-26B-A4B

## Resumen

Boulesis-v2.1-26B-A4B es un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de la familia Gemma 4, especializado en roleplay y generacion de prosa narrativa. Lo desarrolla SubMaroon, un autor independiente que publica merges experimentales en Hugging Face, y se construye a partir de tres fine-tunes de la misma base: `coder3101/gemma-4-26B-A4B-it-heretic` (cuerpo abliterado), `Gryphe/Gemma-4-26B-A4B-StyleTune-V2` (estilo) y `Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2` (razonamiento). El resultado es un modelo de 26.544.131.376 parametros totales con 4B activos por token, disenado para sesiones de rol complejas con multiples personajes.

El problema que aborda es concreto: los modelos base tienden a reflejar al usuario en lugar de desarrollar la escena, y pierden coherencia en conversaciones largas. El autor aplica task arithmetic sobre las matrices Q y K (con alphas medidos y verificados por norma de Frobenius) mas un fused LoRA horneado en las capas 10 a 28, preservando intactos los expertos MoE, el router, los embeddings, el MLP y la torre de vision. La version v2.1 ajusta la escala de horneado a 0.40 y prioriza memoria de contexto y fidelidad a la ficha de personaje.

Es relevante ahora porque demuestra una tecnica de merge reproducible y documentada con metricas (rotaciones por fila de hasta 9,53 grados en global_k), y porque ofrece una alternativa Apache 2.0 a modelos de rol cerrados, con soporte de modo thinking y sin las restricciones de censura del Gemma original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (Gemma 4), con atencion sliding y global, torre de vision |
| Parametros totales | 26.544.131.376 |
| Parametros activos | 4B (aproximado, segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (existen versiones GGUF mencionadas para KoboldCPP) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 53,1 GB) |

## Arquitectura y entrenamiento

El modelo es un MoE de la familia Gemma 4 con 26,5B parametros totales y aproximadamente 4B activos por token. Combina capas de atencion con ventana deslizante (sliding) y capas de atencion global, y conserva la torre de vision del modelo original. El merge no altera los expertos, el router, los embeddings ni el MLP: el autor verifica por comparacion de tensores tras cada paso que esas componentes son identicas al cuerpo abliterado de partida.

El entrenamiento no es from scratch sino un merge compuesto en dos fases. Primero, task arithmetic sobre las matrices Q y K usando Pantheon-Reasoning-1.1-V2 como donante, con alpha 0.85 para sliding q/k y 0.65 para global q/k. Segundo, un fused LoRA aplicado a las capas 10 a 28 con 35 targets y escala de horneado 0.40. Los datos de entrenamiento del LoRA son exclusivamente en ingles, a diferencia de v1 que mezclaba ingles y ruso. El autor publica las normas de Frobenius relativas del task vector (entre 0,00263 y 0,00356 de media) y las rotaciones por fila resultantes, lo que hace el proceso auditable.

## Capacidades

- Generacion de texto narrativo y prosa de rol con estilo consistente y decision propia de la escena.
- Razonamiento con modo thinking activable o desactivable (etiquetas think gestionadas por la plantilla de chat).
- Memoria de contexto para sesiones largas con multiples personajes: seguimiento de posiciones, a quien se dirige cada intervencion y coherencia de la logica de escena.
- Aprovechamiento de fichas de personaje: extrae lore y hechos de la character card en lugar de limitarse a espejar al usuario.
- Capacidades de vision heredadas de la torre del Gemma 4 original.
- Soporte multilingue limitado al ingles (el modelo declara unicamente `en`).
- Sin censura en la capa de alineamiento (cuerpo heretic/abliterado), orientado a contenido adulto y temas restringidos en el base.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Roleplay multi-personaje en SillyTavern: el modelo esta calibrado con temperatura 1.0, top-k 64, top-p 0.95 y repetition penalty 1.05-1.1, y su principal mejora frente a v1 es mantener quien habla y a quien se dirige en escenas con varios personajes.
- Escritura narrativa asistida: util para generar dialogos y descripciones con voz de personaje diferenciada, gracias al entrenamiento de estilo sobre StyleTune-V2.
- Simulacion de entrevistas o interrogatorios: el modo thinking permite al modelo razonar sobre motivaciones del personaje antes de responder, manteniendo consistencia psicologica a lo largo de la sesion.
- Prototipado de agentes conversacionales con personalidad: la licencia Apache 2.0 y el formato safetensors permiten desplegarlo en infraestructura propia sin restricciones de uso comercial derivadas de la licencia.
- Investigacion sobre merges y task arithmetic: el modelo sirve como caso de estudio reproducible, con metricas publicadas de norma de Frobenius y rotacion por fila para validar tecnicas de composicion de pesos.
- Generacion de contenido creativo sin filtros: para proyectos que requieren narrativa adulta o temas que los modelos alineados rechazan, con la advertencia de que la responsabilidad legal y etica recae en el desplegador.
- Fine-tuning posterior sobre dominios concretos: al conservar intactos router y expertos, es una base estable para LoRAs adicionales de estilo o idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas internas del merge (normas de Frobenius del task vector y rotaciones por fila en grados), no evaluaciones de calidad tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 53 GB de pesos, por lo que requiere al menos 60-64 GB de VRAM considerando cache KV y overhead.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 27-30 GB; en 4 bits, alrededor de 14-16 GB (estimaciones por tamano, no confirmadas por el autor).
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, o dos RTX 4090/3090 en paralelo.
- Cabe en GPU de consumo en cuantizaciones bajas: una RTX 4090 de 24 GB o una RTX 3090 de 24 GB pueden ejecutar versiones GGUF de 4-5 bits.
- Opciones de despliegue: llama.cpp y KoboldCPP (el autor documenta explicitamente la configuracion para KoboldCPP con SillyTavern), ademas de vLLM o TGI para servir los pesos safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Boulesis-v2.1-26B-A4B | 26,5B | ~4B | no disponible | Apache 2.0 | Roleplay sin censura, MoE |
| Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2 | 26B | ~4B | no disponible | no disponible | Razonamiento y rol, donante QK |
| Gryphe/Gemma-4-26B-A4B-StyleTune-V2 | 26B | ~4B | no disponible | no disponible | Estilo de prosa |
| coder3101/gemma-4-26B-A4B-it-heretic | 26B | ~4B | no disponible | no disponible | Base abliterada sin censura |

Los tres modelos de comparacion son los progenitores directos del merge, por lo que comparten arquitectura y tamano. Boulesis se diferencia por combinar las tres senales (razonamiento, estilo y ausencia de censura) en un unico checkpoint con licencia Apache 2.0 explicita.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea degradado.
- Es un merge experimental: el propio autor reconoce que su cobertura de pruebas es estrecha y se limita a sus propias character cards.
- Riesgo de alucinacion en hechos de lore no presentes en la ficha de personaje; el modelo prioriza coherencia narrativa sobre veracidad factual.
- Ausencia de alineamiento de seguridad (cuerpo heretic/abliterado): puede generar contenido adulto, violento o sensible sin filtros. El despliegue en produccion exige moderacion externa.
- No hay datos publicados de benchmarks, por lo que la calidad relativa frente a otros modelos de rol no esta cuantificada.
- La longitud de contexto no esta documentada; asumir la del Gemma 4 base sin confirmacion es arriesgado para aplicaciones que dependan de ventanas muy largas.
- Aunque la licencia es Apache 2.0, las condiciones de los modelos base (Gemma) pueden imponer restricciones adicionales que conviene verificar antes de un uso comercial.
- El modo thinking requiere configuracion manual de plantilla en herramientas como SillyTavern y KoboldCPP; sin ella, el razonamiento no se activa correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SubMaroon/Boulesis-v2.1-26B-A4B
- Modelo base (cuerpo abliterado): https://huggingface.co/coder3101/gemma-4-26B-A4B-it-heretic
- Modelo base (estilo): https://huggingface.co/Gryphe/Gemma-4-26B-A4B-StyleTune-V2
- Modelo base (razonamiento, donante QK): https://huggingface.co/Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2
- Pagina de donaciones del autor: https://boosty.to/submaroon/donate
- Perfil de Naphula (creditos): https://huggingface.co/Naphula
- Perfil de redaihf (creditos): https://huggingface.co/redaihf
- Perfil de Vortex5 (creditos): https://huggingface.co/Vortex5
- Hilo de ajustes de sampling en Reddit: https://www.reddit.com/r/SillyTavernAI/comments/1w9abpf/comment/p8b064y/
