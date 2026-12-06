# sag-uniroma2/FrameLlama-3.1-8B-Instruct-FN17-Italian

## Resumen

FrameLlama-3.1-8B-Instruct-FN17-Italian es un ajuste fino supervisado del modelo meta-llama/Llama-3.1-8B-Instruct desarrollado por el grupo SAG de la Universidad de Roma Tor Vergata (sag-uniroma2). El modelo está especializado en semántica de marcos (frame semantics) de FrameNet 1.7 en italiano, y forma parte del estudio FrameLLaMA-Multilingual, publicado como Findings de EACL 2027. Su propósito dentro de ese trabajo es servir como condición monolingüe italiana para medir la transferencia cross-lingual frente a modelos entrenados solo en urdu o en los tres idiomas.

El modelo parte de la arquitectura Llama 3.1 (transformer decoder-only de 8.030 millones de parámetros) y aplica una adaptación LoRA de rango 8 sobre las proyecciones de self-attention, que después se fusiona con los pesos base. El entrenamiento se realiza sobre 275.900 instancias italianas construidas a partir de 1.221 marcos de FrameNet y 40 familias de tareas, con preguntas abiertas, de sí/no y de elección múltiple.

Su relevancia es fundamentalmente de investigación: no es un modelo de propósito general mejorado, sino una sonda controlada para estudiar cómo el idioma de los datos de entrenamiento en semántica de marcos afecta al razonamiento semántico cross-lingual, evaluado mediante inferencia de lenguaje natural (NLI) en inglés, italiano y urdu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste LoRA fusionado |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en la configuración de evaluación del paper (el modelo base soporta hasta 128K) |
| Tipos de cuantizacion | No especificados en la información disponible; al ser safetensors en bf16/fp16 es compatible con cuantización estándar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | Inglés, italiano y urdu (según la model card) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador LoRA fusionado en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un Llama 3.1-8B-Instruct denso, con la arquitectura estándar de transformer decoder-only de Meta (atención con RoPE, SwiGLU en las MLP, normalización RMSNorm). Sobre esta base se aplica un adaptador LoRA con rango 8, alpha 8 y dropout 0.1, restringido a las proyecciones de self-attention. Tras el entrenamiento, el adaptador se fusiona en los pesos del modelo base, por lo que el checkpoint publicado es un modelo completo de 8.030 millones de parámetros en safetensors.

Los datos de entrenamiento proceden de `train_it.json` del dataset FrameLLaMA-Multilingual-Instructions: 275.900 instancias en italiano generadas a partir de FrameNet 1.7, con los campos Instruction, Question, Answer y Task Family. Cubren 1.221 marcos y 40 familias de tareas (definiciones de marcos, elementos de marco, unidades léxicas, ejemplos anotados y relaciones entre marcos), con formatos de pregunta abierta, sí/no y elección múltiple. Los textos italianos son traducciones automáticas en las que los nombres de FrameNet se mantienen sin traducir. No se documenta en la información disponible el uso de RLHF o DPO adicional sobre este ajuste.

## Capacidades

- Generación de texto y respuesta a preguntas sobre semántica de marcos en italiano: definiciones de marcos, elementos de marco, unidades léxicas y relaciones entre marcos.
- Clasificación de inferencia de lenguaje natural (NLI) en tres etiquetas: entailment (E), contradiction (C) y neutral (N), con prompts zero-shot y three-shot.
- Razonamiento semántico cross-lingual, con transferencia parcial a inglés y urdu pese al entrenamiento solo en italiano.
- Manejo de preguntas de elección múltiple y de sí/no dentro del dominio de FrameNet.
- Capacidades heredadas del modelo base Llama 3.1-8B-Instruct: generación de texto general, razonamiento y código, aunque no se han evaluado específicamente en esta ficha.
- No se documenta soporte específico de tool calling, function calling ni modo de agentes en la información disponible.
- No se documenta modo thinking ni capacidades de visión o audio.

## Casos de uso

- Investigación en semántica de marcos: evaluación controlada del efecto del idioma de entrenamiento sobre la transferencia cross-lingual en NLI, usando este modelo como condición monolingüe italiana frente a las variantes en urdu y multilingüe.
- Anotación asistida de FrameNet en italiano: el modelo puede responder preguntas sobre qué marco corresponde a una unidad léxica o qué elementos de marco aparecen en un ejemplo, útil para preanotar corpus antes de revisión humana.
- Clasificación NLI en italiano en pipelines de investigación: con el prompt del paper y decodificación greedy, produce una única etiqueta E/C/N, lo que simplifica su integración en scripts de evaluación.
- Extracción de relaciones entre marcos: dado que el entrenamiento incluye la familia de tareas de relaciones entre marcos, puede emplearse para identificar jerarquías y herencias entre marcos de FrameNet.
- Docencia y prototipado en lingüística computacional: sirve como ejemplo reproducible de ajuste LoRA sobre Llama 3.1 para tareas de semántica léxica, con código y configuración públicos en el repositorio GitHub.
- Reproducción de experimentos: al ser un checkpoint publicado junto al dataset y al paper, permite replicar las tablas de resultados del estudio FrameLLaMA-Multilingual con vLLM.
- Evaluación comparativa de adaptaciones LoRA: útil como referencia para medir cuánto aporta un ajuste de dominio estrecho (FrameNet italiano) frente al modelo base en tareas fuera de dominio.

