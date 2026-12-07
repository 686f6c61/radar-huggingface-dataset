# richmondsin/grpo-posterior-no-belief-score-look-cost-qwen3-vl-4b-thinking

## Resumen

`richmondsin/grpo-posterior-no-belief-score-look-cost-qwen3-vl-4b-thinking` es un modelo derivado de Qwen/Qwen3-VL-4B-Thinking, publicado por Richmond Sin Jing Xuan (grupo DECLARE Lab, autor principal del paper asociado) en noviembre de 2026. No es un modelo entrenado desde cero: es el resultado de fusionar un adaptador LoRA de rango 16 sobre los pesos del modelo base de Qwen, dando como resultado un checkpoint completo de 4.437.815.808 parametros (4,44 B) en formato safetensors.

El modelo forma parte de la investigacion "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe" (arXiv:2611.32884). El objetivo del trabajo es corregir un fallo conocido en agentes LLM: responder segun lo que el modelo cree que es correcto en lugar de actuar sobre la informacion que ha verificado mediante herramientas. El entrenamiento emplea GRPO (Group Relative Policy Optimization) con recompensas verificables sobre el estado de creencia del agente.

Se trata, por tanto, de una ablacion concreta dentro de una familia de experimentos: la variante "no belief score" con coste de inspeccion `tau_look = 0.02`. Es un checkpoint de investigacion, no un modelo de produccion pulido: la model card es minima, no declara licencia ni idiomas y no incluye resultados de benchmarks propios. Su interes es reproducir y auditar el efecto del RL sobre el comportamiento de agente multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL, vision-language) con modo thinking; pesos base + LoRA fusionado |
| Parametros totales | 4.437.815.808 (4,44 B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-VL-4B-Thinking) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers); repo de 8,9 GB; 8.875.631.616 bytes de tensores |
| Modalidad | image-text-to-text (entrada imagen + texto, salida texto) |
| Metodo de ajuste | GRPO con recompensas verificables de creencia (RLVB), ablacion sin belief score |
| LoRA | rango 16, alpha 32, escala 2,0; 252 modulos fusionados; calculo en fp32, almacenado en bf16 |
| Modelo base | Qwen/Qwen3-VL-4B-Thinking |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-VL-4B-Thinking: un transformer multimodal que procesa imagenes y texto y que incorpora un modo de razonamiento explicito (etiquetas think) antes de emitir la respuesta. El checkpoint publicado no modifica esa arquitectura; solo sustituye los pesos de 252 modulos lineales por la version fusionada del adaptador LoRA. El resto de tensores (461) son byte-identicos al modelo base, y los ficheros de configuracion, tokenizer, chat template y processor son los originales de Qwen.

El entrenamiento consiste en un ajuste con GRPO sobre tareas de agente en las que el modelo debe inspeccionar informacion (accion de "look") antes de responder. La variante publicada es una ablacion: se elimina la recompensa de coherencia de creencia (`line_score none`) y se aplica un coste de inspeccion `tau_look = 0.02`, con parametros de fase 25, phase_set 300, set_keep 200 y update 50. La fusion se realizo con la regla `W <- W + (lora_alpha / r) * B @ A` en fp32 y se almaceno en bf16, por lo que las salidas pueden diferir ligeramente respecto a ejecutar base + adaptador por separado. El autor incluye un MERGE-REPORT.json con comprobaciones de integridad (3 modulos aleatorios dentro del redondeo bf16, 461 tensores identicos).

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta imagenes y texto y produce respuestas razonadas en modo thinking.
- Razonamiento de agente con inspeccion de informacion: entrenado para decidir cuando consultar informacion adicional antes de responder, con un coste explicito de inspeccion.
- Coherencia creencia-accion: el objetivo del RL es alinear la respuesta final con la evidencia verificada, no con la creencia previa del modelo.
- Procesamiento de documentos e imagenes: hereda las capacidades de percepcion visual de Qwen3-VL-4B-Thinking.
- Soporte de tool calling: no confirmado en la informacion proporcionada para este checkpoint concreto; el modelo base Qwen3-VL lo soporta, pero el ajuste no lo documenta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: si, heredado del modelo base (etiquetas think).

