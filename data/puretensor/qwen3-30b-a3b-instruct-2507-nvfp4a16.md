# puretensor/Qwen3-30B-A3B-Instruct-2507-NVFP4A16

## Resumen

Qwen3-30B-A3B-Instruct-2507-NVFP4A16 es una cuantización de 4 bits de los pesos (W4A16) del modelo Qwen/Qwen3-30B-A3B-Instruct-2507, publicada por PureTensor. Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: el autor parte de los pesos oficiales en BF16 y aplica GPTQ con el esquema NVFP4A16 sobre las proyecciones de atención y las 18.432 capas de expertos, manteniendo en BF16 los routers de expertos, los embeddings, la cabeza de salida, las normas y todas las activaciones. El resultado ocupa 18,09 GB frente a los 61,08 GB del BF16 original.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 30.532.122.624 parámetros totales, 48 bloques y 128 expertos por bloque con 8 activos por token, lo que da un recuento de parámetros activos de aproximadamente 3.000 millones por token. Está orientado a generación de texto conversacional y razonamiento, con licencia Apache 2.0. La cuantización busca reducir los requisitos de VRAM sin degradar de forma apreciable la calidad: según la model card, la perplejidad en WikiText-2 pasa de 7,67 a 7,81 y la precisión en MMLU cae 0,46 puntos sobre 14.042 preguntas.

La relevancia de esta ficha es doble. Por un lado, muestra el estado del arte en cuantización de MoE con formatos FP4 nativos (E2M1 con escalas FP8 por grupo de 16) y su rendimiento real en vLLM sobre GPU Blackwell. Por otro, el autor documenta con detalle el método de calibración de expertos y advierte de que cargar el checkpoint de forma convencional en Transformers produce salidas incorrectas sin error, lo que lo convierte en un caso útil para entender los entresijos del despliegue de modelos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe): 48 bloques, 128 expertos por bloque, 8 activos por token |
| Parametros totales | 30.532.122.624 |
| Parametros activos | Aproximadamente 3.000 millones por token (8 de 128 expertos) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4A16 (W4A16): valores 4 bits E2M1, una escala FP8 E4M3 por grupo de 16, una escala FP32 por tensor; GPTQ con block_size 128, dampening_frac 0,01, actorder static |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, formato compressed-tensors nvfp4-pack-quantized |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 bloques y 128 expertos por bloque, de los cuales se activan 8 por token. Esta cuantización no entrena el modelo: aplica GPTQ sobre los pesos BF16 oficiales. Las capas cuantizadas son las proyecciones de atención y las 18.432 capas de expertos; se mantienen en BF16 los routers de expertos, los embeddings de tokens, la cabeza de salida, todas las normas y todas las activaciones, de ahí la denominación W4A16.

La calibración se hizo con 512 muestras en formato chat del dataset mlabonne/open-perfectblend, de hasta 2.048 tokens cada una, usando llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1. La innovación metodológica destacable es la calibración de expertos: cada token de calibración se pasa por todos los expertos, y los tokens que el router no envió a un experto cuentan con peso 0,1 en las estadísticas de ese experto. El autor compara tres variantes (todos los tokens con peso 1, todos con peso 0,1 para los no enrutados, y solo los tokens enrutados) y encuentra diferencias no significativas en tareas (p entre 0,47 y 0,76), aunque la variante publicada obtiene la KL más baja en los dos conjuntos de texto.

## Capacidades

- Generación de texto conversacional multi-turno sobre el modelo base Qwen3-30B-A3B-Instruct-2507.
- Razonamiento y matemáticas: la model card reporta resultados en GSM8K (89,46 con extracción flexible).
- Conocimiento general y respuesta a preguntas: evaluado en MMLU con 14.042 preguntas.
- Capacidades multilingües: no documentadas en la información disponible para esta cuantización; dependen del modelo base.
- Soporte de tool calling y function calling: no documentado en la model card de esta cuantización.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card de esta cuantización.
- Capacidades de visión o audio: no disponibles.
- Modo thinking: no documentado para esta cuantización.

## Casos de uso

- Despliegue de un MoE de 30B en una sola GPU de 24 GB: con 18,09 GB de pesos en FP4 y activaciones en 16 bits, el checkpoint deja margen para caché KV y overhead del runtime en tarjetas consumer de gama alta, algo inviable con los 61,08 GB del BF16.
- Servicio de chat a alta concurrencia: en vLLM sobre GPU Blackwell el autor mide 2,27 veces el throughput de BF16 con 8 peticiones concurrentes y 1,86 veces con 32, lo que lo hace adecuado para endpoints conversacionales con muchas sesiones simultáneas.
- Evaluación de pipelines de razonamiento matemático: con GSM8K prácticamente idéntico al BF16 (89,46 frente a 88,70), sirve para prototipar asistentes de resolución de problemas sin pagar el coste de memoria del modelo completo.
- Investigación sobre cuantización de MoE: la model card documenta KL por token, acuerdo de routing (95,3 % de media) y comparación de tres estrategias de calibración de expertos, lo que lo convierte en un caso de estudio reproducible para quien diseñe sus propias cuantizaciones.
- Sustitución de BF16 en entornos con restricciones de VRAM: cuando el modelo base no cabe pero se necesita la misma familia y licencia Apache 2.0, este checkpoint permite mantener el pipeline con cambios mínimos en el servidor de inferencia.
- Pruebas de regresión de calidad en producción: el autor publica métricas de fidelidad (KL media 0,028 en WikiText-2 y 0,023 en chat, con un 93,1 % y 94,6 % de coincidencia en el token top-1) que permiten fijar umbrales de aceptación antes de desplegar variantes cuantizadas.

