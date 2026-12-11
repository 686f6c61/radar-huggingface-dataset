# Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix

## Resumen

Qwen3.5-4B-Base-Tenstorrent-Tensix es una cuantizacion del modelo base Qwen3.5-4B-Base de Alibaba Qwen, adaptada especificamente para su ejecucion sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole, nucleos Tensix). La desarrolla Xylolabs y emplea formatos de coma flotante por bloques (block floating point, BFP) junto con una tecnica propia de cuantizacion denominada tensix-bfp-gptq. El modelo resuelve el problema de desplegar un transformer de 4.000 millones de parametros en hardware no-GPU con memoria limitada, manteniendo una divergencia controlada respecto al modelo original en bfloat16.

El repositorio incluye cuatro variantes: BFP4 y BFP8, cada una en formato desempaquetado y empaquetado como tiles de Tensix. La variante BFP4 ocupa 3,283 GB empaquetada con un KL medio de 0,03398 frente a BF16, mientras que BFP8 ocupa 5,065 GB con un KL medio de 0,00072. Estas cifras se miden sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 y Wikipedia en coreano), con un limite de KL medio fijado en 1,5 veces la referencia Q4_K_M.

Es relevante ahora porque amplia el ecosistema de inferencia de Qwen3.5 a aceleradores alternativos a NVIDIA, y porque el modelo base conserva la plantilla de chat aunque no esta ajustado por instrucciones: esta pensado para fine-tuning, experimentos de aprendizaje en contexto y evaluacion de la cadena de herramientas de Tenstorrent (tt-metal, ttnn, tt-forge). El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas DeltaNet; pesos cuantizados a BFP4/BFP8 para Tensix |
| Parametros totales | 4B (heredados de Qwen3.5-4B-Base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion, MLP y DeltaNet; bfloat8_b en a/b de DeltaNet) y BFP8 (bfloat8_b en atencion, DeltaNet y MLP); resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/); los packed usan tiles de Tensix |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base es un transformer de 4.000 millones de parametros que incorpora capas DeltaNet junto con atencion estandar, segun se deduce de la descripcion de los modulos cuantizados (attention, DeltaNet, MLP). Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento mediante el metodo tensix-bfp-gptq de Xylolabs, que combina GPTQ con formatos de coma flotante por bloques propios de los nucleos Tensix. En BFP4, los pesos de atencion, MLP y DeltaNet se almacenan en bfloat4_b, salvo los parametros a/b de DeltaNet, que se mantienen en bfloat8_b; el resto de tensores permanece en bf16 o float32. En BFP8, atencion, DeltaNet y MLP van en bfloat8_b.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO; la model card de esta cuantizacion no los detalla. La innovacion tecnica destacable es el empaquetado en tiles de Tensix (carpetas -packed), que almacena los mismos valores que las carpetas desempaquetadas pero en el formato nativo del hardware, con identidad tensor a tensor salvo el signo del cero (-0.0 se carga como +0.0). Esto permite cargar los pesos directamente con tensix-runner (commit 1cd8d64 o posterior) sin conversion en tiempo de ejecucion.

## Capacidades

