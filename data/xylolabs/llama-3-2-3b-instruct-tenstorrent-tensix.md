# Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix

## Resumen

Llama-3.2-3B-Instruct-Tenstorrent-Tensix es una versión cuantizada del modelo Llama-3.2-3B-Instruct de Meta, adaptada por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura y los pesos del original, pero transforma las capas de atención y MLP a formatos de coma flotante por bloques (bfloat4_b y bfloat8_b) propios del hardware Tensix, lo que reduce el tamaño del checkpoint y permite su despliegue en aceleradores especializados.

El modelo base es un transformer decoder-only de 3.200 millones de parámetros con una ventana de contexto de 128.000 tokens, entrenado por Meta con datos multilingües y ajustado por instrucciones. Esta variante de Xylolabs no reentrena ni modifica el comportamiento del modelo: solo cambia la representación numérica de los pesos para que el hardware de Tenstorrent pueda procesarlos de forma nativa.

La relevancia de esta ficha es doble: por un lado, permite evaluar el impacto de la cuantización BFP4/BFP8 sobre la calidad del modelo (medida en divergencia KL frente a BF16); por otro, sirve como referencia para quienes despliegan modelos Llama en aceleradores Tenstorrent en lugar de GPU convencionales. El repositorio incluye dos carpetas de formato (bfp4 y bfp8) y scripts de empaquetado y verificación para el hardware Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), pesos cuantizados a formatos block-floating-point (BFP4/BFP8) para Tensix |
| Parametros totales | 3.200 millones (3B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama-3.2-3B-Instruct) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención y MLP; resto en bf16 |
| Idiomas soportados | Inglés (en) y coreano (ko), según los tags del repositorio |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors, con carpetas separadas bfp4/ y bfp8/; scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo base Llama-3.2-3B-Instruct es un transformer decoder-only con atención causal estándar, 3.200 millones de parámetros y contexto de 128.000 tokens, entrenado por Meta con un corpus multilingüe y posteriormente ajustado por instrucciones (SFT) y optimizado con técnicas de alineación (RLHF/DPO según la práctica habitual de Meta para la familia Llama 3.2). Esta variante de Xylolabs no introduce cambios arquitectónicos ni reentrena: parte de los pesos oficiales y los cuantiza.

La innovación técnica está en la cuantización a block-floating-point (BFP) propia de Tensix. En lugar de usar una escala por tensor o por canal, BFP agrupa valores en bloques y comparte un exponente por bloque, lo que encaja con la unidad de cómputo del NPU. Las capas de atención y MLP se almacenan en bfloat4_b o bfloat8_b, mientras que el resto de parámetros permanece en bf16. La model card reporta la divergencia KL media frente a BF16: 0,0442 para BFP4 y 0,0008 para BFP8, lo que cuantifica la pérdida de fidelidad de cada formato. También se incluye una comparación con Q4_K_M de llama.cpp (KL 0,0315), lo que sitúa a BFP4 ligeramente por encima en error y a BFP8 muy por debajo.

## Capacidades

