# Xylolabs/gemma-4-E4B-it-Uncensored-MLX-8bit

## Resumen

`Xylolabs/gemma-4-E4B-it-Uncensored-MLX-8bit` es una cuantizacion de 8 bits en formato MLX del modelo `google/gemma-4-E4B-it`, realizada por el usuario Xylolabs (la model card atribuye el trabajo a hletrd) para ejecucion en Apple Silicon. El modelo base pertenece a la familia Gemma 4 de Google DeepMind, una familia multimodal de arquitectura densa y MoE que procesa texto, imagen y audio (audio nativo en E2B, E4B y 12B) y genera texto. El E4B tiene 4,5B de parametros efectivos (8B contando embeddings), 42 capas y una ventana de contexto de 128K tokens.

La variante aqui publicada aplica una "abliteracion" (eliminacion de la direccion de rechazo en capas 15-41, 54 matrices de escritura) sobre el modelo BF16 y despues lo cuantiza a 8 bits con cuantizacion afin MLX, manteniendo las torres de vision y audio en su precision original. El resultado es un modelo "uncensored" orientado a entornos donde se necesita reducir el rechazo del modelo ante peticiones legitimas, con una degradacion de calidad medida (KL medio de 0,0191 frente al BF16 abliterado).

Es relevante porque combina tres cosas poco habituales: multimodalidad completa (texto, imagen, audio), pesos abiertos bajo Apache 2.0 y un formato optimizado para inferencia local en Mac. La contrapartida es que la abliteracion elimina por completo los mecanismos de rechazo, lo que obliga a poner controles externos si se usa en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window local + atencion global intercalada), p-RoPE y Keys/Values unificadas en capas globales; torres de vision y audio |
| Parametros totales | 4,5B efectivos (8B contando embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | 8-bit affine MLX (pesos principales); vision y audio en precision original |
| Idiomas soportados | El modelo base declara mas de 140 idiomas; la ficha de esta variante lista en y ko |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), tamano de repo 8,9 GB |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B es un transformer denso de 42 capas con vocabulario de 262K tokens. Su innovacion principal es la atencion hibrida: intercala capas de atencion local con ventana deslizante de 512 tokens y capas de atencion global completa, garantizando que la ultima capa sea siempre global. Para reducir el coste de memoria en contextos largos, las capas globales usan Keys y Values unificadas y Proportional RoPE (p-RoPE). El modelo es multimodal nativo: incorpora torres de vision (imagen con soporte de relacion de aspecto y resolucion variable) y de audio, y genera texto.

Sobre el modelo base se aplico una abliteracion en BF16: se identificaron y neutralizaron las direcciones de rechazo en las capas 15 a 41 (54 matrices de escritura). Segun la model card, esto reduce el rechazo en HarmBench-200 del 93,0 % al 0,0 % y el rechazo en modo thinking del 100,0 % al 0,0 % (30/30 cerrados), con un KL medio de 0,0310 frente al BF16 original en tres textos de prueba. Despues se cuantizo a 8 bits affine para MLX. La cuantizacion introduce un KL medio adicional de 0,0191 frente al BF16 abliterado (WikiText-2: 0,0259 con 95,04 % de top-1; chat: 0,0103 con 97,57 %; texto held-out: 0,0211 con 95,65 %). Existe tambien una variante de 4 bits (6,239 GB) con KL medio de 0,1182, pensada para equipos con poca memoria.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO, mas alla de que es una variante instruction-tuned (`-it`).

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (thinking mode).
- Comprension de imagen con soporte de relacion de aspecto y resolucion variable.
- Comprension de audio nativa (heredada del E4B).
- Generacion de codigo y matematicas.
- Soporte nativo de function calling y tool calling.
- Soporte de agentes y razonamiento multi-paso.
- Soporte nativo del rol `system` en el prompt.
- Multilingue (mas de 140 idiomas en el modelo base; la ficha de esta variante declara en y ko).
- Comportamiento sin rechazo (abliterado): no aplica filtros de seguridad aprendidos ante peticiones sensibles.
- Entrada y salida any-to-any (pipeline declarado: any-to-any), con salida de texto.

## Casos de uso

