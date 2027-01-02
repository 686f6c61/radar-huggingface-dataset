# zeekay/zen-musician

## Resumen

Zen Musician (edición de investigación de Zach Kelling, `zeekay`) es un modelo de generación de música y audio a partir de texto y letras, presentado como la etapa 1 de la tubería YuE. No es un entrenamiento original: el repositorio reempaqueta los pesos de `m-a-p/YuE-s1-7B-anneal-en-cot` (Apache 2.0) bajo el paraguas de Zen LM / Hanzo AI y Zoo Labs Foundation. El modelo usa una arquitectura LlamaForCausalLM de 7B con vocabulario de 83 968 tokens, la firma característica de YuE, y el Hub reporta 6 224 613 376 parámetros en pesos completos y un tamaño de repositorio de 12,5 GB.

Su relevancia práctica es limitada pero concreta: sirve para quien quiera experimentar con generación de canciones en inglés desde una interfaz transformers estándar, siempre que combine este modelo con la etapa 2 (`m-a-p/YuE-s2-1B-general`) para obtener audio completo. Al ser un fork de investigación con 0 descargas y 0 likes en el momento de la consulta, debe tratarse como un artefacto de nicho y no como un servicio listo para producción.

No hay información sobre longitud de contexto, datos de entrenamiento propios ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only), etapa 1 de la tuberia YuE; 32 capas, dimension oculta 4096 |
| Parametros totales | 6 224 613 376 (~6,2 B, denominado 7B en la documentación del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 83 968 tokens (firma YuE) |
| Pipeline en el Hub | text-to-audio |
| Biblioteca | transformers |
| Tamano del repositorio | 12,5 GB |
| Modelo base | zenlm/zen-musician (finetune), derivado a su vez de m-a-p/YuE-s1-7B-anneal-en-cot |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo LlamaForCausalLM con 32 capas y dimensión oculta 4096, tomado de la etapa 1 de YuE. En la tubería YuE, esta etapa se encarga de convertir letras y metadatos de estilo en la representación intermedia que después consume la etapa 2 (`m-a-p/YuE-s2-1B-general`) para sintetizar el audio final. El repositorio declara explícitamente que Zen no entrenó pesos desde cero: se trata de un reempaquetado de `m-a-p/YuE-s1-7B-anneal-en-cot`, un modelo afinado con datos de razonamiento en cadena en inglés ("anneal-en-cot").

No se dispone de información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni de innovaciones técnicas adicionales más allá de la propia arquitectura de la tubería YuE. Tampoco se documenta si este fork introduce cambios en el tokenizador o en los pesos respecto al modelo original.

## Capacidades

- Generación de música a partir de texto y letras en inglés (etapa 1 de la tubería YuE).
- Generación de texto autoregresiva al ser un LlamaForCausalLM estándar.
- Condicionamiento por letras y descripción de estilo, según el diseño de YuE.
- Integración con transformers y con text-generation-inference, según las etiquetas del Hub.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Capacidades multilingües: limitadas a inglés según el campo `language`.
- No se documentan capacidades de visión, audio de entrada, tool calling, function calling ni modo de razonamiento explícito.

## Casos de uso

- Prototipado de canciones en inglés: combinar este modelo con `m-a-p/YuE-s2-1B-general` para generar pistas vocales e instrumentales a partir de letras, usando el pipeline de YuE documentado en el repositorio original.
- Investigación sobre generación musical condicionada por texto: el modelo sirve como punto de partida reproducible al estar publicado en safetensors y con licencia Apache 2.0.
- Evaluación de la etapa 1 de YuE de forma aislada: permite estudiar la calidad de la representación intermedia sin tener que ejecutar la etapa 2 en cada experimento.
- Fines educativos sobre modelos generativos de audio: el tamaño de 6,2 B y el formato estándar de transformers facilitan explicar el funcionamiento de un LM aplicado a música.
- Integración en entornos de investigación con text-generation-inference: las etiquetas del Hub indican compatibilidad con TGI y con endpoints, lo que facilita desplegar una demo interna.
- Generación de borradores musicales para compositores que trabajen en inglés: útil para explorar variaciones de letra y estilo antes de una producción real.
- Reproducción de experimentos académicos de YuE: al ser un reempaquetado del modelo original, permite comparar resultados frente a `m-a-p/YuE-s1-7B-anneal-en-cot` con las mismas entradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: alrededor de 13-14 GB solo para pesos (6,2 B × 2 bytes), más overhead de activaciones y caché KV; no hay datos oficiales de contexto, por lo que el pico real es incierto.
- En cuantización de 8 bits se estiman unos 7-8 GB de pesos; en 4 bits, unos 4 GB. Son estimaciones basadas en el número de parámetros, no cifras publicadas por el autor.
- GPU recomendadas: A100 40 GB o H100 para inferencia cómoda en fp16; L40S o RTX A6000 como alternativas de 48 GB.
- GPU de consumo: una RTX 4090 (24 GB) debería poder cargar los pesos en fp16 con margen ajustado, y con más holgura en 8 o 4 bits. No hay datos de pruebas reales en estas tarjetas.
- Opciones de despliegue: transformers y text-generation-inference (declarados en el Hub). No se documenta soporte para llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `zeekay/zen-musician` | 6,2 B | no disponible | Apache 2.0 | Fork de investigación de YuE etapa 1; 0 descargas y 0 likes |
| `m-a-p/YuE-s1-7B-anneal-en-cot` | ~7 B | no disponible | Apache 2.0 | Modelo original de la etapa 1 de YuE; misma arquitectura y vocabulario |
| `m-a-p/YuE-s2-1B-general` | ~1 B | no disponible | no disponible en la información | Etapa 2 necesaria para sintetizar el audio final; complementaria, no alternativa |
| `zenlm/zen-musician` | no disponible en la información | no disponible | no disponible en la información | Maestro canónico del que deriva este fork |

No se dispone de datos de benchmarks ni de otros modelos comparables de generación musical en la información proporcionada.

## Limitaciones y advertencias

- Es un reempaquetado, no un modelo nuevo: cualquier mérito y cualquier defecto del modelo original se heredan íntegramente.
- No genera audio por sí solo: requiere la etapa 2 de YuE para producir una canción completa.
- Solo admite inglés según el campo `language`; no hay soporte multilingüe documentado.
- Longitud de contexto no documentada, lo que impide planificar entradas largas con garantías.
- Riesgo de alucinación y de resultados musicalmente incoherentes inherente a los modelos generativos de audio; no hay evaluaciones publicadas que lo cuantifiquen.
- Licencia Apache 2.0: permite uso comercial siempre que se mantenga la atribución a M-A-P y el aviso de licencia. El README incluye un NOTICE con la atribución a YuE.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día; es un artefacto de investigación sin validación comunitaria.
- No se documentan sesgos conocidos ni restricciones adicionales más allá de la licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zeekay/zen-musician
- Modelo maestro canónico: https://huggingface.co/zenlm/zen-musician
- Modelo base original: https://huggingface.co/m-a-p/YuE-s1-7B-anneal-en-cot
- Etapa 2 de YuE: https://huggingface.co/m-a-p/YuE-s2-1B-general
- Proyecto YuE en GitHub: https://github.com/multimodal-art-projection/YuE
- Colección Zen Musician: https://huggingface.co/collections/zenlm/zen-musician-music-generation
- Sitio de Zen LM: https://zenlm.io
- Sitio del autor: https://zeekay.io
- Blog del autor: https://blog.zeekay.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