- Generación de texto conversacional y ajuste por instrucciones, heredado del modelo base Llama-3.2-3B-Instruct.
- Razonamiento de propósito general y respuesta a preguntas en inglés y coreano.
- Generación de código y tareas básicas de programación (capacidad del modelo base, no evaluada específicamente en esta variante).
- Soporte de plantilla de chat (apply_chat_template) con roles system/user/assistant.
- Ejecución en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante empaquetado BFP y verificación de rejilla.
- Compatibilidad con Transformers para inferencia en GPU/CPU usando los pesos cuantizados cargados como bfloat16.
- No se documentan capacidades de visión, audio, tool calling nativo ni modo thinking en la información disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el formato BFP4/BFP8 permite ejecutar Llama-3.2-3B en NPUs Wormhole o Blackhole, reduciendo el tamaño del checkpoint a 2,374 GB (BFP4) o 3,783 GB (BFP8) frente a 6,42 GB en BF16, lo que facilita la carga en memoria del dispositivo.
- Evaluación de cuantización en producción: los valores de divergencia KL permiten decidir entre BFP4 (mayor compresión, KL 0,0442) y BFP8 (mayor fidelidad, KL 0,0008) según la tolerancia del caso de uso.
- Asistentes conversacionales en inglés o coreano: el modelo mantiene la plantilla de chat y el ajuste por instrucciones del original, adecuado para bots de atención al cliente con contexto moderado.
- Prototipado en hardware no-GPU: equipos que trabajan con placas Tenstorrent pueden usar este checkpoint para validar pipelines de inferencia sin depender de CUDA.
- Generación de código asistida en entornos con recursos limitados: el tamaño de 3B y la ventana de 128k permiten incluir archivos completos en el contexto para tareas de autocompletado o revisión.
- Investigación en formatos numéricos: los scripts pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y verificar la rejilla de cuantización, útil para estudiar el impacto de BFP frente a otras cuantizaciones (Q4_K_M, etc.).
- Inferencia en CPU/GPU con Transformers: aunque el destino es Tensix, los pesos pueden cargarse con dtype bfloat16 y device_map auto para pruebas rápidas en hardware convencional.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El único dato cuantitativo es la divergencia KL media frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| bfp4/ | 2,374 | 0,0442 |
| bfp8/ | 3,783 | 0,0008 |
| bf16 (original) | 6,42 | 0 |
| Q4_K_M (llama.cpp) | 2,019 | 0,0315 |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: aproximadamente 6-7 GB en bf16 (3B parámetros), 4-5 GB en BFP8 y 3-4 GB en BFP4, considerando overhead de activaciones y contexto.
- GPU recomendadas para pruebas en Transformers: RTX 4090, RTX 3090, A100, H100; el modelo cabe en GPUs de consumo con 8 GB o más en bf16.
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (Tensix), para las que se han generado los formatos BFP4/BFP8.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, así como en GPUs con 8 GB usando cuantización adicional.
- Opciones de despliegue: Transformers (con dtype bfloat16 y device_map auto), scripts propios pack_tensix.py y verify_grid.py para Tensix; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI en esta variante.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix | 3B | 128k | BFP4/BFP8 para Tensix | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128k | BF16 (safetensors) | Llama 3.2 Community | Hugging Face |
| Llama-3.2-3B-Instruct en Q4_K_M (llama.cpp) | 3B | 128k | GGUF Q4_K_M | Llama 3.2 Community | Hugging Face / llama.cpp |
| Llama-3.2-1B-Instruct | 1B | 128k | BF16 | Llama 3.2 Community | Hugging Face |

La comparación directa más relevante es con el modelo base sin cuantizar y con la versión Q4_K_M de llama.cpp, ya que la model card aporta la KL de ambos. Frente a Q4_K_M (KL 0,0315), BFP4 presenta mayor error (0,0442) y BFP8 mucho menor (0,0008), con tamaños intermedios. No se dispone de benchmarks de tareas para comparar calidad downstream.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL de 0,0442 frente a BF16, superior a la de Q4_K_M de llama.cpp (0,0315); puede degradar tareas sensibles a precisión numérica.
- El modelo está pensado para hardware Tenstorrent Tensix; fuera de ese hardware se ejecuta como un Llama-3.2-3B cuantizado estándar, sin aprovechar las ventajas del formato BFP.
- Idiomas soportados limitados a inglés y coreano según los tags; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a un modelo de 3B, especialmente en tareas de razonamiento complejo o conocimiento factual extenso.
- Licencia Llama 3.2 Community: restricciones de uso comercial, obligación de incluir aviso "Built with Llama" y cumplimiento de la Acceptable Use Policy.
- Los scripts pack_tensix.py y verify_grid.py están bajo Apache 2.0, pero los pesos mantienen la licencia Llama 3.2.
- No se documentan capacidades de tool calling, agentes, visión ni modo thinking; no asumir su disponibilidad.
- El repositorio tiene muy pocas descargas (114) y ningún like, lo que indica escasa validación comunitaria.
- La fecha de creación (2026-11-17) y actualización (2026-12-04) son posteriores a la información de benchmarks habitual; verificar compatibilidad con versiones actuales de Transformers y tt-metal.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de código tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas (pack_tensix.py, verify_grid.py): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia Llama 3.2: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix/blob/main/LICENSE
