# Rawalovely67/Rawamodel

## Resumen

Rawamodel es una publicación derivada del modelo Qwen3.8-27B de Qwen, distribuida por el usuario Rawalovely67 bajo licencia Apache 2.0. Se trata de una variante "abliterated" (es decir, con los mecanismos de rechazo eliminados mediante intervención sobre los pesos) del modelo base, empaquetada principalmente en formato GGUF para su uso con llama.cpp y con un pipeline declarado de image-text-to-text, lo que indica capacidades multimodales de entrada imagen-texto.

El modelo conserva los 27.320.697.856 parámetros del Qwen3.8-27B original y hereda sus características arquitectónicas, entre las que la model card cita atención híbrida y un modo de contexto extendido de hasta 1.048.576 tokens mediante escalado YaRN sobre una ventana nativa declarada de 262.144 tokens. La publicación incluye además múltiples series derivadas (UD, UD-DW, GSQ-RCO, Ternary, Swift, Underdog-Saluki y variantes patch-unsloth) que aplican la abliteración solo a un subconjunto de capas, típicamente de la 17 o 22 a la 52, dejando intactas las primeras capas, el módulo MTP y el codificador visual.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantización agresiva (incluyendo variantes ternarias de 2 bits y mezclas IQ2) orientadas a inferencia en dispositivo; por otro, advierte de que varias de estas variantes requieren forks específicos de llama.cpp y no funcionan con la versión estándar. El repositorio ocupa 865,3 GB, lo que refleja la acumulación de decenas de cuantizaciones y parches en un mismo espacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (hybrid-attention) y módulo MTP; multimodal image-text-to-text |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se declara configuración MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 tokens con escalado YaRN (rope-scale 4) |
| Tipos de cuantizacion | BF16, Q8_0, Q8_0_L, Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_L, Q2_K_L, UD-IQ1_S, IQ2-mix, ternario (PTQ1 convertido a Q2_K/Q3_K) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (llama.cpp); incluye mmproj para el codificador visual |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer con atención híbrida, según los tags de la publicación, y un módulo MTP (multi-token prediction) que la model card indica que no ha sido modificado durante la abliteración. La componente multimodal se materializa en un proyector visual (mmproj) que se carga por separado en llama.cpp, lo que permite entrada de imagen junto con texto. La ventana de contexto nativa declarada es de 262.144 tokens, ampliable a 1.048.576 mediante escalado YaRN con factor 4.

El proceso de entrenamiento original del Qwen3.8-27B no se detalla en la información proporcionada: no se especifican el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí se documenta es el post-procesado: la abliteración se aplica mediante la técnica de eliminación de rechazos con transformers (remove-refusals-with-transformers), un método de prueba de concepto que interviene sobre un conjunto reducido de pesos (token_embd, output, ffn_down, ssm_out, attn_output). En las series más recientes solo se abliteran las capas 22 a 52 (indexación desde 0), y en la serie UD las capas 17 a 52, preservando las primeras capas para conservar capacidades del modelo original.

