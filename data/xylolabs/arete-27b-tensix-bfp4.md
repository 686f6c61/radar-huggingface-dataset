# Xylolabs/Arete-27B-Tensix-BFP4

## Resumen

Arete-27B-Tensix-BFP4 es una cuantizacion del modelo NousResearch/Arete-27B, un ajuste fino supervisado (SFT) de Qwen/Qwen3.8-27B realizado por Nous Research. La publica Xylolabs, un estudio especializado en optimizacion de modelos para aceleradores Tenstorrent, y su proposito es ejecutar el modelo en las NPU Tensix de Tenstorrent (arquitectura Blackhole) empleando formatos de coma flotante por bloques (block floating point) nativos del hardware: bfloat4_b y bfloat8_b.

El modelo conserva los 27.356.728.560 parametros del modelo base (27,36 mil millones), pero reduce el peso empaquetado hasta 17,596 GB en la variante BFP4 y 30,963 GB en la BFP8, frente a los 106 GB del repositorio completo. La cuantizacion se aplica a las capas de atencion, DeltaNet y MLP, mientras que el LM head se mantiene en bfloat8_b y el resto en bf16. La licencia es Apache 2.0, heredada del modelo base.

La relevancia de esta ficha reside en que no es un modelo nuevo, sino un artefacto de despliegue: permite servir un modelo de 27B en una sola NPU Blackhole con un coste de fidelidad medido (KL medio de 0,02909 para BFP4 y 0,00071 para BFP8 frente a BF16). Es de interes para quienes evaluen inferencia en hardware no convencional (Tenstorrent frente a GPU) y para quienes necesiten cuantizaciones de 4 bits con degradacion controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas DeltaNet (heredada de Qwen3.8-27B), con torre de vision en el modelo base |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) por bloques; LM head en bfloat8_b; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con metadatos de cuantizacion en quant4.json y pack_tensix.py / verify_grid.py |

## Arquitectura y entrenamiento

