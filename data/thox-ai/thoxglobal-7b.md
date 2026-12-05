# Thox-ai/ThoxGlobal-7B

## Resumen

ThoxGlobal-7B es un ajuste fino mediante LoRA (rango 8) del modelo Qwen2.5-7B-Instruct, publicado por Thox-ai como adaptador PEFT en safetensors junto con un GGUF cuantizado en Q4_K_M dentro del mismo repositorio. El modelo se presenta como el asistente multilingüe de la familia THOX, orientado a despliegues locales y on-device a través de ThoxOS, Ollama y la malla MeshStack. Con 7.615.616.512 parámetros totales (heredados del modelo base), el peso del adaptador es de apenas 80,8 MB, mientras que el GGUF completo ocupa 4,68 GB.

El problema que resuelve es el de ofrecer un asistente conversacional ejecutable en hardware de consumo sin depender de servicios en la nube, manteniendo las capacidades del Qwen2.5-7B-Instruct subyacente. La relevancia actual radica en su doble vía de carga: como adaptador sobre el modelo base con Transformers + PEFT, o como GGUF listo para Ollama y llama.cpp, lo que elimina el paso intermedio de conversión. La licencia Apache-2.0 y el acceso público sin gating facilitan su adopción.

No obstante, conviene señalar que la model card no aporta detalles sobre la composición del dataset de ajuste, el número de tokens de entrenamiento ni resultados de evaluación, y que el repositorio apenas acumula 260 descargas y ningún "like", lo que sugiere una adopción todavía incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct) con adaptador LoRA de rango 8 |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 32.768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | Q4_K_M (GGUF incluido); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Ingles (declarado en la model card); el tag "multilingual" aparece pero no se detallan idiomas adicionales |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) y GGUF Q4_K_M (build completo) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parámetros con atención por ventanas deslizantes y mecanismos estándar de atención causal. Sobre esa base, THOX aplicó un ajuste fino supervisado (SFT) mediante LoRA de rango 8, cuyos pesos resultantes se publican como adaptador PEFT. El repositorio incluye tanto `adapter_model.safetensors` (80,8 MB) como el GGUF `thoxglobal-7b-Q4_K_M.gguf` (4,68 GB), generado por THOX a partir del modelo fusionado.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas propias más allá del empaquetado del adaptador y el GGUF en un único repositorio. El tokenizador también se incluye en el repositorio.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y respuesta a instrucciones, con el estilo de alineación del modelo base.
- Capacidades multilingües declaradas mediante el tag "multilingual", aunque la model card solo lista inglés como idioma oficial.
- Ejecución local on-device mediante Ollama (`ollama run Thox-ai/thoxglobal-7b`) y llama.cpp.
- Carga como adaptador PEFT sobre el modelo base con Transformers.
- Integración con superficies de chat y agentes de ThoxOS a través del endpoint local de Ollama.
- Compartición entre nodos de una malla MeshStack desde un único nodo.
- No se documentan explícitamente capacidades de tool calling, function calling, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistente conversacional local en escritorio: el GGUF Q4_K_M de 4,68 GB permite ejecutar el modelo en un portátil o torre con GPU de consumo mediante Ollama, sin conexión a internet ni envío de datos a terceros.
- Chat integrado en ThoxOS: el modelo sirve las superficies de chat y agentes del sistema operativo a través del endpoint local de Ollama, actuando como motor de conversación por defecto.
- Despliegue distribuido en malla MeshStack: un único nodo puede alojar el modelo y compartirlo con el resto de nodos de la malla, reduciendo la huella de hardware total.
- Prototipado rápido con adaptador: investigadores que ya trabajan con Qwen2.5-7B-Instruct pueden adjuntar el adaptador LoRA de 80,8 MB sobre su copia del modelo base para comparar el comportamiento ajustado sin descargar pesos completos adicionales.
- Procesamiento de texto en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, es adecuado para borradores, resúmenes o clasificación de documentos sensibles que no deben salir de la infraestructura propia.
- Evaluación comparativa de ajustes LoRA: sirve como caso de estudio de un SFT de rango 8 sobre un modelo de 7B, útil para medir el impacto de un adaptador pequeño frente al modelo base en tareas conversacionales.
- Generación de contenido asistida en inglés: dado el soporte declarado de inglés y la licencia Apache-2.0, puede integrarse en herramientas de redacción o atención al cliente en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas con el modelo base u otros modelos.

## Requisitos de hardware

- VRAM estimada para el GGUF Q4_K_M: en torno a 5-6 GB, suficiente para GPUs de consumo con 8 GB o más.
- VRAM para el adaptador sobre el modelo base en precisión completa (fp16): aproximadamente 15-16 GB, requiriendo GPUs como A100 40 GB, H100 o RTX 4090 (24 GB).
- GPUs de consumo compatibles: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 para el GGUF; las de 8 GB pueden funcionar con Q4_K_M si se limita el contexto.
- Despliegue: Ollama (vía `ollama run Thox-ai/thoxglobal-7b`), llama.cpp (`llama-cli`), y Transformers + PEFT para el adaptador. No se documenta soporte explícito de vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxGlobal-7B | 7,6B (adaptador LoRA rango 8) | No disponible | Apache-2.0 | Público, sin gating, con GGUF incluido | Ajuste SFT sobre Qwen2.5-7B-Instruct; sin benchmarks publicados |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens (hasta 131.072 con configuración) | Apache-2.0 | Público en Hugging Face | Modelo base; ampliamente evaluado y con benchmarks publicados |
| Mistral-7B-Instruct | 7,2B | 32.768 tokens | Apache-2.0 | Público en Hugging Face | Alternativa de 7B con ecosistema maduro y benchmarks públicos |
| Llama-3.1-8B-Instruct | 8,0B | 128.000 tokens | Llama 3.1 Community License | Público con aceptación de licencia | Contexto mucho mayor; licencia con restricciones de uso comercial |

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia medida de que el ajuste LoRA mejore al modelo base, por lo que su rendimiento real es incierto.
- La model card declara únicamente inglés como idioma, pese al tag "multilingual"; el soporte real de otros idiomas no está verificado.
- Riesgo de alucinación inherente a los modelos de 7B, sin datos de evaluación que lo cuantifiquen.
- Sesgos potenciales heredados del dataset de preentrenamiento y ajuste de Qwen2.5, no documentados por el autor.
- El ajuste se realizó con SFT; no se menciona RLHF ni DPO, lo que puede limitar la calidad de alineación frente al modelo base.
- Adopción muy baja (260 descargas, 0 likes) y creado en 2026: ecosistema y soporte comunitario prácticamente inexistentes.
- La licencia Apache-2.0 cubre el ajuste y las adiciones de THOX, pero el uso comercial debe verificar también los términos del modelo base Qwen2.5-7B-Instruct.
- La model card incluye notas del fundador sobre "libertad creativa" y ausencia de restricciones, lo que sugiere que el modelo puede no tener salvaguardas adicionales; conviene evaluar su comportamiento en producción.
- No se documentan capacidades de tool calling, agentes multi-paso ni modo de razonamiento, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxGlobal-7B
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Ejecución en Ollama: `ollama run Thox-ai/thoxglobal-7b` (referencia en la model card)
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios adicionales ni demos.
