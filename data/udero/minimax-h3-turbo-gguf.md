# udero/minimax-h3-turbo-gguf

## Resumen

MiniMax-H3 Turbo GGUF es una colección de pesos cuantizados en formato GGUF del modelo fundacional MiniMax-H3 FL2VA, orientado a la generación de vídeo de alta definición con audio estéreo sincronizado nativo. La ficha corresponde al repositorio `udero/minimax-h3-turbo-gguf`, derivado de `unsloth/MiniMax-H3-GGUF`, que revoluciona el flujo de trabajo habitual al integrar de forma permanente el LoRA Turbo de 8 pasos directamente en los pesos base en lugar de aplicarlo en tiempo de ejecución.

La propuesta técnica clave es la fusión offline en FP32 del adaptador LoRA de 8 pasos sobre los pesos BF16 oficiales, seguida de una única cuantización directa a GGUF. Esto elimina el pico de VRAM por desquantización que provocaba errores OOM en GPU de consumo y permite ejecutar el modelo con solo 8 pasos y CFG 1.0 sin cargar adaptadores adicionales en runtime. El repositorio contiene siete variantes de cuantización (desde Q3_K de 8.13 GiB hasta Q8_0 de 19.95 GiB) que cubren desde GPU de 12 GB hasta equipos con más de 64 GB de RAM.

