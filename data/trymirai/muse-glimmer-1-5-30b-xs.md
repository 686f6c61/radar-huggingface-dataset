# trymirai/Muse-Glimmer-1.5-30B-XS

## Resumen

Muse-Glimmer-1.5-30B-XS es una cuantizacion extrema (denominada Extra-Small) del modelo multimodal Muse-Glimmer-1.5-30B de Meta, preparada por trymirai (Mirai Labs) para inferencia local eficiente en Apple silicon. El checkpoint reduce el modelo base de 30B a aproximadamente 4.197 millones de parametros almacenados con pesos mayoritariamente de 2 bits, lo que permite ejecutarlo en equipos de consumo con memoria unificada. Es relevante porque demuestra que la cuantizacion agresiva con destilacion consciente de cuantizacion puede mantener una fidelidad alta respecto al modelo BF16 original: segun la model card, alcanza 0.1664 KL y un 88.0 % de acuerdo top-1 frente a Muse-Glimmer-1.5-30B en BF16.

El checkpoint ocupa 8.50 GB en total, de los cuales 6.51 GB corresponden a los pesos del modelo de lenguaje e incluye el codificador de vision Glimmer 1.5 Vision-L en 8 bits. Se distribuye con licencia Apache 2.0 y esta pensado para su uso con el runtime Uzu, disponible via Homebrew cask en macOS 27 o posterior. La biblioteca de inferencia es uzu y el pipeline declarado es text-generation, aunque el modelo base es multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse-Glimmer-1.5-30B; detalles de arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 4.197.520.336 (pesos almacenados tras cuantizacion); modelo base de 30B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit (trellis-coded tail-biting QTIP-style en capas principales, D4 lattice en embeddings, enteros 2-bit en filas de salida, enteros 4-bit en tokens mas frecuentes de embedding y head); encoder de vision en 8-bit RTN con proyeccion de patch en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria uzu) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Muse-Glimmer-1.5-30B de Meta, del que no se proporcionan detalles estructurales en la informacion disponible. La cuantizacion aplicada por Mirai Labs, denominada Mirai Extra-Small 2.0, emplea cuantizacion trellis tail-biting (un trellis estilo QTIP cuyos estados de inicio y fin coinciden, evitando gastar bits en el estado inicial) y asigna el numero de bits por grupo de capas segun la KL medida. Para reducir valores atipicos en los pesos se aplican rotaciones de Hadamard aleatorias sobre bloques de 128x128. Los tokens mas frecuentes del embedding y del head de salida se almacenan en enteros de 4 bits, el resto de embeddings en 2-bit D4 lattice y las filas de salida restantes en enteros de 2 bits.

El procedimiento de preparacion combino cuantizacion post-entrenamiento y destilacion consciente de cuantizacion. El encoder de vision Glimmer 1.5 Vision-L se cuantizo con 8-bit RTN y mantiene la proyeccion de patch en BF16. En la evaluacion romakl por defecto de 20 conversaciones, el checkpoint obtiene 0.1664 KL y 88.0 % de acuerdo top-1 frente a la version BF16 del modelo base, con 6.51 GB de pesos de lenguaje y 8.50 GB totales.

## Capacidades

- Generacion de texto en el modelo de lenguaje cuantizado.
- Procesamiento de entradas de imagen mediante el encoder Glimmer 1.5 Vision-L incluido (requiere runtime con soporte de vision Glimmer 1.5).
- Inferencia local en Apple silicon mediante el CLI y runtime Uzu.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo agentico o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes locales en Mac con memoria unificada: el checkpoint de 8.50 GB cabe en equipos Apple silicon de gama alta y permite ejecutar un modelo base de 30B sin GPU dedicada, usando el CLI `mirai --model trymirai/Muse-Glimmer-1.5-30B-XS`.
- Prototipado offline de aplicaciones generativas: desarrolladores que necesitan probar prompts y flujos de texto en local sin conexion ni costes de API, aprovechando la fidelidad del 88 % top-1 frente al BF16.
- Procesamiento de documentos con imagenes: el encoder de vision permite tareas como descripcion de imagenes o extraccion de texto de capturas, siempre que el runtime soporte Glimmer 1.5 vision.
- Evaluacion de tecnicas de cuantizacion extremas: investigadores pueden comparar el checkpoint con el modelo base BF16 usando la metrica KL y el acuerdo top-1 reportados.
- Distribucion de modelos en entornos con poco almacenamiento: los 8.50 GB totales facilitan empaquetar el modelo en imagenes de contenedor o equipos con disco limitado.
- Integracion en pipelines de CI para pruebas de regresion de prompts: el tamano reducido y la ejecucion local permiten validar respuestas de forma rapida en maquinas Apple silicon.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| KL en evaluacion romakl (20 conversaciones) | 0.1664 |
| Acuerdo top-1 frente a BF16 Muse-Glimmer-1.5-30B | 88.0 % |
| Tamano de pesos del modelo de lenguaje | 6.51 GB |
| Tamano total del checkpoint (incluye vision) | 8.50 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria necesaria: aproximadamente 8.50 GB de pesos; se requiere memoria unificada suficiente para los pesos mas la cache KV, cuyo tamano depende del contexto y no esta especificado.
- Plataforma objetivo: Apple silicon con macOS 27 o posterior, segun la model card.
- GPU recomendadas: no se especifican modelos concretos; el diseno apunta a Apple silicon. No hay datos sobre compatibilidad con A100, H100 o RTX 4090.
- Opciones de despliegue: CLI de Mirai (`brew install --cask mirai`) y runtime Uzu, construible desde el repositorio GitHub de trymirai. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| trymirai/Muse-Glimmer-1.5-30B-XS | 4.197.520.336 (pesos cuantizados); base 30B | no disponible | Apache 2.0 | Hugging Face, runtime Uzu |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 30B | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de cuantizacion extrema en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce perdida de fidelidad: el acuerdo top-1 frente al BF16 es del 88.0 %, por lo que un 12 % de decisiones difieren del modelo original.
- Las entradas de imagen requieren un runtime que soporte Glimmer 1.5 vision; la evaluacion KL publicada solo cubre el modelo de lenguaje.
- La longitud de contexto, los idiomas soportados y las capacidades de tool calling no estan documentados en la informacion disponible.
- El despliegue documentado se limita a Apple silicon con macOS 27 o posterior mediante el runtime Uzu; no hay garantia de funcionamiento en otras plataformas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base enlazada en la model card.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al tratarse de una cuantizacion agresiva, la degradacion puede ser mayor en tareas sensibles a precision numerica o de razonamiento largo.

## Enlaces

- Hugging Face: https://huggingface.co/trymirai/Muse-Glimmer-1.5-30B-XS
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Repositorio Uzu: https://github.com/trymirai/uzu#development
- Blog de cuantizacion de Mirai: https://trymirai.com/blog/quantization
