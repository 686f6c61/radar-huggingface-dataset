# RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsts-gguf

## Resumen

NexteraBERTv2-JaEn-extratiny-jsts-gguf es la versión cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsts, un encoder de la familia NexteraBERTv2 afinado para clasificación de secuencias en japonés e inglés. Lo publica RikkaBotan, investigador independiente japonés, y su propósito es ofrecer una variante compacta y ejecutable en CPU sin depender de PyTorch para tareas de clasificación de texto.

El paquete incluye seis ficheros GGUF (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que van de 126 MiB a 24,4 MiB, cada uno autocontenido con pesos, hiperparámetros, tokenizer y cabeza de clasificación. La relevancia actual reside en que demuestra que los encoders BERT-like pueden cuantizarse con los formatos de ggml y ejecutarse mediante un runtime C++ específico (NexteraBERTv2.cpp) con un kernel int8, manteniendo la precisión del modelo fp32 (Spearman 86,26 en fp32 frente a 85,96 en Q4_K_M).

Al tratarse de un modelo "extratiny", su tamaño es muy reducido y está pensado para inferencia en CPU con baja latencia, no para generación de texto ni para tareas generativas. El repo ocupa 0,3 GB y acumula 207 descargas desde su creación el 18 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer BERT-like (familia NexteraBERTv2), con cabeza de clasificación de secuencias |
| Parametros totales | No disponible (etiqueta "extratiny"; el fichero F32 pesa 126,0 MiB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor ggml; no compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsts, un encoder de la familia NexteraBERTv2 afinado para clasificación de secuencias. La versión GGUF es una cuantización del modelo base: los pesos bidimensionales de las capas lineales y la matriz de embeddings se cuantizan, mientras que las normas, kernels de convolución, sesgos y otros tensores pequeños permanecen en float32. Los tipos K requieren filas de un múltiplo de 256 pesos; las filas restantes usan el tipo uniforme más cercano, siguiendo la regla de llama.cpp.

El autor no detalla en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable es el runtime C++ propietario NexteraBERTv2.cpp, que ejecuta los ficheros GGUF en CPU con un kernel int8 y sin PyTorch, y que además cuantiza las activaciones de los tipos cuantizados a 8 bits. Según el autor, Q8_0 se mantiene a menos de 0,4 puntos de fp32 y Q4_K_M a menos de 1,3 puntos en las métricas evaluadas. El runtime ofrece un CLI (`nexterabertv2-cli`) y un binding de Python.

## Capacidades

- Clasificación de secuencias de texto (pipeline `text-classification`), con salida de logits para una o dos frases de entrada.
- Procesamiento bilingüe japonés-inglés.
- Ejecución en CPU sin PyTorch mediante el runtime C++ NexteraBERTv2.cpp, con kernel int8 para los tipos cuantizados.
- Inferencia con baja huella de memoria (desde 24,4 MiB en Q4_K_M).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder de clasificación, no un modelo generativo.
- No tiene modo "thinking", visión ni audio.
- Carga alternativa en PyTorch mediante `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp (descuantiza los pesos; no acelera la inferencia).

## Casos de uso

- Clasificación de reseñas o comentarios en japonés e inglés: el modelo devuelve logits por secuencia que pueden mapearse a etiquetas de sentimiento o categoría, con un coste de memoria inferior a 40 MiB en Q8_0 para despliegues en servidores sin GPU.
- Filtrado de contenido en pipelines de datos: al ejecutarse en CPU con baja latencia, puede clasificar lotes de documentos en ingesta antes de pasarlos a modelos mayores.
- Detección de idioma o de pares de frases relacionadas: la API `logits("first sentence", "second sentence")` permite clasificación de pares (p. ej. similitud o entailment) en el runtime C++.
- Servicio de clasificación en entornos edge o embebidos: el fichero Q4_K_M de 24,4 MiB cabe en dispositivos con poca RAM y no requiere dependencias de PyTorch.
- Enrutamiento de consultas en sistemas de atención al cliente: clasificar una consulta entrante en categorías para derivarla al flujo adecuado, con latencia de milisegundos en CPU (según el autor, 2,3x a 5,0x más rápido que PyTorch fp32 en Q4_K_M en un Core Ultra 7 265K con 18 hilos).
- Moderación previa en foros o chats bilingües japonés-inglés: clasificación rápida por secuencia sin GPU, integrable en un servicio HTTP ligero.
- Investigación en cuantización de encoders: el paquete permite comparar precisión y velocidad entre F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M con el mismo modelo y los mismos datos de validación.

## Benchmarks y rendimiento

El autor publica una evaluación de precisión frente al modelo fp32 (500 ejemplos de validación, posiciones enmascaradas para el encoder; puntuaciones multiplicadas por 100 salvo la coseno):

| Tipo de fichero | Spearman | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | 86,26 | - |
| F32 | 86,26 | 1,0000 |
| F16 | 86,26 | 1,0000 |
| Q8_0 | 86,23 | 1,0000 |
| Q6_K | 86,25 | 0,9999 |
| Q5_K_M | 86,35 | 0,9996 |
| Q4_K_M | 85,96 | 0,9982 |

En velocidad, el autor indica que Q4_K_M en el runtime C++ es entre 2,3x y 5,0x más rápido que el modelo PyTorch fp32 para una secuencia (2,0x a 3,5x para un lote de 8), medido en un Core Ultra 7 265K con 18 hilos sobre los encoders extratiny, small y base en inglés. Todos los tipos cuantizados corren a la misma velocidad porque comparten el kernel int8; el tipo solo afecta a tamaño y precisión.

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el modelo está diseñado para ejecutarse en CPU).
- Tamaño en disco/RAM según cuantización: 126,0 MiB (F32), 66,2 MiB (F16), 38,2 MiB (Q8_0), 31,4 MiB (Q6_K), 27,8 MiB (Q5_K_M), 24,4 MiB (Q4_K_M).
- GPU recomendadas: no aplica; el runtime C++ está orientado a CPU.
- Cabe en cualquier equipo doméstico, incluidos dispositivos con poca RAM y sin GPU.
- Opciones de despliegue: NexteraBERTv2.cpp (`nexterabertv2-cli` o binding de Python `nexterabertv2_cpp`), y carga en PyTorch con `python/nexterabert_v2_gguf.py` del mismo repositorio. No es compatible con vLLM, llama.cpp, Ollama ni TGI, porque llama.cpp no reconoce esta arquitectura y los ficheros no cargan en `llama-server` ni `llama-embedding`.
- Latencia y throughput: según el autor, Q4_K_M es 2,3x a 5,0x más rápido que PyTorch fp32 para una secuencia y 2,0x a 3,5x para un lote de 8, medido en un Core Ultra 7 265K (18 hilos); no se dan valores absolutos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-jsts-gguf | No disponible (extratiny; F32 126 MiB) | No disponible | GGUF (runtime C++ propio) | cc-by-sa-4.0 | Hugging Face, 207 descargas |
| RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsts (original) | No disponible | No disponible | Safetensors/PyTorch (no especificado) | cc-by-sa-4.0 | Hugging Face |
| Otros encoders BERT-like bilingües ja-en cuantizados | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de alternativas concretas con datos comparables de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Es un modelo de clasificación de secuencias, no generativo: no produce texto, no admite instrucciones y no soporta tool calling ni agentes.
- Los ficheros GGUF no cargan en llama.cpp, `llama-server` ni `llama-embedding`; requieren el runtime C++ NexteraBERTv2.cpp o el loader específico de PyTorch. Desplegarlo en infraestructura basada en llama.cpp exige adaptar el código.
- La licencia cc-by-sa-4.0 obliga a atribución y a compartir derivados bajo la misma licencia; conviene revisar las implicaciones para uso comercial cerrado.
- El tamaño extremadamente reducido ("extratiny") implica una capacidad de representación limitada; no se han publicado evaluaciones exhaustivas por tarea en la información disponible.
- La model card no documenta el dataset de entrenamiento, la composición ni posibles sesgos; el riesgo de sesgo y de errores sistemáticos en japonés e inglés no está cuantificado.
- Solo cubre japonés e inglés; el rendimiento en otros idiomas no está garantizado.
- La cuantización en Q4_K_M añade una degradación medible (Spearman 85,96 frente a 86,26 en fp32), y el runtime C++ cuantiza las activaciones a 8 bits, lo que introduce una diferencia adicional frente al modelo original.
- Al tratarse de un proyecto de un investigador independiente con 207 descargas y 0 likes, el mantenimiento, la comunidad y el soporte a largo plazo son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsts-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jsts
- Repositorio del runtime: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Gráfico de velocidad: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
