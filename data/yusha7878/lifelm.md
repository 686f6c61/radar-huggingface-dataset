# Yusha7878/LifeLM

## Resumen

LifeLM es un modelo de lenguaje autorregresivo experimental de pequena escala desarrollado de forma independiente por Yusha Ali (usuario Yusha7878 en Hugging Face). Es un transformer decoder-only de 99.631.744 parametros implementado y entrenado desde cero en PyTorch, con un tokenizador BPE a nivel de byte propio de 16.384 tokens y una ventana de contexto nativa de 2.048 tokens. El repositorio distribuye 17 checkpoints historicos de la linea de desarrollo v0.2, tanto en Safetensors de precision original como en 68 variantes ONNX (FP32, FP16, INT8 e INT4) para inferencia en navegador y CPU con ONNX Runtime.

El proyecto nace como un ejercicio de aprendizaje de primera mano sobre modelado del lenguaje: tokenizacion, algebra lineal, atencion causal, entrenamiento, evaluacion controlada e interpretabilidad mecanica. El checkpoint principal de inferencia es FCL03 Final, etiquetado como `final`. El propio autor lo define como un artefacto de investigacion y educacion, no como un asistente de produccion ajustado a instrucciones, y advierte de que no debe confiarse en sus salidas para precision factual.

Su relevancia es fundamentalmente metodologica y docente: ofrece un modelo completo, reproducible y verificable (con hashes SHA-256 de identidad de tensores sobre los 17 checkpoints) para estudiar el ciclo de vida completo de un LLM pequeno, asi como un conjunto de checkpoints intermedios utiles para experimentos de interpretabilidad y comparacion entre etapas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autorregresivo; atencion multi-cabeza causal, RoPE, RMSNorm, SwiGLU |
| Parametros totales | 99.631.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (maximo nativo) |
| Tipos de cuantizacion | FP32, FP16, INT8, INT4 (variantes ONNX) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (precision original) y ONNX (grafo + datos externos) |
| Bloques transformer | 16 |
| Cabezas de atencion | 10 por bloque, 160 en total |
| Dimension oculta (embedding) | 640 |
| Dimension por cabeza | 64 |
| Dimension intermedia SwiGLU | 1.706 |
| Vocabulario | 16.384 |
| Tokenizador | BPE a nivel de byte (`tokenizer.json`, compartido por todos los checkpoints) |
| Token EOS | ID 0 (`<\|endoftext\|>`) |
| Cabeza de salida | No atada a embeddings y con sesgo (untied, biased) |
| Framework de entrenamiento | PyTorch |
| Objetivo de entrenamiento | Prediccion autorregresiva del siguiente token |
| Tamano del repositorio | 19,7 GB |

## Arquitectura y entrenamiento

LifeLM es un transformer decoder-only estandar con 16 bloques, dimension oculta de 640, 10 cabezas de atencion por bloque (dimension por cabeza de 64) y atencion causal multi-cabeza. Incorpora embeddings posicionales rotatorios (RoPE), normalizacion RMSNorm y una red feed-forward con activacion SwiGLU de dimension intermedia 1.706. La cabeza de salida no comparte pesos con los embeddings y tiene sesgo. El tokenizador es un BPE a nivel de byte entrenado desde cero con un vocabulario de 16.384 tokens, compartido por todos los checkpoints.

El desarrollo se organizo en fases verificables: la v0.1 incluyo modelos estadisticos a nivel de caracter (unigrama, bigrama y ordenes superiores) y una implementacion en NumPy de autoatencion causal; la v0.2 anadio modelos entrenables en PyTorch, BPE, autoatencion causal de una y varias cabezas, el transformer decoder-only, preentrenamiento, varios experimentos de post-entrenamiento (SFT), analisis de checkpoints, evaluacion controlada, experimentos de interpretabilidad mecanica, inferencia en CPU, exportacion a ONNX, almacenamiento de pesos en precision reducida e inferencia nativa en navegador. La documentacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO.

Los 17 checkpoints del repositorio corresponden a distintas etapas de entrenamiento y ramas experimentales de una misma arquitectura: preentrenamiento (`base`, `early_pretrain`, `colab_pretrain`, `pretrain_last`), SFT (`s512_first`, `s512_late`, `fcl02_sft64`), ramas de fundacion (`foundation_lora`, `signed_quantity`), experimentos FCL de distintas iteraciones (`fcl01_arm_a`, `fcl01_arm_b_cpt`, `fcl01_arm_b_final`, `fcl03_rolling_7750`, `fcl04_a240`, `fcl04_a400`) y los checkpoints de post-entrenamiento `final` y `s075`. El autor advierte explicitamente de que no estan ordenados por calidad y de que un checkpoint posterior no es necesariamente mejor. La autenticidad de todos los checkpoints se verifico mediante hashes SHA-256 de identidad de tensores contra un manifiesto cientifico original (17/17 aprobados), aunque esto no garantiza por si solo que todos los conjuntos de pesos sean distintos entre si.

## Capacidades

- Generacion de texto autorregresiva en ingles con una ventana nativa de 2.048 tokens.
- Capacidad base de razonamiento, codigo y matematicas limitada por su escala (~100 M parametros) y por la ausencia de instrucciones de ajuste alineado.
- Soporte de tool calling / function calling: no disponible de forma documentada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma documentada.
- Capacidades multilingues: unicamente ingles.
- Capacidades especiales: no se documentan modos de razonamiento, vision ni audio.
- Inferencia en CPU y en navegador gracias a las variantes ONNX (FP32, FP16, INT8, INT4) con ONNX Runtime.
- Checkpoints intermedios orientados a interpretabilidad mecanica y evaluacion controlada.

