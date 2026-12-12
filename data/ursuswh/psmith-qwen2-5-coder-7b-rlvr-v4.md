# ursuswh/psmith-qwen2.5-coder-7b-rlvr-v4

## Resumen

PSMITH rlvr-v4 es un adaptador LoRA (rsLoRA/QLoRA) publicado por el usuario ursuswh sobre el modelo base `unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit`, que a su vez deriva de Qwen2.5-Coder-7B-Instruct. El adaptador se ha entrenado específicamente para la generación de scripts de PowerShell dentro de un pipeline de generación aumentada por recuperación (RAG) de tres fuentes, denominado PSMITH. No se trata de un modelo de propósito general, sino de un ajuste fino orientado a una tarea muy concreta: producir código PowerShell sintácticamente válido y alineado con un esquema de API autoritativo (v2.3).

El entrenamiento combina dos fases: una inicialización desde un adaptador previo (Auto-RAFT v3) y un post-entrenamiento con aprendizaje por refuerzo verificable (RLVR) de cuatro canales, optimizado mediante Group-Decoupled Policy Optimization (GDPO) sobre GRPO en política. La verificación es estrictamente estática (`script_executed = False`), usando el parser AST de PowerShell 7.4 para validar sintaxis y calcular recompensas de precisión y exhaustividad sobre comandos y parámetros.

El modelo es relevante para desarrolladores que necesiten automatizar la generación de scripts de administración en Windows/entornos PowerShell con garantías de validez sintáctica y alineación con esquemas de API, aunque su alcance es limitado: un solo idioma (inglés), una tarea concreta y un tamaño de adaptador pequeño (unos 80 MB). No es un modelo generalista ni sustituye al modelo base para otras tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B) con adaptador PEFT LoRA de tipo rsLoRA/QLoRA |
| Parametros totales | 7B en el modelo base; adaptador LoRA de ~80,8 MB (`adapter_model.safetensors`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B, no confirmada) |
| Tipos de cuantizacion | Base cargado en 4-bit NF4 con doble cuantizacion (`load_in_4bit`, `bnb_4bit_quant_type="nf4"`, `bnb_4bit_use_double_quant=True`); adaptador en safetensors |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); modelo base en formato Unsloth bnb-4bit |
| Rango LoRA (`r`) | 16 |
| `lora_alpha` | 16 |
| `lora_dropout` | 0.10 |
| Modulos objetivo | `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj` |
| Algoritmo de post-entrenamiento | GRPO en política con GDPO (normalización z por canal) + penalización KL de Schulman |
| Dataset de entrenamiento | 483 prompts selectivos sin fuga (420 difíciles + 63 fáciles de replay, 8 regímenes RAG) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros. El ajuste se realiza mediante PEFT con rsLoRA (rank-stabilized LoRA), con rango 16, alpha 16 y dropout 0,10, aplicado a los módulos de atención y MLP (`q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`). El modelo base se carga cuantizado en 4 bits (NF4 con doble cuantización) mediante BitsAndBytes, lo que reduce los requisitos de memoria para el entrenamiento y la inferencia.

El post-entrenamiento emplea RLVR con cuatro canales de recompensa verificable: formato (`r_format=0.15`), validez AST (`r_ast=0.25`), precisión de comandos/parámetros (`r_P=0.30`) y exhaustividad (`r_R=0.30`). La optimización usa GRPO en política con GDPO, que normaliza cada canal de recompensa por separado (z-normalization) para evitar que un canal domine el gradiente. Los hiperparámetros incluyen `group_size=4`, `prompts_per_step=4`, 1 época, `lr=5e-6`, `beta_kl=0.04`, `clip_eps=0.20`, `temperature=0.80` y `top_p=0.95`. El checkpoint seleccionado es el step 80, elegido por mayor Composite en dev (N=113), con parada temprana en el step 120/121. La verificación es estrictamente estática: se usa el parser AST de PowerShell 7.4 (`[Parser]::ParseInput`) sin ejecutar nunca los scripts, y se contrasta contra el esquema de API autoritativo v2.3.

## Capacidades

- Generación de scripts de PowerShell alineados con un esquema de API autoritativo (v2.3), con validación sintáctica estática.
- Generación aumentada por recuperación (RAG) multi-fuente: el pipeline PSMITH usa tres fuentes de contexto (regímenes RAG) para condicionar la generación.
- Razonamiento de código orientado a comandos y parámetros: las recompensas de precisión y exhaustividad sobre AST entrenan al modelo para elegir comandos y parámetros correctos.
- Cumplimiento de formato estructurado: el canal `r_format` entrena la salida para respetar un formato verificable.
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Capacidad multilingüe limitada: solo inglés declarado.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Automatización de administración de Windows: el modelo genera scripts de PowerShell para tareas de gestión de sistema a partir de una consulta en lenguaje natural y contexto recuperado, con garantía de validez sintáctica verificada por AST antes de su revisión humana.
- Generación de scripts alineados con un esquema de API interno: en entornos donde los comandos y parámetros deben ceñirse a un contrato v2.3, el adaptador produce código que respeta ese esquema, reduciendo errores de parámetros inexistentes.
- Asistente de operaciones (Ops) con RAG: integrado en un pipeline de tres fuentes de recuperación, el modelo responde consultas operativas citando comandos válidos extraídos de documentación interna.
- Generación de scripts para revisión en CI/CD: dado que la verificación es estática y no ejecuta código, el modelo encaja en un paso previo de un pipeline que valida sintaxis y esquema antes de aprobar el script para ejecución.
- Formación y documentación técnica: el modelo puede producir ejemplos de scripts PowerShell correctos sintácticamente para manuales o tutoriales internos, partiendo de descripciones de tareas.
- Migración de procedimientos manuales a scripts: a partir de la descripción de un procedimiento administrativo y del contexto recuperado de la documentación, el modelo redacta el script correspondiente para su posterior validación por un administrador.
- Prototipado de asistentes de código especializados: sirve como base para experimentar con RLVR y GDPO en dominios de código con verificación estática, dado que el adaptador es pequeño y reutilizable sobre el modelo base.