## Benchmarks y rendimiento

Resultados de precisión en NLI sobre los conjuntos de test del paper (decodificación greedy, vLLM). La columna Avg. es la media de los cuatro conjuntos:

| Setting | Modelo | XNLI-EN | XNLI-UR | MT-MNLI-IT | MT-MNLI-UR | Avg. |
|---|---|---:|---:|---:|---:|---:|
| Zero-shot | Base | 0.62 | 0.50 | 0.57 | 0.43 | 0.53 |
| Zero-shot | Este modelo | 0.56 | 0.49 | 0.56 | 0.44 | 0.51 |
| Three-shot | Base | 0.69 | 0.58 | 0.65 | 0.48 | 0.60 |
| Three-shot | Este modelo | 0.72 | 0.42 | 0.54 | 0.45 | 0.53 |

El ajuste monolingüe en italiano produce una transferencia desigual: mejora el XNLI-EN en configuración three-shot (0.72 frente a 0.69 del base), pero reduce la media en ambos settings (0.51 frente a 0.53 en zero-shot; 0.53 frente a 0.60 en three-shot) y degrada notablemente el XNLI-UR three-shot (0.42 frente a 0.58). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 20-24 GB para contexto de 4.096 tokens.
- Cuantización a 8 bits: alrededor de 8-9 GB de VRAM; a 4 bits: alrededor de 5-6 GB, viable en GPUs de consumo con suficiente memoria.
- GPUs recomendadas: A100 (40/80 GB) o H100 para servir con vLLM en producción o con lotes grandes; RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado; RTX 3090 (24 GB) igualmente válida.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16 con contexto de 4K, y en GPUs de 8-12 GB si se cuantiza a 4-8 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, etc.).
- Opciones de despliegue: vLLM (usado en el paper, con `max_model_len=4096`), transformers con safetensors, y llama.cpp/Ollama/TGI previa conversión a los formatos correspondientes.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FrameLlama-3.1-8B-Instruct-FN17-Italian (este modelo) | 8,03B | 4.096 en evaluación (base hasta 128K) | Ajuste LoRA en FrameNet italiano | Llama 3.1 Community | Hugging Face, 97 descargas |
| meta-llama/Llama-3.1-8B-Instruct (base) | 8,03B | 128K | Instrucciones generales | Llama 3.1 Community | Hugging Face, ampliamente usado |
| FrameLlama variante Urdu-only | 8,03B (misma base) | 4.096 en evaluación | Ajuste LoRA en FrameNet urdu | Llama 3.1 Community | Parte del mismo estudio |
| FrameLlama variante multilingüe (EN/IT/UR) | 8,03B (misma base) | 4.096 en evaluación | Ajuste LoRA en FrameNet en tres idiomas | Llama 3.1 Community | Parte del mismo estudio |

La comparación más directa es con el modelo base y con las otras dos condiciones del estudio FrameLLaMA-Multilingual, ya que no se identifican en la información disponible otros modelos públicos especializados en semántica de marcos con los que comparar parámetros, contexto y rendimiento de forma homogénea.

## Limitaciones y advertencias

- El ajuste monolingüe en italiano no mejora la media de NLI: en zero-shot baja de 0.53 a 0.51 y en three-shot de 0.60 a 0.53 respecto al modelo base, con una caída acusada en XNLI-UR three-shot (0.42 frente a 0.58).
- El modelo está especializado en un dominio muy estrecho (FrameNet 1.7 en italiano) y no debe esperarse una mejora general en tareas de propósito general; el ajuste puede degradar capacidades fuera de dominio.
- Los textos italianos del dataset son traducciones automáticas, lo que puede introducir artefactos y sesgos de traducción en el comportamiento del modelo.
- Riesgo de alucinación en preguntas abiertas sobre marcos o elementos de marco no cubiertos por el entrenamiento; para clasificación NLI se mitiga con decodificación greedy y `max_tokens=2`.
- El prompt recomendado es el plano del paper, sin plantilla de chat; usar la plantilla conversacional de Llama puede alterar el formato de salida esperado (letra única E/C/N).
- Licencia Llama 3.1 Community: impone restricciones de uso (incluida la política de uso aceptable de Meta) y requisitos de atribución ("Built with Llama"); revisar los términos antes de cualquier uso comercial.
- No se documentan evaluaciones de sesgo, seguridad ni robustez en la información disponible.
- El modelo tiene un uso muy limitado fuera de la investigación: 97 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sag-uniroma2/FrameLlama-3.1-8B-Instruct-FN17-Italian
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sag-uniroma2/FrameLLaMA-Multilingual-Instructions
- Repositorio GitHub: https://github.com/crux82/FrameLLaMA-Multilingual
- Configuración de entrenamiento: https://github.com/crux82/FrameLLaMA-Multilingual/tree/main/configs/adaptation
- Paper (Findings of EACL 2027): *Multilingual Frame-Semantic Adaptation for Cross-Lingual Semantic Reasoning*, Shahid Iqbal Rai, Roberto Basili, Danilo Croce
- Trabajo previo (ACL 2026, solo inglés): https://aclanthology.org/2026.acl-short.55/
- Código del trabajo previo: https://github.com/crux82/FrameLLaMA
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- vLLM: https://github.com/vllm-project/vllm
