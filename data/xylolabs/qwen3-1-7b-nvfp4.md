# Xylolabs/Qwen3-1.7B-NVFP4

## Resumen

Xylolabs/Qwen3-1.7B-NVFP4 es una version cuantizada en formato NVFP4 (FP4 de NVIDIA) del modelo Qwen3-1.7B de Alibaba Qwen. La desarrolla Xylolabs, un actor independiente que publica pesos optimizados para inferencia de baja precision. El modelo resuelve el problema de reducir el coste de memoria y computo de un transformer de 2.031.739.904 parametros manteniendo una fidelidad alta respecto al modelo original en BF16, con el objetivo de desplegarlo en hardware NVIDIA moderno.

La cuantizacion se ha realizado con ModelOpt de NVIDIA, empleando Full-Hessian Block-OBS e intra-block GPTQ con grupos de 16 pesos. El checkpoint resultante ocupa 2.038 GB y esta pensado para ejecutarse en vLLM con el kernel `HummingNvFp4LinearKernel`, que aplica GEMM FP4 solo de pesos con activaciones en BF16 (W4A16); la aceleracion nativa W4A4 requiere GPU Blackwell.

Es relevante porque demuestra que un modelo pequeno de la familia Qwen3 puede comprimirse a 4 bits con perdida de calidad medida y acotada (KL medio de 0,0577 en W4A16 frente a BF16), y porque incluye una comparativa directa contra llama.cpp Q4_K_M, lo que facilita la decision entre formatos de despliegue. La licencia es Apache 2.0, heredada de la revision upstream fijada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa `--max-model-len 1024` |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), grupos de 16 pesos, GPTQ intra-bloque con Block-OBS |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; cuantizacion ModelOpt) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. Esta publicacion no reentrena el modelo: aplica cuantizacion post-entrenamiento sobre la revision `70d244cc86cc` de Qwen/Qwen3-1.7B. El proceso combina Full-Hessian Block-OBS para la asignacion de escalas por bloque e intra-block GPTQ con grupos de 16 pesos, una configuracion pensada para minimizar el error de reconstruccion en cada capa lineal.

La innovacion tecnica principal es el uso de NVFP4, el formato de 4 bits de NVIDIA, con dos variantes: W4A16 (pesos FP4, activaciones BF16), que es la que se ejecuta en Hopper mediante `HummingNvFp4LinearKernel`, y W4A4 (pesos y activaciones FP4 simuladas con escalas calibradas), que solo obtiene aceleracion nativa en Blackwell. No se dispone de informacion sobre el dataset de calibracion, el numero de tokens ni si hubo RLHF o DPO en esta publicacion; esos detalles pertenecen al modelo upstream y no se reproducen aqui.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada de Qwen3-1.7B.
- Razonamiento y matematicas basicas propias de un modelo de 1,7B; sin datos de benchmarks en esta ficha.
- Generacion de codigo, limitada por el tamano del modelo base.
- Soporte de tool calling y function calling segun las capacidades del modelo upstream (no verificado en esta version cuantizada).
- Capacidades multilingues del modelo base (idiomas no declarados en esta model card).
- Compatibilidad con text-generation-inference y con endpoints compatibles, segun los tags del repositorio.
- No se declaran capacidades de vision, audio ni modo thinking en esta publicacion.

## Casos de uso

