# Xylolabs/Qwen3-8B-Base-GGUF

## Resumen

Xylolabs/Qwen3-8B-Base-GGUF es una cuantización GGUF del modelo base Qwen3-8B-Base, desarrollado originalmente por el equipo Qwen de Alibaba. El modelo original es un transformer denso de 8.190.735.360 parámetros (8,19 mil millones) entrenado para generación de texto y continuación de secuencias, sin ajuste por instrucciones (es un modelo base, no un modelo conversacional afinado con RLHF). Este repositorio concreto lo publica Xylolabs, un tercero que convierte y cuantiza los pesos BF16 originales a formato GGUF para su uso con llama.cpp.

El problema que resuelve esta versión es la portabilidad: el modelo original en BF16 ocupa aproximadamente 16 GB, mientras que esta cuantización Q4_K_M ocupa 5,028 GB, lo que permite ejecutarlo en GPU de consumo (RTX 4090, RTX 3090) y en equipos con memoria unificada (Mac Studio, DGX Spark). La cuantización se ha realizado con técnicas de GPTQ con Hessiano completo por bloques (Full-Hessian Block-OBS + Intra-Block GPTQ), según indica el autor, y reporta una divergencia KL media de 0,01665 frente a los pesos de referencia BF16.

Es relevante ahora porque el ecosistema Qwen3 ha generado mucho interés por su relación calidad/tamaño y su contexto largo, y porque las cuantizaciones GGUF de calidad son la vía principal para desplegar estos modelos en entornos sin infraestructura de datacenter. Este repositorio se actualizó por última vez en diciembre de 2026 con una mejora de la cuantización Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), no MoE |
| Parametros totales | 8.190.735.360 (8,19 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens (según tabla de hardware del autor) |
| Tipos de cuantizacion | Q4_K_M (único fichero publicado); referencia a otros ficheros de mradermacher añadidos el 2026-11-30 |
| Idiomas soportados | en, ko (según metadatos del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero Qwen3-8B-Base-Q4_K_M.gguf, 5,028 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B-Base es un transformer denso de 8,19 mil millones de parámetros desarrollado por el equipo Qwen. Al tratarse de una cuantización, la arquitectura es idéntica a la del modelo original; este repositorio no introduce cambios estructurales, solo la conversión de pesos BF16 a GGUF y su cuantización a Q4_K_M. El proceso de cuantización emplea, según el autor, Full-Hessiano Block-OBS combinado con GPTQ intra-bloque, con calibración mediante imatrix (la etiqueta `imatrix` aparece en los tags del repositorio).

No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. Al ser un modelo base (`base-model` en los tags), se entiende que no ha sido afinado para seguir instrucciones ni para conversación, y que su uso previsto es la continuación de texto y el ajuste fino posterior por parte del usuario. El informe técnico de referencia es el Qwen3 Technical Report (arXiv:2505.09388), que documenta los detalles del entrenamiento original.

## Capacidades

- Generación de texto y continuación de secuencias: el modelo está diseñado para completar prefijos de texto, tal como indica el autor con el ejemplo `llama-completion -f prompt.txt -no-cnv`.
- Modelo base, no instruido: no incluye plantilla de chat ni ajuste conversacional; no se debe esperar un comportamiento de asistente sin un ajuste fino previo.
- Capacidades multilingües limitadas según metadatos: inglés (en) y coreano (ko) declarados en el repositorio.
- Soporte de tool calling / function calling: no disponible en un modelo base sin ajuste específico.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; requeriría ajuste fino o prompting estructurado.
- Modo thinking, visión o audio: no disponible en esta variante (el modelo base Qwen3-8B-Base no incluye estas capacidades en la información proporcionada).
- Ejecución local con llama.cpp: compatible con el binario `llama-completion` del repositorio ggml-org/llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior).

## Casos de uso

- Ajuste fino específico de dominio: al ser un modelo base de 8,19 mil millones de parámetros con licencia Apache 2.0, es adecuado como punto de partida para fine-tuning supervisado en tareas concretas (clasificación, extracción, generación especializada) sin restricciones de uso comercial.
- Generación de texto a gran escala en local: con 5,028 GB en Q4_K_M cabe en una RTX 4090 o RTX 3090 de 24 GB y permite desplegar generación de texto por lotes en estaciones de trabajo sin GPU de datacenter.
- Prototipado e investigación en entornos con memoria unificada: equipos como Mac Studio o DGX Spark (128 GB unificados) pueden ejecutar el modelo con contexto de 32K, útil para experimentos de continuación de documentos largos.
- Evaluación de cuantizaciones: el repositorio publica métricas de divergencia KL y top-1 frente a BF16 (WikiText-2 KL 0,022178, top-1 91,779 %; held-out KL 0,011114, top-1 94,539 %), lo que lo convierte en un caso de estudio para comparar técnicas de cuantización.
- Generación de datos sintéticos para entrenamiento: un modelo base puede emplearse para producir corpus de continuación de texto que luego se filtren y se usen en pipelines de datos.
- Docencia y experimentación con llama.cpp: el tamaño reducido del fichero y la instrucción de ejecución con `llama-completion` facilitan demostraciones reproducibles en hardware de consumo.
- Inferencia en el borde (edge) con CPU: al ser GGUF, puede ejecutarse en CPU con llama.cpp cuando no hay GPU disponible, a costa de mayor latencia.

## Benchmarks y rendimiento

El autor solo publica métricas de fidelidad de la cuantización frente a los pesos BF16 de referencia, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Q4_K_M (5,028 GB) |
|---|---|
| WikiText-2 KL | 0,022178 |
| WikiText-2 top-1 | 91,779 % |
| Held-out KL | 0,011114 |
| Held-out top-1 | 94,539 % |
| KL media (actualización 2026-12-06) | 0,01665 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible para esta cuantización concreta. Para los resultados del modelo base original, debe consultarse el Qwen3 Technical Report.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,028 GB para el fichero Q4_K_M, más overhead de contexto KV; con 32K de contexto se recomienda reservar al menos 8-12 GB en total.
- GPU recomendadas: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y RTX 5090 con contexto de 32K según la tabla del autor.
- Memoria unificada: Mac Studio M5 Max / M5 Ultra (128-512 GB), DGX Spark (128 GB).
- Opciones de despliegue: llama.cpp (binario `llama-completion`, commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior); el repositorio incluye la etiqueta `endpoints_compatible`, lo que sugiere compatibilidad con endpoints de inferencia, aunque no se detalla el soporte en vLLM, TGI u Ollama en la información proporcionada.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-GGUF (este) | 8,19 mil M | 32K | GGUF Q4_K_M (5,028 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-Base (original) | 8,19 mil M | 32K (según reporte técnico) | safetensors BF16 (~16 GB) | Apache 2.0 | Hugging Face |
| Cuantizaciones de terceros (p. ej. mradermacher, añadidas el 2026-11-30) | 8,19 mil M | 32K | GGUF en varios niveles | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de capacidad para comparar el rendimiento frente a alternativas de la misma categoría en la información proporcionada. La comparación se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- Es un modelo base, no un asistente: no sigue instrucciones ni mantiene conversaciones de forma fiable sin ajuste fino o prompting específico.
- Idiomas declarados limitados a inglés y coreano en los metadatos; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje; al ser un modelo base, la generación puede derivar en contenido factualmente incorrecto sin mecanismos de verificación.
- La cuantización Q4_K_M introduce pérdida de fidelidad respecto a BF16 (KL media 0,01665); para tareas sensibles a la precisión puede ser preferible usar los pesos originales en BF16.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el aviso de licencia del repositorio y citar el Qwen3 Technical Report según indica el autor.
- El repositorio solo publica un fichero Q4_K_M; no hay variedad de niveles de cuantización en el momento de la consulta (los ficheros de mradermacher se añadieron como referencia externa).
- El contexto de 32K es el indicado en la tabla de hardware del autor; no se especifica si el modelo soporta extensiones tipo YaRN más allá de ese valor.
- Las fechas de creación y actualización del repositorio (noviembre y diciembre de 2026) deben tomarse como metadatos del autor; verificar la vigencia de los enlaces antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3-8B-Base
- Informe técnico Qwen3: https://arxiv.org/abs/2505.09388
- llama.cpp (commit referenciado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de la herramienta de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3-8B-Base-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3-8B-Base-GGUF/blob/main/LICENSE
