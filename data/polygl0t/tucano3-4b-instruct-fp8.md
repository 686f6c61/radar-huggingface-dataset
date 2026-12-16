# Polygl0t/Tucano3-4B-Instruct-FP8

## Resumen

Tucano3-4B-Instruct-FP8 es la versión cuantizada en FP8 (formato E4M3) de Tucano3-4B-Instruct, un modelo de lenguaje decoder-only de 3.765.198.336 parámetros desarrollado por Polyglot (Universidad de Bonn) y orientado principalmente al portugués, con soporte de inglés y código. Se construye a partir de Tucano3-4B-Base mediante ajuste supervisado (SFT) sobre aproximadamente 3,8 millones de conversaciones y posterior optimización de preferencias con APO sobre unas 340.000 parejas, lo que lo convierte en un modelo instructivo de chat sin modo de razonamiento.

La relevancia de esta ficha concreta reside en la cuantización: los pesos se han cuantizado en FP8 con escalas por bloques de 128×128 y escalas dinámicas de activación, manteniendo `lm_head` en BF16, lo que reduce el almacenamiento a unos 3,9 GB (aproximadamente la mitad que el checkpoint BF16). El modelo conserva la ventana de contexto de 32.768 tokens y un tokenizador diseñado específicamente para portugués, lo que mejora la eficiencia de tokenización en esa lengua frente a tokenizadores genéricos.

Arquitectónicamente es un transformer estándar con 36 capas, dimensión oculta de 2.560, MLP de 9.728, atención completa en todas las capas con GQA (32 cabezas de consulta y 8 de clave/valor) y vocabulario de 51.440 tokens con embeddings de entrada y salida compartidos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer (`Qwen3ForCausalLM`), 36 capas, hidden size 2.560, MLP 9.728, atención completa con GQA (32 Q / 8 KV, head dim 128) |
| Parametros totales | 3.765.198.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (RoPE linear scaling, factor 4, `rope_theta` = 1.000.000) |
| Tipos de cuantizacion | FP8 (E4M3, escalas de peso por bloques 128×128, escalas dinámicas de activación, `lm_head` en BF16); también existen versiones BF16 y GGUF (BF16, Q8_0, Q4_K_M) en repositorios separados |
| Idiomas soportados | Portugués (principal), inglés, código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), librería transformers; repo de 3,9 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 (`Qwen3ForCausalLM`) con 36 capas, dimensión oculta de 2.560, tamaño de MLP de 9.728 y atención completa en todas las capas usando Grouped Query Attention con 32 cabezas de consulta y 8 de clave/valor (head dim 128). El vocabulario es de 51.440 tokens con un tokenizador Tucano diseñado con foco en portugués, y los embeddings de entrada y salida están compartidos. La longitud de contexto alcanza 32.768 tokens mediante escalado lineal de RoPE con factor 4 y `rope_theta` de 1.000.000.

El entrenamiento parte de Tucano3-4B-Base y aplica primero SFT sobre aproximadamente 3,8 millones de conversaciones (dataset `Polygl0t/gigaverbo-v3-sft`) y después optimización de preferencias con APO sobre unas 340.000 parejas (dataset `Polygl0t/gigaverbo-v3-preferences`). No es un modelo de razonamiento y no genera trazas de razonamiento. La cuantización FP8 se realizó cargando el checkpoint BF16 con la receta fine-grained FP8 de Transformers (`FineGrainedFP8Config`), con bloques de peso 128×128 y escalas dinámicas de activación; la arquitectura, el tokenizador y los datos de entrenamiento no cambian respecto al original. Los registros de entrenamiento por paso y las especificaciones están publicados en el repositorio original.

## Capacidades

- Generación de texto y conversación multi-turno en portugués e inglés, con plantilla de chat estilo ChatML (`<|im_start|>role ... <|im_end|>`).
- Seguimiento de instrucciones y uso como asistente, tras SFT y optimización de preferencias con APO.
- Tokenización eficiente en portugués gracias al tokenizador Tucano.
- Ventana de contexto de 32.768 tokens, adecuada para documentos y conversaciones largas.
- Generación de código (el modelo declara soporte de código entre sus idiomas).
- No dispone de modo de razonamiento: no emite bloques de pensamiento ni trazas de razonamiento.
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.

## Casos de uso

