# pinoutlabs/slime-0.8B-GGUF

## Resumen

slime-0.8B es un modelo de lenguaje de pesos abiertos desarrollado por Pinout Labs, derivado del modelo base Qwen/Qwen3.5-0.8B mediante cuantizacion y publicacion en formato GGUF para su uso con llama.cpp y Ollama. Esta ficha cubre la distribucion GGUF (checkpoint J4-B), que incluye tres variantes de precision: BF16, Q8_0 y Q4_K_M. El modelo emplea la arquitectura `qwen35` y declara una longitud de contexto nativa de 262.144 tokens.

Su relevancia radica en ofrecer un modelo conversacional de menos de 1.000 millones de parametros con soporte de modo "thinking" (etiquetas think) y modo sin razonamiento, con licencia Apache 2.0 y despliegue trivial en hardware de consumo. El repositorio GGUF ocupa 2,9 GB e incluye checksums SHA-256 para verificar la integridad de los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (transformer; detalles internos no disponibles) |
| Parametros totales | 752.393.024 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (nativa) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF); MLX 4-bit y 8-bit en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors BF16 y MLX en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-0.8B y utiliza la arquitectura denominada `qwen35`. No se proporcionan en la informacion disponible detalles sobre el numero de capas, dimensiones de atencion, mecanismo de atencion (estandar o lineal), ni sobre el proceso de entrenamiento del modelo base (tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion).

La aportacion de Pinout Labs en esta release consiste en la cuantizacion y empaquetado: las variantes Q8_0 y Q4_K_M se generaron directamente desde el GGUF BF16 verificado, y se publican checksums SHA-256 de los tres ficheros. El modelo soporta dos modos de chat: con razonamiento (etiquetas think) y sin razonamiento, seleccionables mediante `enable_thinking` en la plantilla de chat de llama.cpp o con `--think=true/false` en Ollama.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat compatible con llama.cpp (`--jinja -cnv`) y Ollama.
- Dos modos de inferencia: modo thinking (etiquetas think) y modo non-thinking, conmutables por configuracion.
- Generacion de codigo, con resultados medidos en HumanEval, HumanEval+, MBPP y MBPP+.
- Razonamiento matematico basico, medido en GSM8K y MATH-500.
- Seguimiento de instrucciones, medido con IFEval en cuatro variantes de evaluacion.
- Conocimiento general y de tipo experto, medido con MMLU y GPQA-Diamond.
- Contexto largo de hasta 262.144 tokens, segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatil o equipo de sobremesa: con la variante Q4_K_M (534,7 MB) el modelo se ejecuta en CPU o en GPU de gama baja mediante llama.cpp u Ollama, lo que permite mantener un asistente de chat privado sin conexion a servicios externos.
- Generacion de codigo asistida en editor o CLI: con un 35,37 % en HumanEval y un 48,15 % en MBPP en modo non-thinking, es adecuado para autocompletado de funciones sencillas, generacion de scripts y snippets, verificando siempre la salida antes de ejecutarla.
- Clasificacion y extraccion de informacion en pipelines de datos: su tamano reducido permite procesar lotes de documentos en CPU con Q4_K_M, usando el modo non-thinking para minimizar latencia en tareas de extraccion estructurada.
- Prototipado rapido de aplicaciones conversacionales: el contexto nativo de 262.144 tokens permite construir demos con historiales largos o documentos extensos sin necesidad de truncar, siempre que el runtime soporte esa ventana.
- Evaluacion comparativa de tecnicas de razonamiento: la disponibilidad de modo thinking y non-thinking con benchmarks publicados en ambos modos permite estudiar el efecto del razonamiento explicito en un modelo pequeno.
- Despliegue en entornos con restricciones de memoria o air-gapped: el formato GGUF y los checksums publicados facilitan la distribucion verificable en entornos sin acceso a internet, con huella de integridad comprobable mediante `sha256sum`.
- Chat en movil o Apple Silicon: los repositorios MLX 4-bit y 8-bit publicados en paralelo permiten ejecutar el modelo en dispositivos Apple con el framework MLX.