- Despliegue de bajo coste en GPU Hopper: servir el checkpoint con `vllm serve Xylolabs/Qwen3-1.7B-NVFP4 --quantization modelopt_fp4` reduce la huella de pesos a 2.038 GB, lo que permite alojar varias instancias por GPU para tareas de generacion de texto.
- Prototipado rapido de asistentes conversacionales: al ocupar poco espacio, se puede levantar un endpoint de chat en una unica GPU y validar flujos multi-turno antes de invertir en modelos mayores.
- Clasificacion y etiquetado de texto a gran escala: el modelo cabe en memoria junto con el resto del pipeline y permite procesar lotes con latencia baja en hardware NVIDIA moderno.
- Generacion de codigo en entornos de desarrollo: util como autocompletado o generador de fragmentos en herramientas internas donde el coste por token es critico.
- Evaluacion comparativa de formatos de cuantizacion: la model card incluye metricas KL y top-1 frente a llama.cpp Q4_K_M, lo que lo convierte en un banco de pruebas para decidir entre NVFP4 y GGUF en produccion.
- Fine-tuning ligero o adaptadores sobre una base cuantizada: sirve como punto de partida para experimentos de adaptacion con requisitos de VRAM reducidos.
- Inferencia en Blackwell con W4A4: cuando se disponga de GPU Blackwell, la variante W4A4 permite explotar aceleracion nativa de 4 bits para mayor throughput.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (KL y top-1 frente al modelo BF16; tamano 2.038 GB en ambas variantes):

| Variante | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL medio | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| NVFP4-W4A16 | 0,053752 | 91,24% | 0,057591 | 91,23% | 0,061798 | 89,05% | 0,057714 | 28/33 + 5/7 |
| NVFP4-W4A4 | 0,142102 | 84,75% | 0,157808 | 85,74% | 0,178925 | 82,39% | 0,159611 | 26/33 + 4/7 |

Comparativa declarada por el autor: W4A16 obtuvo 33/40 con KL medio 0,057714, frente a llama.cpp Q4_K_M con 31/40 y KL medio 0,100385. La autoevaluacion BF16 frente a si misma dio KL 0,000000 en wiki, chat y held-out. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,1 GB solo para pesos en NVFP4; hay que sumar la cache KV y las activaciones BF16, por lo que un despliegue realista parte de unos 3-4 GB segun longitud de contexto y lote.
- GPU recomendadas: NVIDIA Hopper (H100, H200) para W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleracion nativa W4A4.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras Ada en la informacion proporcionada; el autor solo documenta ejecucion en Hopper.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4`; tambien figura compatibilidad con text-generation-inference y endpoints compatibles segun los tags.
- Latencia y throughput: no disponibles; el autor solo indica que genero texto coherente en dos prompts greedy, con 8 y 0 tokens coincidentes antes de divergir del BF16 respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-NVFP4 | 2,03B | no disponible | NVFP4 W4A16/W4A4 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (BF16) | 2,03B | no disponible en esta ficha | BF16 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B en GGUF Q4_K_M (llama.cpp) | 2,03B | no disponible | Q4_K_M | Apache 2.0 | Hugging Face / llama.cpp |

Frente al BF16, la version NVFP4 reduce el tamano a 2.038 GB con un KL medio de 0,0577 (W4A16). Frente a Q4_K_M de llama.cpp, el autor reporta mejor KL medio (0,057714 frente a 0,100385) y mas respuestas correctas en su conjunto de prueba (33/40 frente a 31/40). No se dispone de comparaciones con otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL medio de 0,0577 en W4A16 y 0,1596 en W4A4, con top-1 del 89-91% y 82-86% respectivamente.
- La variante W4A4 solo obtiene aceleracion nativa en Blackwell; en Hopper se ejecuta W4A16 con pesos FP4 y activaciones BF16.
- El autor documenta solo dos prompts greedy, con 8 y 0 tokens coincidentes antes de divergir del BF16; la evidencia de calidad es limitada.
- No se declaran idiomas soportados en esta model card; el comportamiento multilingue depende del modelo upstream y no esta verificado tras la cuantizacion.
- Riesgo de alucinacion inherente a un modelo de 1,7B; no se han publicado evaluaciones de factualidad.
- La longitud de contexto no se especifica; el ejemplo de servicio limita a 1024 tokens, lo que restringe casos de contexto largo.
- Licencia Apache 2.0 heredada de la revision upstream fijada; conviene revisar los avisos incluidos en el repositorio antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Revision upstream fijada: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Model card upstream: https://huggingface.co/Qwen/Qwen3-1.7B/blob/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e/README.md
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3-1.7B-NVFP4/blob/main/BENCHMARKS.md