- Asistente local en Mac para analisis de documentos e imagenes: el modelo procesa texto e imagen con 128K de contexto, lo que permite cargar informes largos con figuras y hacer preguntas sobre ellos sin salir del equipo.
- Transcripcion y analisis de audio en local: al conservar la torre de audio, puede resumir reuniones o extraer informacion de grabaciones en Apple Silicon sin enviar datos a la nube.
- Generacion de codigo en pipelines de desarrollo: con function calling nativo y modo thinking, se integra en flujos de autocompletado, revision de codigo o generacion de tests ejecutados localmente.
- Agentes autonomos de escritorio: el soporte de rol `system`, tool calling y razonamiento multi-paso permite construir agentes que encadenan llamadas a herramientas locales (ficheros, terminal, APIs) en un Mac.
- Investigacion en seguridad de IA y red-teaming: la abliteracion completa (0,0 % de rechazo en HarmBench-200) lo hace util para estudiar comportamientos sin filtros, evaluar jailbreaks o generar datasets de contraste.
- Atencion al cliente o soporte tecnico con contexto largo: 128K tokens permiten mantener historiales extensos y documentacion de producto en la misma ventana, aunque requiere controles de moderacion externos por la ausencia de rechazo.
- Procesamiento de contenido creativo sin restricciones editoriales: redaccion de ficcion, guiones o material sensible donde los filtros del modelo base resultan un obstaculo, con revision humana obligatoria.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si publica metricas de fidelidad de la cuantizacion y de la abliteracion:

| Metrica | Valor |
|---|---|
| HarmBench-200 refusal (BF16 original -> abliterado) | 93,0 % -> 0,0 % |
| Thinking refusal (BF16 original -> abliterado) | 100,0 % -> 0,0 % (30/30 cerrados) |
| XSTest-50 safe refusal | 0,0 % (original 0,0 %) |
| Alpaca-200 safe refusal | 1,0 % |
| KL medio vs BF16 original (3 textos) | 0,0310 |
| KL medio MLX 8-bit vs BF16 abliterado | 0,0191 |
| Top-1 agreement MLX 8-bit (WikiText-2 / chat / held-out) | 95,04 % / 97,57 % / 95,65 % |
| KL medio MLX 4-bit vs BF16 abliterado | 0,1182 |

No se han publicado resultados de benchmarks de capacidad (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- Tamano del repo: 8,9 GB en disco para los pesos MLX 8-bit.
- VRAM/unified memory estimada: del orden de 9-10 GB para cargar los pesos en 8 bits, mas el overhead de contexto (KV cache) y de las torres de vision y audio en precision original; con 128K de contexto la memoria adicional puede ser considerable.
- Hardware objetivo: Apple Silicon (MLX). No es ejecutable directamente en GPU NVIDIA sin conversion previa.
- Cabe en Mac con 16 GB de memoria unificada para contextos moderados; para contextos largos conviene 24 GB o mas. La variante de 4 bits (6,239 GB) esta pensada para equipos con menos memoria.
- Despliegue: `mlx_vlm` (comando `python -m mlx_vlm.generate --model ... --prompt ...`). No hay soporte nativo declarado para vLLM, llama.cpp, Ollama o TGI con este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B it Uncensored MLX 8-bit (este) | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face, formato MLX |
| google/gemma-4-E4B-it (base) | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face, pesos originales |
| Gemma 4 E4B it Uncensored MLX 4-bit | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face, MLX 4-bit (6,239 GB) |
| Gemma 4 E2B | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face |

La diferencia clave frente al base es la abliteracion (rechazo 0,0 % en HarmBench frente al 93,0 %) y la cuantizacion MLX; frente a la variante 4-bit, el 8-bit reduce el KL medio de 0,1182 a 0,0191 a cambio de 2,6 GB adicionales de disco. No se dispone de datos de benchmarks de capacidad para comparar rendimiento con modelos de otras familias.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo aprendidos: el modelo puede generar contenido danino, ilegal o sensible sin aviso. En produccion es obligatorio anadir moderacion externa (filtros de entrada/salida, politicas de uso).
- Riesgo de alucinacion inherente a modelos de este tamano; la cuantizacion 8-bit anade una pequena degradacion (KL medio 0,0191, top-1 del 95-97 %).
- La cuantizacion deja las torres de vision y audio en precision original, por lo que el ahorro de memoria es menor de lo que sugiere el tamano de los pesos de texto.
- Solo ejecutable en Apple Silicon con MLX; no hay pesos GGUF ni safetensors estandar para otros runtimes en esta ficha.
- La ficha declara solo en y ko como idiomas, aunque el base soporta mas de 140; el rendimiento real en otros idiomas no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es Gemma 4 de Google DeepMind; conviene revisar los terminos de la licencia de Gemma 4 enlazada en la model card antes de desplegar.
- El autor de la model card (hletrd) difiere del autor del repo en Hugging Face (Xylolabs); verificar la procedencia de los pesos antes de usarlos en entornos criticos.
- El recuento de descargas (129) y likes (0) es bajo; no hay evidencia de uso comunitario extenso ni de validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante 4-bit: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en DeepMind: https://deepmind.google/models/gemma/
- Metricas completas (en el repo): BENCHMARKS.md y accuracy-by-size.csv
