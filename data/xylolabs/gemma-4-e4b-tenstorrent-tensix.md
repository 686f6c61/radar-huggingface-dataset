# Xylolabs/gemma-4-E4B-Tenstorrent-Tensix

## Resumen

Gemma-4-E4B-Tenstorrent-Tensix es una distribucion cuantizada del modelo base google/gemma-4-E4B, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de un empaquetado de los pesos originales en formatos de coma flotante en bloque (block floating point, BFP) que las unidades Tensix pueden consumir directamente mediante las librerias tt-metal, ttnn y tt-forge. El modelo mantiene la licencia Apache 2.0 del modelo base.

El repositorio ofrece dos variantes de cuantizacion: BFP4 (attention y MLP en bfloat4_b, resto en bf16) con un tamano empaquetado de 9,365 GB y una divergencia media KL de 0,05101 frente a BF16, y BFP8 (attention y MLP en bfloat8_b, resto en bf16) con 11,337 GB y una divergencia media KL de 0,00186. La metrica KL se calcula sobre 8.176 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de divergencia de 1,5 veces la referencia Q4_K_M.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Gemma 4 sobre hardware de aceleracion alternativo al ecosistema GPU tradicional, con pesos ya preempaquetados para el formato de tile de Tensix. El pipeline declarado es any-to-any, aunque la model card describe el uso como modelo preentrenado de continuacion de texto sin plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E4B); pesos empaquetados para NPU Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en attention y MLP, resto bf16) y BFP8 (bfloat8_b en attention y MLP, resto bf16) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantizacion (quant4.json, model.safetensors.index.json); empaquetado adicional para ttnn en TILE_LAYOUT |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint google/gemma-4-E4B, no un entrenamiento nuevo. La model card no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, mecanismo de atencion ni si emplea mezcla de expertos); esa informacion corresponderia al informe tecnico Gemma 4 (arXiv:2607.02770) referenciado en la citacion. Lo que si se especifica es que la cuantizacion afecta a las capas de attention y MLP, que pasan a bfloat4_b o bfloat8_b, mientras el resto de tensores permanece en bf16.

El proceso de cuantizacion se apoya en el repositorio tensix-bfp-gptq de Xylolabs, que aplica un esquema de coma flotante en bloque compatible con el formato de tile de Tensix. El repositorio incluye scripts pack_tensix.py y verify_grid.py para empaquetar las matrices y verificar el round-trip de los valores empaquetados contra los originales. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO, ya que no hubo entrenamiento adicional.

## Capacidades

- Continuacion de texto: el modelo es el checkpoint preentrenado y genera continuaciones; la model card indica explicitamente que no dispone de plantilla de chat.
- Generacion en ingles y coreano: la evaluacion de divergencia KL se realizo sobre WikiText-2 test y Wikipedia en coreano, lo que confirma cobertura funcional en ambos idiomas.
- Inferencia sobre NPU Tensix: los pesos estan empaquetados para ejecutarse en Wormhole y Blackhole mediante ttnn, con soporte de los formatos bfloat4_b y bfloat8_b.
- Compatibilidad con transformers: la model card muestra carga mediante AutoModelForCausalLM y AutoTokenizer con dtype bfloat16 y device_map auto.
- Capacidades del modelo base: al derivar de google/gemma-4-E4B, hereda las capacidades de ese checkpoint, pero la model card de esta distribucion no las enumera ni las valida.
- Tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: el pipeline declarado es any-to-any, pero la model card no describe ni valida ninguna modalidad adicional.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es ejecutar Gemma 4 E4B en aceleradores Wormhole o Blackhole, usando la variante BFP8 para maxima fidelidad (KL 0,00186) o BFP4 para reducir huella a 9,365 GB cuando la memoria de la NPU es limitada.
- Investigacion en cuantizacion de bajo nivel: los scripts pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y verificar el round-trip de los valores, lo que sirve para estudiar el impacto de BFP4 y BFP8 en la calidad del modelo.
- Evaluacion comparativa de formatos: con dos carpetas (bfp4 y bfp8) y metricas KL publicadas, se puede medir la degradacion de calidad frente a BF16 y frente a Q4_K_M en un mismo hardware.
- Generacion de texto en ingles y coreano: el modelo preentrenado puede usarse para continuacion de texto en ambos idiomas, que son los cubiertos por la evaluacion KL.
- Prototipado en pipelines de transformers: la carga estandar con AutoModelForCausalLM permite integrar el modelo en flujos de Python existentes antes de migrar a la NPU.
- Benchmarking de throughput en Tensix: al estar preempaquetado en TILE_LAYOUT, sirve para medir latencia y throughput de inferencia en NPU sin tener que convertir pesos manualmente.

## Benchmarks y rendimiento

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| BFP4 | Attention y MLP bfloat4_b; resto bf16 | 9,365 | 0,05101 |
| BFP8 | Attention y MLP bfloat8_b; resto bf16 | 11,337 | 0,00186 |

La divergencia KL se calcula sobre 8.176 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria de acelerador: 9,365 GB para la variante BFP4 y 11,337 GB para BFP8, en tamano empaquetado.
- GPU compatibles: no aplica como objetivo principal; el modelo esta pensado para NPU Tensix (Wormhole, Blackhole). La carga en GPU mediante transformers es posible pero no es el escenario optimizado.
- Consumer GPU: no disponible; la model card no indica compatibilidad con GPUs de consumo.
- Opciones de despliegue: ttnn sobre tt-metal para Tensix; transformers con AutoModelForCausalLM para carga estandar en bf16. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-Tenstorrent-Tensix | no disponible | no disponible | BFP4, BFP8 | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) |
| google/gemma-4-E4B | no disponible | no disponible | bf16 (original) | Apache 2.0 | GPU/CPU generico |
| Referencia Q4_K_M | no disponible | no disponible | Q4_K_M | no disponible | GPU/CPU generico |

La comparativa se limita al modelo base y a la referencia Q4_K_M citada en la model card. No se dispone de datos de otros modelos cuantizados para Tensix en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint preentrenado sin plantilla de chat: no esta ajustado para instrucciones ni para conversacion multi-turno.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,05101 frente a BF16, muy superior a la de BFP8 (0,00186); para tareas sensibles a la fidelidad conviene usar BFP8.
- La evaluacion de calidad solo cubre ingles y coreano; el comportamiento en otros idiomas no esta validado.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto especificas de esta distribucion.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial debe verificarse contra la licencia original de google/gemma-4-E4B y el NOTICE del repositorio.
- El pipeline declarado es any-to-any, pero la model card no describe ni valida capacidades multimodales; conviene no asumirlas en produccion.
- El despliegue optimizado requiere hardware Tenstorrent y las librerias tt-metal, ttnn y tt-forge; fuera de ese ecosistema el rendimiento no esta caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix/blob/main/LICENSE
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
