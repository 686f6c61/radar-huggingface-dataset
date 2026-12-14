# Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix

## Resumen

Ling-3.0-tiny-Tenstorrent-Tensix es una cuantizacion del modelo inclusionAI/Ling-3.0-tiny realizada por Xylolabs, optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base emplea una arquitectura hibrida denominada bailing_hybrid, que combina atencion lineal KDA (Kimi Delta Attention) con atencion MLA (Multi-head Latent Attention), ademas de capas MLP densas y expertos. Esta version cuantiza a formato block-floating-point bfloat4_b (BFP4) las matrices de KDA, MLA, MLP denso, expertos y la cabeza LM, manteniendo el resto en bf16 o float32.

El paquete pesa 4,794 GB empaquetado (frente a los 15,8 GB del repositorio completo) y presenta una divergencia media de KL de 0,0903 respecto a BF16, medida sobre 16.276 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat. El limite de calidad declarado es 1,5 veces la KL de referencia de Q4_K_M.

La relevancia de esta ficha radica en que es una de las pocas distribuciones publicas de un modelo Ling de inclusionAI adaptada al ecosistema Tenstorrent (tt-metal, ttnn, tt-forge), lo que permite ejecutar inferencia en hardware NPU alternativo a las GPU convencionales. La licencia es MIT, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido bailing_hybrid: atencion lineal KDA + atencion MLA, MLP denso y expertos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en KDA, MLA, MLP denso, expertos y LM head; resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (con metadatos quant4.json e index.json para empaquetado en Tensix) |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny, de inclusionAI, utiliza una arquitectura hibrida etiquetada como bailing_hybrid. Combina capas de atencion lineal KDA (Kimi Delta Attention) con capas de atencion MLA (Multi-head Latent Attention), e incorpora componentes de tipo experto junto a MLP denso. Esta distribucion esta cuantizada por Xylolabs mediante una tecnica de block-floating-point (BFP4, formato bfloat4_b de TTNN) aplicada a las matrices de proyeccion KDA y MLA, al MLP denso, a los expertos y a la cabeza LM, mientras que el resto de tensores permanece en bf16 o float32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La innovacion tecnica destacable de esta distribucion es el empaquetado especifico para Tensix: las matrices se almacenan en formato bfloat4_b con layout TILE y memoria DRAM, y se documentan excepciones de empaquetado para q_b_proj y kv_a_proj_with_mqa en las capas 3, 7, 11, 15, 19 y 23, donde se recortan filas y se reordena el sufijo rotatorio en indices pares e impares. La verificacion de correctitud se realiza comparando la conversion a torch con el tensor original.

## Capacidades

- Generacion de texto autoregresiva con soporte de plantilla de chat (apply_chat_template).
- Razonamiento y conversacion multi-turno, heredado del modelo base Ling-3.0-tiny.
- Capacidades de codigo y matematicas: no confirmadas de forma explicita en la informacion disponible, pero plausibles por herencia del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la evaluacion KL cubre ingles y coreano, lo que sugiere soporte para ambos idiomas; el resto no disponible.
- Capacidad especial: inferencia en NPU Tensix (Wormhole, Blackhole) mediante tt-metal, ttnn y tt-forge; tambien ejecutable en GPU con transformers y flash-linear-attention.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado para NPU Wormhole y Blackhole, por lo que encaja en entornos que ya dispongan de estas tarjetas y quieran ejecutar un LLM sin depender de GPU NVIDIA.
- Inferencia en memoria reducida: con 4,794 GB empaquetados en BFP4, permite servir generacion de texto en dispositivos con DRAM limitada dentro del ecosistema Tensix.
- Prototipado de pipelines de texto en ingles y coreano: la evaluacion KL sobre WikiText-2 y Wikipedia coreana respalda su uso en tareas de generacion y resumen en ambos idiomas.
- Chat multi-turno con plantilla de chat: el modelo soporta apply_chat_template, lo que facilita su integracion en asistentes conversacionales.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de BFP4 frente a BF16 y Q4_K_M en tareas de generacion.
- Investigacion en atencion hibrida: al conservar la arquitectura KDA + MLA, es util para estudiar el comportamiento de atencion lineal en hardware NPU.
- Integracion en pipelines de transformers: el quickstart con trust_remote_code permite usarlo como cualquier modelo de Hugging Face en GPU con las dependencias CUDA/FLA adecuadas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media a BF16 | 0,0903 |
| Posiciones evaluadas | 16.276 |
| Corpus de evaluacion | WikiText-2 test (ingles) y Wikipedia coreana, texto plano y plantilla de chat |
| Limite de calidad declarado | 1,5x la KL de referencia de Q4_K_M |
| Tamano empaquetado (BFP4) | 4,794 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete BFP4 ocupa 4,794 GB empaquetado, por lo que la huella en memoria del dispositivo sera del orden de esa cifra mas overhead de activaciones y cache KV.
- GPU recomendadas: no especificadas; el quickstart usa device_map="auto" con torch_dtype bfloat16 y requiere dependencias CUDA y flash-linear-attention 0.4.2.
- NPU objetivo: Tenstorrent Wormhole y Blackhole (Tensix), mediante tt-metal, ttnn y tt-forge.
- Cabe en GPU consumer: no confirmado; el tamano empaquetado sugiere que podria caber en GPU con 8 GB o mas, pero no hay dato oficial.
- Opciones de despliegue: transformers (trust_remote_code=True, Transformers 4.57.1), scripts pack_tensix.py y verify_grid.py para empaquetado en Tensix; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Tenstorrent-Tensix (este) | no disponible | no disponible | safetensors BFP4 | MIT | Tensix (Wormhole, Blackhole) |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | safetensors bf16 | MIT | GPU |
| Referencia Q4_K_M (mencionada en la model card) | no disponible | no disponible | cuantizacion Q4_K_M | no disponible | GPU/CPU |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL de 0,0903 frente a BF16; puede degradar la calidad en tareas sensibles.
- El empaquetado para Tensix requiere respetar excepciones especificas en q_b_proj y kv_a_proj_with_mqa (capas 3, 7, 11, 15, 19 y 23) y un reordenamiento rotatorio concreto; un empaquetado incorrecto invalida los resultados.
- El quickstart en GPU exige el codigo original con trust_remote_code=True, Transformers 4.57.1 y flash-linear-attention 0.4.2, lo que limita la portabilidad.
- Idiomas soportados no declarados formalmente; la evaluacion solo cubre ingles y coreano.
- No hay datos publicados de benchmarks de tareas, sesgos ni tasas de alucinacion.
- La licencia MIT se hereda del modelo original; el archivo de modelado original conserva cabecera Apache-2.0, lo que conviene revisar antes de uso comercial.
- El repositorio tiene 154 descargas y 0 likes, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Assets de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
