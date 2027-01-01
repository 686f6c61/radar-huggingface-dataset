# zeekay/zen6-nano-2b

## Resumen

Zen 6 Nano 2B (edición Zeekay) es una cuantización ternaria en formato GGUF de un modelo multimodal de 2B parámetros desarrollado por Zen LM (Hanzo AI, Inc.). El paquete consolida el modelo de lenguaje `zen6-nano-2b-PTQ1_0.gguf` y dos proyectores de visión alternativos (BF16 y Q8_0) para tareas image-text-to-text. El total del repositorio son 3 archivos y 1.465.221.184 bytes.

La peculiaridad técnica de esta edición es la cuantización PTQ1_0 (post-training quantization ternaria de 1,75 bits por peso): 151 de los 320 tensores usan esa representación y los 169 restantes mantienen FP32. Eso reduce el modelo de lenguaje a unos 429 MB, lo que hace viable la inferencia en hardware muy modesto, a costa de exigir un runtime que soporte explícitamente el formato PTQ1_0.

Es relevante ahora porque populariza el uso de modelos multimodales agénticos (tool calling, MCP, capacidades agenticas) en entornos con restricciones de memoria y sin necesidad de GPU de gama alta. Los metadatos de Hub indican 1.881.825.088 parámetros de pesos completos, licencia Apache-2.0 y pipeline `image-text-to-text`. El modelo base es `zenlm/zen6-nano-2b`, del que esta publicación es un finetune/derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + proyector de visión); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (ternario, 1,75 bpw) en 151 tensores; FP32 en 169 tensores; proyectores de visión en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El paquete sigue una arquitectura de dos piezas: un modelo de lenguaje principal más un proyector de visión (`mmproj`) que traduce embeddings visuales al espacio del LLM. El proyector se ofrece en dos variantes, BF16 (671.372.992 bytes) y Q8_0 (364.664.512 bytes), lo que permite escoger el equilibrio entre precisión visual y consumo de memoria. La información disponible no especifica el tipo de atención, el número de capas, el esquema de normalización ni si existe mezcla de expertos.

Sobre el entrenamiento no hay datos: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO o etapas de fine-tuning multimodal. La cuantización es PTQ (post-training quantization) ternaria a 1,75 bits por peso; el resto de pesos, 169 de 320 tensores, se conserva en FP32. La model card advierte que "la certificación de formatos emparejados sigue sin verificarse", lo que implica que la equivalencia numérica entre esta cuantización y el modelo base no está confirmada formalmente. Etiquetas declaradas en los metadatos: `mcp`, `tool-calling`, `agentic`, `multimodal`.

## Capacidades

- Generación de texto conversacional (pipeline `image-text-to-text`).
- Comprensión de imágenes y texto combinados mediante proyector de visión.
- Tool calling y function calling (declarados en las etiquetas de Hub).
- Capacidades agenticas, con referencia explícita a MCP (Model Context Protocol).
- Ejecución en runtimes GGUF locales, apta para entornos sin GPU.
- No disponibles: tamaño de ventana de contexto, cobertura lingüística, rendimiento matemático o de código, y cualquier modo de razonamiento extendido (no se menciona en la información disponible).

## Casos de uso

- Automatización de escritorio local: al pesar unos 429 MB el modelo de lenguaje, se puede integrar en herramientas de escritorio que invocan herramientas vía MCP para consultar archivos, leer capturas de pantalla o accionar servicios locales sin salir a la nube.
- Procesamiento de documentos escaneados en dispositivos sin GPU: la combinación de proyector de visión Q8_0 (364 MB) y modelo ternario permite hacer OCR asistido y resumen de facturas o recibos en un portátil con 4-8 GB de RAM.
- Asistentes de bajo consumo para IoT y mini-PC: queda viabilidad para ejecutar tareas de tool calling (por ejemplo, lectura de sensores convertidos a texto o formularios) en Raspberry Pi y hardware ARM.
- Clasificación y etiquetado multimodal en pipelines de datos: como filtro previo para descartar imágenes irrelevantes antes de pasar por modelos más grandes, gracias a su bajo coste de inferencia.
- Chat de soporte conversacional embebido en aplicaciones: modelo pequeño con tool calling para gestionar consultas simples y derivar a herramientas de negocio.
- Experimentación con cuantización ternaria: sirve como referencia práctica para estudiar el equilibrio entre compresión (1,75 bpw) y calidad, al tratarse de un formato poco común en la comunidad GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un `eval_report.json` incluido en el repositorio y un descriptor `1.75-bpw`, pero no se facilitan las métricas concretas (MMLU, HumanEval, GSM8K, ni comparaciones numéricas). No se reproduce ningún valor aquí para no inventar cifras.

