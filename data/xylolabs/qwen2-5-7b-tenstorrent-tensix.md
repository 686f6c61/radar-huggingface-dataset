# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix

## Resumen

Qwen2.5-7B-Tenstorrent-Tensix es una version cuantizada del modelo Qwen2.5-7B de Alibaba Qwen, adaptada por Xylolabs para ejecutarse en las NPU Tensix de Tenstorrent. El modelo base es un transformer decoder-only denso de 7.610 millones de parametros con 128.000 tokens de contexto y soporte para 29 idiomas; esta version preserva la arquitectura y los pesos, pero sustituye parte de las matrices por formatos de bloque flotante (block floating point) que el hardware Tensix procesa de forma nativa.

La relevancia de esta ficha no reside en el modelo base —ampliamente conocido desde septiembre de 2024— sino en el proceso de cuantizacion: Xylolabs publica dos variantes, BFP4 y BFP8, con metricas de divergencia KL respecto a BF16 medidas sobre 8.184 posiciones de texto en ingles y coreano. La variante BFP4 ocupa 6,262 GB empaquetada con una KL media de 0,05152, mientras que BFP8 ocupa 9,114 GB con una KL de 0,00133, lo que permite evaluar el coste de calidad de cada formato antes de desplegar en hardware Tenstorrent.

Es importante subrayar que se trata del modelo preentrenado, no de la version instruct: continua texto y no sigue instrucciones, aunque conserva la plantilla de chat del tokenizer. El repositorio incluye scripts de empaquetado (`pack_tensix.py`) y verificacion (`verify_grid.py`) para validar el round-trip de los pesos en `ttnn`, y requiere tt-metal v0.81.1 con `--use_hf_rope` para su ejecucion en TT-Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 7.610 millones (modelo base Qwen2.5-7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (modelo base) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | Ingles declarado en la model card; el modelo base soporta 29 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantizacion (`quant4.json`, `model.safetensors.index.json`) |
| Tamano del repo | 28,3 GB (comprimido BFP4 6,262 GB; BFP8 9,114 GB) |
| Hardware objetivo | NPU Tenstorrent Tensix (tt-metal, ttnn, tt-forge) |
| Version de runtime | tt-metal v0.81.1, flag `--use_hf_rope` en tt-transformers |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B emplea la arquitectura Qwen2: transformer decoder-only con normalizacion RMSNorm, activacion SwiGLU, atencion con RoPE y sesgos QKV, y tokenizer BPE con vocabulario de 151.936 tokens. Fue preentrenado por el equipo Qwen sobre un corpus de 18 billones de tokens con mezcla de datos web, codigo, matematicas y multilingue, seguido de una fase de ajuste supervisado y optimizacion por preferencias (DPO) en la version instruct. Esta ficha corresponde a los pesos preentrenados, sin ese ajuste posterior.

La contribucion de Xylolabs es exclusivamente de cuantizacion y empaquetado: no hay reentrenamiento ni calibracion adicional documentada mas alla del proceso GPTQ implicito en el nombre del repositorio de codigo (`tensix-bfp-gptq`). Los formatos `bfloat4_b` y `bfloat8_b` son tipos de bloque flotante propios de Tenstorrent que agrupan exponentes compartidos por bloque, lo que reduce el ancho de banda de memoria en DRAM del chip Tensix. La model card reporta la divergencia KL frente a BF16 sobre WikiText-2 test y Wikipedia en coreano (8.184 posiciones), lo que constituye la unica metrica de calidad publicada para estas variantes.

## Capacidades

- Generacion de texto autoregresiva: el modelo continua secuencias; no es un modelo instruct y no sigue instrucciones sin un ajuste posterior.
- Razonamiento, codigo y matematicas: heredadas del modelo base Qwen2.5-7B, que obtuvo resultados competitivos en MMLU, HumanEval y GSM8K en su momento.
- Capacidades multilingues: el modelo base cubre 29 idiomas; la model card solo declara ingles y la evaluacion KL incluye coreano.
- Tool calling y function calling: no documentado para esta variante preentrenada; disponible en la version instruct de Qwen2.5.
- Modo thinking: no disponible en esta variante.
- Vision y audio: no soportado (modelo solo texto).
- Ejecucion en NPU Tensix: soporte nativo de `ttnn.bfloat4_b` y `ttnn.bfloat8_b` con layout TILE y memoria DRAM.
- Verificacion de empaquetado: scripts `pack_tensix.py` y `verify_grid.py` para round-trip de pesos.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Un equipo con una tarjeta Tensix (por ejemplo, Wormhole n150 o n300) puede cargar la variante BFP4 (6,262 GB) o BFP8 (9,114 GB) y ejecutar inferencia sin GPU convencional, reduciendo el consumo energetico frente a soluciones NVIDIA equivalentes.
- Investigacion en cuantizacion de bloques flotantes: la pareja BFP4/BFP8 con KL reportada permite comparar el impacto de la precision en la capa MLP frente a la atencion, util para estudiar tecnicas de cuantizacion mixta.
- Generacion de texto en pipelines de bajo consumo: al ser un modelo preentrenado, encaja en tareas de continuacion de texto, autocompletado o generacion de datos sinteticos donde no se requiere seguir instrucciones.
- Validacion de toolchain tt-metal: los scripts de empaquetado y verificacion sirven como caso de prueba reproducible para desarrolladores que integran modelos en TT-Forge.
- Experimentacion academica con modelos de 7B: el contexto de 128.000 tokens del modelo base permite estudiar recuperacion de informacion en ventanas largas, aunque con la advertencia de que el ajuste instruct no esta presente.
- Comparativa de calidad por formato: la metrica KL publicada permite a un equipo de MLOps decidir entre BFP4 (menor huella, mayor divergencia) y BFP8 (mayor huella, divergencia casi nula) segun tolerancia a errores.
- Base para ajuste fino posterior: al conservar la plantilla de chat y los pesos del modelo base, puede servir como punto de partida para SFT/DPO en dominios especificos antes de recuantizar.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL frente a BF16. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Variante | Tamano empaquetado | KL media vs BF16 | Cobertura KL |
|---|---|---|---|
| BFP4 | 6,262 GB | 0,05152 | 8.184 posiciones (WikiText-2 test + Wikipedia coreano) |
| BFP8 | 9,114 GB | 0,00133 | 8.184 posiciones (WikiText-2 test + Wikipedia coreano) |

No se dispone de latencia ni throughput medidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM/DRAM: BFP4 requiere al menos 6,3 GB de memoria del dispositivo; BFP8 al menos 9,2 GB, mas overhead de activaciones y cache KV para el contexto elegido.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal v0.81.1. Tambien puede cargarse en GPU convencional con `transformers` y `dtype="bfloat16"` como referencia de validacion.
- GPU consumer: la variante BFP4 empaquetada cabe en GPUs con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 3070), aunque el beneficio real de estos formatos se obtiene en Tensix.
- Despliegue: `tt-transformers` con `--use_hf_rope` sobre tt-metal v0.81.1; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificacion. vLLM, llama.cpp, Ollama y TGI no soportan nativamente los tipos `bfloat4_b`/`bfloat8_b`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Tenstorrent-Tensix | 7,6 B | 128 K | BFP4 / BFP8 | Apache 2.0 | Tensix NPU |
| Qwen/Qwen2.5-7B (base) | 7,6 B | 128 K | BF16 | Apache 2.0 | GPU/CPU |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 128 K | BF16 | Apache 2.0 | GPU/CPU |
| Qwen/Qwen2.5-7B-GGUF (comunidad) | 7,6 B | 128 K | Q4_K_M, Q5_K_M, Q8_0 | Apache 2.0 | CPU/GPU consumer |