## Benchmarks y rendimiento

Resultados sobre el test `PSStrikes` (N=113, `script_executed = False`), con perfil de decodificación congelado `fair-beam5-v2` (`num_beams=5`, `max_new_tokens=256`, `do_sample=False`) y verificación offline `ASTBeam5`:

| Configuración | HFG (P2.4) | HFG v2.3 | Composite | Static F1(P,R) | FULL_MATCH (LLM-Judge) | FULL+PART | Micro F1 | Macro F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `S7-v3` + `raft-v3` (baseline P3) | 89,38% | 92,04% | 0,7543 | 0,5814 | 69,91% (79/113) | 93,81% | 87,72% | 86,05% |
| `S7-v3` + `rlvr-v4` | 89,38% | 92,04% | 0,7635 | 0,6004 | 71,68% (81/113) | 93,81% | 87,89% | 86,37% |
| `S7-v4.2` + `rlvr-v4` | 89,38% | 93,81% | 0,7554 | 0,5813 | 67,26% (76/113) | 95,58% (WRONG=5) | 88,63% | 86,65% |

La mejora de Static F1(P,R) frente al baseline `S7-v3` es de +1,90 pp (IC 95% = [+0,0026, +0,0412]), estadísticamente significativa. La selección del checkpoint en dev (N=113) se hizo por Composite máximo: 0,69955 → 0,70764, con HFG v2.3 de 69,03% → 70,80% y `r_ast` de 0,8354 → 0,8553.

## Requisitos de hardware

- VRAM estimada para inferencia: al cargar el base en 4-bit NF4 con doble cuantización más el adaptador, el consumo ronda los 5-6 GB de VRAM (estimación a partir del tamaño del base cuantizado; no confirmada en la información proporcionada).
- GPU recomendadas: tarjetas con al menos 8 GB de VRAM para la configuración 4-bit; A100, H100 o RTX 4090 para mayor margen y throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) usando la carga 4-bit documentada.
- Opciones de despliegue: `transformers` + `peft` (`PeftModel.from_pretrained`) es el método documentado. Para `num_beams > 1` se debe usar esta vía estándar y no envolver con `FastLanguageModel.for_inference()` de Unsloth. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación con `num_beams=5` incrementa el coste computacional respecto a decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PSMITH rlvr-v4 (este) | 7B base + adaptador LoRA ~80 MB | No disponible | PowerShell + RAG, RLVR/GDPO | No disponible | Hugging Face (adaptador PEFT) |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible en esta ficha | Generación de código general | No disponible en esta ficha | Hugging Face |
| PSMITH Auto-RAFT v3 (adaptador previo) | 7B base + adaptador LoRA | No disponible | PowerShell + RAG, fase RAFT | No disponible | Hugging Face |

La comparación con alternativas de propósito general no es directa: este adaptador está especializado en PowerShell y en un esquema de API concreto, por lo que su rendimiento en tareas generales de código no está documentado. No se dispone de datos de benchmarks frente a otros modelos de código en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado exclusivamente para generación de PowerShell en el pipeline PSMITH; su rendimiento en otras tareas o lenguajes no está evaluado y probablemente sea inferior al del modelo base.
- Idioma: solo se declara inglés; no hay evidencia de soporte para consultas en castellano u otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Es imprescindible verificar la licencia del modelo base (Qwen2.5-Coder) y del adaptador antes de usarlo en producción.
- Riesgo de alucinación: aunque la verificación AST garantiza validez sintáctica, no garantiza corrección semántica ni que los comandos existan en el entorno de destino; la verificación es estática y no ejecuta los scripts.
- Dependencia del esquema v2.3: el adaptador está alineado con un esquema de API autoritativo concreto; cambios en el esquema pueden degradar la calidad de las salidas.
- Dependencia del pipeline RAG: el modelo está entrenado para funcionar con contexto recuperado de tres fuentes; sin ese contexto, el rendimiento puede caer.
- Sesgos: no se documentan análisis de sesgos en la información proporcionada.
- Tamaño del dataset de entrenamiento reducido (483 prompts), lo que limita la generalización.
- El checkpoint está seleccionado por métricas de dev (N=113); el test también es N=113, por lo que la significancia estadística de las mejoras es limitada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ursuswh/psmith-qwen2.5-coder-7b-rlvr-v4
- Adaptador previo (Auto-RAFT v3): https://huggingface.co/ursuswh/psmith-qwen2.5-coder-7b-autoraft-v3
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
