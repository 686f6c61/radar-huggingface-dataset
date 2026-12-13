# pratikgx/Clairic-Flash-MLX

## Resumen

Clairic-Flash-MLX es un port no oficial a MLX de los modelos de extracción estructurada Clairic-flash (9,65B parámetros) y Clairic (27,8B) desarrollados por Cloudflare y su equipo de Workers AI. El paquete `clairic_mlx` permite ejecutar estos modelos sobre Apple Silicon sin depender de PyTorch, aprovechando la GPU unificada de los chips M-series. El objetivo es la extracción de datos estructurados —campos tipados, puntuaciones de confianza y spans de caracteres— a partir de texto, imágenes y PDF.

La relevancia del proyecto reside en que `mlx-lm` estándar no puede cargar la cabeza personalizada de extracción de Clairic, lo que motivó la creación de este port. Los pesos originales, publicados bajo licencia Apache-2.0, se descargan desde Cloudflare en tiempo de ejecución y no se redistribuyen en este repositorio. El backbone de los modelos procede de la familia Qwen (Qwen3.5 y Qwen3.8), también bajo Apache-2.0.

El estado actual del port es parcial: la entrada de texto está verificada con 33 de 34 campos correctos en pruebas sintéticas, pero la entrada de imagen y PDF está rota y produce salidas corruptas. El autor recomienda usar la ruta oficial de PyTorch para esas modalidades hasta que se corrija la torre de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5/Qwen3.8) con cabeza de extracción estructurada personalizada |
| Parametros totales | 9,65B (Clairic-flash) / 27,8B (Clairic) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (probado hasta 16K en benchmarks) |
| Tipos de cuantizacion | BF16, 4-bit (MLX), cuantización en carga con `--quant 4` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors originales de Cloudflare; checkpoints MLX convertidos localmente |

## Arquitectura y entrenamiento

El modelo se apoya en un backbone transformer de la familia Qwen (Qwen3.5 para Clairic-flash y Qwen3.8 para Clairic, según la model card) al que se añade una cabeza de extracción personalizada que produce campos tipados con puntuaciones de confianza y spans de caracteres. Esta cabeza es la razón por la que `mlx-lm` no puede cargar el modelo directamente y por la que existe este port específico.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente menciona que los pesos oficiales son Apache-2.0 y que el runtime oficial se distribuye junto a los repositorios de Hugging Face. El port MLX cuantiza el backbone mientras mantiene la cabeza en float32 para preservar la precisión de la extracción.

## Capacidades

- Extracción estructurada de texto con campos tipados (texto, número, fecha) y puntuaciones de confianza.
- Extracción desde imágenes y PDF mediante torre de visión (actualmente rota en este port MLX).
- Generación de spans de caracteres que localizan cada campo extraído en el documento original.
- Definición de esquemas de extracción mediante diccionarios JSON con tipos e instrucciones por campo.
- Inferencia local en Apple Silicon con cuantización 4-bit para reducir huella de memoria.
- Conversión de checkpoints a formato MLX 4-bit con la CLI incluida.
- No se documenta soporte de tool calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Extracción de datos de facturas: el modelo puede recibir el texto de una factura y devolver campos como proveedor, importe total y fecha de emisión con tipos validados. Adecuado por su cabeza de extracción tipada y sus 33/34 aciertos en pruebas de texto.
- Procesamiento de recibos en local: con cuantización 4-bit y 7,18 GB de pico de memoria, se puede ejecutar en un Mac con 64 GB para extraer líneas de artículos y totales sin enviar datos a la nube.
- Digitalización de formularios: el esquema JSON permite definir campos arbitrarios con instrucciones en lenguaje natural, lo que facilita adaptar la extracción a distintos formatos de formulario sin reentrenar.
- Automatización de back-office financiero: integración en pipelines que reciben documentos y necesitan salida estructurada con confianza por campo para decidir revisión humana.
- Enriquecimiento de bases de datos documentales: extracción de metadatos (fechas, importes, entidades) de grandes volúmenes de texto para poblar índices de búsqueda.
- Prototipado en Apple Silicon: desarrolladores que quieran evaluar Clairic sin GPU NVIDIA pueden usar este port para texto, con la advertencia de que imagen y PDF no funcionan aún.
- Validación de esquemas en CI: la CLI `extract` permite ejecutar extracciones sobre documentos de prueba y comparar contra ground truth en tests automatizados.

## Benchmarks y rendimiento

Rendimiento medido en un Mac mini M5 Pro con 64 GB (18 de noviembre de 2026, mlx 0.32.4, generación greedy de 256 tokens nuevos, thinking desactivado, mediana de 3 ejecuciones):

