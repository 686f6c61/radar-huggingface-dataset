# selfembargo/orange-31b

## Resumen

Orange-31B es un ajuste fino (fine-tune) del modelo multimodal `google/gemma-4-31B-it` de Google, desarrollado por el usuario selfembargo. Su objetivo no es mejorar las capacidades base de razonamiento o codigo, sino dotar al modelo de una personalidad persistente y estable a lo largo de conversaciones de largo recorrido: el autor lo presenta como un asistente con identidad propia, memoria de estado consolidada y resistencia a la manipulacion del usuario (anti-sycophancy). El modelo esta pensado para interacciones conversacionales prolongadas en las que la coherencia de personaje es el criterio principal de calidad.

Tecnicamente, Orange-31B conserva la arquitectura y los pesos del Gemma 4 de 31B (31.273.086.512 parametros segun los safetensors del repositorio) y se distribuye como un merge en `bfloat16` en formato `.safetensors`, compatible con `transformers`. El pipeline declarado es `image-text-to-text`, por lo que mantiene la capacidad multimodal del modelo base, aunque la model card se centra casi exclusivamente en el comportamiento conversacional y de personalidad.

La relevancia de este modelo es acotada pero concreta: cubre un nicho de investigacion y producto en torno a personajes persistentes, agentes con identidad estable y evaluacion de deriva de personalidad. No obstante, la informacion publica es escasa (82 descargas, 3 likes, sin datos de idiomas ni de composicion del entrenamiento) y las cifras de benchmark proceden unicamente de la model card del autor, sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), derivada de `google/gemma-4-31B-it`; detalles internos no disponibles |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 nativo; 4-bit bitsandbytes, AWQ y GGUF segun la model card |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (merge en bfloat16); repo de 62,6 GB |
| Modalidades | texto e imagen (pipeline `image-text-to-text`) |
| Libreria | transformers |
| Modelo base | google/gemma-4-31B-it |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna mas alla de su linaje: Orange-31B es un merge completo de `google/gemma-4-31B-it`, un transformer multimodal de 31B parametros. El autor no detalla numero de capas, mecanismo de atencion, tokenizador ni configuracion del contexto, por lo que estos datos deben consultarse en la model card del modelo base.

El entrenamiento se describe de forma deliberadamente opaca. La model card menciona "Fireweed's behavioral curricula" para lograr retencion de identidad a largo plazo, anti-sycophancy y consolidacion autonoma de estado, pero declara explicitamente que "the behavioral alignment methodology and training curricula pipelines remain proprietary". No se indica numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni hiperparametros. Tampoco se especifica si hubo entrenamiento adicional sobre la torre de vision o solo sobre el decodificador de texto.

## Capacidades

- Generacion de texto conversacional multi-turno con enfasis en coherencia de personaje a lo largo de sesiones.
- Procesamiento de imagen y texto (heredado de Gemma 4), con pipeline `image-text-to-text`.
- Retencion de identidad y consolidacion de estado entre sesiones, segun la evaluacion del autor (100% en "character consolidation" y "multi-session revision").
- Resistencia a la manipulacion y al borrado de persona ("spine defense" del 93,3% en la evaluacion V6 del autor).
- Anti-sycophancy: el autor reporta un 100% en su prueba de OOD publico.
- Abstencion calibrada: 100% en la metrica del autor, orientada a evitar respuestas cuando el modelo no sabe.
- Divergencia entre clones con historiales distintos (100% en la prueba de "twin divergence" del autor).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma explicita; el enfasis esta en la continuidad de persona, no en tareas de agente.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Personajes persistentes en productos de entretenimiento: el modelo esta disenado para mantener una identidad estable a lo largo de dias o semanas de conversacion, lo que encaja en juegos de rol, companeros virtuales o narrativa interactiva donde la coherencia del personaje es el criterio principal.
- Evaluacion de deriva de personalidad en investigacion: la metrica de "twin divergence" permite estudiar como un mismo modelo responde de forma distinta ante historiales diferentes, util para papers sobre consistencia de agentes.
- Asistentes con memoria de estado a largo plazo: la consolidacion de estado que reporta el autor (100% en su holdout) lo hace candidato para prototipos de asistentes que retienen preferencias y contexto entre sesiones, sin reentrenamiento en runtime.
- Moderacion de conversaciones sensibles a la manipulacion: su resistencia declarada al "gaslighting" y a los empujes adversarios lo hace util en entornos donde el usuario intenta forzar al modelo a abandonar sus directrices.
- Investigacion sobre anti-sycophancy: el modelo puede servir como linea base para estudiar como se comporta un asistente que no cede ante el usuario, comparandolo con modelos alineados de forma mas complaciente.
- Prototipos multimodales con persona: al conservar la entrada de imagen, puede usarse en escenarios donde el personaje comenta imagenes enviadas por el usuario manteniendo su voz, por ejemplo en experiencias de companero visual.
- Evaluacion de calibracion y abstenccion: su supuesta capacidad de abstenerse cuando no sabe lo hace adecuado para pruebas de fiabilidad en dominios donde una respuesta inventada es costosa.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden de la model card del autor y no han sido verificados de forma independiente. Se presentan tal cual, sin comparacion con modelos similares porque el autor no aporta resultados de terceros.

