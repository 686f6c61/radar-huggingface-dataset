# Xylolabs/granite-4.2-8b-Tensix-BFP8

## Resumen

Xylolabs/granite-4.2-8b-Tensix-BFP8 es una cuantizacion del modelo ibm-granite/granite-4.2-8b de IBM, adaptada especificamente para su ejecucion sobre las NPU Tensix de Tenstorrent. El trabajo lo firma Xylolabs, que aplica su propio pipeline de cuantizacion por bloques en coma flotante (block floating point, BFP) para producir pesos en formato bfloat8_b y bfloat4_b compatibles con el stack tt-metal/ttnn. El modelo base es un transformer denso de 8.791.592.960 parametros, publicado bajo licencia Apache 2.0 y orientado a generacion de texto multilingue.

La relevancia de esta ficha no esta en el modelo base, sino en el formato de despliegue: permite correr un LLM de casi 9.000 millones de parametros en hardware de inferencia alternativo a las GPU tradicionales, con un coste de calidad medido (divergencia KL respecto a BF16 de 0,00487 para BFP8 y 0,13995 para BFP4). Es un artefacto para quienes trabajan con aceleradores Tenstorrent y necesitan integrar modelos abiertos en produccion sin depender de CUDA.

Conviene subrayar que este repositorio no contiene una version del modelo pensada para transformers convencional con pesos ya cuantizados en un formato estandar tipo GPTQ/AWQ: los pesos estan empaquetados para el layout de tiles de Tensix y requieren el flujo de ttnn para su uso real. La carga via transformers se documenta como referencia, pero el proposito declarado es el despliegue en NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la del modelo base granite-4.2-8b) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (bfloat8_b) y BFP4 (bfloat4_b) por bloques; atencion y MLP cuantizados, resto en bf16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para Tensix; cuantizacion por bloques BFP) |

## Arquitectura y entrenamiento

El modelo no introduce cambios arquitectonicos respecto a ibm-granite/granite-4.2-8b: es un transformer denso de ~8,8 mil millones de parametros. Lo que cambia es el proceso de cuantizacion. Xylolabs aplica un esquema de block floating point en el que las matrices de atencion y MLP se almacenan como bfloat8_b o bfloat4_b (tipos nativos de ttnn), mientras que el resto de tensores permanece en bf16. El empaquetado respeta el layout de tiles de la NPU Tensix y se acompaña de scripts (`pack_tensix.py`, `verify_grid.py`) para empaquetar y verificar la reconstruccion de cada matriz contra los pesos originales.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card tampoco documenta innovaciones de decodificacion (decodificacion especulativa, atencion lineal, etc.) mas alla del propio esquema de cuantizacion BFP. La calidad de la cuantizacion se reporta mediante divergencia KL frente a BF16 sobre 16.216 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat.

## Capacidades

- Generacion de texto y conversacion multi-turno en 12 idiomas (incluido el castellano).
- Razonamiento y comprension lectora propios del modelo base granite-4.2-8b.
- Generacion de codigo y matematicas, segun las capacidades declaradas del modelo base (no verificadas en esta informacion).
- Soporte de plantilla de chat (`apply_chat_template`) para dialogos con roles.
- Ejecucion nativa en NPU Tensix mediante ttnn (bfloat8_b y bfloat4_b).
- Verificacion de integridad de pesos empaquetados con scripts incluidos.
- No se documenta en esta informacion soporte de vision, audio, tool calling ni modo thinking especifico.

## Casos de uso

- Despliegue en hardware Tenstorrent: servir granite-4.2-8b en aceleradores Tensix usando los pesos BFP8, que ofrecen un equilibrio razonable entre tamano (10,1 GB empaquetados) y fidelidad (KL 0,00487).
- Prototipado en entornos sin GPU NVIDIA: equipos que ya operan NPU Tenstorrent pueden ejecutar un LLM de ~9B sin reescribir el pipeline de inferencia hacia CUDA.
- Evaluacion de cuantizacion BFP: investigadores que estudian el impacto de block floating point en calidad pueden comparar BFP4 (KL 0,13995) frente a BFP8 (KL 0,00487) sobre el mismo modelo.
- Generacion de texto multilingue en produccion: el modelo cubre 12 idiomas, incluidos castellano, portugues, frances, aleman, japones, coreano y arabe, lo que permite atender mercados diversos con un solo checkpoint.
- Asistencia conversacional interna: con plantilla de chat y contexto heredado del modelo base, puede usarse en asistentes corporativos sobre infraestructura Tenstorrent.
- Verificacion de integridad en pipelines MLOps: los scripts `pack_tensix.py` y `verify_grid.py` permiten validar que los pesos empaquetados coinciden con los originales antes de desplegar, util en CI de modelos.
- Benchmarking de hardware: sirve como carga de referencia para medir latencia y throughput de NPU Tensix con un modelo denso de ~8,8B.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 6,127 | 10,112 |
| Divergencia KL media vs BF16 | 0,13995 | 0,00487 |
| Cobertura de la medicion KL | 16.216 posiciones (WikiText-2 test + Wikipedia coreano, plano y con plantilla de chat) | idem |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Solo se reporta la divergencia KL respecto a BF16.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP8 ocupa 10,112 GB empaquetados; BFP4 ocupa 6,127 GB empaquetados. El repo completo pesa 33,5 GB porque incluye ambos formatos y los originales.
- Hardware objetivo: NPU Tenstorrent Tensix (stack tt-metal/ttnn). No es un modelo pensado para GPU NVIDIA/AMD.
- GPU consumer: no aplica como destino principal; la carga via transformers con `device_map="auto"` se documenta como referencia, pero los pesos estan empaquetados para Tensix.
- Despliegue: ttnn (apertura de dispositivo, conversion a `TILE_LAYOUT` y `DRAM_MEMORY_CONFIG`), scripts `pack_tensix.py` y `verify_grid.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-Tensix-BFP8 | 8,79B | no disponible | BFP8 / BFP4 | Apache 2.0 | NPU Tensix |
| ibm-granite/granite-4.2-8b (base) | 8,79B | no disponible | bf16 (original) | Apache 2.0 | GPU/CPU |
| Versiones GPTQ/AWQ de modelos ~8B | ~8B | segun base | int4/int8 | segun base | GPU CUDA |

La comparativa directa con alternativas cuantizadas para GPU no es posible con los datos disponibles: no se han publicado en esta informacion resultados de tareas que permitan contrastar calidad frente a GPTQ, AWQ o GGUF.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL notable (0,13995) frente a BF16; no es recomendable para tareas sensibles a la fidelidad sin evaluacion previa.
- La medicion de KL solo cubre ingles y coreano; el impacto en otros idiomas (castellano incluido) no esta cuantificado.
- Los pesos estan empaquetados para Tensix: no son directamente utilizables en pipelines CUDA estandar sin conversion.
- El modelo hereda los sesgos y el riesgo de alucinacion del modelo base; no se documentan mitigaciones adicionales.
- No se especifica la longitud de contexto soportada en esta informacion, lo que impide planificar cargas de contexto largo con garantias.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar `NOTICE` y `LICENSE` del repo para los terminos exactos de los scripts de Xylolabs.
- El repositorio tiene muy poca traccion (181 descargas, 0 likes) y fue creado en noviembre de 2026; la madurez del ecosistema Tensix para produccion debe validarse en cada caso.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md (referenciado en el repo, no enlazado externamente en la informacion disponible)
