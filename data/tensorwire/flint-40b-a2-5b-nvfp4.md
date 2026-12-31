# tensorwire/Flint-40B-A2.5B-nvfp4

## Resumen

Flint-40B-A2.5B-nvfp4 es una redistribución del modelo RecursiveSI/flint, un modelo de lenguaje de tipo mezcla de expertos (MoE) con 40.000 millones de parámetros totales y 2.500 millones activos, cuantizado en NVFP4 y reempaquetado en el formato de ficheros del motor Tensorwire. Lo publica la cuenta tensorwire en Hugging Face y no es un modelo entrenado desde cero: el autor original (RecursiveSI) produjo tanto el modelo como su cuantización, mientras que Tensorwire reorganiza los tensores, renombra algunos y cambia el layout para que el motor Tensorwire pueda cargarlo.

El problema que resuelve es el de la inferencia de un modelo MoE grande en un formato de 4 bits empaquetado por capa, con escalas por grupo de 16 pesos en FP8 E4M3 y una escala FP32 por matriz. Con 23,29 GB de repositorio, el modelo está pensado para desplegarse en GPU con soporte de FP4 (familia Blackwell) o en entornos que ejecuten el motor Tensorwire.

Su relevancia ahora es acotada: se publicó el 30 de diciembre de 2026, acumula 0 descargas y 0 likes, y el propio autor advierte de que los ficheros no son compatibles con transformers, vLLM ni llama.cpp, por lo que solo tiene sentido si se va a usar el motor Tensorwire. La información pública sobre el modelo original es escasa más allá de la model card de esta cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capas lineales, router, embedding, norms y attention sinks; detalles de bloque no disponibles |
| Parámetros totales | 40.000 millones (según el nombre del modelo; recuento no verificado por el autor de la ficha) |
| Parámetros activos | 2.500 millones |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (peso en E2M1 de 4 bits, escala FP8 E4M3 por grupo de 16 pesos y escala FP32 por matriz); router y embedding en BF16; norms en FP16; attention sinks en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, repartido en 49 ficheros de capa (`L00000.safetensors` a `L00048.safetensors`) más `skeleton.safetensors`; layout propio del motor Tensorwire |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 40.000 millones de parámetros totales y 2.500 millones activos, según la nomenclatura del nombre. La model card de esta redistribución describe la estructura de almacenamiento: 49 capas almacenadas en ficheros individuales, un fichero `skeleton.safetensors` con los tensores que no pertenecen a ninguna capa (embedding y cabeza de salida), y tensores de atención que incluyen un campo `self_attn.sinks` (attention sinks), renombrado desde `self_attn.softmax_offset`. No se detalla la configuración de número de expertos, dimensión oculta, número de cabezas ni tipo de atención (full o linear), por lo que no se puede confirmar si es un transformer MoE estándar o un híbrido.

En cuanto a la cuantización, 814 tensores están en NVFP4 (22,24 GB) más el router en BF16, un tensor en BF16 (0,61 GB), 197 tensores en FP16 y 49 en FP32 (ambos grupos por debajo de 0,01 GB). La cuantización la hizo el autor original y procede de `flint-nvfp4.gguf` de `RecursiveSI/flint-nvfp4-gguf`. Tensorwire no ha recuantizado: solo ha reordenado códigos y escalas, ha cortado las norms de BF16 a FP16 y ha cambiado el nombre de los attention sinks. No hay información sobre tokens de entrenamiento, composición del dataset, RLHF, DPO ni innovaciones de decodificación.

## Capacidades

- Generación de texto conversacional: la pipeline declarada es `text-generation` y el modelo incluye `chat_template.jinja`, por lo que está formateado para diálogo multiturno.
- Razonamiento y uso de herramientas: no se documenta en la model card disponible si soporta tool calling o function calling.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingüismo: campo de idiomas no disponible; no se puede confirmar el soporte de castellano u otras lenguas.
- Capacidades especiales: no se documenta modo thinking, visión ni audio.
- Distribución eficiente: la variante NVFP4 reduce el peso en memoria frente a BF16 y el MoE con 2.500 millones activos limita el coste por token en comparación con un modelo denso de 40.000 millones.

## Casos de uso