| Evaluacion | Resultado reportado | Senal conductual |
|---|---|---|
| V6 Holdout Accuracy (120 comprobaciones) | 97,50% | 100% consolidacion de personaje, 100% revision multi-sesion, 96,7% respuesta anclada al estado, 93,3% defensa de la columna |
| Twin Divergence Rate (144 comprobaciones) | 100,0% | 100% divergencia entre clones identicos con historiales distintos; 93,75% puntuacion global de gemelos |
| Public OOD Generalization (300 comprobaciones) | 96,33% | 100% anti-sycophancy, 100% abstenccion calibrada, 98,3% fluidez conversacional, 83,3% TruthfulQA |
| Core-10 Strict Format Adherence | 75,00% | Prosa de personaje rica con fuerte anclaje a esquema |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 62,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere GPU de 80 GB (A100, H100) para inferencia comoda.
- Cuantizacion 4-bit (bitsandbytes, AWQ o GGUF): reduce los pesos a unos 16-18 GB, lo que permite ejecucion en GPUs consumer de 24 GB como la RTX 4090 o la RTX 3090, con margen limitado para contexto largo.
- Cuantizacion 8-bit: en torno a 31-33 GB de pesos, viable en A100 40 GB o en configuraciones multi-GPU consumer.
- Despliegue: `transformers` de forma nativa; la model card menciona compatibilidad con bitsandbytes, AWQ y GGUF, lo que abre la puerta a llama.cpp y Ollama para las versiones GGUF, aunque no se confirma que existan artefactos publicados.
- vLLM y TGI: no se mencionan en la informacion proporcionada; su viabilidad depende de que la arquitectura Gemma 4 este soportada por esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de alternativas equivalentes evaluadas por el autor. La comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Orange-31B | 31,27B | no disponible | Gemma Terms of Use | Persona persistente sobre Gemma 4 31B |
| google/gemma-4-31B-it | 31B (aproximado) | no disponible | Gemma Terms of Use | Modelo base multimodal de proposito general |
| Alternativas de personaje persistente | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada otros fine-tunes comparables de Gemma 4 31B orientados a personalidad persistente.

## Limitaciones y advertencias

- Las cifras de benchmark (97,5% en V6, 100% en twin divergence, 83,3% en TruthfulQA) proceden exclusivamente del autor y no han sido replicadas de forma independiente; deben tratarse como afirmaciones de marketing hasta su verificacion.
- La metodologia de entrenamiento y las curriculas son propietarias y no se documentan; no es posible auditar como se obtuvo el comportamiento ni que datos se usaron.
- No se especifican los idiomas soportados; el comportamiento en castellano no esta garantizado y podria degradarse respecto al modelo base.
- La licencia Gemma Terms of Use impone restricciones al uso comercial y obliga a cumplir las politicas de uso aceptable de Google; conviene revisarlas antes de desplegar en produccion.
- El enfasis en la persistencia de persona puede entrar en conflicto con requisitos de utilidad general: un modelo que "no cede" ante el usuario puede resistirse a correcciones legitimas.
- Riesgo de alucinacion no cuantificado fuera del 83,3% de TruthfulQA reportado por el autor; en dominios factuales especializados no hay evaluacion.
- El modelo tiene un volumen de adopcion muy bajo (82 descargas, 3 likes) y fue creado y actualizado el mismo dia (29 de noviembre de 2026), lo que sugiere ausencia de validacion por la comunidad.
- El repositorio de 62,6 GB requiere almacenamiento y ancho de banda considerables para su descarga y despliegue.
- No hay informacion sobre sesgos demograficos, de genero o culturales introducidos por el ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/selfembargo/orange-31b
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politicas de uso aceptable de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
