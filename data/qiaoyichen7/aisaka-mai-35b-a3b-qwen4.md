# qiaoyichen7/aisaka-mai-35b-a3b-qwen4

## Resumen
aisaka-mai-35b-a3b-qwen4 es un adaptador LoRA en formato GGUF para el modelo base Qwen4-35B-A3B, orientado a generar personajes de IA con personalidad de Mai Sakurajima (樱岛麻衣), protagonista de la serie *Rascal Does Not Dream of Bunny Girl Senpai*. Lo publica el usuario qiaoyichen7 y está afinado con el flujo de trabajo de Unsloth y TRL (SFT supervisado, rank 16, alpha 16, 1 epoch, 104 pasos) para reproducir el estilo de conversación de la obra original, incluyendo mensajes multilínea imitando burbujas de chat de WeChat.

El repositorio contiene un único archivo de pesos: `qwen4_mai_lora_qkv_gate.gguf` (2,56 GB), una versión fusionada del LoRA pensada para `llama-server --lora`. La fusión combina en una sola capa `attn_qkv` + `attn_gate` en la denominación que el modelo base espera (`attn_gate` → `attn_qkv_gate`), manteniendo la equivalencia numérica con el entrenamiento original. El adaptador PEFT original (3,49 GB, con LoRA 3D sobre capas de atención y expertos MoE) no está publicado en el repositorio; se reproduce ejecutando los scripts del proyecto en GitHub.