Una innovación técnica destacable es la cuantización no estándar de las variantes K_L: los pesos objetivo de la abliteración se elevan a Q8_0 (o BF16 en Q8_0_L) mientras el resto se cuantiza agresivamente, de modo que, por ejemplo, Q2_K_L puede ocupar más que Q3_K o Q4_K. Las variantes ternarias provienen de prism-ml/Ternary-Bonsai-2-27B-gguf y requieren los kernels de atención híbrida ternaria del fork PrismML-Eng/llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado image-text-to-text.
- Procesamiento de imágenes mediante el proyector visual (mmproj) cargado junto al modelo en llama.cpp.
- Razonamiento extendido sobre contextos muy largos, hasta 1.048.576 tokens con YaRN.
- Modo de pensamiento (thinking mode) heredado de la familia Qwen3, con etiquetas think en las respuestas.
- Respuestas sin rechazos por contenido, fruto de la abliteración (comportamiento "uncensored").
- Soporte de tool calling y function calling a través de la plantilla Jinja (flag --jinja en llama-server).
- Ejecución en dispositivo (on-device) gracias a las variantes de 2 bits y ternarias.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: con 1.048.576 tokens de ventana mediante YaRN, el modelo puede mantener conversaciones o analizar documentos extensos sin truncar, útil en atención al cliente con historial completo o análisis de contratos.
- Procesamiento de documentos escaneados con imagen: el pipeline image-text-to-text y el proyector visual permiten extraer información de capturas, formularios o diagramas junto a instrucciones textuales.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar el efecto de la eliminación de rechazos sobre el comportamiento del modelo y comparar capas abliteradas frente a no abliteradas.
- Despliegue en dispositivo con cuantización ternaria: las variantes de 2 bits y ternarias, ejecutadas con el fork PrismML-Eng/llama.cpp, permiten probar inferencia de un modelo de 27B en hardware con memoria limitada.
- Generación de código asistida con tool calling: la plantilla Jinja y el soporte de function calling permiten integrar el modelo en pipelines que invocan herramientas externas, compiladores o linters.
- Evaluación comparativa de cuantizaciones: las series UD, GSQ-RCO, Swift y Underdog-Saluki permiten medir el impacto de distintas estrategias de cuantización y de abliteración parcial sobre la calidad de respuesta.
- Prototipado multimodal en local: con llama-server y el mmproj en BF16, un equipo con dos RTX 6000 Pro puede servir el modelo completo con contexto de 1M tokens para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 54,6 GB solo para pesos (27,3 mil millones de parámetros a 2 bytes), más el proyector visual y la caché KV; la model card cita dos RTX 6000 Pro para BF16 con contexto de 1M tokens.
- VRAM estimada para Q8_0: en torno a 27 GB de pesos; para Q4_K: unos 14-16 GB; para Q2_K y variantes ternarias: aproximadamente 7-9 GB, aunque Q2_K_L puede superar a Q3_K y Q4_K por la elevación de pesos a Q8_0.
- GPU recomendadas: A100 80 GB o H100 para BF16 con contexto largo; RTX 6000 Pro (48 GB) en configuración doble para el caso documentado; RTX 4090 (24 GB) para Q8_0 o Q4_K con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantizaciones Q4_K o inferiores, y en GPUs de 8-12 GB con las variantes de 2 bits o ternarias, a costa de calidad.
- Opciones de despliegue: llama.cpp y llama-server (documentado), con soporte de --jinja, --rope-scaling yarn y caché KV en bf16; las variantes ternarias exigen el fork PrismML-Eng/llama.cpp y no funcionan en llama.cpp estándar. La librería declarada es transformers, por lo que también es posible cargar safetensors con esa librería.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Rawamodel (este) | 27,3 mil millones | 262.144 nativo / 1.048.576 con YaRN | Apache 2.0 | safetensors, GGUF | Abliterated, multimodal, múltiples series derivadas |
| Qwen/Qwen3.8-27B | 27,3 mil millones | 262.144 nativo | Apache 2.0 | safetensors, GGUF | Modelo base sin abliterar; referencia de calidad |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF | 27,3 mil millones | 262.144 nativo / 1.048.576 con YaRN | Apache 2.0 | GGUF | Fuente directa de la model card; misma técnica de abliteración |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27,3 mil millones | no disponible | no disponible | GGUF ternario | Origen de las variantes ternarias; requiere fork de llama.cpp |

## Limitaciones y advertencias

- La abliteración elimina los rechazos de forma deliberada; el modelo puede generar contenido dañino, ilegal o sexualmente explícito sin filtros, lo que lo hace inadecuado para producción sin moderación externa.
- Al ser una prueba de concepto ("crude, proof-of-concept"), no hay garantías de estabilidad ni de calidad frente al modelo base; las series con abliteración parcial (capas 17-52 o 22-52) pueden presentar comportamientos inconsistentes.
- Riesgo elevado de alucinación, especialmente en las cuantizaciones de 2 bits y ternarias, donde la pérdida de precisión es significativa.
- Las variantes ternarias solo funcionan con el fork PrismML-Eng/llama.cpp; el llama.cpp estándar fallará al cargarlas.
- La cuantización K_L no es estándar: los tamaños de archivo no siguen el orden habitual y Q2_K_L puede ser mayor que Q3_K o Q4_K, lo que complica la planificación de almacenamiento y memoria.
- El repositorio ocupa 865,3 GB, por lo que la descarga completa es inviable en la mayoría de entornos; conviene descargar solo la variante necesaria.
- El modelo no declara idiomas soportados; el rendimiento en castellano no está verificado.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterated puede contravenir políticas de plataformas o normativas locales sobre contenido generado.
- El contexto de 1M tokens depende de YaRN y de parámetros de servidor concretos (rope-scale 4, yarn-orig-ctx 262144); sin esa configuración la ventana efectiva es de 262.144 tokens.
- La fecha de creación del repositorio (2026-12-07) y el nombre del modelo base (Qwen3.8-27B) deben verificarse contra fuentes oficiales antes de usarlo como referencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rawalovely67/Rawamodel
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Model card de origen (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Técnica de abliteración (remove-refusals-with-transformers): https://github.com/Sumandora/remove-refusals-with-transformers
- Cuantizaciones Unsloth del modelo base: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Variantes ternarias (prism-ml): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork de llama.cpp con kernels ternarios: https://github.com/PrismML-Eng/llama.cpp
- Cuantizaciones GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Serie Swift (ukisai): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Serie Underdog-Saluki (ConwayResearch): https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
