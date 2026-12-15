# Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen3-VL-4B-Instruct-Tenstorrent-Tensix es una version cuantizada del modelo multimodal Qwen3-VL-4B-Instruct de Qwen (Alibaba), preparada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El paquete convierte los pesos originales en bfloat4_b (para las capas MLP) y bfloat8_b (para la atencion), manteniendo el resto en bf16, y los almacena como tiles nativos de Tensix con un tamano total empaquetado de 4,136 GB.

El modelo base es un vision-language model de arquitectura densa con 4B parametros y contexto nativo de 256K tokens (ampliable a 1M), orientado a tareas de imagen-texto-a-texto, razonamiento espacial, comprension de video y agentes visuales. Esta version cuantizada mantiene una divergencia media de KL de 0,0284 frente al checkpoint BF16, lo que la hace atractiva para despliegues en hardware de Tenstorrent con requisitos de memoria reducidos.

La relevancia actual radica en que ofrece un camino practico para ejecutar modelos multimodales de ultima generacion sobre NPUs no-GPU, un nicho en crecimiento para inferencia en el borde y centros de datos con eficiencia energetica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language) con Interleaved-MRoPE, DeepStack y Text-Timestamp Alignment |
| Parametros totales | 4B (modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 256K tokens nativo, ampliable a 1M |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto); empaquetado como tiles Tensix |
| Idiomas soportados | en, ko (segun model card); el modelo base soporta mas idiomas y OCR en 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tile bytes (`tensix_pack.json`, `quant4.json`); convertible a bf16 mediante `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct emplea una arquitectura transformer densa con mejoras especificas para multimodalidad: Interleaved-MRoPE para asignacion completa de frecuencias sobre tiempo, anchura y altura; DeepStack para fusionar caracteristicas de multiples niveles del ViT; y Text-Timestamp Alignment para localizacion temporal precisa en video. El modelo combina un codificador visual ViT con un decoder de lenguaje, con fusion texto-vision sin perdida.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La cuantizacion realizada por Xylolabs aplica GPTQ con formatos bfloat4_b y bfloat8_b especificos de Tensix, y segun la model card se optimizo el mix de MLP para reducir la KL de 0,0423 a 0,0284 mientras el tamano pasaba de 2,82 a 3,29 GB (posteriormente 4,136 GB empaquetado).

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Razonamiento visual y espacial: posiciones de objetos, puntos de vista, oclusiones, grounding 2D y 3D.
- Comprension de video de larga duracion con indexacion a nivel de segundo.
- OCR en 32 idiomas, robusto ante baja luz, desenfoque e inclinacion.
- Generacion de codigo visual: Draw.io, HTML, CSS, JS a partir de imagenes o videos.
- Agentes visuales: reconoce elementos de GUI de PC y movil, invoca herramientas y completa tareas.
- Razonamiento multimodal en STEM y matematicas con analisis causal.
- Soporte de contexto largo (256K nativo, 1M ampliable) para libros y videos de horas.
- Capacidades multilingues limitadas en esta ficha a en y ko segun la model card; el modelo base declara OCR en 32 idiomas.
- No se menciona soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Agentes de automatizacion de GUI: el modelo puede reconocer elementos de interfaz en capturas de PC o movil, comprender su funcion e invocar acciones, lo que permite construir agentes RPA sobre NPUs Tenstorrent en entornos de bajo consumo.
- Analisis de documentos con OCR multilingue: con soporte de 32 idiomas y contexto de 256K, se puede procesar libros y documentos largos extrayendo estructura y texto en una sola pasada.
- Comprension de video de vigilancia o industrial: la indexacion temporal a nivel de segundo y el contexto ampliable a 1M permiten resumir horas de video y localizar eventos concretos.
- Generacion de codigo visual en pipelines de diseno: a partir de una captura de interfaz o un diagrama, el modelo produce Draw.io o HTML/CSS/JS, integrable en herramientas de prototipado.
- Razonamiento STEM asistido: para analisis causal y resolucion de problemas de matematicas o ciencias a partir de figuras y graficos, aprovechando el razonamiento multimodal.
- Inferencia en el borde con NPUs Tenstorrent: el empaquetado en tiles Tensix con bfloat4/bfloat8 reduce el peso a 4,136 GB, adecuado para Wormhole o Blackhole en despliegues con restricciones de memoria y energia.
- Clasificacion y grounding espacial en robotica: el grounding 2D/3D y la comprension de oclusiones permiten tareas de percepcion para IA encarnada.

## Benchmarks y rendimiento

La model card del paquete cuantizado reporta una divergencia media de KL de 0,0284 frente al checkpoint BF16 del modelo base, con el mix de MLP en bfloat4_b y la atencion en bfloat8_b. No se han publicado en la informacion disponible resultados numericos de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para esta version cuantizada; la model card del modelo base incluye graficas de rendimiento multimodal y de texto puro, pero sin cifras extraibles en el texto proporcionado.

| Metrica | Valor |
|---|---|
| Mean KL a BF16 | 0,0284 |
| Tamano empaquetado | 4,136 GB |
| Benchmarks estandar (MMLU, HumanEval, GSM8K) | no disponible |

## Requisitos de hardware

- VRAM/memoria estimada: 4,136 GB empaquetado en tiles Tensix; al descomprimir a bf16 el checkpoint ocupa aproximadamente el doble (no se indica cifra exacta).
- GPU recomendadas: no aplica; el paquete esta disenado para NPUs Tenstorrent Tensix (Wormhole y Blackhole).
- Cabe en consumer GPU: no directamente, al estar en formato Tensix; seria necesario descomprimir a bf16 para usar en GPU, lo que requiere mas memoria.
- Opciones de despliegue: `tensix-runner` (version e4361257 o posterior) para ejecucion directa; `tensix-bfp-gptq` (`tensix_bfp.packed`) para descomprimir a bf16 y usar con Transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-Tenstorrent-Tensix (este) | 4B | 256K (1M ampliable) | Apache 2.0 | Hugging Face, formato Tensix | Cuantizado bfloat4/bfloat8, KL 0,0284 a BF16 |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4B | 256K (1M ampliable) | Apache 2.0 | Hugging Face, safetensors | Checkpoint BF16 original, sin cuantizar |
| Qwen3-VL-8B-Instruct | 8B | 256K (1M ampliable) | Apache 2.0 | Hugging Face | Misma familia, mayor tamano y rendimiento |
| Modelos comparables de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion bfloat4_b en MLP y bfloat8_b en atencion introduce una divergencia de KL de 0,0284 frente a BF16; puede degradar tareas sensibles a precision numerica.
- El paquete solo funciona con `tensix-runner` e4361257 o posterior; no es directamente cargable en vLLM, llama.cpp, Ollama o TGI sin descomprimir a bf16.
- Los idiomas declarados en la model card son en y ko; aunque el modelo base soporta OCR en 32 idiomas, el soporte multilingue de esta ficha puede ser limitado.
- La model card no detalla sesgos conocidos, riesgo de alucinacion ni restricciones adicionales; se heredan los del modelo base Qwen3-VL-4B-Instruct.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y el archivo NOTICE con los cambios realizados.
- El checkpoint se actualizo el 2026-12-12 eliminando la carpeta `bfp4/` desempaquetada; solo permanece `bfp4-packed/`, lo que obliga a descomprimir para inspeccionar pesos.
- El modelo base tiene 4B parametros; para tareas complejas de razonamiento puede quedar por debajo de variantes mayores de la misma familia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- README del modelo base (referencia): https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/blob/ebb281ec70b05090aa6165b016eac8ec08e71b17/README.md
- Chat Qwen: https://chat.qwenlm.ai/
- Papers referenciados en tags: arXiv 2505.09388, arXiv 2502.13923, arXiv 2409.12191, arXiv 2308.12966
