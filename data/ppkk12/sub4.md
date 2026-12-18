# ppkk12/sub4

## Resumen

Sub4 pack es una conversión del modelo Qwen/Qwen4-35B-A3B a un formato propietario llamado `.sub4` (versión 3), desarrollado por el usuario ppkk12. El objetivo es ejecutar un modelo MoE de 35.000 millones de parámetros totales en un PC Windows con solo 8 GB de RAM y GPU integrada, leyendo los pesos desde un SSD NVMe a medida que se necesitan y manteniendo en memoria únicamente los expertos activos.

El modelo base es un transformer MoE de Qwen con atención lineal GDN (Gated DeltaNet), hyper-connections y proyecciones PLE (Per-Layer Embeddings). La cuantización es mixta y selectiva: los 10.240 expertos se reparten en tres niveles de precisión (4, 3 y ~2,2 bits) según su importancia medida en 1.000 prompts de calibración, mientras que atención, shared expert y proyecciones PLE se mantienen en 8 bits.

Este pack es relevante porque demuestra que un MoE de 35B puede ejecutarse en hardware muy limitado (i5-1235U + Iris Xe) a ~4,8 tok/s, algo inviable con GGUF tradicional en esas condiciones. Sin embargo, solo funciona con el motor Sub4 del mismo autor, no es compatible con llama.cpp, vLLM ni Ollama, y no incluye el vision tower (es text-only).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal GDN, hyper-connections y PLE (basado en Qwen4-35B-A3B) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | A3B (3B activos, según nombre del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: expertos en Q4_0 (top 10%), Q3_0 (30% medio), IQ2_P ~2,2 bits (60% inferior); Q8_0 para atención, shared expert, PLE y hyper-connections; Q4_0 para GDN, embeddings, LM head y tabla PLE |
| Idiomas soportados | Inglés (en), japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.sub4` v3 (exclusivo del motor Sub4; no es GGUF ni safetensors) |
| Tamano del repo | 25,9 GB (`model.sub4` 24,13 GiB + `tokenizer.json` 13 MB) |
| Checksums | CRC32 por chunk en `model.sub4` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos por token. Incluye atención lineal GDN (Gated DeltaNet), hyper-connections y proyecciones PLE (Per-Layer Embeddings). El pack Sub4 no modifica la arquitectura: es una cuantización post-entrenamiento del modelo BF16 original.

La cuantización se realizó midiendo la importancia de cada uno de los 10.240 expertos sobre 1.000 prompts de calibración (código, inglés y japonés) ejecutados sobre el modelo BF16. Los expertos se ordenaron por importancia y se asignaron tres niveles: top 10% en 4 bits (Q4_0), 30% intermedio en 3 bits (Q3_0) y 60% inferior en ~2,2 bits (IQ2_P). Todos los expertos se almacenan en una base rotada por Walsh-Hadamard. Las capas críticas (atención, shared expert, PLE, hyper-connections) se mantienen en 8 bits (Q8_0), y GDN, embeddings, LM head y tabla PLE en 4 bits (Q4_0) con búsqueda de escala. El vision tower se ha eliminado: el modelo es solo texto.

No se dispone de información sobre datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto en inglés y japonés.
- Razonamiento y generación de código (el modelo base es un MoE de propósito general; la calibración incluyó prompts de código).
- Ejecución en hardware muy limitado: 8 GB de RAM y GPU integrada en Windows.
- Carga bajo demanda de expertos desde SSD NVMe (expert cache configurable, p. ej. 900 MiB).
- Modo chat y modo servidor HTTP (`serve --port 8080`).
- Verificación de integridad de pesos mediante CRC32 por chunk.
- No incluye visión (text-only).
- No se dispone de información sobre tool calling, function calling, agentes o modo thinking en la documentación proporcionada.

## Casos de uso

- Ejecución local en portátiles modestos: el pack está diseñado para correr en un i5-1235U con Iris Xe y 8 GB de RAM, ocupando 3,1 GiB en total (1,7 GiB en GPU compartida), lo que permite usar un MoE de 35B en equipos donde GGUF no cabría en memoria.
- Prototipado de aplicaciones en japonés e inglés: el modelo soporta ambos idiomas y la calibración incluyó prompts en japonés, por lo que es adecuado para pruebas de generación bilingüe en local.
- Servidor HTTP local para herramientas internas: el modo `serve` expone un endpoint en el puerto 8080, útil para integrar el modelo en scripts o aplicaciones de escritorio sin depender de la nube.
- Generación de código asistida en entornos sin GPU dedicada: el modelo base es un MoE de propósito general y la calibración incluyó código; a ~4,8 tok/s es viable para autocompletado o generación de fragmentos cortos.
- Evaluación de cuantizaciones extremas: investigadores pueden comparar el impacto de la cuantización mixta (Q4_0/Q3_0/IQ2_P) frente al BF16 usando las métricas publicadas (perplejidad +5,3%, KL 0,170, top-1 coincidente 84,4%).
- Despliegue en entornos con restricciones de memoria: al leer los pesos desde SSD y mantener solo los expertos activos, el pack permite servir el modelo en máquinas con 8 GB de RAM donde un GGUF Q4 de 35B (~20 GB) no cabría.
- Uso educativo: el formato `.sub4` con checksums CRC32 y carga selectiva de expertos sirve como ejemplo didáctico de inferencia out-of-core para MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica métricas de fidelidad de la cuantización frente al modelo BF16:

| Metrica | Valor |
|---|---|
| Perplejidad frente a BF16 | +5,3% |
| Divergencia KL | 0,170 |
| Top-1 token coincidente | 84,4% (12 textos held-out, 4.788 tokens) |
| Memoria total usada | 3,1 GiB (1,7 GiB en GPU compartida) |
| Velocidad | 4,8 tok/s con expert cache de 900 MiB; ~3 tok/s con poca RAM libre |
| Hardware de medida | Core i5-1235U, Intel Iris Xe, 8 GB RAM, SSD NVMe |

## Requisitos de hardware

- RAM: 8 GB es el mínimo documentado; el modelo usa 3,1 GiB en total (1,7 GiB en GPU integrada compartida con RAM del sistema).
- Almacenamiento: SSD NVMe obligatorio (los pesos se leen bajo demanda); el autor advierte de no usar carpetas comprimidas con NTFS.
- GPU: GPU integrada Intel Iris Xe probada; el autor indica que las GPU discretas no se han probado.
- Tamaño de pesos: 24,13 GiB en disco (`model.sub4`), más `tokenizer.json` (13 MB).
- Expert cache: configurable (900 MiB en la medición); con poca RAM libre la velocidad baja a ~3 tok/s.
- Velocidad: 4,8 tok/s en el hardware de referencia.
- Despliegue: exclusivamente con el motor Sub4 (`sub4.exe chat` o `sub4.exe serve`). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Compilación: requiere construir `sub4.exe` siguiendo el README del repositorio de Sub4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ppkk12/sub4 | 35B totales / 3B activos | No disponible | `.sub4` (solo Sub4) | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | No disponible | safetensors | Apache-2.0 | Hugging Face (modelo base) |
| GGUF Q4 de 35B (referencia genérica) | 35B totales / 3B activos | No disponible | GGUF (llama.cpp, Ollama) | Apache-2.0 | Amplia compatibilidad |

La ventaja principal del pack Sub4 frente al BF16 es el tamaño (24,13 GiB frente a ~70 GB en BF16) y la capacidad de ejecutarse con 8 GB de RAM. Frente a un GGUF Q4 típico (~20 GB), el pack Sub4 es ligeramente más grande en disco pero está pensado para carga out-of-core desde SSD, lo que permite ejecutarlo en máquinas con menos RAM. La desventaja es la falta de compatibilidad con el ecosistema estándar (llama.cpp, vLLM, Ollama) y la ausencia de benchmarks estándar publicados.

## Limitaciones y advertencias

- Solo funciona con el motor Sub4; no es un GGUF ni safetensors y no se puede cargar en llama.cpp, vLLM, Ollama ni TGI.
- La cuantización introduce errores: el autor menciona palabras extrañas en texto japonés y hechos incorrectos.
- Fidelidad limitada frente a BF16: perplejidad +5,3%, KL 0,170 y solo 84,4% de top-1 coincidente en la evaluación publicada (12 textos, 4.788 tokens).
- No incluye visión: el vision tower se ha eliminado, el modelo es text-only.
- Idiomas limitados a inglés y japonés.
- Las GPU discretas no se han probado; el rendimiento solo está verificado en Intel Iris Xe.
- Requiere SSD NVMe y no debe ubicarse en carpetas comprimidas con NTFS.
- Con poca RAM libre la velocidad cae de 4,8 a ~3 tok/s.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (18 de diciembre de 2026): no hay evidencia de uso comunitario ni validación independiente.
- Licencia Apache-2.0 heredada del modelo base; el uso comercial está permitido, pero conviene revisar la model card de Qwen/Qwen4-35B-A3B por si añade restricciones.
- No se dispone de información sobre longitud de contexto, tool calling ni capacidades de agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ppkk12/sub4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor Sub4: https://github.com/ppkk12/sub4
- Instrucciones de compilación: https://github.com/ppkk12/sub4#ビルド