Con aproximadamente 20.100 millones de parámetros totales y un tamaño de repositorio de 167.2 GB, el modelo está pensado para text-to-video e image-to-video con generación de audio nativo. La versión v2 mejora la calidad visual y de texturas respecto a la v1 al evitar la doble cuantización, y añade opciones Q3_K y Q4_K_M reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vídeo-áudio (MiniMax-H3 FL2VA) con proyecciones FP32 dedicadas y modulación adaln; arquitectura exacta no disponible |
| Parametros totales | 20.111.438.744 (aproximadamente 20,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q3_K_XL (8,91 GiB), Q3_K (8,13 GiB), Q4_K (10,61 GiB), Q4_K_M (11,79 GiB), Q5_0 (12,95 GiB), Q6_K (15,43 GiB), Q8_0 (19,95 GiB) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF; pesos base originales en safetensors BF16 |
| Pipeline | text-to-video (con image-to-video y audio-generation) |
| Pasos de generación | 8 pasos (Euler), CFG 1.0 |
| Repositorio | 167,2 GB |
| Modelo base | unsloth/MiniMax-H3-GGUF |
| Descargas | 12.213 |
| Fecha de creación | 2026-10-19 |
| Última actualización | 2026-12-28 |

## Arquitectura y entrenamiento

El modelo es una variante destilada tipo Turbo del modelo fundacional MiniMax-H3 FL2VA, que genera vídeo de alta definición junto con audio estéreo sincronizado de forma nativa. La innovación principal de este repositorio no está en el entrenamiento del modelo base, sino en el procedimiento de cuantización: el LoRA oficial de 8 pasos (`minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors`) se fusiona offline en precisión FP32 sobre los pesos base BF16 mediante la fórmula W_baked = Quantize(W_BF16→FP32 + (α/r)(B × A)), y se cuantiza una sola vez al formato GGUF objetivo.

La v2 introduce el esquema "Clean-532 Tensor Layout": las 10 proyecciones nativas de entrada/salida FP32, las cabezas finales de audio y vídeo, `adaln_t_table` y `rope.inv_freq` se mantienen en FP32; las proyecciones de modulación (`adaln_proj`) en F16; y normas y sesgos en FP32. Solo los 209 pesos densos 2D del transformer se cuantizan. Esto evita el ruido de la doble cuantización presente en la v1 y reduce el número de pasos respecto a los 50 pasos que requiere MiniMax-H3 en su configuración estándar. El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO del modelo base.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con alta definición.
- Generación de vídeo a partir de imagen (image-to-video) mediante la variante FL2VA.
- Generación de audio estéreo sincronizado nativo junto con el vídeo.
- Inferencia rápida en 8 pasos con CFG 1.0 gracias al LoRA Turbo integrado, frente a los 50 pasos del flujo estándar.
- Ejecución plug-and-play compatible con ComfyUI mediante `UnetLoaderGGUF`, sin cargar LoRA en runtime.
- Compatibilidad directa con `sd-cli` y las opciones `--steps 8` y CFG 1.0.
- Múltiples niveles de cuantización para ajustar calidad y consumo de VRAM.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe ni modo thinking.

## Casos de uso

- Generación de vídeo publicitario en 8 pasos: el modelo produce clips con audio sincronizado listo para redes sociales o campañas, lo que reduce el coste de inferencia al eliminar LoRA en runtime y usar solo 8 pasos Euler con CFG 1.0.
- Pipelines de postproducción en ComfyUI: se integra mediante `UnetLoaderGGUF` sin cambios en configuraciones existentes, permitiendo flujos de trabajo ya construidos con text-to-video e image-to-video.
- Prototipado en GPU de consumo de 12 GB: las variantes Q3_K, Q4_K y Q4_K_M caben en 12 GB de VRAM, lo que permite experimentar con vídeo-audio generativo en equipos domésticos como RTX 3060/4070.
- Generación de vídeo con audio a partir de imagen fija: el pipeline image-to-video de FL2VA permite animar fotogramas o ilustraciones con sonido sincronizado para demos interactivas.
- Creación de contenido de alta fidelidad en estaciones de trabajo con 64 GB de RAM o más: las variantes Q6_K y Q8_0 ofrecen la máxima fidelidad de texturas, pelaje y follaje para producción final.
- Investigación y evaluación de modelos de vídeo generativo: el repositorio permite comparar el efecto de siete cuantizaciones sobre calidad visual, lo que facilita estudios de trade-off entre tamaño y fidelidad.
- Despliegue en servidores de inferencia con control de costes: el ajuste a 8 pasos reduce el tiempo de generación por clip y el pico de VRAM en comparación con el flujo de 50 pasos con adaptador LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamaño de cada archivo GGUF marca el piso de memoria; las variantes van de 8,13 GiB (Q3_K) a 19,95 GiB (Q8_0), con Q4_K (10,61 GiB) y Q4_K_M (11,79 GiB) como opciones compactas para 12 GB de VRAM.
- El autor indica que UD-Q3_K_XL (8,91 GiB) deja unos 3 GB de margen en GPU de 12 GB y que Q4_K y Q4_K_M caben limpiamente en 12 GB.
- GPU recomendadas: no disponible de forma explícita; por el perfil de memoria, las variantes hasta Q4_K_M se ajustan a GPU de consumo de 12 GB, Q5_0 y Q6_K requieren 16 GB o más, y Q8_0 se recomienda para equipos con 64 GB de RAM o más.
- Cabe en GPU de consumo: sí, en el rango de 12 GB para las cuantizaciones compactas.
- Opciones de despliegue: ComfyUI con `UnetLoaderGGUF` y la librería `minimax-h3` / `sd-cli` (según la model card); no se mencionan vLLM, llama.cpp estándar, Ollama ni TGI para este pipeline de vídeo.
- Latencia y throughput: no disponible; la ventaja documentada es la reducción de 50 pasos a 8 pasos con CFG 1.0 y la ausencia de sobrecarga por LoRA en runtime.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| udero/minimax-h3-turbo-gguf | 20,1 B | no disponible | Sin benchmarks publicados | other | Hugging Face, 12.213 descargas |
| unsloth/MiniMax-H3-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| MiniMax-H3 FL2VA original BF16 | mismo modelo base | no disponible | 50 pasos en flujo estándar | other (según modelo base) | Repositorio oficial lo indica como base |
| Alternativas de text-to-video con audio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks con otros modelos de vídeo generativo en la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones de menor precisión (Q3_K, UD-Q3_K_XL) pueden perder detalle fino en texturas y bordes; el autor recomienda Q6_K y Q8_0 para microtexturas y follaje.
- La licencia "other" no detalla términos concretos en la información disponible; antes de uso comercial es necesario revisar la licencia del modelo base MiniMax-H3 y del LoRA Turbo oficial.
- El modelo es una cuantización de terceros (`udero`) sobre pesos oficiales; la reproducibilidad del bake depende del procedimiento descrito, sin certificación del autor original.
- No se documentan sesgos conocidos, idiomas soportados ni longitudes de contexto; la evaluación lingüística y de sesgo no está disponible.
- La generación en 8 pasos sacrifica pasos de refinamiento frente al flujo de 50 pasos; puede afectar a detalles finos y coherencia temporal en secuencias largas.
- Al ser un pipeline de vídeo, no está pensado para tareas de texto, código ni razonamiento; su uso en aplicaciones de lenguaje no es adecuado.
- La versión v2 corrige la doble cuantización de la v1, pero no se ofrecen métricas objetivas de la mejora de calidad, solo la afirmación cualitativa del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/udero/minimax-h3-turbo-gguf
- Archivos y versiones: https://huggingface.co/udero/minimax-h3-turbo-gguf/tree/main
- Modelo base: https://huggingface.co/unsloth/MiniMax-H3-GGUF
- Descarga UD-Q3_K_XL: https://huggingface.co/udero/minimax-h3-turbo-gguf/resolve/main/minimax_h3_fl2va_turbo_baked-UD-Q3_K_XL.gguf
- Descarga Q3_K: https://huggingface.co/udero/minimax-h3-turbo-gguf/resolve/main/minimax_h3_fl2va_turbo_baked-Q3_K.gguf
- Descarga Q4_K: https://huggingface.co/udero/minimax-h3-turbo-gguf/resolve/main/minimax_h3_fl2va_turbo_baked-Q4_K.gguf
- Descarga Q4_K_M: https://huggingface.co/udero/minimax-h3-turbo-gguf/resolve/main/minimax_h3_fl2va_turbo_baked-Q4_K_M.gguf
- Descarga Q5_0: https://huggingface.co/udero/minimax-h3-turbo-gguf/resolve/main/minimax_h3_fl2va_turbo_baked-Q5_0.gguf
- Descarga Q6_K: https://huggingface.co/udero/minimax-h3-turbo-gguf/resolve/main/minimax_h3_fl2va_turbo_baked-Q6_K.gguf
- Descarga Q8_0: https://huggingface.co/udero/minimax-h3-turbo-gguf/resolve/main/minimax_h3_fl2va_turbo_baked-Q8_0.gguf
