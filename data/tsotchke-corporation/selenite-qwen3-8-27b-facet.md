# Tsotchke-Corporation/Selenite-Qwen3.8-27B-Facet

## Resumen

Selenite-Qwen3.8-27B-Facet es un checkpoint multimodal comprimido derivado de Qwen/Qwen3.8-27B (revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`), publicado por Tsotchke Corporation. El modelo almacena sus pesos en el contenedor unificado `.glcu` (cabecera `GLC-UNI1`, codificación Barnes-Wall Λ₁₆ `BW16`), lo que reduce el peso en disco de 54,713 GB en BF16 a 20,944 GB, es decir, una ratio de compresión de 2,6124× a 5,4726 bits por peso de media sobre 1.184 tensores.

La propuesta técnica clave es la compresión que el autor denomina "certified lossless": las 63 de 63 capas cumplen un umbral SAE de 0,975 (mínimo 0,9787), lo que permite decodificar bloques de anchura 16 directamente durante la multiplicación matriz-vector sin materializar matrices BF16 densas en VRAM. De este modo, el modelo cabe en una única GPU de 24 GB en modo Low-VRAM (`BW16-Huff`, unos 17,1 GB de pesos residentes), e incluso se reporta ejecución en Apple Silicon Metal y CPU mediante un decodificador nativo en C17.

Su relevancia radica en habilitar un modelo de 27.000 millones de parámetros con capacidades multimodales y de razonamiento (etiquetas think, tool calling, agentes, modo de reflexión) sobre hardware de consumo, algo que en BF16 requiere 54,7 GB. Requiere el runtime `georefine-runtime >= 3.9.0` integrado en vLLM mediante los flags `--quantization georefine_facet_bw16` y `--load-format georefine_facet_glcu`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.8-27B; decodificación con bloques BW16 (Barnes-Wall Λ₁₆) y kernel glc-uni-runtime |
| Parametros totales | 27B (1.184 tensores; 54,713 GB en BF16) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.000 tokens (presupuesto de contexto en GPU de 32-48 GB); 32.000 tokens recomendado en 24 GB |
| Tipos de cuantizacion | BW16 (bloques de anchura 16, 5,4726 bits por peso de media); `BW16-Huff` (Low-VRAM, ~17,1 GB residentes); LM head cuantizable a `q4`; escalas en F16 |
| Idiomas soportados | Inglés (`en`), chino (`zh`) y multilingüe (etiqueta `multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.glcu` (`GLC-UNI1`), runtime vLLM con `georefine_facet_glcu` |

Otros datos relevantes: tamaño del repositorio 21,0 GB; descargas 218; 4 likes; biblioteca `transformers`; pipeline `image-text-to-text`; creado el 2026-12-02 y actualizado el 2026-12-30.

## Arquitectura y entrenamiento

El modelo es un checkpoint multimodal derivado por destilación de compresión del Qwen3.8-27B de Qwen, no un modelo entrenado desde cero. La arquitectura subyacente es la de Qwen3.8-27B: un transformer multimodal con codificador de visión integrado, soporte de etiquetas think (modo de razonamiento), predicción de múltiples tokens (MTP, *multi-token prediction*), y capacidades de agente y tool calling. Selenite introduce una capa de compresión propietaria, GeoRefine, que recodifica los pesos BF16 en bloques BW16 (rejilla Barnes-Wall Λ₁₆ de 16 dimensiones) con cabecera autodescriptiva `GLC-UNI1`.

El entrenamiento o destilado de compresión se valida mediante una métrica de certificado: 63 de 63 capas alcanzan un umbral SAE ≥ 0,975 con un mínimo de 0,9787, lo que el autor denomina "certified lossless" porque la condición se verifica en todas las capas y no solo en promedio. La decodificación se hace en el kernel `glc-uni-runtime` (C17/CUDA/HIP/Metal) multiplicando directamente sobre el dominio comprimido BW16 sin reconstruir matrices BF16. Los kernels ROCm/HIP están incluidos pero no verificados en hardware. Los datos de entrenamiento original de Qwen3.8-27B (número de tokens, composición del dataset, si hubo RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional multilingüe (inglés y chino, con etiqueta `multilingual`).
- Razonamiento y conocimiento declarado para el modelo base.
- Modo de razonamiento con etiquetas think (el tag de model card lo incluye entre las capacidades de la familia Qwen3).
- Generación de código y soporte de tool calling / function calling (etiqueta `agentic`).
- Capacidades multimodales de visión: `image-text-to-text` con codificador de visión (puede desactivarse con `--language-model-only` para ahorrar memoria).
- Soporte de agentes y razonamiento multi-paso.
- Predicción de múltiples tokens (MTP, `mtp` entre las etiquetas).
- Aritmética y razonamiento matemático (GSM8K 100% declarado).
- Compatibilidad con endpoints vLLM y con `endpoints_compatible`.

## Casos de uso

- Despliegue en una única GPU de 24 GB: el modelo cabe en una RTX 3090/4090 en modo Low-VRAM (17,1 GB de pesos), dejando unos 7 GB para KV cache. Apto para laboratorios, investigación o despliegue en edge con GPU consumer.
- Atención al cliente multilingüe: conversaciones multi-turno con un presupuesto de contexto de 32.000 tokens en 24 GB o de hasta 262.000 en 32-48 GB, con soporte de tool calling para consultar un backend de incidencias o base de conocimiento.
- Asistente de código en producción: el modelo declara 95% pass@1 en HumanEval y soporta tool calling y modo `agentic`; puede integrarse en pipelines de CI/CD o en un servidor vLLM compatible con OpenAI para autocompletar y refactorizar.
- Razonamiento matemático: 100% EM en GSM8K a decoding greedy con 1.024 tokens, útil para asistentes educativos o calculadoras de tolerancia cero.
- Análisis multimodal de imagen y texto: el pipeline `image-text-to-text` permite describir, clasificar o razonar sobre screenshots, formularios o diagramas si se habilita la visión (32 GB+ recomendado).
- Agentes multi-paso con memoria larga: el presupuesto de 262.000 tokens en GPU de 32-48 GB permite orquestar investigaciones con documentos extensos, manteniendo tool calling entre cada paso.
- Investigación en compresión de pesos: el checkpoint sirve como referencia para evaluar la preservación de calidad de la compresión BW16 frente al BF16 (métricas SAE, benchmarks declarados).

## Benchmarks y rendimiento

Resultados declarados oficialmente por el autor en la model card (verificación `verified: false`):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Razonamiento y conocimiento | AI2 ARC-Challenge (test, N=200) | Accuracy | 96,5 |
| Conocimiento del mundo | MMLU (test, N=200 estratificado) | Accuracy | 79,5 |
| Razonamiento matemático | GSM8K (test, N=64, greedy 1.024 tokens) | Exact Match | 100,0 |
| Generación de código | HumanEval (test, N=40, ejecución en vivo) | pass@1 | 95,0 |

Nota importante: el HumanEval (N=40) y GSM8K (N=64) se midieron sobre subconjuntos reducidos, no sobre el test completo, y la evaluación de MMLU es de 200 preguntas estratificadas. El benchmark de HumanEval se realizó sobre una RTX 3090 de 24 GB en configuración Live-VRAM BW16. Los números base de Qwen3.8-27B en BF16 con los que comparar no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM de pesos residentes: 20,944 GB en formato multimodal completo `.glcu`; unos 17,1 GB en modo Low-VRAM `BW16-Huff` con `--language-model-only`.
- VRAM total recomendada: 24 GB+ para 32.000 tokens de contexto; 32-48 GB para 262.000 tokens.
- GPUs verificadas: NVIDIA RTX 3090 de 24 GB, A100, RTX PRO 6000 Blackwell; Apple Silicon Metal y CPU (C17). Kernels ROCm/HIP incluidos pero no verificados en hardware.
- GPU consumer: sí cabe en RTX 3090/4090 de 24 GB (modo Low-VRAM) y en GPUs de 32 GB+ (RTX 5090, RTX PRO 6000) sin flags restrictivos.
- Opciones de despliegue: vLLM de serie con `georefine-runtime>=3.9.0` y flags `--quantization georefine_facet_bw16 --load-format georefine_facet_glcu`; también disponible decodificador C17/Metal/HIP en GeoRefine. No se documenta soporte de llama.cpp ni Ollama.
- Latencia y throughput: el autor no publica cifras de tokens por segundo ni latencias para ningún hardware.

Comando de arranque mínimo:

```bash
pip install -U "georefine-runtime>=3.9.0"
GEOREFINE_FACET_CPU_EMBED=1 \
GEOREFINE_FACET_LM_HEAD_QUANT=q4 \
GEOREFINE_FACET_SCALES_F16=1 \
vllm serve Tsotchke-Corporation/Selenite-Qwen3.8-27B-Facet \
  --quantization georefine_facet_bw16 \
  --load-format georefine_facet_glcu \
  --language-model-only
```

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Facet | 27B (BW16, 20,9 GB) | 32K en 24 GB; 262K en 32-48 GB | Apache 2.0 | HF, vLLM + georefine-runtime | Compresión certificada; multimodal; benchmark en subconjuntos pequeños |
| Qwen/Qwen3.8-27B (original) | 27B BF16 (54,7 GB) | no disponible en esta ficha | Apache 2.0 | HF | Requiere ~55-62 GB de VRAM en BF16; no cabe en 24 GB |
| Modelos cuantizados convencionales (GGUF/AWQ/GPTQ de Qwen3.8-27B) | 27B | no disponible | Apache 2.0 | HF / llama.cpp / vLLM | No disponibles en la información proporcionada; sin datos certificados de capa |
| Alternativas de la misma categoría (p. ej. otros 27B-30B multimodales) | no disponible | no disponible | no disponible | no disponible | No se han encontrado comparativas en la información proporcionada |

## Limitaciones y advertencias

- Dependencia de runtime propietario: requiere `georefine-runtime>=3.9.0` y vLLM con los flags `georefine_facet_bw16`/`georefine_facet_glcu`; no funciona en llama.cpp, Ollama o versiones de vLLM/TGI sin este soporte.
- Compresión "certificada lossless" es una aserción del autor: los 63/63 umbrales SAE y la ratio 2,6124× provienen únicamente de la model card; los benchmarks declarados están marcados `verified: false`.
- Benchmarks sobre subconjuntos: ARC (N=200), MMLU (N=200), GSM8K (N=64) y HumanEval (N=40) no son test completos; los valores pueden no extrapolarse.
- Idiomas: solo `en` y `zh` explícitamente; `multilingual` declarado sin listado de idiomas verificados. La calidad en castellano no está documentada.
- Riesgo de alucinación y sesgos del modelo base: inherentes a un LLM de 27B; la compresión puede exacerbar errores en tareas fuera del dominio evaluado (los benchmarks se limitan a unos pocos datos).
- Contexto: 262K requiere GPU de 32-48 GB; en 24 GB el contexto práctico es 32K, sensiblemente menor.
- Multimodalidad: el modo `--language-model-only` desactiva la visión; el uso completo multimodal exige 32 GB+ o aceptar un modelo truncado (no hay una variante pre-cuántica de la visión documentada).
- Kernels ROCm/HIP incluidos pero no verificados en hardware; el soporte real en AMD puede ser problemático.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el modelo base es Qwen3.8-27B y hereda sus términos; no hay nota de compatibilidad de licencia explícita.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Facet
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio del autor: https://tsotchke.org
- Repositorio GeoRefine (runtime y `glc-uni-runtime`): https://github.com/Tsotchke-Corporation/GeoRefine
- Rama release v1.1.1 con `glc-uni-runtime`: https://github.com/Tsotchke-Corporation/GeoRefine/tree/release/v1.1.1/glc-uni-runtime
- Documentación de vLLM: no disponible en la información proporcionada.
