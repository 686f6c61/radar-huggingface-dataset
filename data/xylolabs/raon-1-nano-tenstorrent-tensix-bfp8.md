# Xylolabs/Raon-1-nano-Tenstorrent-Tensix-BFP8

## Resumen

Raon-1-nano-Tenstorrent-Tensix-BFP8 es una cuantizacion del modelo Raon-1-nano de KRAFTON, publicada por Xylolabs y orientada especificamente al hardware de aceleracion de Tenstorrent (arquitecturas Tensix Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una distribucion de pesos en formato block floating point de 8 bits (bfloat8_b) que conserva la arquitectura y el comportamiento del modelo base, pero con un empaquetado optimizado para tt-metal y la libreria ttnn.

El modelo base es un transformer de aproximadamente 3.530 millones de parametros, con capacidades de generacion de texto en coreano e ingles, y una licencia Apache 2.0 que permite uso comercial. La cuantizacion de Xylolabs aplica bfloat8_b a las capas MLP, delta-attention, gated MLA (excepto `kv_b_proj`), la entrada de cada capa y el LM head, manteniendo el resto en bf16, con una divergencia media de KL de 0.0019 frente a BF16.

Su relevancia actual radica en que permite desplegar un modelo de ~3.5B parametros en aceleradores Tenstorrent sin reentrenar ni reescribir el modelo, manteniendo una calidad numerica muy cercana al original. Es una pieza util para equipos que evaluan alternativas a GPU en inferencia de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con delta-attention y gated MLA (multi-head latent attention) |
| Parametros totales | 3.529.911.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b) en MLP, delta-attention, gated MLA excepto `kv_b_proj`, entrada por capa y LM head; resto en bf16 |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp8/`), compatible con Transformers via `trust_remote_code` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer con atencion latente multi-cabeza (gated MLA) y un mecanismo de delta-attention, que reduce el coste de atencion reutilizando informacion entre capas. La cuantizacion de Xylolabs no modifica la topologia: aplica block floating point de 8 bits (bfloat8_b) a las proyecciones MLP, las capas de delta-attention, las proyecciones de gated MLA salvo `kv_b_proj`, la entrada de cada capa y el LM head, dejando el resto de tensores en bf16. La capa de prediccion multi-token del modelo base no se incluye en esta distribucion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion principal de esta publicacion es el empaquetado para tt-metal/ttnn, que permite ejecutar el modelo en silicio Tensix con una perdida de calidad medida (KL media de 0.0019 frente a BF16).

## Capacidades

- Generacion de texto autoregresiva en coreano e ingles.
- Razonamiento y respuesta a preguntas de conocimiento general.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Inferencia determinista con `do_sample=False` para tareas de extraccion y clasificacion.
- Ejecucion en hardware Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal.
- Compatibilidad con el ecosistema Transformers 5.22.1 o superior.
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta empaquetado para Wormhole y Blackhole, lo que permite ejecutar inferencia de un modelo de 3.5B en silicio Tensix sin reentrenamiento, reduciendo la dependencia de GPU.
- Asistente conversacional en coreano e ingles: la plantilla de chat y el soporte bilingue permiten construir bots de atencion al cliente para mercados coreano y angloparlante.
- Generacion de texto en produccion con requisitos de coste energetico: al ejecutarse en hardware especializado, es adecuado para pipelines de generacion de contenido donde el consumo por token es critico.
- Prototipado de investigacion en cuantizacion: sirve como referencia para evaluar el impacto de bfloat8_b en un transformer de ~3.5B con atencion latente.
- Extraccion y resumen de documentos: con contexto suficiente y decodificacion determinista, puede emplearse en tareas de resumen y Q&A sobre texto.
- Evaluacion comparativa de backends: util para equipos que comparan rendimiento y calidad entre GPU y Tenstorrent con el mismo modelo base.
- Educacion y demos: su tamano moderado y licencia permisiva facilitan su uso en entornos docentes y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la divergencia media de KL frente a BF16, de 0.0019, que indica una perdida de calidad muy baja tras la cuantizacion.

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0.0019 |
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 7.1 GB en safetensors; la inferencia en bf16 requiere aproximadamente 7 GB de memoria, y en BFP8 el peso efectivo es menor, aunque parte de los tensores permanecen en bf16.
- GPU recomendadas: no se especifican; el modelo esta pensado para aceleradores Tenstorrent Wormhole y Blackhole.
- Compatibilidad con GPU de consumo: no confirmada; por tamano cabria en tarjetas con 8-12 GB de VRAM, pero el empaquetado BFP8 esta orientado a Tensix.
- Opciones de despliegue: Transformers 5.22.1 o superior con `trust_remote_code=True`; tt-metal/ttnn para hardware Tenstorrent. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Raon-1-nano-Tenstorrent-Tensix-BFP8 | 3.53B | no disponible | Apache 2.0 | Tenstorrent Tensix |
| Raon-1-nano (base) | 3.53B | no disponible | Apache 2.0 | GPU/CPU generico |
| Otros modelos ~3B (p. ej. Llama 3.2 3B, Qwen2.5 3B) | ~3B | 128K en algunos casos | licencias variables | GPU/CPU |

La comparativa con modelos de la misma categoria no puede completarse con datos de rendimiento porque no se han publicado benchmarks en la informacion disponible. La diferencia principal frente al modelo base es el formato de pesos y el hardware objetivo, no la arquitectura ni el tamano.

## Limitaciones y advertencias

- Solo soporta coreano e ingles; el rendimiento en otros idiomas no esta garantizado.
- No se documenta la longitud de contexto, lo que impide planificar cargas con ventanas largas.
- La cuantizacion BFP8 introduce una divergencia medible (KL 0.0019) que puede acumularse en generaciones largas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene revisar el modeling file antes de usarlo en produccion.
- La capa de prediccion multi-token del modelo base no esta incluida, por lo que no se puede usar decodificacion especulativa con ella.
- El empaquetado esta orientado a hardware Tenstorrent; el rendimiento en GPU no esta validado.
- Riesgo de alucinacion inherente a modelos de ~3.5B, especialmente en tareas de conocimiento factual.
- Sesgos no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se debe citar el modelo base KRAFTON/Raon-1-nano.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
