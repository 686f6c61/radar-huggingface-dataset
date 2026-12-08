# Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Tensix-BFP4-MLP es una cuantizacion del modelo Qwen2.5-7B de Alibaba Qwen, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de pesos que aplica block floating point (BFP) de 4 y 8 bits sobre las capas del transformer original, manteniendo el resto en bf16. El objetivo es reducir el espacio en memoria y el ancho de banda necesario para ejecutar el modelo en hardware Tensix (tt-metal, ttnn, tt-forge), donde los formatos bfloat4_b y bfloat8_b son nativos.

El modelo base Qwen2.5-7B es un transformer decoder-only denso de 7.615.616.512 parametros, con una ventana de contexto de 32.768 tokens y entrenamiento sobre 18 billones de tokens segun la documentacion del modelo original. Esta version cuantizada conserva la arquitectura y el tokenizador del base, pero no esta ajustada para instrucciones (es el modelo preentrenado que continua texto).

La relevancia de esta ficha radica en que es una de las pocas conversiones publicas de un LLM de 7B a formatos BFP4/BFP8 para aceleradores Tensix, con un KL medio documentado de 0.05152 (BFP4) y 0.00133 (BFP8) frente a BF16 sobre 8.184 posiciones de texto en ingles y coreano. Es un artefacto de infraestructura mas que un modelo de proposito general: su valor esta en desplegar Qwen2.5-7B en hardware de Tenstorrent con una perdida de calidad medida y acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B; no especificada en la model card de la cuantizacion) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16); BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | en (segun metadatos); el base Qwen2.5 soporta multiples idiomas, pero la cuantizacion solo declara ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con index json y ficheros quant4.json / pack_tensix.py para empaquetado Tensix) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B: un transformer decoder-only denso con atencion multi-cabeza con RoPE, normalizacion RMSNorm y capas MLP con activacion SwiGLU. No hay innovaciones arquitectonicas propias de esta publicacion; el trabajo de Xylolabs se limita a la cuantizacion y al empaquetado para Tensix. El modelo base fue entrenado por Qwen sobre 18 billones de tokens con una mezcla multilingue y posteriormente alineado con RLHF y DPO en su version instruct; esta publicacion usa los pesos preentrenados, no la variante instruct.

La innovacion tecnica de esta ficha es el esquema de cuantizacion block floating point: en la variante BFP4, las capas MLP se almacenan en bfloat4_b (bloques con exponente compartido y mantisa de 4 bits) y las capas de atencion en bfloat8_b, dejando el resto en bf16. En BFP8, tanto atencion como MLP usan bfloat8_b. El repo incluye scripts pack_tensix.py y verify_grid.py para empaquetar matrices en ttnn y verificar el round-trip contra torch. La perdida de calidad se mide con divergencia KL frente a BF16 sobre WikiText-2 test y Wikipedia en coreano, con 8.184 posiciones evaluadas. No se documenta un proceso de calibracion GPTQ mas alla del nombre del repositorio de codigo (tensix-bfp-gptq); la model card no detalla el dataset de calibracion ni el numero de muestras.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto (modelo preentrenado, no instruct).
- Razonamiento y conocimiento general heredados de Qwen2.5-7B en su version base.
- Generacion de codigo y matematicas a nivel de modelo base, sin ajuste instructivo.
- Soporte multilingue limitado por la declaracion de idiomas de la cuantizacion (solo en en metadatos), aunque el base soporta mas idiomas.
- No dispone de tool calling ni function calling nativo en esta variante (requiere el modelo instruct de Qwen2.5).
- No dispone de modo thinking ni capacidades de vision o audio.
- Capacidad de ejecucion en NPU Tensix mediante ttnn con dtypes bfloat4_b y bfloat8_b.
- Compatibilidad con transformers para inferencia en GPU/CPU en bf16 (cargando la carpeta bfp4 o bfp8 con dtype bfloat16).

## Casos de uso

