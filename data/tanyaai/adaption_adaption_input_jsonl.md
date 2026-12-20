# TanyaAI/adaption_adaption_input_jsonl

## Resumen

`TanyaAI/adaption_adaption_input_jsonl` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario TanyaAI y se ha generado con AutoScientist, la plataforma de Adaption Labs, mediante ajuste supervisado (SFT) sobre un conjunto de datos conversacional en formato chat. El adaptador pesa aproximadamente 0,1 GB y se distribuye en formato safetensors con pesos en FP32.

Se trata de un ajuste de dominio muy acotado: el 100 % de los 2.916 ejemplos de entrenamiento pertenece al dominio de código. No es un modelo independiente, sino un complemento que debe cargarse junto a Qwen3.5-2B (o fusionarse con él) para modificar su comportamiento en tareas de programación. Su relevancia es limitada pero ilustrativa: muestra el flujo completo de un pipeline de ajuste automático con LoRA de rango 16 sobre un modelo de 2B parámetros.

La evaluación publicada por el autor indica una tasa de victoria del 48 % frente al modelo base en el dominio de código, es decir, sin mejora demostrada sobre el base en el conjunto de test. Cualquier uso en producción debería tratarse con cautela y validarse con datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-2B |
| Parametros totales | No disponible (adaptador de ~0,1 GB en disco; el modelo base tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | Adaptador en FP32; el base admite las cuantizaciones de Qwen3.5-2B (no detalladas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 (`lora_r: 16`) con `lora_alpha: 32` y dropout 0,05 sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del transformer Qwen3.5-2B. El entrenamiento se realizó en precisión mixta BF16 con pesos maestros en FP32, y el adaptador se guarda directamente desde esos pesos maestros en FP32 sin cuantización.

Los hiperparámetros del job de AutoScientist son: 2 épocas, learning rate 8e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,08, weight decay 0,01, `max_grad_norm` 1, `batch_size: max`, `train_on_inputs: false` y 5 evaluaciones intermedias. El conjunto de datos tiene 2.916 filas en formato chat, íntegramente del dominio de código. No se indica el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO; el método declarado es únicamente SFT.

## Capacidades

- Generación de texto en inglés heredada del modelo base Qwen3.5-2B.
- Ajuste específico para tareas de código (el 100 % del dataset de entrenamiento es de dominio `code`).
- Formato conversacional de chat (el dataset está en formato `chat`).
- Capacidades de razonamiento, matemáticas, tool calling o agentes: no documentadas para este adaptador; dependen del modelo base y no se han validado tras el ajuste.
- Capacidades multilingües: solo inglés declarado.
- No se documentan modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso

- Asistencia de código en editor: cargar el adaptador fusionado con Qwen3.5-2B para autocompletar o explicar fragmentos en inglés, aprovechando el ajuste sobre datos de código. Requiere validación previa porque la tasa de victoria frente al base es del 48 %.
- Generación de tests unitarios: usar el pipeline de `text-generation` con mensajes de chat para producir casos de prueba a partir de funciones dadas; el formato chat del adaptador encaja con este flujo.
- Refactorización guiada por instrucciones: pedir al modelo reescrituras de código en inglés; útil en prototipos internos donde no se necesite garantía de calidad.
- Base para ajustes posteriores: el adaptador sirve como punto de partida para fine-tuning adicional con PEFT, ya que se distribuye en safetensors y es compatible con `merge_and_unload()`.
- Experimentación con AutoScientist: reproducir el pipeline de Adaption Labs para comparar configuraciones de LoRA (rango, alpha, épocas) sobre el mismo dataset.
- Evaluación de adaptadores LoRA en investigación: usar este repo como ejemplo mínimo de adaptador de 0,1 GB para probar infraestructura de carga, fusión y despliegue con PEFT.
- Docencia y demos de SFT: ilustrar el ciclo completo de entrenamiento supervisado con LoRA sobre un modelo de 2B en hardware modesto.

## Benchmarks y rendimiento

El autor publica una única métrica de evaluación:

| Dominio | Win rate vs. modelo base |
|---|---|
| code | 48 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El 48 % de win rate indica que el adaptador no supera de forma consistente al modelo base en el conjunto de test de código.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa ~0,1 GB y el modelo base Qwen3.5-2B requiere el grueso de la memoria (estimación orientativa de 4-6 GB en FP16/BF16, no confirmada en la información).
- GPU recomendadas: no especificadas por el autor. Por tamaño del base (2B), cabría en GPUs consumer como RTX 3090, RTX 4090 o RTX 4080 en precisión completa; en GPUs de datacenter (A100, H100) sobraría capacidad.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 2B del base, aunque no hay datos oficiales de VRAM.
- Opciones de despliegue: PEFT + Transformers (flujo documentado por el autor con `PeftModel.from_pretrained(...).merge_and_unload()`), pipeline de `text-generation`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TanyaAI/adaption_adaption_input_jsonl | Adaptador LoRA sobre 2B | No disponible | 48 % win rate vs. base en código | other | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Referencia base | No disponible en la información | Hugging Face |
| Otros adaptadores LoRA sobre Qwen3.5-2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría; los datos de modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no mejora al modelo base en el test de código publicado (48 % de win rate); su utilidad práctica no está demostrada.
- Entrenado exclusivamente con 2.916 filas de dominio `code` en inglés; el comportamiento fuera de ese dominio puede degradarse respecto al base.
- Solo inglés declarado; no hay soporte multilingüe verificado.
- Licencia `other`: no se detallan los términos; es necesario revisar el archivo de licencia del repo antes de cualquier uso comercial.
- Riesgo de alucinación inherente a un modelo de 2B ajustado con SFT sobre un dataset pequeño.
- El repo tiene 0 descargas y 0 likes, y fue creado y actualizado en el mismo instante (2026-12-20): no hay evidencia de uso ni validación por la comunidad.
- No se documentan sesgos conocidos, pero tampoco se han evaluado.
- El adaptador está en FP32; al fusionarlo con el base conviene convertir a BF16/FP16 para reducir memoria.
- No se especifica la longitud de contexto efectiva tras el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/TanyaAI/adaption_adaption_input_jsonl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs (plataforma AutoScientist): https://adaptionlabs.ai
