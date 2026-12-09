# RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA

## Resumen

Qwen4-35B-A3B-EuroPolyglot-LoRA es un adaptador PEFT de tipo LoRA desarrollado por Rhein Industries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura híbrida con mezcla de expertos (MoE). El adaptador está especializado en corrección gramatical europea multilingüe (GEC), corrección con explicación en formato JSON y traducción directa entre 66 pares de lenguas europeas (132 direcciones), cubriendo 12 idiomas: checo, alemán, griego, inglés, español, francés, italiano, neerlandés, polaco, portugués, sueco y ucraniano.

El adaptador tiene un tamaño de 41,19 MB y 21,60 millones de parámetros entrenables, y se entrenó en BF16 puro sobre 38.400 ejemplos balanceados procedentes de los splits públicos de los datasets EuroGEC-Real-12L v4.5 y EuroMT-Clean-12L v3.0. Su relevancia radica en que ofrece un rendimiento muy superior al modelo base congelado en tareas de corrección gramatical (F0.5 de 0,7224 frente a 0,4276) y traducción (chrF++ de 62,27 frente a 60,76), manteniendo un 95% de retención en capacidades generales, y todo ello con un coste de almacenamiento mínimo y compatibilidad total con despliegue dinámico en vLLM y SGLang.

La arquitectura del modelo base combina atención QSA completa (10 capas), Linear Gated DeltaNet (30 capas) y un experto compartido siempre activo (40 capas), junto con una tabla N-gram de 20,5B parámetros residente en CPU y 32,2B parámetros de expertos enrutados. El adaptador congela estos componentes y solo ajusta las capas de atención y el experto compartido con tasas de aprendizaje diferenciadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer híbrido MoE Qwen4-35B-A3B |
| Parametros totales | 21.596.160 parámetros entrenables (adaptador); 27.852.800 en safetensors del repo |
| Parametros activos | No aplica al adaptador; el modelo base es MoE con 3B activos (según nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF, MLX (apple-silicon), NVFP4 (variante twin publicada); BF16 para entrenamiento |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF, MLX |

## Arquitectura y entrenamiento

El adaptador es un LoRA estándar puro con rango r=16 y alpha=32, sin módulos a guardar (modules_to_save nulo), lo que permite cargarlo como PeftModel.from_pretrained o servirlo dinámicamente con --lora-modules en vLLM y SGLang sin duplicar pesos base. Se aplican tasas de aprendizaje diferenciales calibradas mediante un estudio empírico de reactividad de componentes: la atención QSA completa (10 capas) y el experto compartido siempre activo (40 capas) usan lr=1.5e-4, mientras que Linear Gated DeltaNet (30 capas) se limita a lr=5e-5 (3 veces menor) para evitar el sobre-suavizado del estado recurrente y preservar la precisión de copia. La tabla N-gram PLE de 20,5B parámetros en la capa 1 y los 32,2B parámetros de expertos enrutados permanecen completamente congelados.

El entrenamiento se realizó en BF16 puro durante 1.200 pasos con batch de 32 (38.400 ejemplos balanceados), exclusivamente sobre splits públicos y legalmente permisivos: 13.600 ejemplos planos y 4.800 JSON explicados de EuroGEC-Real-12L v4.5, más 20.000 ejemplos de EuroMT-Clean-12L v3.0 cubriendo los 66 pares y 132 direcciones. No se menciona RLHF ni DPO en la información disponible. El adaptador verifica un round-trip bit-equivalente con peft>=0.15.

## Capacidades

- Corrección gramatical multilingüe (GEC) en 12 lenguas europeas con F0.5 de 0,7224 y tasa de sobre-edición del 6,7% en textos limpios.
- Corrección gramatical con explicación en formato JSON estructurado, con validez JSON del 95,0% y F0.5 de 0,7106 sobre texto corregido.
- Traducción directa entre 66 pares de lenguas europeas (132 direcciones), incluyendo pares no ingleses X↔Y, con chrF++ de 62,27 global y 60,96 en pares directos no ingleses.
- Generación de texto general (pipeline text-generation).
- Capacidades generales retenidas al 95%: matemáticas verificables, lógica, código Python/SQL y recuerdo factual.
- Soporte de despliegue dinámico como módulo LoRA en vLLM y SGLang.
- Compatibilidad con llama.cpp, MLX y Apple Silicon gracias a los formatos GGUF y MLX publicados.
- No se menciona soporte explícito de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Corrección gramatical en producción editorial: el adaptador corrige textos en 12 lenguas europeas con una tasa de sobre-edición baja (6,7%), lo que lo hace adecuado para pipelines de revisión automática donde los falsos positivos son costosos.
- Localización de documentación técnica: traducción directa entre pares no ingleses (por ejemplo, checo a alemán o griego a italiano) con chrF++ de 60,96, útil para empresas que operan en múltiples mercados europeos sin pasar por el inglés como pivote.
- Herramientas de escritura asistida: integración como módulo LoRA dinámico en vLLM para servir corrección y traducción en la misma instancia, con conmutación por petición mediante --lora-modules.
- Sistemas de feedback educativo: la salida JSON explicada (95% de validez) permite devolver al usuario no solo el texto corregido sino la justificación del cambio, adecuado para plataformas de aprendizaje de idiomas.
- Atención al cliente multilingüe: normalización y corrección de mensajes de usuario en 12 lenguas antes de pasarlos a un sistema downstream, reduciendo ruido ortográfico y gramatical.
- Preprocesado de corpus para investigación lingüística: limpieza y traducción de datasets europeos con licencia Apache 2.0, sin restricciones de uso comercial.
- Despliegue en hardware de consumo: la variante NVFP4 twin alcanza 303-309 tok/s con MTP3 en una RTX 5090, y los formatos GGUF/MLX permiten ejecución en Apple Silicon para prototipado local.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre splits públicos de test, decodificación greedy con enable_thinking=False:

| Modelo | Tamano adaptador | EuroGEC 12L F0.5 ↑ (OE ↓) | JSON valido · F0.5 (OE ↓) | EuroMT 66 pares chrF++ ↑ (X↔Y / EN↔X) | Retencion ↑ |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (base congelado) | — | 0,4276 (37,2%) | 73,3% · 0,4910 (22,2%) | 60,76 (59,85 / 65,49) | 72,5% |
| EuroGEC-QSA (P0) | 7,38 MB | 0,6975 (8,9%) | 91,7% · 0,7382 (2,8%) | 61,14 (60,04 / 66,88) | 97,5% |
| EuroPolyglot-QSA-Shared-PLE (P1) | 97,02 MB | 0,7201 (7,2%) | 93,3% · 0,6977 (5,6%) | 62,50 (61,22 / 69,21) | 95,0% |
| **EuroPolyglot-LoRA (P2)** | 41,19 MB | **0,7224** (6,7%) | 95,0% · **0,7106** (5,6%) | **62,27** (61,21 / 67,85) | 95,0% |

Desglose por lengua (GEC F0.5 y MT →lengua chrF++, adaptador frente a base congelado):

| Lengua | GEC base F0.5 (OE) | GEC ajustado F0.5 (OE) | Δ GEC F0.5 | MT base →lengua | MT ajustado →lengua |
|---|---:|---:|---:|---:|---:|
| cs | 0,6144 (26,7%) | 0,8152 (6,7%) | +0,2008 | 58,47 | 56,57 (-1,90) |
| de | 0,4234 (13,3%) | 0,6250 (6,7%) | +0,2016 | 61,87 | 62,41 (+0,54) |
| el | 0,3307 (60,0%) | 0,6015 (13,3%) | +0,2708 | 52,08 | 55,10 (+3,02) |
| en | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 41,19 MB, pero requiere cargar el modelo base Qwen4-35B-A3B completo (aproximadamente 70,08 GB en BF16 para el backbone de texto, más la tabla N-gram de 20,5B parámetros residente en CPU).
- VRAM estimada: no disponible de forma explícita; el entrenamiento usó 70,08 GB de GPU para el backbone en BF16, por lo que la inferencia en BF16 requiere hardware de clase A100 80GB o H100.
- Variante NVFP4 twin publicada para RTX 5090 con 303-309 tok/s (MTP3) y cero error de cuantización.
- Formatos GGUF y MLX para ejecución en Apple Silicon y llama.cpp.
- Despliegue recomendado: vLLM o SGLang con --lora-modules para carga dinámica sin duplicar pesos base; también llama.cpp, Ollama (vía GGUF) y MLX.
- Latencia y throughput: 303-309 tok/s en RTX 5090 con NVFP4 y MTP3; no disponible para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GEC F0.5 | MT chrF++ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EuroPolyglot-LoRA (este) | 21,6M adaptador | no disponible | 0,7224 | 62,27 | Apache 2.0 | Hugging Face, GGUF, MLX, NVFP4 |
| EuroGEC-QSA (P0) | 7,38 MB adaptador | no disponible | 0,6975 | 61,14 | no disponible | Hugging Face |
| EuroPolyglot-QSA-Shared-PLE (P1) | 97,02 MB adaptador | no disponible | 0,7201 | 62,50 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | 0,4276 | 60,76 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados (verified: false en el model-index).
- La traducción hacia checo empeora ligeramente respecto al base (-1,90 chrF++), lo que sugiere un posible olvido catastrófico parcial en esa dirección.
- El adaptador está especializado en 12 lenguas europeas; no cubre otras lenguas y su rendimiento fuera de ese conjunto no está evaluado.
- La retención general es del 95%, lo que implica una pérdida del 5% en capacidades generales (matemáticas, lógica, código) respecto al base.
- Requiere cargar el modelo base completo (35B con MoE), por lo que el requisito de hardware real es elevado pese al pequeño tamaño del adaptador.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- No se documentan sesgos conocidos en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones de los datasets de entrenamiento deben verificarse de forma independiente.
- La fecha de creación (diciembre de 2026) y el modelo base Qwen4 no son verificables con la información disponible; conviene confirmar la existencia y disponibilidad del base antes de desplegar.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA
- Variante NVFP4 twin: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA-NVFP4
- Repositorio del estudio y benchmarks: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Space del estudio: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Perfil del autor: https://huggingface.co/RheinIndustries
- Dataset EuroGEC-Real-12L: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset EuroMT-Clean-12L: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