- Despliegue en hardware Tenstorrent: empaquetar las matrices con pack_tensix.py y ejecutar en NPU Tensix usando tt-metal v0.81.1 y tt-transformers con --use_hf_rope, aprovechando los dtypes nativos bfloat4_b y bfloat8_b para reducir el uso de DRAM.
- Investigacion en cuantizacion BFP: comparar la divergencia KL de BFP4 (0.05152) frente a BFP8 (0.00133) sobre WikiText-2 y Wikipedia coreana para estudiar el impacto del block floating point en capas MLP frente a atencion.
- Generacion de texto por continuacion en pipelines de investigacion: usar el modelo como base para experimentos de perplexity o evaluacion de calidad tras cuantizacion, sin esperar comportamiento instruct.
- Prototipado de inferencia de bajo consumo en aceleradores: validar latencia y throughput de un 7B en Tensix antes de migrar a modelos mayores, usando el script verify_grid.py para comprobar la integridad del empaquetado.
- Fine-tuning ligero sobre la variante cuantizada: partir de los pesos BFP8 (mejor KL) para adaptaciones de dominio en ingles, teniendo en cuenta que el modelo base no esta alineado.
- Benchmarking de toolchains: usar el repo como caso de prueba para tt-forge y ttnn, verificando la compatibilidad de safetensors, index json y quant4.json con las versiones de tt-metal.
- Educacion y reproduccion: estudiar el flujo completo de cuantizacion block floating point desde safetensors hasta ttnn.as_tensor con TILE_LAYOUT y DRAM_MEMORY_CONFIG.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 | Referencia |
|---|---|---|---|
| Tamano empaquetado (GB) | 6.262 | 9.114 | repo 28.3 GB total |
| KL medio vs BF16 | 0.05152 | 0.00133 | BF16 |
| Posiciones evaluadas | 8.184 | 8.184 | WikiText-2 test + Wikipedia coreano |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta divergencia KL y tamano empaquetado.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16 via transformers: aproximadamente 15-16 GB para pesos mas overhead de activaciones y cache KV; la carpeta bfp4 empaquetada ocupa 6.262 GB y la bfp8 9.114 GB, pero al cargar con dtype bfloat16 se expanden.
- GPU recomendadas para la ruta transformers: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes para bf16 con contexto moderado.
- Cabe en GPU consumer de 24 GB en bf16; para contextos largos (32K) se necesita cache KV adicional y puede requerir 40 GB o mas.
- Despliegue en Tensix: NPU Tenstorrent con tt-metal v0.81.1 y tt-transformers con --use_hf_rope; los formatos bfloat4_b y bfloat8_b son nativos de ttnn.
- Opciones de despliegue: transformers (GPU/CPU), ttnn/tt-metal (Tensix), tt-forge. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP | 7,6B | 32.768 (heredado) | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 189 descargas |
| Qwen/Qwen2.5-7B (base) | 7,6B | 32.768 | bf16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 | bf16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GPTQ/AWQ de Qwen2.5-7B | 7,6B | 32.768 | INT4/INT8 | Apache 2.0 | Hugging Face |

La comparativa con cuantizaciones INT4/INT8 genericas no esta disponible en la informacion proporcionada; no se aportan cifras de KL ni de tamano para esas alternativas.

## Limitaciones y advertencias

- Modelo preentrenado, no instruct: no sigue instrucciones ni mantiene formato de chat de forma fiable; el tokenizador conserva la plantilla de chat del base pero el modelo no esta alineado.
- Perdida de calidad medible: KL de 0.05152 en BFP4 frente a BF16, lo que puede degradar tareas sensibles a la precision como matematicas o codigo.
- Idiomas declarados: solo en en los metadatos, aunque el base Qwen2.5 soporta mas idiomas; el uso en otros idiomas no esta validado por el autor.
- Dependencia de hardware especifico: la ruta Tensix requiere tt-metal v0.81.1 y --use_hf_rope; versiones distintas pueden romper la compatibilidad.
- Riesgo de alucinacion heredado del modelo base, sin mitigacion adicional por el ajuste instructivo.
- Sesgos conocidos del modelo base Qwen2.5, no evaluados en esta cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad tras cuantizacion; revisar NOTICE para los cambios respecto al base.
- El repo incluye dos carpetas (bfp4 y bfp8) en un unico repositorio de 28.3 GB; descargar solo la carpeta necesaria con --include para evitar consumo innecesario de disco.
- No se documenta el dataset de calibracion ni el proceso GPTQ en detalle; la reproducibilidad de la cuantizacion depende del codigo en GitHub (tensix-bfp-gptq).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2: https://arxiv.org/abs/2407.10671
- Benchmarks del repo: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP/blob/main/LICENSE