## Benchmarks y rendimiento

Todos los resultados se midieron sobre el GGUF BF16 completo (checkpoint J4-B) con decodificacion greedy y maxNewTokens=32768. Las variantes cuantizadas no se han evaluado por separado.

| Benchmark | Non-thinking (%) | Thinking (%) |
|---|---:|---:|
| HumanEval | 35,37 | 37,80 |
| HumanEval+ | 31,10 | 34,15 |
| MBPP | 48,15 | 46,30 |
| MBPP+ | 40,74 | 38,36 |
| MATH-500 | 39,60 | 42,20 |
| GSM8K (parse estricto) | 65,73 | 60,50 |
| IFEval prompt-level strict | 51,94 | 46,58 |
| IFEval prompt-level loose | 57,30 | 51,57 |
| IFEval instruction-level strict | 62,59 | no disponible |
| IFEval instruction-level loose | 67,51 | no disponible |
| GPQA-Diamond | 20,20 | 10,61 |
| MMLU (parse estricto de letra) | 52,98 | pendiente (TBD) |
| MMLU (mapeo de valor boxed) | 53,87 | pendiente (TBD) |
| MMLU-Pro | pendiente (TBD) | pendiente (TBD) |
| LiveCodeBench-v6 | 2,75 | 3,32 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 534,7 MB, Q8_0 811,8 MB y BF16 1.516,7 MB; a estos tamanos hay que sumar la memoria de la cache KV, que crece con la longitud de contexto configurada (la ventana nativa es de 262.144 tokens, pero el ejemplo de la model card usa `-c 8192`).
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano de pesos, cualquier GPU con al menos 2 GB de VRAM libre puede cargar la variante Q4_K_M.
- GPU de consumo: cabe en practicamente cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090, etc.) y tambien en CPU, dado que el fichero mas grande en BF16 es de 1,5 GB.
- Opciones de despliegue: llama.cpp (`llama-cli -hf pinoutlabs/slime-0.8B-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/pinoutlabs/slime-0.8B-GGUF:Q4_K_M`), y MLX en Apple Silicon mediante los repositorios MLX 4-bit y 8-bit. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Los unicos datos objetivos de referencia son los del propio modelo base Qwen/Qwen3.5-0.8B, del que slime-0.8B es una cuantizacion GGUF, por lo que no procede una comparativa de rendimiento independiente sin datos adicionales.

## Limitaciones y advertencias

- El propio autor advierte de que, al ser un modelo pequeno, puede producir respuestas incorrectas, codigo defectuoso o razonamiento repetitivo.
- Puede continuar generando hasta alcanzar el limite de tokens, segun la model card.
- Riesgo de alucinacion inherente a un modelo de 752 millones de parametros; se recomienda verificar salidas importantes y revisar el codigo generado antes de ejecutarlo.
- Los benchmarks del modo thinking estan incompletos: MMLU y MMLU-Pro figuran como pendientes (TBD), y las variantes IFEval instruction-level no tienen resultado en modo thinking.
- Los resultados publicados corresponden solo al GGUF BF16; el rendimiento de las variantes Q8_0 y Q4_K_M no se ha medido por separado.
- No se especifican los idiomas soportados, por lo que no puede garantizarse el rendimiento en castellano u otros idiomas distintos del ingles.
- No hay informacion sobre sesgos conocidos, soporte de tool calling ni capacidades de agente.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero conviene revisar el fichero LICENSE del repositorio.
- El modelo base es Qwen/Qwen3.5-0.8B; las condiciones de uso del modelo base deben verificarse en su propio repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/pinoutlabs/slime-0.8B-GGUF
- Repositorio BF16 safetensors: https://huggingface.co/pinoutlabs/slime-0.8B
- Repositorio MLX 4-bit: https://huggingface.co/pinoutlabs/slime-0.8B-MLX-4bit
- Repositorio MLX 8-bit: https://huggingface.co/pinoutlabs/slime-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