## Requisitos de hardware

- VRAM/RAM para el modelo de lenguaje: aproximadamente 429 MB en PTQ1_0; con el proyector de visión Q8_0 se suma unos 365 MB, total en torno a 800 MB; con BF16, unos 1,1 GB.
- GPU: cualquier GPU con más de 1-2 GB de memoria; también funciona en CPU exclusivamente, siempre y cuando el runtime soporte PTQ1_0.
- GPU consumer: compatible con tarjetas integradas y con RTX serie XX, aunque el formato ternario limita la aceleración específica y depende por completo de la implementación del runtime.
- Opciones de despliegue: la model card indica que el runtime debe soportar `PTQ1_0`; no se documentan compatibilidades verificadas con llama.cpp, llama.cpp-Ollama, vLLM o TGI. Debe comprobarse el soporte en la versión del runtime elegido antes de producción.
- Latencia y throughput: no disponibles. Con esta cuantización son previsiblemente bajos en términos de tiempo por token, pero no hay cifras publicadas.
- Verificación: el repo incluye `SHA256SUMS` y el comando `hf download zeekay/zen6-nano-2b --local-dir ...` seguido de `shasum -a 256 -c SHA256SUMS` para validar integridad.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `zeekay/zen6-nano-2b` (esta ficha) | 1,88 B | GGUF ternario PTQ1_0 + mmproj BF16/Q8_0 | no disponible | Apache-2.0 | Enfoque multimodal y agentico (MCP/tool calling) |
| `zenlm/zen6-nano-2b` (base) | 1,88 B | safetensors (no confirmado) | no disponible | Apache-2.0 | Modelo fundacional; sólo referencia |
| `zenlm/zen6-nano-2b-mlx` | 1,88 B | MLX 4-bit | no disponible | Apache-2.0 | Variante para Apple Silicon |
| Modelos 2B GGUF generalistas (p. ej. Qwen2.5-VL-2B, Gemma-2B) | ~2 B | GGUF Q4_K_M/Q8 | variable, no disponible en esta fuente | diversa | Alternativas de referencia; sus specs no se han contrastado en la información disponible |

La comparación con modelos externos no puede hacerse con datos de la fuente disponible; las cifras de los otros proyectos no se recogen aquí. Dentro del propio proyecto, la diferencia clave es el formato: esta edición es ternaria, la MLX es 4-bit y la base es el modelo de referencia del que derivan las demás.

## Limitaciones y advertencias

- Compatibilidad limitada: el motor de inferencia debe soportar PTQ1_0; los runtimes GGUF estándar pueden no cargar los 151 tensores ternarios. Es un riesgo operativo serio para producción.
- Certificación de formatos sin verificar: la propia model card indica que la certificación de los formatos emparejados no está confirmada. Es posible que la salida difiera de la generada con el modelo base.
- Sesgos: no se ha documentado ningún análisis de sesgos. Debe asumirse riesgo de sesgos de género, etnia y culturales propios de modelos de 2B.
- Alucinación: modelos de esta escala y con cuantización ternaria tienden a alucinar con más frecuencia que sus equivalentes FP16/BF16; no hay evaluación publicada que lo cuantifique.
- Idiomas: el campo `Idiomas soportados` no está relleno; no puede asumirse soporte multilingüe. Es probable que el rendimiento caiga en idiomas que no sean el inglés.
- Contexto desconocido: sin tamaño de ventana publicado, es arriesgado asumir contextos largos (por ejemplo, 32K) en procesos agénticos multi-turno.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar `NOTICE` y `LICENSE` del repositorio base `zenlm/zen6-nano-2b` por atribuciones adicionales.
- Base finetune: la ficha declara `base_model_relation: finetune` respecto a `zenlm/zen6-nano-2b`, no se especifica si la cuantización se debe a un proceso adicional ni cómo impacta en la calidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/zeekay/zen6-nano-2b
- Modelo base: https://huggingface.co/zenlm/zen6-nano-2b
- Variante MLX: https://huggingface.co/zenlm/zen6-nano-2b-mlx
- Checksums: https://huggingface.co/zenlm/zen6-nano-2b/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen6-nano-2b/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen6-nano-2b/raw/main/NOTICE
- Web del autor: https://zeekay.io
- Blog del autor: https://blog.zeekay.io
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
