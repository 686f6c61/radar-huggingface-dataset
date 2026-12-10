# TokenAI-zer/Qwen4-35B-A3B-Uncensored-MLX-oQ8-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ8-mtp es una cuantizacion no oficial en formato MLX del modelo Qwen4-35B-A3B Uncensored de AtomicChat, preparada por TokenAI-zer para su ejecucion en Apple Silicon. Se trata de un modelo MoE multimodal (image-text-to-text) que combina un encoder de vision con un language model de 35.038B parametros logicos y una tabla de embeddings n-gram de 20.480B parametros, alcanzando 56.823B parametros totales en el checkpoint cuantizado.

El modelo parte de los pesos BF16 fusionados de AtomicChat y aplica cuantizacion oMLX oQ8 (Affine 8-bit, grupo 64 por defecto), logrando 8.736 bits por peso efectivos en el conjunto del checkpoint. Mantiene el encoder de vision y la cabeza MTP (Multi-Token Prediction) del modelo original, lo que habilita decodificacion especulativa Lightning MTP en oMLX.

Su relevancia radica en ofrecer una variante de alta fidelidad (oQ8) ejecutable en hardware Apple con 128 GB de memoria unificada, con contexto declarado de 1.048.576 tokens en configuracion, soporte de vision y decodificacion especulativa. La licencia es Apache 2.0 y los idiomas soportados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE con Gated DeltaNet y Qwen Sparse Attention, proporcion 3:1) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (top-8 de 256 expertos enrutados mas un experto compartido; no se especifica el total activo) |
| Longitud de contexto | 1.048.576 tokens en configuracion; el contexto usable depende de la memoria disponible |
| Tipos de cuantizacion | oMLX oQ8 (Affine 8-bit, grupo 64 por defecto; grupo 32 para la tabla n-gram; grupo 128 en algunos tensores); encoder de vision en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (13 archivos, 57,79 GiB / 62,05 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con 40 capas que alternan Gated DeltaNet y Qwen Sparse Attention en proporcion 3:1, hidden size de 2048, 256 expertos enrutados con top-8 mas un experto compartido, y embeddings n-gram en la capa 2. Incluye una cabeza MTP de 1 capa (0,859B parametros logicos, Affine 8-bit grupo 64) que permite decodificacion especulativa Lightning MTP en oMLX. El encoder de vision (0,447B parametros, BF16) se conserva integro desde el modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card solo documenta el proceso de cuantizacion: los pesos se construyen a partir de la revision `95e7771c7eddf10c46201b6f425bf03d353b175c` de los pesos BF16 fusionados de AtomicChat. La cuantizacion es lossy y la tabla de embeddings n-gram tiene su propia configuracion de cuantizacion (grupo 32, 9.00 bits/peso).

## Capacidades

- Generacion de texto y razonamiento, con soporte de modo de razonamiento configurable mediante `reasoning_effort` (valores observados: low).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al encoder de vision conservado.
- Generacion de codigo: la prueba de velocidad del autor usa como prompt la escritura de una funcion Python con type hints, docstring y tests de pytest.
- Decodificacion especulativa mediante la cabeza MTP (Lightning MTP en oMLX), con tasas de aceptacion de borradores entre el 69,9% y el 80,4% en las pruebas publicadas.
- Capacidades multilingues limitadas a ingles y chino.
- Variante "uncensored": el modelo base de AtomicChat esta disenado sin los filtros de rechazo habituales, lo que afecta al comportamiento en temas sensibles.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistencia de codigo en local sobre Apple Silicon: el modelo puede generar funciones completas con type hints, docstrings y pruebas unitarias, como demuestra el prompt de la prueba de velocidad; encaja en flujos de desarrollo que requieren privacidad y no quieren enviar codigo a la nube.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer y razonar sobre contenido de capturas, diagramas o paginas escaneadas, combinando el encoder de vision con el contexto largo declarado.
- Procesamiento de contextos extensos: con 1.048.576 tokens declarados en configuracion, es adecuado para resumir o consultar repositorios, libros o expedientes largos, siempre que la memoria unificada del equipo lo permita.
- Prototipado de investigación sin restricciones de contenido: la variante uncensored facilita experimentos sobre sesgos, seguridad y alineacion, asi como tareas creativas o de analisis que los modelos alineados rechazan.
- Despliegue en estaciones de trabajo Mac: con 128 GB de memoria unificada y oMLX 0.8.6rc1 o superior, permite servir el modelo localmente sin GPU dedicada, util para equipos que trabajan con datos confidenciales.
- Evaluacion comparativa de cuantizaciones: las variantes oQ4, oQ6 y oQ8 del mismo autor permiten medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.
- Generacion de codigo con decodificacion acelerada: la cabeza MTP con tasas de aceptacion cercanas al 80% reduce el coste por token en tareas de generacion larga, como la escritura de tests o la refactorizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica una prueba de velocidad de decodificacion en un MacBook Pro con Apple M5 Max (18 nucleos de CPU, 40 de GPU, 128 GB de memoria unificada, macOS 27.2.1) y oMLX 0.8.6rc1, con `reasoning_effort=low`, `max_tokens=4096` y Lightning MTP activado:

| Variante | Tokens generados (3 ejecuciones) | Tokens de razonamiento | Velocidad de decodificacion | Borradores MTP aceptados |
|---|---|---|---|---|
| oQ4-mtp | 1.503 / 962 / 826 | 462 / 0 / 18 | 126,9 / 106,2 / 154,3 tok/s | 72,8% / 79,9% / 78,1% |
| oQ6-mtp | 885 / 987 / 1.139 | 6 / 16 / 176 | 94,2 / 84,5 / 97,5 tok/s | 77,0% / 79,3% / 80,4% |
| oQ8-mtp | 913 / 1.080 / 751 | 3 / 8 / 6 | 95,6 / 84,2 / 126,9 tok/s | 69,9% / 79,6% / 77,8% |

Media de decodificacion: 129,1 tok/s (oQ4), 92,1 tok/s (oQ6) y 102,2 tok/s (oQ8). El propio autor advierte que son pruebas cortas de una sola peticion y que un benchmark completo deberia evaluar tambien precision y contexto largo.

## Requisitos de hardware

- VRAM/memoria unificada: el directorio completo del modelo ocupa 57,82 GiB (62,08 GB); se necesita un equipo con al menos 64 GB de memoria unificada para cargarlo con holgura, y 128 GB para contexto largo o tabla n-gram residente.
- GPU recomendadas: Apple Silicon de gama alta; la prueba oficial usa un M5 Max con 40 nucleos de GPU y 128 GB. No se documenta soporte para GPU NVIDIA o AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: solo en equipos Apple con memoria unificada suficiente; no es ejecutable en GPUs discretas de consumo mediante este formato.
- Opciones de despliegue: oMLX 0.8.6rc1 o superior, con Trust Remote Code activado (el tokenizer y el chat rendering usan codigo Python incluido en el repositorio: `tokenization_qwen4.py`, `encoding_qwen4.py`, y dependen de `tiktoken`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 102,2 tok/s de media en decodificacion para oQ8 en el hardware de la prueba, con tasas de aceptacion MTP del 69,9% al 79,6%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-oQ8-mtp | 56,823B totales | 1.048.576 | MLX safetensors, 8,736 bits/peso | Apache 2.0 | Vision y MTP incluidos; 57,82 GiB |
| Qwen4-35B-A3B-Uncensored-MLX-oQ6-mtp | 56,823B totales | 1.048.576 | MLX safetensors, 6,859 bits/peso | Apache 2.0 | Vision y MTP incluidos; 45,40 GiB; 92,1 tok/s |
| Qwen4-35B-A3B-Uncensored-MLX-oQ4-mtp | 56,823B totales | 1.048.576 | MLX safetensors, 4,958 bits/peso | Apache 2.0 | Vision y MTP incluidos; 32,82 GiB; 129,1 tok/s |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (BF16) | 56,823B totales | 1.048.576 | GGUF BF16 | Apache 2.0 | Modelo base sin cuantizar; mayor huella de memoria |

No se dispone de datos de benchmarks que permitan comparar la calidad frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion es lossy: oQ8 conserva 8,736 bits por peso, pero puede degradar ligeramente la calidad respecto al BF16 original.
- La variante "uncensored" elimina los filtros de rechazo del modelo alineado, lo que aumenta el riesgo de generar contenido danino, ofensivo o inexacto; no es recomendable para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad publicados.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- El contexto declarado de 1.048.576 tokens depende de la memoria disponible y no se ha validado con pruebas de contexto largo.
- Requiere Trust Remote Code activado, lo que implica ejecutar codigo Python del repositorio; conviene auditar `tokenization_qwen4.py` y `encoding_qwen4.py` antes de usarlo en produccion.
- Dependencia de oMLX 0.8.6rc1 o superior y de hardware Apple Silicon; no hay soporte documentado para otras plataformas.
- El autor es independiente de AtomicChat, Qwen y Alibaba Cloud; no es una cuantizacion oficial.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en el repositorio de AtomicChat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-MLX-oQ8-mtp
- Variante oQ4: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-MLX-oQ4-mtp
- Variante oQ6: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-Uncensored-MLX-oQ6-mtp
- Modelo base (GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Pesos BF16 del modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/95e7771c7eddf10c46201b6f425bf03d353b175c/bf16
- Licencia del modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/95e7771c7eddf10c46201b6f425bf03d353b175c/bf16/LICENSE