## Benchmarks y rendimiento

Resultados publicados en la model card, con BF16 como referencia y el mismo arnés de evaluación:

| Metrica | BF16 | Este checkpoint | Cambio | Test pareado |
|---|---:|---:|---:|---|
| MMLU, accuracy (14.042 preguntas) | 80,12 | 79,66 | -0,46 | 263 perdidas, 199 ganadas, p = 0,003 |
| GSM8K via API de completions de vLLM (1.319 problemas) | 88,70 | 89,46 | +0,76 | no testeado; dentro del ruido |
| Perplejidad WikiText-2 (130.944 tokens) | 7,67 | 7,81 | +0,14 | |

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top que BF16 |
|---|---:|---:|---:|---:|
| WikiText-2 test | 130.944 | 0,028 | 0,29 | 93,1 % |
| Chat (ultrachat_200k, test_sft, 256 conversaciones) | 224.043 | 0,023 | 0,28 | 94,6 % |

Acuerdo de routing entre el modelo cuantizado y BF16: 95,3 % de media (99,1 % en el primer bloque, 96,1 % en el último, mínimo de 93,4 % por bloque). Throughput en vLLM 0.34.0 sobre una GPU Blackwell (compute capability 12.0) con el kernel MarlinNvFp4LinearKernel: 1,42x en un solo stream, 2,27x con 8 concurrentes y 1,86x con 32, con generaciones greedy de 256 tokens.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 18,09 GB; con caché KV y overhead del runtime conviene reservar al menos 22-24 GB para contexto moderado.
- GPU recomendadas: el autor valida el rendimiento en una GPU NVIDIA Blackwell (compute capability 12.0) con vLLM y el kernel MarlinNvFp4LinearKernel; el formato FP4 requiere soporte de hardware adecuado para aprovechar el rendimiento medido.
- GPU consumer: cabe en tarjetas de 24 GB de gama alta si el runtime soporta el esquema NVFP4A16; no se documenta compatibilidad con GPUs de generaciones anteriores en la información disponible.
- Opciones de despliegue: vLLM es el runtime recomendado explícitamente por el autor; cargarlo de forma convencional en Transformers produce salidas incorrectas sin error.
- Latencia y throughput: 1,42x (1 stream), 2,27x (8 concurrentes) y 1,86x (32 concurrentes) respecto a BF16 en la GPU de referencia, con generaciones greedy de 256 tokens; los valores variarán en otro hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (NVFP4A16) | 30,53B totales, ~3B activos | No disponible | Safetensors NVFP4A16 | Apache 2.0 | 18,09 GB; 1,42x-2,27x sobre BF16 en vLLM |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (BF16) | 30,53B totales, ~3B activos | No disponible | Safetensors BF16 | Apache 2.0 | 61,08 GB; referencia de calidad |
| Qwen3-30B-A3B-Instruct-2507-NVFP4A16-ExpertsOnly | 30,53B totales, ~3B activos | No disponible | Safetensors NVFP4A16 | Apache 2.0 | Mantiene atención en 16 bits; KL un tercio menor, 1,3 GB más y 4-11 % menos throughput |

## Limitaciones y advertencias

- Cargar el checkpoint de forma convencional en Transformers produce salidas incorrectas sin lanzar ningún error; es obligatorio usar vLLM u otro runtime compatible con compressed-tensors NVFP4A16.
- La model card es explícita: se trata de una release de prueba, no afiliada ni respaldada por los autores del modelo base.
- En MMLU la caída de 0,46 puntos es estadísticamente significativa (p = 0,003), aunque pequeña; no debe asumirse equivalencia exacta con BF16.
- Los resultados de benchmarks pueden moverse uno o dos puntos entre calibraciones distintas de la misma receta; los publicados corresponden a una sola calibración.
- La fila de KL en chat procede de la misma familia de dataset que parte de los datos de calibración (filas distintas), por lo que el autor la califica de favorecedora.
- El rendimiento medido depende del hardware: las cifras de throughput se obtuvieron en una GPU Blackwell concreta y variarán en otras GPUs.
- No se documentan sesgos, idiomas soportados ni capacidades de tool calling o agentes para esta cuantización; deben verificarse contra el modelo base antes de usarla en producción.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad del checkpoint cuantizado.

## Enlaces

- Hugging Face: https://huggingface.co/puretensor/Qwen3-30B-A3B-Instruct-2507-NVFP4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Variante ExpertsOnly: https://huggingface.co/PureTensorAI/Qwen3-30B-A3B-Instruct-2507-NVFP4A16-ExpertsOnly
- Dataset de calibración: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Referencias citadas en los tags: arXiv 2310.16795, arXiv 2505.03804, arXiv 2508.01625, arXiv 2606.05688