El modelo base NousResearch/Arete-27B es un ajuste fino supervisado de Qwen/Qwen3.8-27B. La arquitectura combina capas de atencion con capas DeltaNet (un mecanismo de estado recurrente lineal), lo que reduce el coste de atencion en secuencias largas. El modelo base incluye ademas una torre de vision, aunque la model card advierte que dicha torre no se ejecuta aun en el dispositivo Tensix. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica de esta publicacion es la cuantizacion en formatos block floating point propios de Tenstorrent. Cada carpeta (bfp4/ y bfp8/) contiene los pesos cuantizados con un fichero quant4.json que describe el formato por capa, y se incluyen scripts para empaquetar las matrices en tensores TT-NN (pack_tensix.py) y verificar la rejilla cuantizada (verify_grid.py). La fidelidad se mide con divergencia KL sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat, comparando contra BF16.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat.
- Razonamiento y matematicas heredados del modelo base Qwen3.8-27B (no verificados en esta publicacion).
- Generacion de codigo (capacidad del modelo base, no medida en la model card).
- Capacidades de vision en el modelo base, pero la torre de vision no funciona en Tensix segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la evaluacion KL incluye ingles y coreano; el resto de idiomas no esta documentado.
- Modo thinking (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en NPU Tenstorrent: desplegar un modelo de 27B en una sola Blackhole (TT-QuietBox 2 p300c) usando la carpeta bfp8/, con 1.162 tok/s de prefill (pp512) y 8,6 tok/s de decodificacion (tg128) medidos, adecuado para entornos con hardware Tenstorrent y sin GPU.
- Servicio de chat de baja latencia en hardware de bajo consumo: la decodificacion en BFP8 consume 65 W en Blackhole, lo que permite servir conversaciones con un presupuesto energetico muy inferior al de una GPU equivalente.
- Evaluacion de cuantizacion de 4 bits: usar la carpeta bfp4/ (17,596 GB) para medir el impacto de BFP4 en tareas propias, partiendo de un KL medio de 0,02909 frente a BF16 sobre 16.240 posiciones.
- Investigacion en formatos block floating point: el par quant4.json + pack_tensix.py permite reproducir el empaquetado y verificar la rejilla cuantizada con verify_grid.py, util para estudiar la fidelidad de bfloat4_b en capas de atencion y MLP.
- Prototipado de pipelines con transformers: cargar la carpeta bfp4/ con AutoModelForCausalLM en bfloat16 y device_map="auto" para validar prompts y plantillas de chat antes de pasar al dispositivo Tensix.
- Benchmarking comparativo GPU frente a NPU: reproducir las condiciones documentadas (TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0, tensix-runner) y comparar con despliegues en vLLM o llama.cpp sobre GPU.
- Fine-tuning o destilado sobre el modelo base: al ser Apache 2.0 y derivar de un SFT de Qwen3.8-27B, sirve como punto de partida para ajustes posteriores, aunque la cuantizacion no es apta para entrenamiento directo.

## Benchmarks y rendimiento

Fidelidad de cuantizacion (KL medio frente a BF16, 16.240 posiciones de ingles y coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|---|
| BFP4 | Atencion, DeltaNet y MLP en bfloat4_b; LM head en bfloat8_b; resto bf16 | 17,596 | 0,02909 |
| BFP8 | Atencion, DeltaNet y MLP en bfloat8_b; resto bf16 | 30,963 | 0,00071 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, una chip de placa p300c, batch 1, decodificacion trazada, relojes de stock, media de 3 ejecuciones):

| Carpeta | Prefill pp512 (tok/s) | Primer token con prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| BFP8 | 1.162 | 440,4 | 8,6 | 8,6 | 65,0 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card indica que 32 tokens greedy en el dispositivo coinciden con transformers sobre los mismos pesos.

## Requisitos de hardware

- VRAM o memoria de dispositivo: la carpeta BFP4 ocupa 17,596 GB empaquetada y la BFP8 30,963 GB; el repositorio completo son 106 GB.
- Hardware objetivo: NPU Tenstorrent Blackhole (una chip de placa p300c, TT-QuietBox 2), con TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0 para las cifras publicadas.
- GPU: no se documentan requisitos ni resultados en GPU; la carga con transformers en bfloat16 requeriria aproximadamente 55 GB de memoria, por encima de una RTX 4090 (24 GB) y dentro de una A100 80 GB o H100 80 GB.
- Cabe en GPU de consumo: no en el formato publicado; en GPU consumer solo seria viable mediante cuantizaciones adicionales no incluidas en este repositorio.
- Opciones de despliegue: TT-NN y tt-metal (demo models/demos/qwen38_27b_qb2 en un checkout de tt-metal v0.81.1), tensix-runner, y transformers para validacion en CPU o GPU.
- Latencia y throughput: 440,4 ms hasta el primer token con prompt de 512 tokens, 1.162 tok/s de prefill y 8,6 tok/s de decodificacion estables hasta profundidad 4096, con 65 W de consumo en decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Arete-27B-Tensix-BFP4 (esta ficha) | 27,36 B | no disponible | BFP4 / BFP8 | Apache 2.0 | Tenstorrent Blackhole |
| NousResearch/Arete-27B (base) | 27,36 B | no disponible | BF16 | Apache 2.0 | GPU / CPU |
| Qwen/Qwen3.8-27B (origen) | 27 B (aproximado) | no disponible | BF16 y otras | no disponible en la informacion | GPU / CPU |

La comparativa se limita a la cadena de derivacion, ya que no se dispone de datos de benchmarks de tareas para contrastar con alternativas de la misma categoria. No disponible para modelos comparables adicionales.

## Limitaciones y advertencias

- La torre de vision del modelo base no se ejecuta en Tensix; solo se admiten prompts de texto en el dispositivo.
- La cuantizacion BFP4 introduce una divergencia medible (KL medio 0,02909 frente a BF16); para tareas sensibles a la fidelidad conviene usar BFP8 (0,00071).
- No se han publicado evaluaciones de tareas (razonamiento, codigo, matematicas) para esta cuantizacion; el unico dato de calidad es la KL sobre ingles y coreano.
- Los datos de rendimiento corresponden a una unica configuracion de hardware y software (TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0, relojes de stock); no son extrapolables a otras versiones ni a otras placas.
- La licencia Apache 2.0 permite uso comercial, pero se heredan los sesgos y riesgos de alucinacion del modelo base, no evaluados en esta publicacion.
- El repositorio es un artefacto de despliegue: los pesos no estan en formato listo para vLLM, llama.cpp u Ollama, y requieren el empaquetado con pack_tensix.py para TT-NN.
- La informacion sobre contexto maximo, idiomas soportados y tool calling no esta disponible en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo origen: https://huggingface.co/Qwen/Qwen3.8-27B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
- Licencia: LICENSE en el repositorio de Hugging Face
