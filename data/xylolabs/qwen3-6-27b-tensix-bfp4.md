# Xylolabs/Qwen3.6-27B-Tensix-BFP4

## Resumen

Qwen3.6-27B-Tensix-BFP4 es una cuantizacion del modelo Qwen3.6-27B de Qwen Team, adaptada especificamente para su ejecucion sobre aceleradores Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). La cuantizacion la firma Xylolabs mediante su herramienta tensix-bfp-gptq, que aplica block floating point (bfloat4_b) a las capas de atencion, DeltaNet y MLP, manteniendo el resto de los pesos en bf16. El resultado es un checkpoint de aproximadamente 18,8 GB empaquetado, frente a los mas de 55 GB que ocuparia el modelo en bf16.

El modelo base es un transformer denso de 27.781.427.952 parametros (unos 27,8 mil millones) con capacidad multimodal imagen-texto, segun el pipeline declarado image-text-to-text. La relevancia de esta ficha radica en que es una de las primeras distribuciones publicas de pesos de un modelo de esta escala optimizados para el stack TT-Metal/TT-NN de Tenstorrent, lo que permite desplegar un LLM de 27B en hardware de inferencia alternativo a NVIDIA.

La cuantizacion mantiene una divergencia KL media de 0,03097 frente a BF16 sobre 16.240 posiciones de texto en ingles y coreano, y ofrece una segunda variante BFP8 con KL de 0,00081. La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (imagen-texto), con capas DeltaNet segun la model card |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atencion, DeltaNet y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json y model.safetensors.index.json) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B es un transformer denso de aproximadamente 27,8 mil millones de parametros. La model card de la cuantizacion menciona explicitamente capas de atencion, DeltaNet y MLP como los modulos cuantizados, lo que sugiere una arquitectura hibrida que combina atencion clasica con mecanismos DeltaNet (una variante de attention lineal recurrente). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) en la informacion proporcionada.

La innovacion tecnica de esta distribucion es el esquema de cuantizacion block floating point aplicado con GPTQ sobre el stack de Tenstorrent. Cada matriz se empaqueta en formato tile de TT-NN (ttnn.bfloat4_b o ttnn.bfloat8_b) y se verifica mediante round-trip en dispositivo: el script verify_grid.py comprueba que los valores empaquetados coinciden con los originales. La model card reporta que en Blackhole, 32 tokens greedy coinciden con transformers sobre los mismos pesos, y que las capas 0, 32 y 63 alcanzan un PCC de al menos 0,99999, lo que respalda la fidelidad numerica de la cuantizacion en hardware.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.6-27B.
- Procesamiento multimodal imagen-texto segun el pipeline declarado (image-text-to-text), aunque la torre de vision no se ejecuta aun en dispositivo Tensix.
- Generacion de codigo: el titulo del paper del modelo base lo describe como "Flagship-Level Coding in a 27B Dense Model".
- Capacidades multilingues: la evaluacion de la cuantizacion cubre ingles y coreano, pero no se detalla la lista completa de idiomas.
- Ejecucion en aceleradores Tenstorrent Wormhole y Blackhole mediante TT-Metal/TT-NN.
- Compatibilidad con transformers para inferencia en GPU/CPU usando los pesos cuantizados como bf16.
- Soporte de plantilla de chat (chat template) para conversaciones multi-turno.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia de un LLM de 27B en hardware Tenstorrent: el caso principal. Un equipo con TT-QuietBox 2 (dos chips Blackhole p300c) puede servir el modelo en BFP8 con 1.300 tok/s de prefill y 10,9 tok/s de decode, evitando depender de GPUs NVIDIA.
- Evaluacion de cuantizacion block floating point: investigadores que estudien el impacto de bfloat4_b/bfloat8_b en modelos densos pueden usar los checkpoints y los scripts de verificacion para reproducir las metricas KL reportadas.
- Generacion de codigo asistida en entornos con hardware Tenstorrent: el modelo base esta orientado a coding, y la variante BFP8 mantiene una KL de 0,00081, adecuada para tareas donde la fidelidad es critica.
- Prototipado multimodal en GPU: cargando los pesos con transformers en bf16 se puede usar la capacidad imagen-texto del modelo base, aunque la torre de vision no corre en Tensix.
- Despliegue en produccion con presupuesto de memoria ajustado: el checkpoint BFP4 ocupa 18,8 GB empaquetado, lo que reduce los requisitos de DRAM frente a bf16.
- Investigacion en eficiencia energetica: la model card reporta 101,6 W de consumo en decode sobre Blackhole, un dato util para comparar coste energetico por token frente a alternativas.
- Fine-tuning o destilacion sobre el modelo base: al estar los pesos en safetensors y con licencia Apache 2.0, se puede partir de ellos para adaptaciones posteriores.

