# Sandpinn06/adaption_ai_agent_failure_diagnosis

## Resumen

`adaption_ai_agent_failure_diagnosis` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3-4B-Base` mediante ajuste supervisado (SFT) con la plataforma AutoScientist de Adaption Labs. Su propósito declarado es el diagnostico de fallos en agentes de IA, un dominio de creciente interes a medida que los sistemas basados en LLM se despliegan en produccion y necesitan analisis automatizado de errores.

El adaptador se distribuye como pesos LoRA en precision completa FP32 (sin cuantizacion), con rango 64 y alpha 128 aplicados sobre los modulos de atencion y MLP del transformer subyacente. El entrenamiento se realizo en BF16 mixto sobre 790 filas de datos adaptados con una distribucion muy concentrada en codigo (50%) y tecnologia (48%).

Su relevancia practica es limitada pero especifica: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a un caso de uso concreto de diagnostico de fallos en agentes. Es util como ejemplo reproducible de un pipeline SFT+LoRA generado automaticamente y como punto de partida para quien necesite un clasificador o generador especializado en analisis de errores de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Base |
| Parametros totales | No disponible (adaptador LoRA; base de 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B-Base) |
| Tipos de cuantizacion | No disponible; el adaptador se guarda en FP32 sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Base`, un transformer decoder-only de 4.000 millones de parametros. Los modulos entrenados son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, es decir, las proyecciones de atencion y las capas MLP (SwiGLU). El rango LoRA es 64 con alpha 128, dropout 0 y sin cuantizacion de los pesos entrenables.

El entrenamiento se realizo con SFT en precision mixta BF16, con pesos maestros FP32 para los parametros LoRA. Hiperparametros clave: 4 epocas, learning rate 5e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, `max_grad_norm` 1 y `train_on_inputs` desactivado. El conjunto de datos consta de 790 filas en formato chat con distribucion por dominio: codigo 50%, tecnologia 48%, RRHH 2% y gobernanza 0%. No se reporta el numero de tokens de entrenamiento ni detalles sobre RLHF o DPO.

## Capacidades

- Generacion de texto en ingles orientada al diagnostico de fallos en agentes de IA.
- Analisis de trazas y errores de agentes (inferido del nombre y del dominio de entrenamiento).
- Razonamiento y generacion de codigo, dado que el 50% de los datos de entrenamiento pertenece al dominio de codigo.
- Soporte de conversaciones en formato chat (el entrenamiento usa `data_format: chat`).
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de tool calling, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Diagnostico automatizado de fallos en agentes LLM: el adaptador puede recibir una traza de ejecucion de un agente (llamadas a herramientas, mensajes intermedios, errores) y generar un analisis de la causa raiz, aprovechando que fue entrenado especificamente sobre datos de fallos de agentes.
- Post-mortem de pipelines de agentes en produccion: integrado en un sistema de observabilidad, el modelo puede clasificar y resumir incidentes a partir de logs estructurados, reduciendo el tiempo de triaje manual.
- Generacion de parches o correcciones de codigo tras un fallo: al estar la mitad del dataset compuesta por codigo, el adaptador puede proponer correcciones sobre el codigo que causo el error del agente.
- Evaluacion de calidad de agentes en CI: el modelo puede actuar como juez automatico que puntua trayectorias de agentes en pruebas de regresion antes de desplegar cambios.
- Asistente interno para equipos de plataforma: un chatbot que responde preguntas sobre fallos conocidos de agentes, con el modelo base Qwen3-4B aportando la generacion general y el adaptador el sesgo hacia el dominio de diagnostico.
- Investigacion sobre metodologias de adaptacion automatica: el adaptador sirve como caso reproducible de un pipeline AutoScientist SFT+LoRA, util para comparar estrategias de ajuste en dominios estrechos.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 69% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es la tasa de victoria del 69% frente al modelo base en un conjunto de test held-out dentro de la distribucion y en un conjunto de test especifico de dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B en BF16 requiere aproximadamente 8-9 GB de VRAM; en FP16 similar; en cuantizacion 4-bit (GGUF Q4) puede bajar a unos 3-4 GB. El adaptador LoRA anadido es pequeno (repo de 0,5 GB) y puede fusionarse con el base.
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 a mayor throughput; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia comoda en BF16.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 o incluso GPUs de 8 GB si se cuantiza el modelo base a 4-bit.
- Opciones de despliegue: transformers + peft (con `merge_and_unload` para fusionar el adaptador), vLLM tras fusionar el adaptador, llama.cpp/Ollama si se convierte el modelo fusionado a GGUF, TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_ai_agent_failure_diagnosis (este) | LoRA sobre 4B | No disponible | 69% win rate vs base en dominio | other | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Base | 4B | No disponible | Base de referencia | No disponible en la informacion | Hugging Face |
| Alternativas de adaptadores LoRA para diagnostico de agentes | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la misma categoria (adaptadores LoRA para diagnostico de fallos de agentes) en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado unicamente en ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- El dataset de entrenamiento es muy pequeno (790 filas) y esta fuertemente sesgado hacia codigo y tecnologia (98% combinado), con representacion minima de RRHH y gobernanza.
- Riesgo de alucinacion inherente al modelo base Qwen3-4B, especialmente en tareas fuera del dominio de entrenamiento.
- La licencia es `other`: no se especifican los terminos exactos, por lo que es necesario revisar el archivo de licencia antes de un uso comercial.
- El adaptador no ha sido evaluado con benchmarks estandar; el unico dato disponible es un win rate del 69% frente al base en un conjunto de evaluacion propio.
- No se documentan capacidades de tool calling, agentes multi-paso ni modo de razonamiento, por lo que no debe asumirse su disponibilidad.
- El modelo tiene cero descargas y cero likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Para produccion, es recomendable fusionar el adaptador con el base y validar en un conjunto de test propio del dominio antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Sandpinn06/adaption_ai_agent_failure_diagnosis
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Adaption Labs: https://adaptionlabs.ai
