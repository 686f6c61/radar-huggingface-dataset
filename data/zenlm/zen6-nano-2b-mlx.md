# zenlm/zen6-nano-2b-mlx

## Resumen

Zen 6 Nano 2B MLX 4-bit es una variante cuantizada a 4 bits del modelo de generacion de texto de la familia Zen 6, distribuida en formato MLX para su ejecucion en hardware Apple (silicio M1/M2/M3/M4). Lo desarrolla Zen LM (Hanzo AI, Inc., San Francisco) junto a la Zoo Labs Foundation, y se publica bajo licencia Apache-2.0 en la organizacion `zenlm` de Hugging Face.

El modelo es un transformer de 24 capas con un tamano de ocultacion de 2.048 y una ventana de contexto declarada de 262.144 posiciones. El repo ocupa 4,3 GB y empaqueta 1.006 tensores en un unico fichero safetensors de 1.843.934.528 bytes, con cuantizacion por defecto de 4 bits y grupos de 64. Su tag `qwen3_5` sugiere que la arquitectura base deriva de la familia Qwen 3.5, aunque la model card no lo confirma explicitamente.

Es relevante para desarrolladores que trabajan en entornos Apple: es una opcion de inferencia local de bajo coste con licencia permisiva y contexto muy largo. La model card advierte de que la certificacion entre formatos emparejados (paired-format certification) sigue sin verificar, lo que conviene tener en cuenta antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag `qwen3_5`; 24 capas, hidden size 2.048) |
| Parametros totales | No disponible (el autor advierte de que el recuento de parametros no esta verificado) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | 262.144 posiciones (segun `config.json`) |
| Tipos de cuantizacion | 4 bits con grupos de 64 (formato MLX); existe una variante ternaria en GGUF con otro repositorio |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue (segun metadatos; la lista no esta detallada) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (1 fichero, 1.006 tensores, 1.843.934.528 bytes); repo de 4,3 GB |

## Arquitectura y entrenamiento

La model card describe un transformer con 24 capas, un tamano de ocultacion de 2.048 y 262.144 posiciones de contexto configuradas. El tag `qwen3_5` apunta a una base arquitectonica de tipo Qwen 3.5, pero no se aporta la ficha completa de atencion ni detalles sobre el mecanismo de posicionamiento. Los pesos distribuidos en este repositorio estan cuantizados a 4 bits con grupos de 64 y se serializan en el formato nativo de MLX, orientado a la ejecucion en Apple Silicon. El indice de tensores agrupa 1.006 entradas en un solo fichero safetensors.

No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Existe un registro de procedencia de datos enlazado (`eval_receipts/data_provenance.json`), pero su contenido no se detalla en la model card. El autor hace una advertencia explicita: la certificacion entre el formato MLX y las variantes GGUF (ternaria, en el repo `zenlm/zen6-nano-2b`) no esta verificada, y esta última build tiene sus propios requisitos de cualificacion.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte multilingue declarado para ingles, chino y otros idiomas (tag `multilingual`), sin detalle de cobertura.
- Requiere plantilla de chat propia (`chat_template.jinja` incluida en el repo) para un uso conversacional correcto.
- Orientado a despliegue edge (`edge`), con inferencia local en Apple Silicon via MLX.
- Capacidad de tool calling, function calling, razonamiento multi-paso, modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponible.

## Casos de uso

- Asistente local en portatiles Mac: el modelo se carga en MLX con cuantizacion de 4 bits y grupos de 64, por lo que puede ejecutarse en un MacBook con memoria unificada sin GPU dedicada, ofreciendo una alternativa privada a APIs en la nube para tareas conversacionales.
- Procesamiento de documentos largos en local: la ventana de 262.144 posiciones permite cargar libros, contratos o expedientes completos en una sola llamada, algo util en entornos de desarrollo sin conexion a red.
- Prototipado de pipelines de generacion de texto: el repositorio incluye `config.json`, plantilla de chat e indice de tensores, lo que facilita integrarlo en scripts de evaluacion rapida sin hacer finetuning.
- Generacion de contenido bilingue (en/zh): util para equipos que trabajan con documentacion o atencion al cliente en ingles y chino con un unico modelo.
- Entornos air-gapped o de investigacion sensible: la licencia Apache-2.0 y la distribucion en safetensors verificables con `SHA256SUMS` permiten auditar los pesos y ejecutarlos sin salida a internet.
- Referencia para evaluar cuantizacion ternaria frente a 4-bit: al existir la variante GGUF ternaria en `zenlm/zen6-nano-2b`, el modelo sirve para experimentar con el equilibrio entre calidad y tamano en dispositivos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo de pesos ocupa 4,3 GB; con cuantizacion de 4 bits, la memoria unificada necesaria en inferencia ronda los 2 GB de pesos mas overhead, aunque el dato exacto no esta publicado. El autor advierte de que no deben inferirse tamanos a partir del recuento de parametros sin verificar.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), al ser un repositorio MLX.
- Cabe en GPU de consumo: si, en Macs con memoria unificada suficiente; el usuo en GPU NVIDIA/AMD no es el objetivo de este formato y requeriria conversion.
- Opciones de despliegue: MLX (libreria nativa del repo); para llama.cpp, Ollama, vLLM o TGI seria necesario contar con el formato GGUF/ternario del repo relacionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Zen 6 Nano 2B MLX 4-bit | No verificado (24 capas, hidden 2.048) | 262.144 | Apache-2.0 | MLX safetensors 4-bit | Hugging Face (zenlm) |
| Zen 6 Mini 2B (ternario GGUF) | No disponible | No disponible | Apache-2.0 (segun repo hermano) | GGUF ternario | Hugging Face (zenlm/zen6-nano-2b) |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de otras alternativas como para elaborar una comparativa cuantitativa fiable; la unica comparacion posible es la variante ternaria del propio autor.

## Limitaciones y advertencias

- Advertencia del autor: la certificacion entre formatos emparejados (MLX vs. GGUF ternario) sigue sin verificar.
- El recuento de parametros no esta verificado; no conviene inferir tamano de pesos o VRAM a partir de el.
- No se publican benchmarks ni datos de entrenamiento, por lo que el rendimiento real en razonamiento, codigo o matematicas es desconocido.
- Idiomas: la cobertura multilingue solo esta etiquetada (en, zh, multilingual); el alcance real no esta detallado.
- Riesgo de alucinacion: inherente a modelos de este tamano y sin datos de evaluacion publicados.
- Contexto de 262.144 posiciones: es probable que la calidad decaiga en ventanas muy largas, aunque no hay estudio publicado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las atribuciones incluidas en `NOTICE`.
- Requiere usar la plantilla de chat proporcionada (`chat_template.jinja`); usarlo sin ella puede degradar la calidad de las respuestas.
- Formato exclusivo de MLX: no es directamente portable a servidores NVIDIA sin conversion previa.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen6-nano-2b-mlx
- Variante ternaria GGUF: https://huggingface.co/zenlm/zen6-nano-2b
- Licencia: https://huggingface.co/zenlm/zen6-nano-2b-mlx/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen6-nano-2b-mlx/raw/main/NOTICE
- Checksums: https://huggingface.co/zenlm/zen6-nano-2b-mlx/raw/main/SHA256SUMS
- Sitio del autor: https://zenlm.io
- Empresa: https://hanzo.ai
- Fundacion: https://zoo.ngo