- Generacion de texto autoregresiva: es un modelo base preentrenado, por lo que continua texto en lugar de seguir instrucciones.
- Razonamiento y conocimiento general heredados de Qwen3.5-4B-Base; no se documentan resultados especificos en esta ficha.
- Capacidades multimodales declaradas por el pipeline image-text-to-text, presumiblemente heredadas del modelo base.
- Plantilla de chat conservada en el tokenizador, aunque el modelo no esta ajustado por instrucciones.
- Soporte multilingue: la evaluacion de cuantizacion incluye texto en ingles y coreano, lo que indica cobertura al menos de esos idiomas.
- Inferencia sobre NPU Tenstorrent mediante ttnn y tt-metal, con tipos nativos bfloat4_b y bfloat8_b.
- No se documenta soporte de tool calling, function calling ni razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Fine-tuning sobre hardware Tenstorrent: al ser un modelo base con licencia Apache 2.0, se puede ajustar para tareas concretas (clasificacion, extraccion, generacion de dominio) y desplegar despues en Wormhole o Blackhole con las variantes BFP8 para maxima fidelidad.
- Experimentacion con aprendizaje en contexto: el modelo base admite ejemplos en el prompt; la variante BFP8, con KL medio de 0,00072, preserva practicamente el comportamiento del BF16 en tareas de few-shot.
- Evaluacion de la cadena de herramientas de Tenstorrent: sirve como banco de pruebas para tt-metal, ttnn y tt-forge, verificando carga de tiles, memoria DRAM y precision numerica en NPU.
- Despliegue en entornos con memoria limitada: la variante BFP4 desempaquetada ocupa 3,283 GB, lo que permite alojar el modelo completo en aceleradores con poca DRAM y comparar el coste de precision (KL 0,03398) frente a BFP8.
- Prototipado de asistentes conversacionales: aunque no esta ajustado por instrucciones, la plantilla de chat del tokenizador permite construir un pipeline de dialogo tras un fine-tuning ligero supervisado.
- Investigacion en cuantizacion: las cuatro carpetas y el script verify_grid.py permiten reproducir la comparacion tensor a tensor entre formatos desempaquetados y empaquetados, util para estudiar el impacto de BFP4 frente a BFP8.
- Generacion de texto en lote sobre aceleradores de bajo consumo: con BFP8 empaquetado (7,258 GB) o BFP4 empaquetado (5,476 GB) se puede servir continuacion de texto en ingles y coreano con latencia predecible en hardware Tensix.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL respecto a BF16 sobre 8.188 posiciones de texto en ingles y coreano. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Variante | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| BFP4 (bfp4/) | 3,283 | 0,03398 |
| BFP4 packed (bfp4-packed/) | 5,476 | 0,03398 |
| BFP8 (bfp8/) | 5,065 | 0,00072 |
| BFP8 packed (bfp8-packed/) | 7,258 | 0,00072 |

El limite de aceptacion declarado es un KL medio de 1,5 veces la referencia Q4_K_M; ambas variantes quedan por debajo segun la model card.

## Requisitos de hardware

- VRAM/DRAM estimada: 3,283 GB para BFP4 desempaquetado, 5,476 GB para BFP4 empaquetado, 5,065 GB para BFP8 desempaquetado y 7,258 GB para BFP8 empaquetado (tamanos de fichero declarados).
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole con nucleos Tensix; no esta pensado para GPU NVIDIA ni para CPU.
- No cabe en GPU de consumo en su formato nativo, ya que los tipos bfloat4_b y bfloat8_b son especificos de ttnn; la carga en Transformers se hace en bfloat16 y requiere memoria equivalente al modelo de 4B en precision completa.
- Opciones de despliegue: ttnn y tt-metal para ejecucion en Tensix; tensix-runner (commit 1cd8d64 o posterior) para las carpetas empaquetadas; Transformers con dtype bfloat16 para inspeccion o validacion fuera del acelerador. No se documenta soporte de vLLM, llama.cpp u Ollama para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix | 4B | no disponible | BFP4 / BFP8 (Tensix) | Apache 2.0 | NPU Tenstorrent |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | BF16 original | Apache 2.0 | GPU/CPU genericas |
| Referencia Q4_K_M citada en la model card | no disponible | no disponible | Q4_K_M (GGUF) | no disponible | CPU/GPU consumer |

La comparativa se limita a los datos publicados: la cuantizacion de Xylolabs se evalua frente a Q4_K_M como referencia de calidad y frente al BF16 del modelo base. No se dispone de comparaciones con otras cuantizaciones para Tensix ni con modelos de otros fabricantes en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo base preentrenado: no sigue instrucciones ni esta alineado; usarlo como asistente sin fine-tuning producira continuaciones de texto, no respuestas.
- La evaluacion de calidad se limita a KL sobre texto en ingles y coreano; el comportamiento en otros idiomas no esta verificado.
- BFP4 introduce una divergencia notable (KL 0,03398) frente a BF16; para tareas sensibles a la precision conviene BFP8 (KL 0,00072).
- Los pesos estan ligados al hardware Tensix: no son portables a GPU sin conversion y la carga en Transformers se realiza en bfloat16, lo que anula el ahorro de memoria.
- Riesgo de alucinacion inherente a un modelo de 4B sin ajuste por instrucciones; no se documentan mitigaciones.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el NOTICE recoge los cambios respecto al modelo base; conviene revisarlo antes de redistribuir.
- El pipeline declarado (image-text-to-text) no se detalla en la model card de esta cuantizacion; verificar las capacidades multimodales contra el modelo base antes de usarlas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- README del modelo base (commit referenciado): https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Qwen Chat: https://chat.qwen.ai
- Benchmarks completos: BENCHMARKS.md dentro del repositorio del modelo
- Licencia: LICENSE dentro del repositorio del modelo
