# Xylolabs/Qwen2.5-3B-Instruct-DEEPX

## Resumen

Qwen2.5-3B-Instruct-DEEPX es una conversión del modelo Qwen2.5-3B-Instruct de Alibaba Cloud a grafos DXNN de 8 bits para la NPU DEEPX DX-M1, publicada por Xylolabs. El paquete contiene 56 grafos (una capa QKV inicial, 36 bloques transformer fusionados y 19 shards de LM-head) que permanecen residentes en 2,90 GiB de DRAM de la NPU sin intercambios de banco, lo que permite ejecutar el modelo completo en aceleradores de borde en lugar de GPU.

El modelo base es un transformer causal de 3,09B parámetros (2,77B sin embeddings) con 36 capas, atención con GQA (16 cabezas Q y 2 KV), RoPE, SwiGLU, RMSNorm y embeddings atados. La versión Instruct está afinada para seguir instrucciones y se distribuye bajo licencia Qwen Research, orientada a investigación.

Su relevancia radica en que demuestra inferencia de un LLM de 3B parámetros en una NPU de borde con 2,90 GiB de huella, alcanzando 11,04-11,27 tok/s en decodificación con calidad casi idéntica al FP32 (coseno 0,9896, top-1 8/8 en 8 prompts). Está pensado para desarrolladores que despliegan LLMs en hardware DEEPX con el runtime dx-open-runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, attention QKV bias y embeddings atados (Qwen2.5) |
| Parametros totales | 3,09B (2,77B sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base); 128K mencionado en la familia Qwen2.5; generación hasta 8.192 tokens |
| Tipos de cuantizacion | Grafos DXNN de 8 bits (cuantización de 8 bits para NPU DX-M1) |
| Idiomas soportados | Más de 29 idiomas según el modelo base (chino, inglés, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, vietnamita, tailandés, árabe y otros) |
| Licencia | Qwen Research License (licencia "other" en Hugging Face) |
| Formato de pesos | Grafos DXNN (dxrt) para NPU DX-M1; tokenizer en pack/tokenizer.json |
| Capas | 36 |
| Cabezas de atencion | 16 Q / 2 KV (GQA) |
| Huella en NPU | 2,90 GiB (56 grafos, carga de 1,92-2,19 s) |
| Tamano del repo | 3,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-3B-Instruct es un transformer causal con 36 capas, atención con Grouped Query Attention (16 cabezas de consulta y 2 de clave/valor), RoPE para codificación posicional, activación SwiGLU, normalización RMSNorm, sesgo en las proyecciones QKV y embeddings de palabra atados. El entrenamiento del modelo base incluyó fases de preentrenamiento y postentrenamiento (instrucción), con mejoras en conocimiento, código, matemáticas, seguimiento de instrucciones, generación de textos largos, comprensión de datos estructurados y generación de JSON, según la documentación de Qwen2.5.

La conversión de Xylolabs transforma el modelo en 56 grafos DXNN de 8 bits: una capa `l00_qkv`, 36 bloques transformer fusionados y 19 shards de LM-head. Todos los grafos permanecen residentes en 2,90 GiB de DRAM de la NPU DX-M1 sin intercambios de banco. La inferencia se ejecuta con `dx_open_llm` del runtime dx-open-runtime (commit d4af7ab3 o posterior) sobre Linux con el driver dxm1-open, y admite modos `--fast`, `--spin-us`, `--async-reap` y KV en int8. La precisión se mide contra PyTorch FP32: KL de 0,0667, coseno de 0,9896 y top-1 de 8/8 en 8 prompts, con 27/33 aciertos en una prueba de respuestas en inglés y coreano (idéntico al FP32).

## Capacidades

- Generación de texto e instrucciones en más de 29 idiomas, incluidos español, inglés, chino, francés, alemán, japonés y coreano.
- Razonamiento, matemáticas y generación de código, con mejoras específicas de la familia Qwen2.5 en estos dominios.
- Seguimiento de instrucciones y generación de textos largos (más de 8K tokens) y salidas estructuradas, especialmente JSON.
- Comprensión de datos estructurados como tablas.
- Mayor resiliencia ante diversidad de system prompts, útil para chatbots y role-play.
- Capacidad multilingüe verificada en la prueba de respuestas en inglés y coreano (27/33).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente conversacional en dispositivos de borde: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto en una NPU DX-M1 de bajo consumo, sin necesidad de GPU ni conexión a la nube.
- Generación de código en entornos embebidos: la mejora en código de Qwen2.5 permite autocompletar y explicar fragmentos en herramientas de desarrollo locales con 11 tok/s de decodificación.
- Extracción de datos estructurados en el borde: la capacidad de generar JSON y comprender tablas lo hace adecuado para convertir documentos o formularios en registros estructurados en dispositivos con NPU.
- Atención al cliente automatizada en kioscos o terminales: el soporte multilingüe (más de 29 idiomas) y la tolerancia a system prompts permiten desplegar chatbots locales con latencia de ~89-91 ms por token.
- Traducción y resumen local: con contexto de 32K tokens puede resumir documentos largos y traducir entre los idiomas soportados en hardware de borde.
- Prototipado de investigación en NPU: el paquete permite evaluar LLMs de 3B en silicio DEEPX con métricas de fidelidad frente a FP32 (KL, coseno, top-1) para estudios de cuantización.
- Educación y tutores offline: respuestas a preguntas en matemáticas y ciencias en dispositivos sin conectividad, aprovechando el entrenamiento específico en matemáticas.