| Backend | Contexto | Prompt tok/s | Gen tok/s | TTFT |
|---|---:|---:|---:|---:|
| MLX BF16 | 512 | 1295 | 15,2 | 0,40 s |
| MLX BF16 | 4K | 1182 | 15,3 | 3,47 s |
| MLX BF16 | 16K | 996 | 14,5 | 16,4 s |
| MLX 4-bit | 512 | 1232 | 40,5 | 0,42 s |
| MLX 4-bit | 4K | 1090 | 38,3 | 3,76 s |
| MLX 4-bit | 16K | 1131 | 36,0 | 14,5 s |
| PyTorch BF16 (MPS) | 512 | 796 | 12,7 | 0,64 s |
| PyTorch BF16 (MPS) | 4K | 791 | 11,9 | 5,18 s |
| PyTorch BF16 (MPS) | 16K | 637 | 10,3 | 25,7 s |

Carga y memoria:

| Backend | Carga | Memoria |
|---|---|---|
| MLX BF16 | 3,1 s | 17,8 GB pico Metal |
| MLX 4-bit | 3,2 s | 7,18 GB pico Metal en carga; 29,0 GB tras ejecución a 16K |
| MLX 4-bit (salida de `convert`, 6,5 GB) | 1,1 s | 6,3 GB pico Metal |
| PyTorch BF16 (MPS) | 7,0 s | 28,8 GB pico |

Precisión de extracción sobre documentos sintéticos con ground truth conocido (recibo, factura PDF y formulario):

| Ruta | Resultado |
|---|---|
| PyTorch oficial | 34/34 campos (recibo 9/9, factura 12/12, formulario 13/13) |
| MLX 4-bit, entrada de texto | 33/34 (recibo 8/9, nombre de artículo truncado; factura 12/12; formulario 13/13) |
| MLX imagen y PDF | falla (BF16: 1/34; 4-bit: 0/34) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Clairic-flash en BF16: unos 17,8 GB de pico de memoria Metal; cabe en Mac con 32 GB o más.
- Clairic-flash en 4-bit: 7,18 GB en carga y hasta 29,0 GB tras ejecución a 16K; recomendable 32 GB o más.
- Clairic 27,8B en BF16: aproximadamente 56 GB solo de pesos antes de activaciones; requiere 64 GB o más.
- Clairic 27,8B en 4-bit: viable en un Mac de 64 GB según el autor.
- Requiere Apple Silicon y Python 3.11 o superior.
- Despliegue mediante el paquete `clairic_mlx` (CLI y API Python) sobre MLX; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 15,2 tok/s en BF16 y 40,5 tok/s en 4-bit a contexto 512; TTFT de 0,40 s a 512 y 16,4 s a 16K en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Extraccion estructurada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clairic-Flash-MLX (este port) | 9,65B / 27,8B | no disponible (probado 16K) | Sí, con cabeza tipada; imagen/PDF rota | Apache-2.0 | MLX en Apple Silicon |
| Cloudflare Clairic-flash (oficial) | 9,65B | no disponible | Sí, texto/imagen/PDF (34/34) | Apache-2.0 | PyTorch oficial |
| Cloudflare Clairic (oficial) | 27,8B | no disponible | Sí, texto/imagen/PDF | Apache-2.0 | PyTorch oficial |

No se dispone de información sobre otros modelos comparables de extracción estructurada en la documentación proporcionada.

## Limitaciones y advertencias

- La entrada de imagen y PDF está rota en este port: BF16 obtuvo 1/34 y 4-bit 0/34, con salidas corruptas. Usar la ruta oficial de PyTorch para esas modalidades.
- En entrada de texto, el 4-bit falla 1 de 34 campos (nombre de artículo truncado en un recibo); considerar BF16 si la precisión es crítica.
- El port no redistribuye pesos; el usuario debe descargarlos de Cloudflare y respetar la licencia Apache-2.0 original.
- Solo funciona en Apple Silicon; no hay soporte para GPU NVIDIA ni otros aceleradores.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específico del modelo.
- El modelo está orientado a extracción, no a generación abierta ni a razonamiento multi-turno; no se documentan capacidades de tool calling ni agentes.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica un proyecto muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face del port: https://huggingface.co/pratikgx/Clairic-Flash-MLX
- Modelo base Clairic-flash: https://huggingface.co/Cloudflare/clairic-flash
- Modelo base Clairic: https://huggingface.co/Cloudflare/clairic
- Blog oficial Open Clairic: https://blog.cloudflare.com/open-clairic/
- Repositorio MLX: https://github.com/ml-explore/mlx
