# Xylolabs/Qwen2.5-7B-Instruct-GGUF

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen2.5-7B-Instruct, publicada por el usuario Xylolabs. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de los pesos originales de Qwen (en BF16) a formato GGUF para su ejecución con llama.cpp. El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only de la familia Qwen2.5 desarrollada por Alibaba Cloud, con 7.615.616.512 parámetros totales y una ventana de contexto de 32K tokens.

Esta ficha se centra en la versión cuantizada distribuida por Xylolabs, que incluye un único fichero Q4_K_M de 4,683 GB. El interés de esta publicación radica en la cuantización con imatrix (etiqueta `imatrix` en los tags) y en la documentación de métricas de fidelidad frente a los pesos de referencia, lo que permite evaluar la pérdida de calidad introducida por la cuantización antes de desplegar el modelo en producción.

La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial. Los idiomas declarados en la model card son inglés y coreano, si bien el modelo base de Qwen2.5 soporta un conjunto más amplio de idiomas que la model card de esta cuantización no detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | Q4_K_M (único fichero publicado) |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only con atención causal estándar, sin mezcla de expertos ni mecanismos híbridos SSM. La model card de esta cuantización no detalla la composición del dataset de entrenamiento ni las fases de alineación del modelo original (RLHF/DPO); esa información corresponde al informe técnico de Qwen2.5, referenciado pero no reproducido aquí.

La aportación específica de esta publicación es la conversión a GGUF y la cuantización Q4_K_M con imatrix a partir de pesos de referencia en BF16. La model card reporta métricas de fidelidad de la cuantización frente a los pesos BF16: divergencia KL de 0,034830 sobre WikiText-2 (top-1 del 91,402%) y divergencia KL de 0,027718 en un conjunto held-out (top-1 del 92,353%). Estos valores cuantifican la degradación introducida por la cuantización, no el rendimiento absoluto del modelo.

## Capacidades

- Generación de texto conversacional en inglés y coreano, según los idiomas declarados.
- Instrucción y seguimiento de instrucciones multi-turno (modelo de la variante Instruct).
- Razonamiento y generación de código heredados del modelo base Qwen2.5-7B-Instruct (no detallados en la model card de esta cuantización).
- Compatibilidad con plantillas de chat mediante la opción `--jinja` de llama.cpp.
- Ejecución local en CPU y GPU mediante llama.cpp.
- No se documentan en la model card capacidades de tool calling, agentes, visión ni audio para esta cuantización concreta; deben consultarse en la model card del modelo base.

## Casos de uso

- Despliegue local en estaciones de trabajo: con un fichero Q4_K_M de 4,683 GB, el modelo cabe en GPU de consumo como la RTX 4090 o RTX 3090 (24 GB) dejando espacio para el contexto de 32K, lo que permite prototipar asistentes conversacionales sin infraestructura cloud.
- Asistente conversacional en inglés o coreano: el modelo está etiquetado como conversacional y soporta chat multi-turno mediante la plantilla Jinja de llama.cpp.
- Evaluación de cuantizaciones: las métricas KL y top-1 publicadas permiten comparar esta Q4_K_M con otras cuantizaciones del mismo modelo antes de elegir un fichero para producción.
- Inferencia en equipos con memoria unificada: la tabla de hardware de la model card contempla Mac Studio (M5 Max, M5 Ultra) y DGX Spark, lo que facilita su uso en portátiles y estaciones Apple Silicon.
- Experimentación académica con modelos de 7B: al ser Apache 2.0 y ejecutable con llama.cpp, sirve como base reproducible para estudios de cuantización y evaluación de fidelidad.
- Integración en pipelines de CI con llama.cpp: el binario `llama-cli` y el fichero GGUF permiten pruebas automatizadas de generación de texto sin dependencias de frameworks pesados.
- Prototipado de aplicaciones multilingües inglés-coreano: útil para demos de traducción o atención al cliente en esos dos idiomas, con la salvedad de que la model card no detalla el resto de idiomas del modelo base.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo se reportan métricas de fidelidad de la cuantización frente a los pesos BF16:

| Metrica | Conjunto | Valor |
|---|---|---|
| Divergencia KL | WikiText-2 | 0,034830 |
| Top-1 | WikiText-2 | 91,402% |
| Divergencia KL | Held-out | 0,027718 |
| Top-1 | Held-out | 92,353% |
| Tamano del fichero | Q4_K_M | 4,683 GB |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 4,683 GB; con contexto de 32K y overhead de llama.cpp se recomienda al menos 8-12 GB de VRAM para uso cómodo.
- GPU recomendadas según la model card: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 5090 y previsiblemente en GPUs con 8 GB o más, aunque la model card solo lista configuraciones de 24 GB en adelante.
- Memoria unificada: Mac Studio M5 Max / M5 Ultra (128-512 GB) y DGX Spark (128 GB).
- Opciones de despliegue: llama.cpp (build concreto enlazado en la model card), con `llama-cli -m Qwen2.5-7B-Instruct-Q4_K_M.gguf --jinja`. No se documentan otros runners (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-GGUF (esta ficha) | 7,6B | 32K | GGUF Q4_K_M | Apache 2.0 | Cuantización con imatrix y métricas KL publicadas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6B | 32K | safetensors BF16 | Apache 2.0 | Pesos de referencia sin cuantizar |
| Otras cuantizaciones GGUF de Qwen2.5-7B-Instruct | 7,6B | 32K | GGUF | Apache 2.0 | La model card referencia un BENCHMARKS.md con comparación frente a ficheros de terceros, no reproducido aquí |

No se dispone en la información proporcionada de datos de benchmarks de tareas que permitan comparar el rendimiento cualitativo con modelos de otros autores.

## Limitaciones y advertencias

- Sesgos: no documentados en la model card de esta cuantización; deben consultarse en la del modelo base.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 7B; no se aportan evaluaciones específicas.
- Idiomas: la model card declara solo inglés y coreano, aunque el modelo base Qwen2.5 soporta más idiomas; la cobertura real de esta cuantización no se detalla.
- Cuantización: la pérdida de fidelidad es medible (KL 0,0348 en WikiText-2, top-1 91,4%); para tareas sensibles a la precisión conviene evaluar con los pesos BF16.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen2.5-7B-Instruct por si hubiera condiciones adicionales.
- Despliegue: solo se documenta llama.cpp; no hay garantías de compatibilidad con vLLM, TGI u otros runners para este fichero concreto.
- Fecha de creación futura (2026-11-14) en los metadatos de Hugging Face; conviene verificar la vigencia de los enlaces y del build de llama.cpp referenciado.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF/blob/main/LICENSE
- Benchmarks de cuantización: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF/blob/main/BENCHMARKS.md
- Build de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gráfico de divergencia KL: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfico de top-1: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF/resolve/main/accuracy-top1-dark.png