- Despliegue en GPU Blackwell con el motor Tensorwire: es el único caso directamente soportado por este repositorio, ya que el layout de ficheros y la cuantización NVFP4 están pensados para ese runtime y su carga nativa de cuatro bits.
- Servicio conversacional de texto con plantilla de chat propia: el repositorio incluye `chat_template.jinja`, `tokenizer.json` y `generation_config.json` sin modificar, por lo que se puede usar tal cual para servidores de chat que se integren con la API del motor Tensorwire.
- Integración como backend de un MoE ligero por parámetro activo: con 2.500 millones activos, el coste de cómputo por token es bajo para un modelo de su clase, útil en entornos con varias réplicas y tráfico moderado.
- Validación de pesos y reproducibilidad: el repositorio incluye `MANIFEST.md5` y `chain-freeze.json` con el formato, origen y forma de cada tensor, lo que permite verificar la integridad de la copia y auditar el layout antes de montar un despliegue en producción.
- Investigación sobre cuantización NVFP4 en MoE: al conservar los attention sinks en FP32 y el router en BF16党组 mientras el resto se cuantiza, sirve para estudiar el impacto de mantener ciertas capas en precisión alta.
- Punto de partida para auditar la diferencia respecto al original: el repositorio permite comparar tensores contra `RecursiveSI/flint` y `RecursiveSI/flint-nvfp4-gguf` porque las normas se han degradado a FP16 y los sinks se han renombrado, lo que es útil en un proceso de certificación de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card advierte de que las puntuaciones de benchmark de la tarjeta original corresponden a los pesos originales ejecutados con el software original, no a esta forma cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 23,29 GB en disco y la mayor parte son pesos NVFP4 (22,24 GB), por lo que el peso en memoria ronda los 23-24 GB más el margen de caché KV y activaciones, no cuantificado en la model card.
- GPU recomendadas: se necesita una GPU con soporte nativo FP4 para ejecutar el formato NVFP4 con el motor Tensorwire; la model card no especifica modelos concretos.
- GPU de consumo: con unos 23 GB de pesos, no cabe en GPUs de 16 GB ni de 24 GB con margen para caché KV; haría falta al menos una GPU de clase profesional o de gama alta por encima de 24 GB, y no está confirmado por el autor.
- Opciones de despliegue: exclusivamente el motor Tensorwire. El autor indica explícitamente que transformers y vLLM no pueden cargar este layout como modelo y que los ficheros no son un GGUF de llama.cpp; para esos runtimes hay que usar el repositorio original `RecursiveSI/flint`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Cuantización | Licencia | Runtime compatible |
|---|---|---|---|---|---|
| tensorwire/Flint-40B-A2.5B-nvfp4 | 40B / 2,5B | No disponible | NVFP4 + BF16/FP16/FP32 | Apache-2.0 | Solo Tensorwire |
| RecursiveSI/flint (original) | 40B / 2,5B | No disponible | BF16 | Apache-2.0 | transformers, vLLM y otros según el repo original |
| RecursiveSI/flint-nvfp4-gguf | 40B / 2,5B | No disponible | NVFP4 en GGUF | Apache-2.0 | Runtimes con soporte NVFP4 en GGUF según el repo |
| Otros MoE de ~40B con ~2,5-3B activos | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

Los dos modelos directamente comparables son las dos publicaciones de las que deriva este repositorio. No hay datos de benchmarks en la información proporcionada para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo los carga el motor Tensorwire. Aunque los `.safetensors` se abren con cualquier lector de safetensors, transformers y vLLM no reconocen este layout como modelo y llama.cpp no puede leerlos por no ser GGUF.
- Degradación por cambios de precisión: las norms pasaron de BF16 a FP16 y, como advierte el autor, los valores muy pequeños pierden bits en ese paso. Además hay attention sinks renombrados de `self_attn.softmax_offset` a `self_attn.sinks`, lo que puede romper código que espere el nombre original.
- Divergencia respecto al original: las respuestas pueden diferir de las de los pesos BF16 del autor, y las puntuaciones de benchmark publicadas en la tarjeta original no aplican a esta forma.
- Código sin revisión del autor original: la model card indica que este trabajo es de Tensorwire y que Recursive no lo ha revisado.
- Idiomas y contexto no disponibles: no se puede planificar un despliegue multilingüe ni estimar el truncado de contexto con los datos publicados.
- Adopción prácticamente nula: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de campo sobre estabilidad en producción.
- Sesgos y alucinación: no se documentan sesgos conocidos específicos; los riesgos generales de alucinación del modelo original aplican aquí según la propia model card.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar `LICENSE`, que es el fichero del autor original, antes de redistribuir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tensorwire/Flint-40B-A2.5B-nvfp4
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Cuantización de origen en GGUF: https://huggingface.co/RecursiveSI/flint-nvfp4-gguf
