# Walkowicz/kairos-sophia-3.0-moe-26b-mlx

## Resumen

Kairos Sophia 3.0 MoE 26B (MLX) es una distribucion nativa para Apple Silicon del modelo multimodal Kairos Sophia 3.0 MoE 26B, un fine-tuning de `thinkingmachines/Inkling-2-Mini` con arquitectura MoE de 26.000 millones de parametros y torre de vision de 422 tensores. La publica el usuario Walkowicz en Hugging Face bajo licencia Apache 2.0, con pesos en formato MLX/safetensors y variantes en bf16, 8 bits y 5 bits. El modelo esta orientado a tareas de vision-lenguaje, generacion de codigo, modernizacion de sistemas legacy (COBOL, Java, Quarkus), desarrollo frontend y tool calling.

La relevancia de esta ficha radica en que ofrece una via de despliegue local en hardware Apple (chips M-series) de un modelo MoE multimodal de 26B, algo poco habitual en el ecosistema MLX. El repositorio ocupa 99,8 GB e incluye varias cuantizaciones en subcarpetas. Existe una edicion paralela en GGUF/CUDA/Ollama publicada por el mismo autor.

La informacion disponible es limitada en cuanto a datos de entrenamiento, benchmarks y parametros activos; esta ficha refleja unicamente lo que consta en la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal vision-language, implementacion `inkling2_loop` para mlx-vlm |
| Parametros totales | 26B (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, 8 bits, 5 bits (5.643 bpw) |
| Idiomas soportados | ingles (en), portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX / safetensors (subcarpetas `bf16/`, `8bit/`, `5bit/`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts (MoE) con un backbone de lenguaje de 26.000 millones de parametros y una torre de vision multimodal de 422 tensores, empaquetada para la libreria `mlx-vlm` bajo la implementacion `inkling2_loop`. El modelo base es `thinkingmachines/Inkling-2-Mini`, sobre el que se ha realizado un fine-tuning orientado a tareas de codigo, modernizacion legacy, frontend y tool calling.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco consta informacion sobre innovaciones tecnicas especificas mas alla de la propia arquitectura MoE y el soporte multimodal vision-texto.

## Capacidades

- Generacion de texto y razonamiento en ingles y portugues.
- Procesamiento multimodal image-text-to-text: comprension de imagenes combinada con texto.
- Generacion y analisis de codigo, con enfasis en modernizacion legacy (COBOL, Java, Quarkus).
- Desarrollo frontend.
- Soporte de tool calling / function calling.
- Capacidad de agentes y razonamiento multi-paso (segun los tags del modelo).
- Capacidades multilingues limitadas a ingles y portugues.

## Casos de uso

- Modernizacion de sistemas legacy: el modelo esta afinado especificamente para COBOL y Java/Quarkus, por lo que puede asistir en la traduccion, refactorizacion y documentacion de codigo heredado en procesos de migracion empresarial.
- Generacion de codigo en pipelines de desarrollo: con soporte de tool calling, puede integrarse en flujos de CI/CD o asistentes de IDE para autocompletado, revision y generacion de tests.
- Desarrollo frontend asistido: generacion de componentes y codigo de interfaz a partir de descripciones textuales o capturas de pantalla, aprovechando la torre de vision.
- Analisis de documentacion tecnica con imagenes: interpretacion de diagramas de arquitectura, esquemas de bases de datos o capturas de errores junto con texto explicativo.
- Atencion al cliente y soporte tecnico en portugues e ingles: conversaciones multi-turno con entrada de imagenes (capturas de pantalla de errores, por ejemplo).
- Despliegue local en Apple Silicon: ejecucion en chips M-series mediante MLX para entornos con requisitos de privacidad o sin acceso a la nube, usando las variantes 5bit u 8bit segun memoria disponible.
- Asistencia en agentes automatizados: uso del tool calling para orquestar llamadas a APIs y tareas multi-paso en flujos de automatizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia un archivo `BENCHMARK.md` en el repositorio hermano (`Walkowicz/kairos-sophia-3.0-moe-26b-mlx/blob/main/BENCHMARK.md`), pero su contenido no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio completo ocupa 99,8 GB, pero cada variante se distribuye en subcarpetas. La variante 5bit (5.643 bpw) es la mas ligera y la recomendada para equipos con menos memoria; la bf16 requiere el mayor espacio.
- GPU recomendadas: chips Apple Silicon (M-series) con memoria unificada suficiente; la model card incluye una columna de "Recommended Apple Silicon" por variante, aunque los valores concretos no aparecen completos en la informacion disponible.
- Compatibilidad con GPU consumer: disenado para Apple Silicon via MLX; para CUDA/NVIDIA existe la edicion GGUF en `Walkowicz/kairos-sophia-3.0-moe-26b`.
- Opciones de despliegue: `mlx-vlm` (libreria principal para esta distribucion); Ollama y GGUF mediante la edicion CUDA/GGUF paralela.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos alternativos. Como referencia estructural, el modelo base es `thinkingmachines/Inkling-2-Mini`, y existe una edicion paralela del mismo modelo en formato GGUF/CUDA/Ollama (`Walkowicz/kairos-sophia-3.0-moe-26b`), que difiere en formato de pesos y plataforma de despliegue, no en arquitectura.

| Modelo | Parametros | Contexto | Licencia | Formato | Plataforma |
|---|---|---|---|---|---|
| Kairos Sophia 3.0 MoE 26B (MLX) | 26B (MoE) | no disponible | Apache 2.0 | MLX/safetensors | Apple Silicon |
| Kairos Sophia 3.0 MoE 26B (GGUF) | 26B (MoE) | no disponible | Apache 2.0 | GGUF | CUDA/Ollama |
| Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a ingles y portugues; no hay soporte declarado para castellano.
- No se han publicado benchmarks que permitan evaluar el rendimiento real frente a alternativas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no consta informacion sobre mitigaciones especificas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini`.
- El modelo esta empaquetado especificamente para MLX/Apple Silicon; para otros entornos debe usarse la edicion GGUF/CUDA.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- No se dispone de informacion sobre sesgos conocidos, longitud de contexto ni parametros activos del MoE.

## Enlaces

- Modelo en Hugging Face (MLX): https://huggingface.co/Walkowicz/kairos-sophia-3.0-moe-26b-mlx
- Edicion GGUF/CUDA/Ollama: https://huggingface.co/Walkowicz/kairos-sophia-3.0-moe-26b
- Auditoria de benchmarks (referenciada): https://huggingface.co/Walkowicz/kairos-sophia-3.0-moe-26b-mlx/blob/main/BENCHMARK.md
- Modelo base: thinkingmachines/Inkling-2-Mini (referenciado en metadatos; sin URL directa en la informacion disponible)