## Casos de uso

- Docencia y formacion en modelado del lenguaje: el repositorio permite seguir, paso a paso, desde el tokenizador BPE a nivel de byte hasta el entrenamiento del transformer, con checkpoints intermedios reproducibles y verificados por hash.
- Experimentos de interpretabilidad mecanica: los 17 checkpoints de etapas distintas permiten analizar como evolucionan representaciones internas, cabezas de atencion y patrones de activacion a lo largo del entrenamiento.
- Investigacion sobre eficiencia de inferencia: las 68 variantes ONNX (FP32, FP16, INT8, INT4) permiten medir el impacto de la cuantizacion en perplejidad y latencia sobre un modelo del mismo linaje con pesos identicos.
- Inferencia en navegador para demostraciones: el playground publico y los grafos ONNX con datos externos hacen viable ejecutar el modelo en cliente sin GPU, util para demos y pruebas de concepto.
- Evaluacion comparativa de tecnicas de post-entrenamiento: las ramas SFT, LoRA fundida y experimentos FCL permiten contrastar enfoques de ajuste sobre una base comun.
- Prototipado de pipelines de generacion de texto en CPU: con ~100 M de parametros y contexto de 2.048 tokens, sirve para validar integraciones de tokenizacion, decodificacion y servicios HTTP antes de escalar a modelos mayores.
- Investigacion reproducible en IA abierta: la combinacion de codigo fuente, informe de investigacion (DOI en Zenodo), manifiesto de integridad y licencia Apache 2.0 facilita auditar y replicar el entrenamiento completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 400 MB de pesos (99,6 M parametros); en FP16, unos 200 MB; en INT8, unos 100 MB; en INT4, unos 50 MB. El consumo real anadira la memoria del estado de la cache KV para 2.048 tokens y 16 bloques con 10 cabezas de dimension 64.
- GPU recomendadas: cualquier GPU con >= 1 GB de VRAM es suficiente; no requiere A100, H100 ni similares.
- Compatibilidad con GPU de consumo: si, cabe en practicamente cualquier GPU de consumo, desde GTX 1650 o RTX 3050 en adelante, y tambien en tarjetas integradas modernas con 1-2 GB de memoria compartida.
- Opciones de despliegue: ONNX Runtime (CPU y navegador) es la via documentada; al ser pesos Safetensors y ONNX con arquitectura transformer estandar, en principio son viables conversiones a llama.cpp, Ollama o vLLM, aunque no se documentan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Entrenado desde cero | Disponibilidad |
|---|---|---|---|---|---|---|
| LifeLM (v0.2, FCL03 Final) | 99,6 M | 2.048 | Ingles | Apache 2.0 | Si | Hugging Face (Safetensors + 68 ONNX) |
| GPT-2 pequeno (124 M) | 124 M | 1.024 | Ingles | MIT | Si | Hugging Face, muy extendido |
| GPT-2 nano (Karpathy) | 124 M | 1.024 | Ingles | MIT | Si (reimplementacion) | Hugging Face, repositorio publico |
| TinyStories (33 M / 1 M) | 1-33 M | 2.048 (aprox.) | Ingles | MIT | Si | Hugging Face |

La comparativa con TinyStories y GPT-2 nano es la mas directa por tamano y por tratarse de modelos entrenados desde cero con fines educativos. LifeLM se diferencia por incluir 17 checkpoints auditados por identidad de tensores, un conjunto amplio de variantes ONNX cuantizadas y documentacion de interpretabilidad mecanica, aunque su ventana de contexto es mayor que la de GPT-2 pequeno. No se dispone de comparativas cuantitativas de rendimiento entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor declara que LifeLM es un artefacto de investigacion y educacion, no un asistente de produccion ajustado a instrucciones, y que no debe confiarse en sus salidas para precision factual.
- Con ~100 M de parametros y entrenamiento limitado, cabe esperar alta propension a alucinaciones y errores factuales, aunque no se publican tasas concretas.
- Ventana de contexto reducida (2.048 tokens nativos), insuficiente para tareas de contexto largo.
- Soporte unicamente en ingles; no multilingue.
- Sin datos publicados sobre sesgos, composicion del dataset ni evaluaciones de seguridad; los sesgos del dataset de entrenamiento se trasladarian al modelo.
- No se documenta soporte de tool calling, agentes ni alineacion por RLHF/DPO.
- Los 17 checkpoints no estan ordenados por calidad; el autor advierte que un checkpoint posterior no implica mejor rendimiento, y `s075` tiene paso de entrenamiento y linaje sin resolver.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas y la advertencia del autor desaconsejan su uso en produccion sin evaluacion previa.
- No se publican benchmarks que permitan estimar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Yusha7878/LifeLM
- Codigo fuente y historial de aprendizaje: https://github.com/Yusha5757/LifeLM
- Informe de investigacion y suplemento (Zenodo): https://doi.org/10.5281/zenodo.25364437
- Playground en vivo: https://lifelm.vercel.app/playground
- Documentacion de entrenamiento: https://github.com/Yusha5757/LifeLM/blob/main/docs/training.md
