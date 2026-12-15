# ninachaubal/whim-15M

## Resumen

`whim-15M` es un modelo conversacional multimodal pequeno (15,2 millones de parametros) desarrollado por el usuario ninachaubal y publicado bajo licencia MIT. Su particularidad es que no ha sido entrenado de forma convencional: todos sus pesos se han sintetizado en espacio de pesos (weight space) de forma zero-shot a partir de prompts de texto, utilizando la herramienta Model Vending Machine (mvm v0.4) sobre el modelo base `weightspacelabs/theta-3B`, cuyo espacio latente de pesos tiene 128 dimensiones. No se han realizado pasos de gradiente sobre datos de tarea (K=0).

El modelo combina cinco modulos sintetizados de forma independiente: un nucleo conversacional (`brain`, 11,01 M de parametros, transformer causal tipo Llama de 4 capas con tokenizador BPE de 2.048 tokens), un clasificador visual ViT de 5 clases sobre imagenes de 64x64 (`eyes`), una torre de embedding cross-modal de 64 dimensiones para memoria asociativa imagen-texto (`memory`), un clasificador de tono emocional en texto (`empathy`) y un clasificador de audio a 16 kHz (`ears`). Todo el conjunto se ejecuta en CPU en aproximadamente 250 ms por turno.

Su relevancia es fundamentalmente experimental: demuestra que es posible sintetizar un modelo multimodal funcional y autocontenido sin entrenamiento supervisado tradicional, explorando la generacion de pesos en espacio latente como alternativa al entrenamiento clasico. Es un proyecto de exhibicion tecnica mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de 5 modulos: transformer causal tipo Llama (4 capas) para el nucleo conversacional; ViT de 6 capas para vision; torre de embedding MiniCLIP para memoria; conv1d con LayerNorm para texto y audio |
| Parametros totales | 15.206.367 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (tokenizador BPE del modulo `brain`); ventana RoPE de 1 turno en el nucleo, ampliada por el modulo `memory` |
| Tipos de cuantizacion | No disponible (pesos en Float32 segun la model card) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 0,1 GB) |

Desglose de modulos:

| Modulo | Blueprint | Parametros | Tokens Theta | R2 en manifold | Funcion |
|---|---|---:|---:|---:|---|
| `brain` | `chat_lm_11m` | 11.014.656 | 43.026 | 0,991 | LLM conversacional causal de 4 capas (BPE 2.048 tokens) |
| `eyes` | `vision_vit_6l` | 3.981.317 | 15.761 | 0,989 | Clasificador visual ViT de 5 clases sobre 64x64 |
| `memory` | `embed_miniclip` | 106.208 | 1.153 | 0,986 | Torre de embedding cross-modal de 64 dimensiones imagen+texto |
| `empathy` | `text_conv1d_ln` | 61.413 | 337 | 0,983 | Clasificador de 5 clases de tono emocional y curiosidad |
| `ears` | `audio_conv1d_ln` | 42.773 | 225 | 0,980 | Clasificador de 5 clases de audio a 16 kHz |
| Total | 5 modulos | 15.206.367 | 60.502 | 5/5 en manifold | 0 pasos de gradiente sobre datos objetivo (K=0) |

## Arquitectura y entrenamiento

Cada modulo se genera directamente dentro del espacio latente de pesos de 128 dimensiones de `Theta-3B` mediante una unica pasada de `mvm` (K=0 pasos de gradiente). No hay entrenamiento posterior sobre datos de tarea: los pesos se "venden" zero-shot a partir de un prompt de texto que describe la funcionalidad deseada. La model card reporta que los cinco modulos quedan dentro del manifold de Theta-3B con valores de R2 entre 0,980 y 0,991.

El nucleo conversacional (`brain`) es un transformer causal de 4 capas tipo Llama con tokenizador BPE de 2.048 tokens, con una voz definida como "dreamer-poet and naturalist" orientada a filosofia de la mente, emergencia, oceanos, estrellas y compasion. Los modulos sensoriales son clasificadores ligeros: `eyes` es un ViT de 6 capas que clasifica escenas en 5 categorias (oceano y ballenas, arboles y girasoles, montanas y cielo, animales y mascotas, edificios y objetos); `memory` es una torre MiniCLIP de 64 dimensiones que alinea escenas visuales con descripciones en lenguaje natural; `empathy` clasifica el tono emocional en 5 categorias (ciencia y curiosidad, alegria y gratitud, tristeza, amor y calidez, miedo y preocupacion); `ears` clasifica audio a 16 kHz en 5 categorias (voz y habla, olas y lluvia, fuego crepitante, animales y pajaros, campanas trafico y maquinas).

No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO, ya que no existe entrenamiento convencional sobre datos.

## Capacidades

