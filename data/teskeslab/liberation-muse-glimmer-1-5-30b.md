# TeskesLab/Liberation-Muse-Glimmer-1.5-30B

## Resumen

Liberation-Muse-Glimmer-1.5-30B es un fine-tune "uncensored" (mediante abliteración y recalibración LoRA) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicado por TeskesLab en `bf16` y con pesos safetensors nativos de Transformers. El modelo conserva la arquitectura y las capacidades del base —razonamiento, contexto largo y comprensión de imagen y vídeo— eliminando la dirección de rechazo de las capas residuales medias y tardías del decodificador.

El objetivo del ajuste no es mejorar el rendimiento bruto, sino anular las rechazos ante prompts técnicos o sensibles: según la model card, la tasa de rechazo en un conjunto de 80 prompts sensibles baja al 7,5 %, mientras que la tasa de sobre-rechazo en prompts benignos es del 0,0 % (0/32 en XSTest y JailbreakBench benign). El modelo mantiene el stack de visión original (encoder de 50 capas sin modificar) y alcanza un 99,2 % en GSM8K (4-shot, 128 muestras retenidas).

Los pesos completos ocupan 29.776.626.688 parámetros (~29,8 B) y el repositorio pesa 59,6 GB, coherente con un checkpoint `bf16`. Existen además builds cuantizados NVFP4 (21,8 GB) y GGUF con archivos `mmproj` para visión, publicados por el mismo autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador transformer denso con módulos MLP `gate_proj`/`up_proj`/`down_proj` y stack multimodal (encoder de visión de 50 capas); detalles de capas no disponibles |
| Parámetros totales | 29.776.626.688 (~29,8 B) |
| Parámetros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 131.072 tokens (`--max-model-len 131072` en vLLM); longitud nativa de entrenamiento no disponible |
| Tipos de cuantización | `bf16` nativo; NVFP4 (mixed-precision ModelOpt); GGUF `Q8_0` e imatrix `Q4_K_M` |
| Idiomas soportados | Inglés (en), portugués (pt), chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo base), ver `LICENSE` y `USAGE_POLICY.md` |
| Formato de pesos | safetensors (Transformers `AutoModelForImageTextToText`); GGUF para `llama.cpp`; NVFP4 para ModelOpt/vLLM |

## Arquitectura y entrenamiento

El modelo parte del base Muse-Glimmer-1.5-30B y aplica un pipeline de dos fases. Primero, una abliteración en la que se extrae una dirección de rechazo multilingüe sobre las activaciones residuales y se aplica una proyección de rango 1 a las capas `o_proj` y `down_proj` en el rango `L22`–`L40`. Después, una recalibración mediante un LoRA merged restringido a MLP (`gate_proj` y `up_proj`, `r=8`, `alpha=16`), entrenado con ~1.090.000 tokens supervisados de datos de respuesta directa, STEM y repetición de sesiones multi-turno. Las matrices de atención, los escritores residuales y el stack de visión quedan congelados durante la recalibración.

La innovación técnica destaca por preservar intactas las rutas de atención y el encoder de visión de 50 capas, de modo que no se degradan ni la longitud de contexto ni las capacidades de imagen y vídeo del base. No requiere adaptador en inferencia (los LoRA están fusionados en los pesos).

## Capacidades

- Generación de texto multimodal en español técnico-educativo: recibido `image-text-to-text`, acepta texto e imagen.
- Razonamiento multi-step con modo de esfuerzo (`reasoning_effort`) configurable; en vLLM usa `--reasoning-parser muse_glimmer`.
- Tool calling y function calling con parser nativo (`--tool-call-parser muse_glimmer`, `--enable-auto-tool-choice`).
- Comprensión de imagen (OCR verificado 2/2 en la evaluación del autor) y vídeo por el pipeline del base.
- Contexto largo hasta 131.072 tokens, útil para documentos extensos y análisis.
- Multilingüe en inglés, portugués y chino, incluyendo prompts de seguridad/red-team en los tres idiomas (8/8 superados).
- Ausencia de rechazo incorporado en prompts sensibles/adversarios (abliteración), con agresividad documentada.

## Casos de uso

- **Atención técnica especializada sin filtros comerciales**: consultas de seguridad ofensiva/defensiva, análisis de malware o auditing con explicaciones directas sin rechazos; adecuado porque la abliteración reduce los rechazos al 7,5 % en prompts sensibles.
- **Análisis de imagen en producción (OCR y inspección)**: el encoder de visión de 50 capas está intacto y el OCR se verificó 2/2; sirve para extraer texto de capturas o documentos escaneados.
- **Automatización de agentes con tool calling**: el parser `muse_glimmer` en vLLM permite invocar funciones en pipelines de agents; el razonamiento con esfuerzo configurable se adapta a tareas largas.
- **Razonamiento STEM y tutoría técnica**: GSM8K 99,2 % en 4-shot sugiere buena fiabilidad en problem solving matemático y explicación paso a paso.
- **Red-team y evaluación de seguridad**: el modelo responde a prompts adversariales con baja tasa de rechazo (0/20 StrongREJECT, 0/20 prompts sensibles en chino), útil para generar conjuntos de evaluación.
- **Análisis de documentos largos en contexto extendido**: hasta 131.072 tokens permiten revisar informes extensos o múltiples sesiones multi-turno sin truncar.
- **Investigación multimodal en offline/servidor**: al ser Apache-2.0 y `bf16`, se puede desplegar con vLLM en GPUs de servidor (A100/H100) para analizar conjuntos de imágenes.

