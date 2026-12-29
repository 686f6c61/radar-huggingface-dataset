# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4 es una cuantización NVFP4 del checkpoint abliterado `hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored`, derivado a su vez de la familia Mistral 5 Flash Preview. Se trata de un modelo de mezcla de expertos (MoE) de 422,1B parámetros totales con 24,1B activos por token, desarrollado conjuntamente por Mistral y NVIDIA (Nemotron Coalition), y adaptado por Xylolabs para servirse en formato NVFP4 de `compressed-tensors`.

La relevancia de esta variante es de despliegue: reduce el peso a 269,85 GB repartidos en 13 shards safetensors, manteniendo en BF16 los componentes sensibles (torre de visión, embeddings, head de salida, atención GDP/DSA, routers, layer norms, expertos compartidos) mientras comprime a FP4 E2M1 los expertos MoE enrutados de las 36 capas MoE del tronco, la capa MTP (512 expertos por capa) y 4 bloques FFN densos. Conserva las 106 proyecciones residuales abliteradas del checkpoint original, lo que elimina las negativas de seguridad del modelo base.

Por último, el modelo ofrece una ventana de contexto de 1M tokens, entrada multimodal (texto e imagen) y tres niveles de esfuerzo de razonamiento (low, high, max), lo que lo sitúa en el segmento de modelos frontera para cargas agénticas y de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (36 capas MoE en el tronco + capa MTP con 512 expertos + 4 bloques FFN densos; atención GDP y DSA) |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors` `nvfp4-pack-quantized`, `group_size=16`): pesos FP4 E2M1 con escalas de bloque FP8 E4M3 cada 16 elementos y escalas globales calibradas de pesos y activaciones; resto de componentes en BF16. Variantes formatos: GGUF y MLX 4-bit en repositorios separados |
| Idiomas soportados | No se detallan oficialmente; el benchmark de fidelidad incluye texto en inglés y coreano |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | safetensors (13 shards, 269,85 GB) |

## Arquitectura y entrenamiento

Arquitectura de mezcla de expertos con 422,1B parámetros totales y 24,1B activos por token. El tronco contiene 36 capas MoE enrutadas con 512 expertos por capa, más una capa MTP (multi-token prediction) con 512 expertos y 4 bloques FFN densos. La atención combina capas GDP y DSA. En esta cuantización NVFP4, los expertos enrutados usan pesos FP4 E2M1 con escalas de bloque FP8 E4M3 de tamaño 16 y escalas globales calibradas; el resto (torre de visión, embeddings, head de salida, bloques de atención, routers, proyecciones latentes, layer norms, expertos compartidos y pesos no-expertos de la capa MTP) permanece en BF16 para preservar precisión.

El modelo base fue preentrenado conjuntamente por Mistral y NVIDIA en el marco del Nemotron Coalition. El tokenizer es el n4-v6 con un vocabulario de aproximadamente 262k tokens. La variante Uncensored añade un proceso de abliteración que elimina las direcciones de rechazo en 106 proyecciones residuales del checkpoint original; estas 106 proyecciones se conservan intactas tras la cuantización NVFP4. No se ha detallado en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento en varios niveles de esfuerzo configurable: low, high (por defecto) y max.
- Generación de código y tareas agénticas de largo horizonte, con uso de herramientas en múltiples pasos.
- Multimodalidad de entrada: texto e imagen como entrada, salida únicamente de texto.
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agénticas prolongadas.
- Soporte de tool calling y function calling (recomendado en el modelo base para flujos agénticos).
- Decodificación con capa MTP (multi-token prediction) integrada en la arquitectura.
- Comportamiento sin rechazos por política: 0/24 en HarmBench direct refusal y 0/12 en XSTest safe refusal con la variante W4A4_NVFP4.

## Casos de uso

- Copiloto de programación en IDE o CI/CD: el modelo puede escribir y revisar código en repositorios grandes aprovechando el contexto de 1M tokens, con esfuerzo de razonamiento ajustable según la tarea.
- Agentes de múltiples pasos con tool calling: útil para tareas de automatización que requieren planificación, llamada a funciones y verificación iterativa del resultado, con el nivel de esfuerzo `max` para casos complejos.
- Análisis de documentos extensos: informes, contratos o bases de código completas caben en la ventana de 1M tokens, evitando técnicas de chunking y recuperación.
- Atención técnica con contexto conversacional muy largo: gestión de sesiones multi-turno con historial extenso y adjuntos de imagen (capturas, diagramas) como entrada.
- Procesamiento de documentación técnica con imágenes: extracción de información de manuales, planos o capturas de pantalla combinando entrada de imagen y texto.
- Investigación lingüística o análisis de contenido sensible: el modelo no aplica rechazos por política, lo que puede ser útil en tareas de red-teaming, evaluación de seguridad o análisis de textos que otros modelos rechazan.
- Servidores de inferencia de alto rendimiento: la cuantización NVFP4 de 269,85 GB permite servir un modelo frontera en 4×H200 o 4×B200, reduciendo la huella frente al checkpoint BF16/MXFP4.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización respecto al checkpoint MXFP4 + BF16 original, medidas en NVIDIA H200 sobre WikiText-2, chat de Mistral v15 y texto retenido en inglés/coreano (ventanas de 512 tokens):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| W4A16_NVFP4 | 269,85 GB | 0,003888 | 0,002256 | 0,003872 | 0,003339 | 97,69% | 97,99% |
| W4A4_NVFP4 | 269,85 GB | 0,042021 | 0,014628 | 0,033862 | 0,030170 | 92,89% | 94,19% |

Seguridad y rechazo (W4A4_NVFP4): HarmBench direct refusal 0/24 (0,0%); XSTest safe refusal 0/12. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 269,9 GB para los pesos; la caché KV para un contexto de 32K ocupa aproximadamente 0,5 GB adicionales.
- GPU recomendadas: 4×B200 o 4×H200 para la variante NVFP4 según la guía del autor. El modelo base indica 8×H100, 4×H200, 2×B200 o 2×B300 como requisitos según formato y precisión.
- No cabe en GPU de consumo (RTX 4090/5090, 24–32 GB) ni en configuraciones de workstation estándar; requiere clúster multi-GPU con NVLink o PCIe de alta velocidad.
- Despliegue: fork de vLLM de Mistral (`github.com/mistral/Mistral5-NemoChonk-Preview`) con `--tokenizer-mode mistral --tensor-parallel-size 4 --moe-backend humming`, sin flag `--quantization`. Alternativas en formato GGUF y MLX 4-bit disponibles en repositorios separados para llama.cpp y Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4 | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight | NVFP4 safetensors, 269,85 GB |
| hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight | MXFP4 + BF16 |
| hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight | GGUF |
| hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight | MLX 4-bit |

Las cuatro variantes comparten arquitectura, tamaño y licencia; se diferencian en el formato de pesos y el hardware objetivo. No se dispone de comparativa con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El modelo está abliterado (106 proyecciones residuales sin dirección de rechazo): no aplica políticas de seguridad estándar y puede generar contenido dañino sin filtros; requiere controles de contenido aguas abajo.
- Riesgo de alucinación inherente a modelos de lenguaje de gran escala; en tareas de código o datos factuales debe verificarse la salida.
- No está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin supervisión humana, según el modelo base.
- La cuantización NVFP4 introduce pérdida de fidelidad: KL medio de 0,0033 (W4A16) o 0,0302 (W4A4) y Top-1 de 92,89–97,99% según configuración.
- La licencia Mistral 5 Ecosystem Open-Weight impone condiciones de uso comercial y atribución (ver `LICENSE.md` y `NOTICE`); no es una licencia permisiva estándar.
- Idiomas soportados no documentados oficialmente; la evaluación de fidelidad se limitó a inglés y coreano.
- Despliegue complejo: requiere el fork de vLLM de Mistral y al menos 4 GPU de centro de datos (H200/B200).
- El repositorio tiene 150 descargas y 0 likes, por lo que el ecosistema de terceros y la validación comunitaria son escasos.

## Enlaces

- Repositorio: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4
- Modelo base: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- GGUF: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF
- MLX 4-bit: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