## Casos de uso

- Investigacion en agentes con verificacion: reproducir el experimento RLVB y comparar la ablacion "no belief score" frente a las variantes con recompensa de creencia, midiendo como cambia la tasa de inspeccion y la precision de las respuestas.
- Auditoria de comportamiento de agente: analizar si el modelo consulta fuentes antes de responder en tareas de pregunta-respuesta sobre imagenes o documentos, y si su respuesta final coincide con la evidencia inspeccionada.
- Evaluacion de robustez ante alucinacion: usar el checkpoint como caso de estudio de un modelo entrenado explicitamente para reducir la brecha entre creencia y accion, comparandolo con el base sin ajustar.
- Prototipos de asistencia sobre documentos visuales: extraccion de datos de capturas, formularios o graficos con razonamiento previo, adecuado por el tamano de 4,44 B y su naturaleza multimodal.
- Baseline en experimentos de RL con recompensas verificables: servir de punto de comparacion controlado (sin belief score) para nuevas variantes del metodo.
- Docencia y divulgacion: ejemplo didactico de fusion de LoRA y de entrenamiento GRPO sobre un modelo vision-lenguaje pequeno, con trazabilidad de los pesos publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 9 GB solo para pesos (8,9 GB de repo), mas overhead de activaciones y cache KV; con contexto largo y vision, prever 12-16 GB en GPU.
- Cuantizacion: no se documentan pesos GGUF ni cuantizados en el repo; habria que generarlos a partir de los safetensors.
- GPU consumer: cabe en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) en bf16 con contexto moderado; en 12 GB requeriria cuantizacion a 8 bits o 4 bits, no publicada.
- GPU profesional: A100 40/80 GB, H100, L40S y A10G sin problema; util para servir varias instancias.
- Despliegue: transformers (libreria declarada); compatible con endpoints; vLLM, TGI o llama.cpp no estan confirmados en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (GRPO RLVB, ablacion) | 4,44 B | no disponible | imagen + texto | no disponible | Ajuste GRPO de investigacion, sin benchmarks publicados |
| Qwen/Qwen3-VL-4B-Thinking (base) | 4,4 B aprox. | no disponible | imagen + texto | no disponible en esta ficha | Modelo original de Qwen; referencia directa |
| Qwen2.5-VL-3B / 7B | 3 B / 7 B | no disponible | imagen + texto | no disponible en esta ficha | Alternativas multimodales de la familia Qwen |
| Modelos VLM de ~4 B (p. ej. variantes de Llama o InternVL) | ~4 B | no disponible | imagen + texto | no disponible en esta ficha | Categoria equivalente en tamano |

La comparacion cuantitativa de rendimiento no esta disponible: el autor no publica metricas propias en la model card.

## Limitaciones y advertencias

- Checkpoint de investigacion: es una ablacion concreta, no un modelo validado para produccion; no hay benchmarks ni evaluaciones independientes publicadas.
- Licencia no declarada: no se puede confirmar el uso comercial; hay que consultar la licencia del modelo base Qwen3-VL-4B-Thinking y del repositorio del autor antes de desplegarlo.
- Idiomas no declarados: no se especifica cobertura linguistica; el comportamiento multilingue es incierto.
- Riesgo de alucinacion: aunque el entrenamiento busca alinear accion y creencia, la variante sin belief score elimina una de las senales de coherencia, lo que puede aumentar la discrepancia entre lo inspeccionado y lo respondido en algunos casos.
- Diferencias por fusion en bf16: las salidas pueden no coincidir exactamente con base + adaptador ejecutados por separado.
- Contexto no documentado: no se indica la longitud de contexto efectiva de este checkpoint.
- Sesgos: no se documentan evaluaciones de sesgo; hereda los del modelo base y los del dataset de entrenamiento de la ablacion.
- Tool calling y agentes: no confirmado para este checkpoint; verificar antes de integrarlo en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/grpo-posterior-no-belief-score-look-cost-qwen3-vl-4b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Paper (arXiv:2611.32884): https://arxiv.org/abs/2611.32884
- Pagina del proyecto RLVB: https://declare-lab.github.io/RLVB/