## Benchmarks y rendimiento

Datos de rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, dos chips p300c en tensor parallel, batch 1, decode eager sin MTP, relojes de fabrica, media de 3 ejecuciones):

| Metrica | BFP8 |
|---|---|
| Prefill pp512 (tok/s) | 1.300 |
| Primer token con prompt de 512 tokens (ms) | 393,9 |
| Decode tg128 (tok/s) | 10,9 |
| Decode a profundidad 4096 (tok/s) | 10,8 |
| Potencia en decode (W) | 101,6 |

Calidad de cuantizacion (KL media frente a BF16 sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, con y sin plantilla de chat):

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 | 18,788 | 0,03097 |
| BFP8 | 30,963 | 0,00081 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint BFP4 empaquetado ocupa 18,8 GB y el BFP8 31,0 GB; en inferencia con transformers los pesos se cargan como bf16, por lo que se necesita espacio equivalente al modelo completo (mas de 55 GB).
- Hardware objetivo: aceleradores Tenstorrent Wormhole y Blackhole; el benchmark reportado usa una placa TT-QuietBox 2 con dos chips Blackhole p300c.
- GPU consumer: no se documenta soporte nativo de bfloat4_b en GPUs consumer; para ejecucion en GPU se usaria el checkpoint como bf16, lo que requiere GPUs de 80 GB (A100/H100) o multiples GPUs de 24 GB.
- Opciones de despliegue: TT-Metal v0.81.1 con TT-NN 0.83.0 para dispositivo; transformers con device_map="auto" para GPU/CPU; scripts pack_tensix.py y verify_grid.py para empaquetado y verificacion.
- Latencia y throughput: prefill de 1.300 tok/s, primer token en 393,9 ms con prompt de 512 tokens y decode de 10,9 tok/s en Blackhole segun la model card.
- La torre de vision no se ejecuta en dispositivo Tensix; solo se soportan prompts de texto en esa ruta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-Tensix-BFP4 | 27,8B | no disponible | Apache 2.0 | Tenstorrent Wormhole/Blackhole | Cuantizacion BFP4/BFP8, 18,8 GB empaquetado |
| Qwen/Qwen3.6-27B (base) | 27,8B | no disponible | Apache 2.0 | GPU/CPU generico | Pesos bf16 sin cuantizar, referencia de calidad |
| Qwen3.6-27B-Tenstorrent-Tensix-BFP8 | 27,8B | no disponible | Apache 2.0 | Tenstorrent Wormhole/Blackhole | Variante BFP8, 31,0 GB, KL 0,00081 |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,03097 frente a BF16, superior a la de BFP8 (0,00081); para tareas sensibles a la precision conviene usar BFP8.
- La torre de vision no funciona en dispositivo Tensix: la ruta multimodal solo esta disponible cargando los pesos con transformers en GPU/CPU.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion en la informacion disponible.
- Riesgo de alucinacion inherente a los LLM de esta escala; no se reportan evaluaciones de factualidad.
- La longitud de contexto no esta especificada en la model card de la cuantizacion.
- La lista completa de idiomas soportados no esta disponible; la evaluacion KL solo cubre ingles y coreano.
- El uso comercial esta permitido por la licencia Apache 2.0, pero conviene revisar el archivo NOTICE por los cambios introducidos por Xylolabs.
- El rendimiento reportado corresponde a una configuracion concreta (TT-QuietBox 2, TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0); otras configuraciones pueden variar.
- El decode de 10,9 tok/s es bajo para aplicaciones interactivas de altas prestaciones; el modelo esta pensado para despliegues donde el hardware Tenstorrent es el objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de benchmarks: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
