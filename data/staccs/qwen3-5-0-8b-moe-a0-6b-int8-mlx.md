# staccs/Qwen3.5-0.8B-MoE-A0.6B-int8-mlx

## Resumen

Qwen3.5-0.8B-MoE-A0.6B-int8-mlx es una cuantización en 8 bits (afín, grupo 64) del modelo bayliner1980/Qwen3.5-0.8B-MoE-A0.6B, publicada por el usuario staccs. Se trata de una variante de tipo Mixture-of-Experts (MoE) de la familia Qwen3.5, con 0,8B parámetros totales y aproximadamente 0,6B activos por token, orientada a generación de texto en inglés y ejecutable mediante la librería MLX en Apple Silicon.

El modelo base emplea una arquitectura híbrida de 24 capas: 18 capas Gated DeltaNet y 6 capas de atención completa, con 28 expertos y top-14 por token, y un vocabulario de 248.320 entradas con LM-head atado. La cuantización reduce el tamaño de 1,41 GB (BF16) a 826 MB en disco (769 MiB en `model.safetensors`), manteniendo en BF16 los routers, gates, normas, convoluciones y proyecciones `in_proj_a/b`.

Su relevancia radica en que ofrece un punto de compromiso calidad/velocidad para inferencia local en Mac: según las mediciones del autor, la versión int8 alcanza 222,6 tok/s a 2048 tokens de contexto frente a 149,9 tok/s de BF16, con una coincidencia top-1 del 100% en 20 prompts de siguiente token y una divergencia KL media de 0,0114 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida transformer MoE: 18 capas Gated DeltaNet + 6 capas de atención completa, 28 expertos con top-14 |
| Parámetros totales | 0,8B (según nombre del modelo; recuento sin verificar) |
| Parámetros activos | 0,6B (según nombre del modelo; MoE) |
| Longitud de contexto | No disponible de forma explícita; el autor reporta mediciones hasta 64K con caché KV int8 |
| Tipos de cuantización | Int8 afín, group size 64 (MLX); existe también una variante int4 del mismo autor |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 769 MiB en `model.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido de 24 capas que combina 18 capas Gated DeltaNet (atención lineal con estado recurrente) y 6 capas de atención completa, con 28 expertos y enrutamiento top-14, vocabulario de 248.320 tokens y LM-head atado a los embeddings. Esta combinación busca reducir el coste de atención en contextos largos manteniendo capacidad expresiva mediante el componente MoE.

La cuantización se realizó con `tools/quantize_checkpoint.py` del PR #27 de FreeToken-metal, en modo afín a 8 bits con grupo 64. Se cuantizan embeddings/LM-head, expertos enrutados, proyecciones de atención/GDN y las proyecciones gate/up del experto compartido; los routers, gates, normas, convoluciones y proyecciones `in_proj_a/b` permanecen en BF16. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés con pipeline `text-generation` y uso conversacional.
- Razonamiento y continuaciones de hasta 48 tokens verificadas en las pruebas del autor (coincidencia de prefijo medio de 28,2/48 tokens frente a BF16).
- Ejecución eficiente en Apple Silicon mediante MLX y FreeToken-metal, con kernels fusionados de decodificación MoE afín.
- Soporte de contexto largo: el autor reporta mediciones a 32K y 64K con caché KV int8 (opcional y con pérdida).
- Servidor con concurrencia acotada (`ftm serve --max-running-requests 32`), con throughput agregado medido hasta 441,9 tok/s a concurrencia 32.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inferencia local en Mac: el modelo cabe en 826 MB y se ejecuta con MLX en Apple Silicon (M5 Pro, M3 Pro), lo que permite desplegar generación de texto en portátiles sin GPU dedicada.
- Asistentes conversacionales en inglés de baja latencia: con 222,6 tok/s a 2048 tokens de contexto, es adecuado para chatbots interactivos en local donde la latencia percibida es crítica.
- Procesamiento de documentos largos en local: las mediciones a 32K y 64K con caché KV int8 (164,9 tok/s a 32K con pesos int8) permiten resumir o extraer información de textos extensos sin salir del dispositivo.
- Servicio multiusuario ligero: el servidor FreeToken-metal soporta hasta 32 peticiones concurrentes con 441,9 tok/s agregados, útil para prototipos de API interna.
- Evaluación y experimentación con arquitecturas MoE híbridas: al ser un checkpoint pequeño con 28 expertos top-14, sirve para estudiar enrutamiento y comparar Gated DeltaNet frente a atención completa en un entorno controlado.
- Generación de texto en pipelines de CI o pruebas: su tamaño reducido y la cuantización determinista (SHA-256 reproducible en int4 según el autor) facilitan tests reproducibles de inferencia.
- Base para ajuste fino o destilación en Apple Silicon: al estar en formato MLX y safetensors, puede cargarse en flujos de trabajo locales de experimentación.

## Benchmarks y rendimiento

Calidad frente a la fuente BF16 (20 prompts de siguiente token + 5 continuaciones greedy de 48 tokens):

| Métrica | Valor |
|---|---|
| Coincidencia top-1 siguiente token vs BF16 | 20 / 20 |
| Divergencia KL (bits) media / máxima | 0,0114 / 0,066 |
| Continuaciones greedy de 48 tokens idénticas | 2 / 5 |
| Prefijo común medio | 28,2 / 48 tokens |

Throughput de decodificación (greedy, CommandGraph activado, MacBook Pro M5 Pro 24 GB):

| Pesos | @2048 tok/s | @8192 tok/s | @32768 tok/s |
|---|---:|---:|---:|
| BF16 | 149,9 | 143,2 | 119,4 |
| int8 (este repo) | 222,6 (+48,5%) | 205,3 (+43,4%) | 164,9 (+38,1%) |
| int4 | 302,2 (+101,6%) | 267,3 (+86,7%) | 202,8 (+69,8%) |

Con el kernel fusionado de decodificación MoE afín (PR #29): 280,4 tok/s a 2048 y 251,5 tok/s a 8192. Con el head greedy exacto (PR #26, `FTMETAL_FAST_LM_HEAD=1`): ~319 tok/s a 2048 y ~286 tok/s a 8192, con salida idéntica en 240/240 tokens probados.

Concurrencia acotada (mac1, prompts de ~890 tokens): decodificación agregada int8 de 170,6 / 237,8 / 305,3 / 375,6 / 409,9 / 441,9 tok/s a concurrencia 1/2/4/8/16/32 (BF16: 128,8 / 196,9 / 262,6 / 346,7 / 398,1 / 444,3).

Contexto largo con caché KV int8 a 64K: 136,0 tok/s con pesos int8 automático frente a 163,2 tok/s con KV int8 (+20,0%), aunque la caché KV int8 es con pérdida y no está activada por defecto.

## Requisitos de hardware

- VRAM/almacenamiento: 826 MB en disco (769 MiB en `model.safetensors`); el autor no reporta cifras de VRAM, pero el tamaño permite ejecución en memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon con Metal (medido en MacBook Pro M5 Pro 24 GB y M3 Pro 36 GB). No se documenta soporte para GPU NVIDIA.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon; no hay datos de ejecución en GPUs de consumo NVIDIA.
- Opciones de despliegue: MLX con FreeToken-metal (`ftm serve --model-path ... --port 1934`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: 222,6 tok/s a 2048 tokens de contexto con int8 en M5 Pro (hasta ~319 tok/s con el head exacto del PR #26); 441,9 tok/s agregados a concurrencia 32.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-MoE-A0.6B-int8-mlx (este) | 0,8B totales / 0,6B activos | Hasta 64K medido con KV int8 | 222,6 tok/s @2048 (M5 Pro) | Apache-2.0 | Hugging Face, MLX |
| bayliner1980/Qwen3.5-0.8B-MoE-A0.6B (BF16) | 0,8B totales / 0,6B activos | Igual que el base | 149,9 tok/s @2048 (M5 Pro) | Apache-2.0 | Hugging Face |
| Variante int4 del mismo modelo | 0,8B totales / 0,6B activos | Igual que el base | 302,2 tok/s @2048 (M5 Pro) | Apache-2.0 | Hugging Face, MLX |
| Qwen3.5-0.8B denso | 0,8B | No disponible | No evaluado por el autor | No disponible | No disponible |

El autor indica explícitamente que no se ha evaluado frente al Qwen3.5-0.8B denso original.

## Limitaciones y advertencias

- La cuantización int8 no es bit-exacta: solo 2 de 5 continuaciones greedy de 48 tokens coinciden con BF16 y el prefijo común medio es de 28,2/48 tokens.
- La caché KV int8 (64K) es con pérdida y no está activada por defecto.
- El modelo solo está documentado para inglés; no hay datos de rendimiento multilingüe.
- Las mediciones son de una sola máquina (M5 Pro 24 GB y M3 Pro 36 GB) y exclusivas de Apple Silicon con Metal; no hay datos para CUDA.
- El recuento de parámetros (0,8B/0,6B) proviene del nombre del modelo y está marcado como no verificado.
- No se dispone de información sobre sesgos, riesgo de alucinación ni datos de entrenamiento del modelo base.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones de los componentes de FreeToken-metal usados para la cuantización y el servidor.
- El modelo tiene muy pocas descargas (29) y ningún like en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su fiabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen3.5-0.8B-MoE-A0.6B-int8-mlx
- Modelo base: https://huggingface.co/bayliner1980/Qwen3.5-0.8B-MoE-A0.6B
- Repositorio FreeToken-metal: https://github.com/FlashML-org/FreeToken-metal
- Fork con el kernel MoE (rama `quant-moe-kernel`): https://github.com/staccDOTsol/FreeToken-metal