La diferencia clave frente a las alternativas es el hardware objetivo: las variantes GGUF y BF16 se ejecutan en GPU/CPU convencionales, mientras que esta version esta pensada para NPU Tensix y no es portable a otros backends sin conversion. En calidad, la KL de BFP8 (0,00133) es practicamente indistinguible de BF16, mientras que BFP4 (0,05152) introduce una divergencia medible pero contenida.

## Limitaciones y advertencias

- No es un modelo instruct: continua texto y no sigue instrucciones; para tareas conversacionales es necesario usar Qwen2.5-7B-Instruct o aplicar SFT.
- Idiomas: la model card declara solo ingles; el modelo base soporta 29 idiomas, pero la evaluacion de calidad solo cubre ingles y coreano.
- Formato propietario: los tipos `bfloat4_b` y `bfloat8_b` solo son interpretables por tt-metal; fuera de Tensix hay que convertir a BF16, lo que anula la ventaja de tamano.
- Version de runtime fijada: requiere tt-metal v0.81.1 y `--use_hf_rope`; versiones distintas pueden romper la carga.
- Riesgo de alucinacion: heredado del modelo base preentrenado, sin mitigacion adicional.
- Sesgos: no documentados en la model card; se asumen los del corpus de Qwen2.5.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar `NOTICE` por los cambios declarados por Xylolabs.
- Sin benchmarks de tareas: no hay MMLU, HumanEval ni GSM8K para estas variantes; la unica metrica es KL, que no mide capacidad.
- Repositorio con 0 likes y 193 descargas: ecosistema reducido, menor soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2: https://arxiv.org/abs/2407.10671