- Atención al cliente en portugués: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto, lo que permite mantener el historial completo de una sesión y consultar documentación extensa sin truncar.
- Asistente de chat para usuarios lusófonos: con plantilla ChatML y ajuste instructivo sobre 3,8 millones de conversaciones, es adecuado para asistentes conversacionales generales en portugués con despliegue en GPU con soporte nativo de FP8.
- Procesamiento de documentos largos en portugués: resúmenes, extracción de información y preguntas sobre contratos, informes o artículos que quepan en la ventana de 32.768 tokens.
- Generación y revisión de código: el modelo cubre código entre sus idiomas declarados y puede integrarse en asistentes de programación, aunque sin capacidades documentadas de tool calling.
- Despliegue con vLLM en producción: la versión FP8 está pensada para vLLM (>=0.28.0) en GPUs con soporte nativo de FP8, reduciendo el almacenamiento a la mitad frente a BF16 y facilitando el servicio con text-generation-inference y endpoints compatibles.
- Evaluación e investigación en PLN portugués: los registros de entrenamiento por paso están publicados en el repositorio original, lo que facilita la reproducibilidad y el estudio de la cuantización FP8 frente al checkpoint BF16.
- Despliegue en entornos con llama.cpp: aunque esta ficha es FP8, el autor publica conversiones GGUF (BF16, Q8_0, Q4_K_M) en un repositorio separado para aplicaciones compatibles con llama.cpp.

## Benchmarks y rendimiento

La model card incluye resultados de evaluación en BF16 sobre nueve benchmarks en portugués para la familia Tucano3 instruct (0.5B, 1.5B y 4B), pero la tabla está truncada en la información proporcionada y no se dispone de las puntuaciones numéricas completas. Además, el autor indica explícitamente que los ficheros FP8 de este repositorio no se reevaluaron por separado: los resultados corresponden al checkpoint BF16 original.

| Modelo | Evaluación | Nota |
|---|---|---|
| Tucano3-4B-Instruct (BF16) | Nueve benchmarks en portugués (media simple) | Puntuaciones no disponibles en la información proporcionada (tabla truncada) |
| Tucano3-4B-Instruct-FP8 | No reevaluado | El autor remite a los resultados del checkpoint BF16 |

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo FP8 ocupa 3,9 GB, por lo que la carga de pesos requiere aproximadamente 4 GB de VRAM; con caché KV para 32.768 tokens y overhead de runtime, se recomienda al menos 8-12 GB para contextos largos.
- GPU recomendadas: GPUs con soporte nativo de FP8 (el autor indica que se ha probado con `vllm>=0.28.0` en GPUs con soporte nativo de FP8); para el checkpoint BF16 equivalente se necesitarían del orden de 8 GB solo para pesos.
- Cabe en GPU consumer: sí, en GPUs con soporte FP8 y al menos 8 GB de VRAM; para GPUs sin FP8 nativo, usar la versión GGUF (Q4_K_M) o BF16.
- Opciones de despliegue: vLLM (>=0.28.0) para FP8; transformers (cuantización con `transformers==5.24.1`, fine-grained FP8); llama.cpp y aplicaciones compatibles mediante el repo GGUF; text-generation-inference y endpoints compatibles según los tags del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Tucano3-4B-Instruct-FP8 | 3,77B | 32.768 | pt, en, código | Apache 2.0 | safetensors FP8 | Cuantización FP8 del instruct; sin modo de razonamiento |
| Tucano3-4B-Instruct | 3,77B | 32.768 | pt, en, código | Apache 2.0 | safetensors BF16 | Checkpoint original; evaluado en nueve benchmarks en portugués |
| Tucano3-4B-Instruct-GGUF | 3,77B | 32.768 | pt, en, código | Apache 2.0 | GGUF (BF16, Q8_0, Q4_K_M) | Conversiones para llama.cpp |
| Tucano3-1.5B-Instruct | no disponible | no disponible | pt, en | Apache 2.0 | no disponible | Miembro de la misma familia, evaluado en la misma tabla |

No se dispone de datos de benchmarks numéricos ni de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado principalmente en portugués, el rendimiento en otras lenguas puede ser inferior.
- Riesgo de alucinación: como modelo generativo sin modo de razonamiento ni verificación, puede producir contenido plausible pero incorrecto; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: la ventana es de 32.768 tokens; el soporte se declara para portugués, inglés y código, sin garantías para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con las obligaciones habituales de atribución y aviso de licencia.
- Caveats para producción: los resultados de evaluación publicados corresponden al checkpoint BF16 y no se ha reevaluado la versión FP8; la cuantización FP8 requiere GPUs con soporte nativo y vLLM >= 0.28.0; el modelo no emite trazas de razonamiento, por lo que no es adecuado para tareas que dependan de cadenas de pensamiento explícitas; no se documentan capacidades de tool calling ni de agentes.

## Enlaces

- Hugging Face (esta versión FP8): https://huggingface.co/Polygl0t/Tucano3-4B-Instruct-FP8
- Checkpoint BF16 original: https://huggingface.co/Polygl0t/Tucano3-4B-Instruct
- Conversiones GGUF: https://huggingface.co/Polygl0t/Tucano3-4B-Instruct-GGUF
- Modelo base: https://huggingface.co/Polygl0t/Tucano3-4B-Base
- Registros de entrenamiento: https://huggingface.co/Polygl0t/Tucano3-4B-Instruct/tree/main/logs
- Dataset SFT: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-sft
- Dataset de preferencias: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-preferences
- Paper referenciado en los tags: arxiv:2603.03543 (no se ha podido verificar el contenido en la información proporcionada)