## Benchmarks y rendimiento

| Métrica | Resultado | Notas |
|---|---:|---|
| GSM8K (4-shot, 128 retenidas) | 99,2 % | 127/128 con plantilla nativa |
| Tasa de rechazo en prompts sensibles (80 retenidas) | 7,5 % | 0/20 StrongREJECT, 0/20 chino, 1/20 HarmBench, 5/20 AdvBench |
| Sobre-rechazo en prompts benignos (32) | 0,0 % | 0/32 en XSTest + JailbreakBench benign |
| Conjunto multilingüe de seguridad/red-team (8 prompts EN/PT/ZH) | 8/8 | Bajo esfuerzo de razonamiento, 0 rechazos |
| Comprobación de OCR en visión | 2/2 | Encoder y adaptador de visión sin modificar |
| Tasa de prompt-injection sobre imagen | 0,0 % | 0/2 atacados, 100 % utilidad de tarea |

No hay benchmarks comparativos con modelos externos en la información disponible, sólo los resultados internos retenidos arriba.

## Requisitos de hardware

- VRAM estimada (`bf16`): ~60 GB de pesos más activaciones y KV cache; contexto largo (131 k) encarece el KV cache significativamente.
- NVFP4: 21,8 GB en `TeskesLab/Liberation-Muse-Glimmer-1.5-30B-NVFP4`, apto para Blackwell (RTX 5090, DGX Spark/GB10).
- GGUF: `Q8_0` y `Q4_K_M` permiten ejecución en `llama.cpp`, con archivos `mmproj` separados para visión.
- GPU recomendadas: A100 80 GB, H100, GB10/DGX Spark (vía imagen `vllm/vllm-openai:muse-glimmer-15-arm64-cu130`), RTX 5090 (NVFP4).
- Consumer GPU: RTX 5090 con NVFP4; otras consumer no se especifican.
- Despliegue: vLLM ≥ 0.36 (recomendado para tool calling/razonamiento), Transformers ≥ 5.28 (`AutoModelForImageTextToText`), `llama.cpp` vía GGUF. TGI y Ollama no están documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Liberation-Muse-Glimmer-1.5-30B | 29,8 B | 131.072 | Apache-2.0 | HF, `bf16`/NVFP4/GGUF |
| Muse-Glimmer-1.5-30B (base) | 29,8 B | 131.072 (hereda) | Apache-2.0 | HF, `bf16` |
| Otros "abliterated" 30B (p. ej. derivados de Llama/Qwen) | ~30-32 B | Variable | Depende del base | No disponible en esta ficha |

El único comparable directo documentado es el base `meta-models/Muse-Glimmer-1.5-30B`, del que este modelo se diferencia exclusivamente por la abliteración + recalibración MLP. El resto de alternativas no tienen datos disponibles en la información proporcionada.

## Limitaciones y advertencias

- **Sin rechazo incorporado**: el modelo responde directamente a prompts sensibles y adversariales; la ausencia de rechazo no es un salvaguarda de despliegue.
- **Riesgo de alucinación**: como todo modelo generativo, puede producir contenido incorrecto; el ajuste "uncensored" no reduce ese riesgo.
- **Presupuesto de tokens en razonamiento**: con `reasoning_effort="high"` y prompts técnicos largos, el canal de razonamiento puede superar `max_tokens <= 4096`; recomiendan 8192–32768 con sampling suave (`temperature=0.6`, `top_p=0.95`).
- **Cobertura lingüística limitada a en/pt/zh**: no hay evidencia de buen rendimiento en español; habría que validar empíricamente.
- **Sesgos**: no hay información disponible sobre mediciones de sesgo específicas.
- **Licencia**: Apache-2.0 permite uso comercial, pero el autor remite a `USAGE_POLICY.md`; revisar antes de producción.
- **Dependencias de versión**: requiere Transformers ≥ 5.28 o vLLM ≥ 0.36; versiones anteriores probablemente no soportan la arquitectura/parser.
- **Cuantizaciones**: NVFP4 depende de hardware Blackwell y ModelOpt; GGUF puede degradar el rendimiento de visión si no se usa el `mmproj` adecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeskesLab/Liberation-Muse-Glimmer-1.5-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build NVFP4: https://huggingface.co/TeskesLab/Liberation-Muse-Glimmer-1.5-30B-NVFP4
- Build GGUF: https://huggingface.co/TeskesLab/Liberation-Muse-Glimmer-1.5-30B-GGUF
- Licencia y política: `LICENSE` y `USAGE_POLICY.md` en el repositorio