## Benchmarks y rendimiento

Mediciones del autor en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X y `dxm1-open` (dx_open_llm de dx-open-runtime d4af7ab3), prompt WikiText-2 de 128 tokens y 128 tokens greedy (mediana de 3 ejecuciones en placa fría a 60-69 °C). La precisión se mide contra PyTorch FP32.

| Metrica | Valor |
|---|---:|
| Decodificacion (`--fast --spin-us 2000`, KV FP32) | 11,04 tok/s (90,6 ms/tok) |
| Decodificacion (`--async-reap`, bit-exact vs KV FP32) | 11,20 tok/s (89,3 ms/tok) |
| Decodificacion (`--kv-dtype int8`) | 11,27 tok/s (88,7 ms/tok) |
| Huella en NPU | 2,90 GiB (56 grafos, carga 1,92-2,19 s) |
| KL / coseno / top-1 en silicio (8 prompts) | 0,0667 / 0,9896 / 8/8 |
| Prueba de respuestas (33 items, EN/KO) | 27/33 (FP32: 27/33, sin perdidas) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU obligatoria: DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4). El paquete está compilado específicamente para DXNN y no se indica ejecución en GPU.
- Huella en NPU: 2,90 GiB de DRAM de la NPU para los 56 grafos residentes.
- Host: Linux con el driver dxm1-open y dx-open-runtime (commit d4af7ab3 o posterior); el benchmark usó un Ryzen 5 9600X.
- Cabe en GPU consumer: no aplica; no se documenta soporte para RTX 4090, A100, H100 ni otras GPU.
- Opciones de despliegue: `dx_open_llm` del runtime dx-open-runtime (Rust, compilación con cargo). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11,04-11,27 tok/s en decodificación (88,7-90,6 ms/tok); carga de grafos de 1,92-2,19 s.
- Tamaño del repo: 3,7 GB; requiere descarga completa del paquete (pack y graphs).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Qwen2.5-3B-Instruct-DEEPX | 3,09B | 32.768 (base) | NPU DEEPX DX-M1 | 11,04-11,27 tok/s en DX-M1 | Qwen Research |
| Qwen2.5-3B-Instruct (original) | 3,09B | 32.768 | GPU/CPU (transformers) | no disponible en esta ficha | Qwen Research |
| Qwen2.5-1.5B-Instruct | 1,5B (aprox.) | 32.768 | GPU/CPU | no disponible | Qwen Research |
| Qwen2.5-7B-Instruct | 7B (aprox.) | 32.768 | GPU/CPU | no disponible | Qwen Research |

La comparativa se limita a variantes de la familia Qwen2.5 porque no hay datos de modelos de 3B en NPU DEEPX comparables en la información disponible. La diferencia clave de la versión DEEPX es el despliegue en NPU de borde con 8 bits y 2,90 GiB de huella, frente al modelo original orientado a GPU.

## Limitaciones y advertencias

- Licencia Qwen Research: restringe el uso comercial; debe revisarse el archivo LICENSE y NOTICE antes de cualquier despliegue en producción.
- Cuantización de 8 bits: aunque la fidelidad medida es alta (coseno 0,9896, top-1 8/8), existe una pequeña degradación frente a FP32 (KL 0,0667) que puede afectar a tareas sensibles.
- Dependencia de hardware específico: solo funciona en NPU DEEPX DX-M1 con el runtime y driver propietarios/open de Xylolabs; no hay portabilidad documentada a GPU o CPU.
- Contexto efectivo limitado en la práctica: aunque el modelo base soporta 32.768 tokens, el ejemplo de uso emplea `--ctx 512`, y no se documenta el rendimiento con contextos largos en la NPU.
- Riesgo de alucinación inherente a modelos de 3B parámetros, especialmente en conocimiento factual y matemáticas complejas.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; el modelo base puede reflejar sesgos de sus datos de entrenamiento.
- Idiomas: aunque se declaran más de 29 idiomas, la prueba de calidad en silicio solo cubre inglés y coreano (27/33); el rendimiento en español no está verificado.
- Proyecto comunitario independiente: no está afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Sin soporte documentado de tool calling, agentes, visión ni audio; no debe asumirse su disponibilidad en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
- Paper referenciado (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