Es relevante porque demuestra un caso concreto y técnicamente documentado de LoRA sobre un modelo MoE para uso de chat de personaje, con notas explícitas sobre problemas prácticos de llama.cpp (fusión de tensores `attn_gate`, incompatibilidad de Ollama; pérdida de velocidad por LoRA en expertos) y sobre licencia de la obra original (uso personal, no comercial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base Qwen4-35B-A3B (transformer MoE; LoRA aplicado a capas de atención y expertos MoE 3D) |
| Parametros totales | No disponible (adaptador LoRA, no un modelo completo; el base es Qwen4-35B-A3B según su nombre, tamaño sin verificar en esta fuente) |
| Parametros activos | No disponible (heredado del modelo base Qwen4-35B-A3B; no se especifica el rezagado en la documentación disponible) |
| Longitud de contexto | Ejemplo en la model card con `-c 4096`; límite oficial del adaptador no disponible |
| Tipos de cuantizacion | GGUF (archivo LoRA publicado); base recomendada Q8_0 (55,9 GB en 2 shards) o UD-Q4_K_XL (~34 GB) |
| Idiomas soportados | Chino (zh); capacidad multilingüe del base no documentada para este adaptador |
| Licencia | Other (licencia personalizada; model card declara uso personal / no comercial por derechos de obra) |
| Formato de pesos | GGUF (safetensors del PEFT adapter original no publicado) |

## Arquitectura y entrenamiento
El adaptador se entrena con SFT (unsloth + trl) sobre Qwen4-35B-A3B con configuración LoRA rank 16 / alpha 16, un epoch y 104 pasos. El archivo publicado es una versión fusionada que combina `attn_qkv` y `attn_gate` en `attn_qkv_gate` (rank 32 / alpha 16, equivalente numéricamente al entrenamiento original) para que `llama.cpp` pueda cargarlo como LoRA sin errores de tensores ausentes en el modelo base. Los scripts de entrenamiento, exportación y el front-end de chat estilo WeChat están en el repositorio de GitHub del autor.

No se publica información sobre datasets (tokens, composición), técnicas de RLHF/DPO ni innovaciones de arquitectura distintas de las del base. El adaptador cubre capas de atención y, en su versión PEFT original, expertos MoE en forma de LoRA 3D; los LoRA sobre expertos representan el 98,4 % del tamaño del adaptador y, según el autor, son responsables de la mayor parte de la caída de velocidad al cargarlo. La model card advierte que los datos de entrenamiento no contienen trazas de razonamiento (etiquetas think en el base), por lo que se recomienda desactivar el modo razonamiento en inferencia (`reasoning_effort="off"` o parámetro equivalente).

## Capacidades
- Generación de chat en personaje con la personalidad y estilo de habla de Mai Sakurajima, basado en la obra *Rascal Does Not Dream*.
- Formato conversacional multilínea: cada línea se presenta como un mensaje o «burbuja» separada, delimitando los turnos.
- Char-to-char roleplay en chino (idioma principal del adaptador).
- Compatibilidad con `llama.cpp` mediante `llama-server --lora` (versión con soporte b13708 / `qwen4exp` y backend Vulkan probado).
- Dependencia del modelo base Qwen4-35B-A3B, por lo que hereda el resto de capacidades del base (no documentadas específicamente para este adaptador).
- No recomendado su uso con modo de razonamiento activado (no se entrenó con él).

## Casos de uso
- Chat de personaje en local: ejecutar `llama-server` con Qwen4-35B-A3B-GGUF Q8_0 o UD-Q4_K_XL más el LoRA y consumir la API BD/OpenAI-compatible desde un front-end propio; permite conversaciones de rol con un personaje consistente sin cuotas de proveedor.
- Demostración de front-end estilo WeChat: los scripts `start_mai_Q8.bat` y `start_mai_Q4.bat` levantan una interfaz de chat imitando la app; útil para prototipar productos de chat de personajes.
- Investigación sobre LoRA en modelos MoE: el caso documenta problemas concretos (fusión `attn_gate` → `attn_qkv_gate`, coste de LoRA en expertos, compatibilidad con llama.cpp y Ollama) útil para laboratorios que ajusten adaptadores sobre arquitecturas MoE.
- Generación de fan-fiction y diálogos de guion en chino: el modelo produce respuestas fragmentadas en varias líneas, adecuado para simular intercambios escritos en redes sociales o narrativa epistolar.
- Estudio de licencias y derechos de autor: al derivarse de una obra protegida, sirve como caso para investigar cómo encajar adaptadores de personaje con restricciones de uso personal y no comercial.
- Referencia educativa de deploy Mixto CPU+GPU: la tabla de rendimiento del autor (RTX 3060 Ti 8 GB + 32 GB RAM, Vulkan) demostró que un 35B MoE cuantizado puede correr en hardware de consumo con llama.cpp en modo offload parcial, útil como tutorial de despliegue de bajo presupuesto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

Sí constan datos de velocidad de inferencia (hardware: 32 GB de RAM + RTX 3060 Ti 8 GB, backend Vulkan):
- Q8_0 + LoRA completo: 3,6–4,5 tok/s.
- UD-Q4_K_XL + LoRA completo: 4,5–6,0 tok/s.
- UD-Q4_K_XL sin LoRA (baseline): 17,5–20,8 tok/s.

## Requisitos de hardware
- VRAM/RAM para el modelo base Q8_0: ~55,9 GB (dos shards) repartibles entre CPU y GPU; UD-Q4_K_XL: ~34 GB.
- LoRA adicional: 2,56 GB (versión GGUF publicada); PEFT original 3,49 GB.
- GPU recomendadas: no se documenta hardware objetivo; en las pruebas del autor funciona con una RTX 3060 Ti (8 GB) con offload parcial y 32 GB de RAM del sistema. Para modelo completo en GPU convendrían A100 80 GB, H100 o varias RTX 4090 con cuantización Q4/Q5 (estimación no publicada por el autor).
- Cabe en consumer GPU en modo híbrido CPU+GPU (caso documentado: RTX 3060 Ti 8 GB); con Q8_0 y LoRA el throughput baja a 3,6–4,5 tok/s.
- Opciones de despliegue: `llama-server --lora` (versión b13708 o posterior con `qwen4exp`); no usar Ollama 0.40+, que eliminó LoRA; no usar `ollama create`.
- Otros frameworks (vLLM, TGI): no documentados para este adaptador; el PEFT original con LoRA 3D en expertos no es directamente compatible con llama.cpp.
- Latencia/throughput observados: 4,5–6,0 tok/s con UD-Q4_K_XL + LoRA; 17,5–20,8 tok/s sin LoRA (mismo hardware). El autor señala que los LoRA sobre expertos MoE suponen el 98,4 % del adaptador y son la causa principal de la caída al cargarlo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aisaka-mai-35b-a3b-qwen4 (este) | LoRA sobre Qwen4-35B-A3B | 4096 en ejemplo; máximo del base no disponible | Sin benchmarks; 4,5–6,0 tok/s con Q4_K_XL + LoRA en RTX 3060 Ti + 32 GB RAM | Other (uso personal, no comercial) | Hugging Face (0 descargas, 0 likes al publicarse) |
| Qwen4-35B-A3B (base) | 35B totales, A3B activos (nomenclatura) | No disponible | Sin datos publicados en esta ficha | Según Qwen (no disponible aquí) | Sí, GGUF en unsloth |
| Otros LoRA de personaje sobre Qwen2/3 | No disponible | No disponible | No disponible | Variable según obra | No disponible como comparativa específica |

El autor no publica una comparativa con modelos similares. No se dispone de datos fiables de evaluaciones comparativas para este adaptador.

## Limitaciones y advertencias
- Licencia: el archivo declara licencia «other» y el autor prohíbe explícitamente el uso comercial por fundamentarse en una obra protegida (*Rascal Does Not Dream*). Uso personal y educativo.
- Sesgos y conocimiento del personaje: entrenado sobre 104 pasos de SFT con transcripciones de la obra; el comportamiento fuera del dominio del personaje no está evaluado.
- Alucinación: sin benchmarks; riesgo habitual en modelos de chat no validados para tareas factuales o código.
- Modo razonamiento: el base Qwen4 viene con modo de razonamiento activado por defecto, y los datos no lo incluyen; hay que desactivarlo manualmente o la salida puede degradarse.
- Compatibilidad: Ollama 0.40+ no soporta LoRA; usar la versión fusionada `qkv_gate`; con el LoRA sin fusionar fallará la carga con el error de tensor `blk.0.attn_gate.weight`.
- Rendimiento: cargar LoRA sobre expertos MoE reduce el throughput de 17–21 a 4,5–6 tok/s en el hardware probado; eliminar el LoRA de expertos provoca repeticiones y errores en el nombre del personaje.
- Idioma: solo se declara chino (zh); la calidad en castellano no está documentada.
- Repositorio: 0 descargas y 0 likes, sin revisión externa; 2,6 GB de pesos sin firmas ni verificación.
- Nomenclatura «35b-a3b» en el ID: el autor no verifica los parámetros en la ficha; tratar el tamaño como no confirmado para cálculos de VRAM (ver también la nota de Hugging Face sobre recuento no verificado).

## Enlaces
- Hugging Face: https://huggingface.co/qiaoyichen7/aisaka-mai-35b-a3b-qwen4
- Repositorio GitHub (scripts, front-end WeChat, documentación de entrenamiento): https://github.com/qiaoyichen7/aisaka-mai-35b-a3b-qwen4
- Modelo base (PEFT/GGUF, referencia del autor): https://huggingface.co/Qwen/Qwen4-35B-A3B y https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Documentación del autor: `docs/TRAINING.md` dentro del repositorio GitHub; scripts `scripts/train_lora.py`, `scripts/start_mai_Q8.bat`, `scripts/start_mai_Q4.bat`
- No se han proporcionado más enlaces (paper, blog, demo) en la información disponible.
