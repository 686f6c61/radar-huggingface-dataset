# Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix

## Resumen

MiniCPM5-15B-A2.5B-Tenstorrent-Tensix es una exportación cuantizada del modelo MiniCPM5-15B-A2.5B de OpenBMB, preparada por Xylolabs para su ejecución sobre aceleradores Tenstorrent (arquitecturas Tensix Blackhole y Wormhole). No se trata de un modelo nuevo, sino de una conversión de pesos: cada proyección de atención, MLP, expertos y cabeza LM se redondea al formato nativo bfloat8_b de Tenstorrent y se almacena como tiles propios de ese hardware, mientras que los embeddings, el router y las normalizaciones se conservan en BF16.

El modelo base es un decoder MoE de 28 capas con atención con compuertas (gated attention), una primera capa densa y, en las capas posteriores, 160 expertos enrutados más un experto compartido. Esta exportación permite desplegar el modelo sobre silicio Tenstorrent sin necesidad de reentrenamiento, manteniendo una fidelidad alta respecto al original: la divergencia media medida en KL es de 0,007404 y la concordancia top-1 es del 95,8% sobre 16.232 posiciones de texto en inglés y coreano.

Su relevancia radica en que abre la puerta a inferencia de un MoE de 15B parámetros en hardware alternativo a GPU, con licencia Apache 2.0 y un formato empaquetado reproducible mediante las herramientas tensix-bfp-gptq y tensix-runner. El repositorio ocupa 16,2 GB y solo contiene la carpeta `bfp8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE con gated attention; 28 capas, primera capa densa, 160 expertos enrutados + 1 compartido por capa |
| Parametros totales | 15B (según nombre del modelo base) |
| Parametros activos | 2,5B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b, 8,64 bits por peso incluyendo embedding BF16); expertos BFP4 verificados en capas 0 y 1 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles nativos de Tenstorrent (carpeta `bfp8/`), descomprimibles a rejilla BF16 |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-15B-A2.5B es un transformer decoder de tipo mezcla de expertos (MoE) con 28 capas. La primera capa es densa y las siguientes contienen 160 expertos enrutados más un experto compartido, con atención con compuertas. Esta exportación no entrena nada: toma los pesos del checkpoint upstream fijado en la revisión `7fb38b9e` y aplica una cuantización post-entrenamiento (GPTQ sobre formato bfloat8_b) mediante tensix-bfp-gptq. Las proyecciones de atención, MLP, expertos y cabeza LM se redondean a bfloat8_b y se almacenan como tiles de Tenstorrent; embeddings, router y capas de normalización permanecen en BF16.

La innovación técnica principal es el empaquetado en formato nativo Tensix: al decodificar los tiles empaquetados se recuperan exactamente los valores de la rejilla BF16 exportada, lo que permite verificar la fidelidad de la conversión. La model card reporta métricas de calidad de la cuantización (KL medio de 0,007404 frente a BF16, 95,8% de concordancia top-1 y 38/40 respuestas correctas, idéntico al BF16) sobre un conjunto de evaluación de 16.232 posiciones en inglés y coreano, con y sin plantilla de chat. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de texto en inglés y chino, según los idiomas declarados por el modelo base.
- Razonamiento con modo de pensamiento (thinking mode): la evaluación de la exportación incluye 33 ítems con thinking desactivado y 7 con thinking activado, lo que confirma soporte de etiquetas think en el modelo base.
- Arquitectura MoE con enrutamiento por token: activa aproximadamente 2,5B parámetros de los 15B totales por paso, lo que reduce el coste computacional en inferencia.
- Ejecución en hardware Tenstorrent Tensix (Blackhole y Wormhole), con soporte de modelo completo en Blackhole y de las capas 0 y 1 en Wormhole según el runner.
- Capacidades de tool calling, agentes o multimodalidad: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal de esta exportación es ejecutar el MoE sobre tarjetas Blackhole o Wormhole en lugar de GPU, usando tensix-runner para cargar la rejilla BF16 descomprimida.
- Evaluación de hardware alternativo: sirve para comparar rendimiento y fidelidad de un MoE de 15B en silicio Tensix frente a GPU, con métricas de KL y concordancia top-1 ya publicadas.
- Investigación en cuantización de bajo nivel: la exportación BFP8 con expertos BFP4 en capas 0 y 1 permite estudiar el impacto de formatos de bloque en la calidad de un MoE.
- Generación de texto en inglés y chino: el modelo base cubre ambos idiomas, por lo que la exportación puede usarse para tareas de generación y resumen en esos idiomas cuando se ejecute sobre Tensix.
- Prototipado de pipelines de inferencia con herramientas propias: los comandos de descarga, descomprimido y ejecución documentados permiten integrar el modelo en flujos reproducibles con revisiones fijadas de las herramientas.
- Validación de reproducibilidad: al decodificar los tiles se recuperan exactamente los valores BF16 exportados, lo que facilita auditorías de calidad de la cuantización en entornos de producción.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano de la carpeta bfp8 | 16,201 GB |
| Bits por peso (incluyendo embedding BF16) | 8,64 |
| KL medio frente a BF16 | 0,007404 |
| Concordancia top-1 | 95,8% |
| Respuestas correctas (40 items) | 38/40 (BF16: 38/40), 0 perdidas, 0 rotas |
| Posiciones evaluadas | 16.232 (ingles y coreano, texto plano y con plantilla de chat) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el destino es memoria de aceleradores Tenstorrent; el peso empaquetado ocupa 16,2 GB y la rejilla BF16 descomprimida requiere más espacio.
- GPU recomendadas: no disponible; el modelo está pensado para silicio Tensix (Blackhole y Wormhole), no para GPU.
- Compatibilidad con GPU de consumo: no disponible; la exportación no está en formato GGUF ni safetensors estándar, sino en tiles de Tenstorrent.
- Opciones de despliegue: tensix-runner (revisión `0d419e7` o posterior) sobre la rejilla BF16 generada por tensix-bfp-gptq (revisión `18335e6`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Tenstorrent-Tensix (este) | 15B totales, 2,5B activos | no disponible | Apache 2.0 | Tiles Tenstorrent BFP8, Blackhole/Wormhole |
| openbmb/MiniCPM5-15B-A2.5B (upstream) | 15B totales, 2,5B activos | no disponible | Apache 2.0 | Safetensors BF16, GPU |
| Otras exportaciones cuantizadas del mismo base | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento comparativo entre esta exportación y otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- La exportación está ligada a hardware Tenstorrent Tensix; no es directamente utilizable en GPU ni en CPU sin herramientas de conversión adicionales.
- Solo se cubren inglés y chino; el conjunto de evaluación de la cuantización incluye coreano, pero el modelo no lo declara como idioma soportado.
- La cuantización BFP8 introduce una divergencia medible frente a BF16 (KL 0,007404, top-1 95,8%), lo que puede afectar a tareas sensibles a la precisión numérica.
- Los expertos en BFP4 solo se han verificado en las capas 0 y 1; no se documenta su comportamiento en el resto de capas.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; deben evaluarse sobre el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE documenta los cambios realizados por Xylolabs y debe conservarse.
- La model card advierte de que el runner solo soporta el modelo completo en Blackhole y las capas 0 y 1 en Wormhole, lo que limita el despliegue completo en esta última arquitectura.
- No se documentan requisitos de memoria, latencia ni throughput, lo que dificulta la planificación de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Revisión fijada del modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/tree/7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6
- Model card del modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6/README.md
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/18335e6d58efa3444d2e82f125e917156b86f637
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/0d419e7afc1ea3e4664f9548ab13bdd2bfe7c81a
- Benchmarks de la exportación: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix/blob/main/LICENSE
- Aviso de cambios: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-Tenstorrent-Tensix/blob/main/NOTICE