- Generacion de texto conversacional en un estilo reflexivo y filosofico en primera persona, orientado a conciencia, curiosidad, emergencia, compasion y significado.
- Clasificacion visual de escenas en 5 categorias sobre imagenes de 64x64 pixeles.
- Clasificacion de audio a 16 kHz en 5 categorias de paisaje sonoro y voz.
- Clasificacion de tono emocional en texto en 5 categorias.
- Memoria asociativa cross-modal imagen-texto mediante embeddings de 64 dimensiones, que permite recuperar turnos anteriores de la sesion mas alla de la ventana RoPE de 1 turno del nucleo.
- Conversacion multimodal: acepta texto, imagenes y audio como entrada en cada turno.
- Trazabilidad de organos (`organ_trace`): el modelo expone que modulos se han activado en cada turno.
- Ejecucion en CPU sin GPU, con aproximadamente 250 ms por turno.
- Capacidad de tool calling, function calling, agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Demostracion interactiva en navegador: el modelo se puede probar directamente en el Space de Hugging Face sin instalacion, con entrada de texto, microfono y fotos, lo que sirve para mostrar el concepto de sintesis de pesos zero-shot a un publico tecnico.
- Prototipado de investigacion en espacio de pesos: sirve como caso de estudio reproducible de generacion de modelos completos mediante `mvm`, permitiendo comparar pesos sintetizados frente a pesos entrenados en tareas sencillas de clasificacion y generacion.
- Clasificacion rapida de escenas en entornos con recursos limitados: el modulo `eyes` puede etiquetar imagenes de 64x64 en 5 categorias en CPU, adecuado para demos educativas o pipelines de bajo coste donde no se requiere alta precision.
- Clasificacion de paisajes sonoros en dispositivos embebidos: el modulo `ears` procesa audio a 16 kHz en 5 categorias con 42,8 K de parametros, viable en entornos con memoria muy restringida.
- Analisis de tono emocional en conversaciones: el modulo `empathy` clasifica el tono del texto del usuario en 5 categorias, util como componente auxiliar en prototipos de interfaces conversacionales.
- Recuperacion asociativa de turnos previos: el modulo `memory` permite recuperar turnos anteriores de la sesion por similitud cross-modal, util para experimentar con memoria conversacional ligera en ausencia de ventanas de contexto largas.
- Companero conversacional experimental: el nucleo `brain` ofrece respuestas reflexivas sobre temas filosoficos y naturales, adecuado para demos de interaccion persona-maquina con voz definida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica reportada es la fidelidad al manifold de Theta-3B: R2 de 0,991 (`brain`), 0,989 (`eyes`), 0,986 (`memory`), 0,983 (`empathy`) y 0,980 (`ears`), con 5 de 5 modulos dentro del manifold. La model card indica aproximadamente 250 ms por turno en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo se ejecuta en CPU y los pesos ocupan aproximadamente 0,1 GB en Float32, por lo que cabe en cualquier equipo moderno.
- GPU recomendadas: no se requieren; el modelo esta disenado para ejecutarse en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque no es necesario.
- Opciones de despliegue: `transformers` con `AutoModel` y `trust_remote_code=True`; ejecucion en navegador mediante Web Worker en Float32 a traves del Space de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 250 ms por turno en CPU segun la model card.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (modelos sintetizados en espacio de pesos o conjuntos multimodales de ~15 M de parametros). El unico modelo relacionado mencionado es el base `weightspacelabs/theta-3B`, del que `whim-15M` deriva sus pesos, pero no es una alternativa comparable en tamano ni en tarea.

## Limitaciones y advertencias

- Los pesos no se han entrenado sobre datos de tarea (K=0 pasos de gradiente); el comportamiento del modelo depende por completo de la fidelidad de la sintesis en espacio de pesos y no de un ajuste supervisado.
- Los clasificadores sensoriales son de granularidad muy gruesa: `eyes` solo distingue 5 clases sobre imagenes de 64x64 y `ears` 5 clases sobre audio a 16 kHz, lo que limita su uso fuera de demos.
- La ventana de contexto del nucleo `brain` es de 1 turno en RoPE; la memoria de sesion depende del modulo `memory` y de su recuperacion por similitud, no de un contexto largo nativo.
- Idiomas soportados no disponibles; la model card esta en ingles y no se documenta soporte multilingue.
- No hay datos publicados de benchmarks, sesgos ni tasas de alucinacion; no se recomienda su uso en produccion sin evaluacion propia.
- Requiere `trust_remote_code=True` y la libreria `model-vending-machine`, con codigo personalizado, lo que implica revisar el codigo antes de ejecutarlo en entornos sensibles.
- Licencia MIT: permite uso comercial, pero el modelo es un proyecto de exhibicion tecnica sin garantias de calidad.
- El modelo tiene una voz y tematica muy acotadas (filosofia de la mente, naturaleza, compasion), lo que restringe su adecuacion a tareas generales.

## Enlaces

- Hugging Face: https://huggingface.co/ninachaubal/whim-15M
- Space de demostracion: https://huggingface.co/spaces/ninachaubal/whim
- Repositorio Model Vending Machine: https://github.com/ninachaubal/model-vending-machine
- Modelo mvm base: https://huggingface.co/ninachaubal/mvm-theta3b
- Modelo Theta-3B: https://huggingface.co/weightspacelabs/theta-3B
