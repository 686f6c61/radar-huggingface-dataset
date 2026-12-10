# real0xSI/qwen3-4b-code-sft

## Resumen

qwen3-4b-code-sft es un adaptador LoRA para el modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario real0xSI y publicado en Hugging Face. Se trata de un ajuste fino supervisado (SFT) orientado a la generacion de codigo Python, entrenado con el framework Halo (competicion de post-entrenamiento de White Circle, pista ft-hf, version 1.3.0). El adaptador no es un modelo autonomo: requiere cargar el modelo base Qwen3-4B-Instruct-2507 y aplicar los pesos LoRA encima.

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 4 mil millones de parametros de la familia Qwen3, con una ventana de contexto nativa de 262 144 tokens (extensible) y capacidades de instruccion, razonamiento y codigo. El adaptador anade una especializacion en codigo Python mediante un dataset derivado de nvidia/OpenCodeInstruct, con un ratio de muestreo del 5 % (unas 15 000 filas).

Su relevancia actual es limitada pero ilustrativa: se trata de un experimento de post-entrenamiento con LoRA de rango 64 sobre un modelo pequeno y moderno, con licencia Apache 2.0 y un coste de entrenamiento reducido (1000 pasos en una sola H100 en poco mas de 80 minutos). No obstante, el autor declara explicitamente que la evaluacion con HumanEval y MBPP esta pendiente, por lo que no hay evidencia publicada de mejora sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer denso Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA r64/alpha 128; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en entrenamiento; el modelo base soporta hasta 262 144 tokens (no verificado para el adaptador) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion GGUF/AWQ/GPTQ por su cuenta) |
| Idiomas soportados | No disponible (el modelo base es multilingue; el adaptador se entreno solo con codigo Python en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 64 y alpha 128, dropout 0.05, sobre las proyecciones q/k/v/o y gate/up/down del modelo base. El entrenamiento uso atencion SDPA (flash-attn no estaba disponible en la imagen de entrenamiento al no haber nvcc, por lo que el packing de secuencias estaba desactivado), learning rate 1e-4 con scheduler coseno, longitud maxima de 4096 tokens, batch 1 con acumulacion de 16 y 1000 pasos completos en una unica GPU H100 80 GB, con un tiempo total de 1 h 20 min 26 s (aproximadamente 4,94 s por paso).

El dataset fue real0xSI/opencodeinstruct-sft, derivado de nvidia/OpenCodeInstruct (licencia CC BY 4.0) con un ratio del 5 % (unas 15 000 filas). La perdida descendio de 0,8925 en el primer paso a 0,1132 en el ultimo, con una media de 0,1699. El autor reporta una prueba de humo con 2 de 2 generaciones correctas (funciones Python `add(a, b)` e `is_even(n)` con docstrings). No se menciona uso de RLHF, DPO ni ninguna innovacion de decodificacion; el commit base de Halo utilizado es `70cd62be9e925056afac9b8fa005bb72573079f8`.

## Capacidades

- Generacion de codigo Python: el adaptador esta especializado en producir funciones Python con docstrings, segun la prueba de humo reportada por el autor.
- Generacion de texto e instrucciones: hereda las capacidades conversacionales del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y matematicas: disponibles a traves del modelo base, no reforzados especificamente por el adaptador.
- Tool calling y function calling: soportados por el modelo base (Qwen3), no verificados tras el ajuste LoRA.
- Capacidades de agente y razonamiento multi-paso: heredadas del modelo base, sin evaluacion especifica del adaptador.
- Multilingue: el modelo base es multilingue, pero el adaptador solo se entreno con codigo en ingles; el rendimiento en otros idiomas no esta documentado.
- Modo thinking: el modelo base Qwen3-4B-Instruct-2507 incorpora etiquetas think; el adaptador no documenta cambios al respecto.

## Casos de uso

- Asistente de autocompletado de funciones Python en el IDE: el adaptador puede integrarse en extensiones tipo Continue o Copilot alternativo para sugerir funciones con docstrings, aprovechando su especializacion en codigo Python y su bajo coste de inferencia (modelo base de 4B).
- Generacion de tests unitarios: dado que el modelo base maneja contexto largo (hasta 262 144 tokens teoricos), se le puede alimentar un modulo completo y pedirle tests con pytest; el adaptador refuerza el estilo de codigo Python.
- Documentacion automatica de funciones: generar docstrings y comentarios a partir de firmas de funciones, tarea para la que el autor reporta resultados correctos en la prueba de humo.
- Prototipado rapido en notebooks: al ser un modelo de 4B, puede ejecutarse en GPU de consumo (por ejemplo, RTX 4090 o incluso GPUs de 16 GB con cuantizacion del base) para asistir en sesiones interactivas de ciencia de datos.
- Pipeline de revision de codigo en CI/CD: combinado con el tool calling del modelo base, puede emplearse para generar sugerencias de parche en pull requests, aunque requiere validacion humana por el riesgo de alucinacion.
- Educacion y ensenanza de programacion: generar ejercicios y soluciones comentadas en Python para plataformas de aprendizaje, con la ventaja de que el modelo es pequeno y desplegable en infraestructura modesta.
- Base para experimentos de post-entrenamiento: sirve como ejemplo reproducible de un SFT con LoRA sobre Qwen3-4B usando Halo, util para investigadores que quieran replicar el flujo con sus propios datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la evaluacion con HumanEval (164 problemas) y MBPP (500 problemas) mediante bigcode-evaluation-harness (pass@1, seed 1, n=5) esta pendiente y bloqueada a la espera de una revision de seguridad del harness. No se reclama ninguna cifra de rendimiento para el adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en si ocupa muy poco (repo de 0,3 GB); el modelo base Qwen3-4B-Instruct-2507 en bfloat16 requiere aproximadamente 8-9 GB de VRAM, y en cuantizacion de 4 bits unos 3-4 GB.
- GPU recomendadas: H100 o A100 para entrenamiento y evaluacion a gran escala; para inferencia, RTX 4090, RTX 3090, L40S o cualquier GPU con 12 GB o mas en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con holgura en bf16, y en GPUs de 8-12 GB si se cuantiza el modelo base a 4 u 8 bits.
- Opciones de despliegue: transformers + peft (metodo documentado por el autor), vLLM (previa fusion del adaptador con el base o mediante soporte LoRA), llama.cpp/Ollama (requiere fusionar el adaptador y convertir a GGUF), TGI.
- Latencia y throughput estimados: no disponibles. El autor solo reporta tiempos de entrenamiento (4,94 s por paso en H100 con batch efectivo de 16 y secuencias de hasta 4096 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-code-sft (este) | Adaptador LoRA sobre 4B | 4096 en entrenamiento (base hasta 262 144) | Codigo Python (SFT) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B densos | 262 144 tokens | Instrucciones generales, codigo, razonamiento | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-Coder-3B-Instruct | 3B densos | 32 768 tokens | Codigo (multi-lenguaje) | Apache 2.0 | Hugging Face, muy popular |
| DeepSeek-Coder-V2-Lite-Instruct | 16B MoE (2,4B activos) | 128 000 tokens | Codigo (multi-lenguaje) | Licencia propia con restricciones | Hugging Face |

La comparacion con Qwen2.5-Coder-3B-Instruct y DeepSeek-Coder-V2-Lite es orientativa: no hay benchmarks publicados de este adaptador que permitan afirmar superioridad o paridad con ellos. El modelo base Qwen3-4B-Instruct-2507 es la referencia directa mas fiable para medir el efecto del ajuste.

## Limitaciones y advertencias

- Ausencia total de benchmarks: el autor no ha ejecutado HumanEval ni MBPP, por lo que no hay evidencia cuantitativa de que el adaptador mejore al modelo base en generacion de codigo.
- Especializacion estrecha: entrenado solo con codigo Python en ingles y con un subconjunto del 5 % de OpenCodeInstruct (unas 15 000 filas); no se espera mejora en otros lenguajes de programacion ni en tareas generales.
- Riesgo de alucinacion: como cualquier modelo generativo de 4B, puede producir APIs inexistentes, imports erroneos o logica incorrecta; requiere tests automatizados en produccion.
- Sesgos: no documentados por el autor; el dataset de origen (OpenCodeInstruct) puede contener sesgos de estilo, licencias de codigo o practicas de programacion no deseadas.
- Contexto de entrenamiento limitado a 4096 tokens: aunque el base soporta ventanas mucho mayores, el adaptador no fue entrenado para ellas, por lo que su comportamiento en contextos largos es incierto.
- Reproducibilidad parcial: el autor documenta hiperparametros y commit de Halo, pero no publica curvas de evaluacion ni el script exacto de entrenamiento en la model card.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene verificar la licencia del dataset derivado (CC BY 4.0 de nvidia/OpenCodeInstruct) y las condiciones de la competicion Halo.
- Modelo practicamente sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin issues ni discusiones que permitan validar su calidad de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/real0xSI/qwen3-4b-code-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/real0xSI/opencodeinstruct-sft
- Dataset de origen: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Framework Halo: https://github.com/whitecircle/halo
- Harness de evaluacion previsto: https://github.com/bigcode-project/bigcode-evaluation-harness
