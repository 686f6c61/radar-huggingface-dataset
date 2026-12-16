# richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-code-GGUF

## Resumen

`richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-code-GGUF` es una cuantización en formato GGUF de un derivado "abliterated" (sin censura) del modelo Qwen2.5-Coder-14B-Instruct de Alibaba. El autor, richardyoung, aplica una técnica de "abliteration" con un factor de escala 1x sobre el modelo base para eliminar los mecanismos de rechazo, y posteriormente publica versiones cuantizadas con imatrix para su uso en llama.cpp y Ollama.

El modelo conserva la arquitectura transformer densa del Qwen2.5-Coder-14B original, con aproximadamente 14.770 millones de parámetros y una ventana de contexto de 32.768 tokens (característica del Qwen2.5). Está orientado a generación de código y texto en inglés, y su relevancia radica en ofrecer una alternativa sin restricciones de contenido para investigación en seguridad, evaluación de sesgos y experimentación con modelos abliterated, aunque con las advertencias éticas y de licencia que ello implica.

El repositorio tiene acceso restringido (gated) en Hugging Face, lo que requiere aceptar condiciones antes de la descarga. El tamaño total del repositorio es de 55,5 GB, lo que indica la presencia de múltiples cuantizaciones GGUF de distintos niveles de precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-Coder) |
| Parametros totales | 14.770.033.664 (~14,77 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5) |
| Tipos de cuantizacion | GGUF con imatrix (múltiples niveles en el repo) |
| Idiomas soportados | Inglés (en) según metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-14B-Instruct, un transformer denso desarrollado por Alibaba, entrenado sobre un corpus masivo de código y texto en inglés con técnicas de instrucción (SFT y RLHF/DPO). La variante "heretic1x" aplica una técnica de abliteration que modifica los pesos de las capas de atención y MLP para suprimir la dirección de rechazo, reduciendo la tendencia del modelo a negarse a responder solicitudes. El factor "1x" indica una intensidad de abliteration estándar.

La cuantización GGUF se realiza con imatrix (importance matrix), una técnica que mejora la fidelidad de la cuantización al ponderar los pesos según su importancia en la activación, lo que permite niveles de compresión más agresivos (como Q4_K_M o Q5_K_M) con menor pérdida de calidad. No se dispone de información sobre el número exacto de tokens de entrenamiento ni la composición del dataset en la información proporcionada.

## Capacidades

- Generación de texto y código en inglés, con capacidad de razonamiento y matemáticas heredada de Qwen2.5-Coder.
- Soporte de tool calling y function calling (característica del modelo Instruct original).
- Capacidad de agentes y razonamiento multi-paso, aunque la abliteration puede afectar la coherencia en tareas que requieren rechazo de contenido dañino.
- Capacidades multilingües limitadas: los metadatos indican solo inglés, aunque el modelo base Qwen2.5 soporta múltiples idiomas; la abliteration puede degradar el rendimiento en idiomas no ingleses.
- Modo "uncensored": elimina los mecanismos de rechazo, lo que permite generar contenido que el modelo original bloquearía.
- No se mencionan capacidades de visión, audio ni thinking mode en la información disponible.

## Casos de uso

- **Investigación en seguridad de IA**: evaluar cómo la abliteration afecta la tendencia del modelo a generar contenido dañino, sesgos o alucinaciones, comparando con el modelo original.
- **Generación de código en entornos controlados**: el modelo puede asistir en tareas de programación (autocompletado, refactorización, explicación de código) en pipelines internos donde se requiere ausencia de rechazos por contenido sensible (por ejemplo, código de seguridad ofensiva en un laboratorio).
- **Red teaming y pruebas de penetración**: generar payloads, scripts de explotación o documentación técnica que el modelo original rechazaría, para evaluar defensas en un entorno autorizado.
- **Análisis de sesgos y alineación**: estudiar cómo la eliminación de la dirección de rechazo afecta la coherencia, la veracidad y la utilidad del modelo en tareas benignas.
- **Despliegue local con llama.cpp/Ollama**: al estar en GGUF, puede ejecutarse en hardware consumer (por ejemplo, RTX 4090 con cuantización Q4_K_M) para experimentación sin conexión.
- **Generación de texto creativo sin restricciones**: producción de narrativa o diálogos que el modelo original filtraría por contenido sensible, en contextos de investigación artística o literaria.
- **Fine-tuning posterior**: servir como base para experimentos de ajuste fino en dominios específicos donde se necesita un modelo sin sesgo de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No se dispone de datos de MMLU, HumanEval, GSM8K ni comparativas con el modelo original en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia**: para 14,77 B parámetros, en cuantización Q4_K_M se requieren aproximadamente 9-10 GB de VRAM; en Q5_K_M, 11-12 GB; en Q8_0, 16-17 GB; en FP16, ~30 GB.
- **GPU recomendadas**: RTX 4090 (24 GB) puede ejecutar Q8_0 o Q6_K; RTX 3090 (24 GB) similar; A100 (40/80 GB) para FP16 o cuantizaciones altas; H100 para despliegue de alta concurrencia.
- **Cabe en consumer GPU**: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) con Q4_K_M, y en GPUs de 12 GB con cuantizaciones más agresivas (Q3_K_M).
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, text-generation-webui; también compatible con vLLM si se convierte a safetensors, aunque el formato GGUF está orientado a llama.cpp.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada. En RTX 4090 con Q4_K_M, se espera un throughput de decenas de tokens por segundo, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-14B-Instruct (original) | 14,77 B | 32.768 | Apache 2.0 | Público | Modelo base sin abliteration, con rechazo de contenido |
| richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-code-GGUF | 14,77 B | 32.768 | Apache 2.0 | Gated | Variante abliterated en GGUF |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | 32.768 | Apache 2.0 | Público | Menor tamaño, menor VRAM, menor rendimiento |
| DeepSeek-Coder-33B-Instruct | 33 B | 16.384 | DeepSeek License | Público | Mayor tamaño, requiere más VRAM, contexto menor |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos**: la abliteration puede amplificar sesgos y reducir la capacidad del modelo para rechazar contenido dañino, lo que aumenta el riesgo de generar respuestas tóxicas o inseguras.
- **Riesgo de alucinación**: como todo modelo de lenguaje, puede inventar información; la abliteration no corrige este problema y puede agravarlo al eliminar la cautela en respuestas.
- **Limitaciones de contexto e idioma**: el contexto es de 32.768 tokens, adecuado para muchas tareas pero limitado para documentos muy extensos; el soporte multilingüe puede estar degradado respecto al modelo original.
- **Restricciones de licencia**: la licencia Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) y el uso de un modelo abliterated puede conllevar responsabilidades legales y éticas según la jurisdicción.
- **Caveats para producción**: no se recomienda su uso en aplicaciones orientadas al público sin filtros adicionales; la abliteration puede afectar la coherencia en tareas que requieren juicio ético; el rendimiento en benchmarks no está verificado.
- **Acceso gated**: requiere aceptar condiciones en Hugging Face, lo que puede limitar su disponibilidad para despliegues automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-code-GGUF
- Modelo base (no GGUF): https://huggingface.co/richardyoung/Qwen2.5-Coder-14B-Instruct-heretic1x-code
- Paper de referencia (arxiv:2612.06691): https://arxiv.org/abs/2612.06691
- Qwen2.5-Coder (modelo original): https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
