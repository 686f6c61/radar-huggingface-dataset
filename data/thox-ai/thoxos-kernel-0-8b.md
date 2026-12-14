# Thox-ai/ThoxOS-Kernel-0.8B

## Resumen

ThoxOS-Kernel-0.8B es un ajuste fino por destilación de Qwen/Qwen3.5-0.8B desarrollado por THOX.ai para actuar como núcleo de triaje ("triage kernel") dentro de su sistema operativo ThoxOS, orientado a dispositivos de borde de su propia familia de hardware (ThoxAir, ThoxMini, ThoxClip, ThoxKey). El modelo se presenta como alumno destilado de un profesor mayor, ThoxOS-Kernel-27B, y está dimensionado para ejecutarse en placas Allwinner A733 con 4-12 GB de RAM y en el host pack de ThoxKey. Con 752 millones de parámetros reales según los metadatos del Hub, se distribuye en formato GGUF (Q4_K_M de 529 MB, Q4_0 de 501 MB, Q8_0 de 812 MB) y safetensors merged de 1,50 GB, con licencia Apache 2.0 y soporte de llama.cpp/Ollama.

Su relevancia actual es doble. Por un lado, ejemplifica la tendencia de modelos sub-1B especializados en tareas de sistema (enrutado, triaje, decisión de invocar o no una herramienta) en lugar de conocimiento general. Por otro, la propia model card documenta una divergencia de medición no resuelta: el gate original GATE49 marcó 37/49 el 2026-11-01 y una re-medición normalizada sobre los pesos publicados dio 27/49 el 2026-11-08, con el estado "measurement divergence under review". Esa transparencia es inusual y relevante para quien evalúe el modelo para producción.

Los resultados publicados son modestos: GSM8K 10,0%, MATH L1-4 16,0%, ARC-Challenge 18,7%, llamada nativa de herramienta 1,4% y coincidencia exacta 0,0%, aunque con 98,0% de acierto en no invocar herramienta cuando ninguna aplica. El modelo no debe confundirse con un asistente general: es un componente de triaje con un harness externo que ejecuta las acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-0.8B, tag `qwen3_5_text`); ajuste fino LoRA en punto flotante fusionado (fp-LoRA merged) |
| Parametros totales | 752.393.024 (metadatos del Hub); safetensors merged de 1,50 GB |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8.192 tokens en ThoxAir; 32.768 tokens en ThoxMini, ThoxClip y ThoxKey |
| Tipos de cuantizacion | GGUF Q4_K_M (529 MB), Q4_0 (501 MB), Q8_0 (812 MB); pesos completos en safetensors (1,50 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF; compatible con llama.cpp y Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5, y se obtiene mediante un ajuste fino con LoRA en punto flotante que después se fusiona en los pesos base. La supervisión proviene de un profesor mayor, ThoxOS-Kernel-27B, que según la model card había superado el gate de calidad; se trata, por tanto, de destilación de comportamiento más que de preentrenamiento desde cero. THOX realizó el entrenamiento, el gating y las conversiones a GGUF internamente; el modelo base es de Qwen. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación declarada no está en la arquitectura sino en el contrato de uso: "the model proposes; the harness disposes", es decir, el modelo propone acciones de triaje pero nunca ejecuta acciones de sistema directamente. El diseño se acompaña de un conjunto de evaluación propio (THOX standard evaluation) con GSM8K, MATH niveles 1-4, ARC-Challenge, 146 prompts de function calling reservados y 100 preguntas sin herramienta aplicable, ejecutado con thinking activado, semilla por ítem y system prompt plano. La model card advierte además de una divergencia de medición entre el gate original y la re-medición normalizada, pendiente de revisión.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento (thinking) activado por defecto en las evaluaciones publicadas.
- Triaje de kernel y sistema operativo: clasificación y enrutado de peticiones dentro de ThoxOS.
- Decisión de invocación de herramientas: distingue cuándo procede llamar a una función y cuándo no (98,0% de acierto en abstención cuando ninguna herramienta aplica).
- Function calling nativo en formato de plantilla, aunque con fiabilidad muy baja medida (1,4% de llamada nativa, 0,0% de coincidencia exacta).
- Aritmética y razonamiento matemático básico (GSM8K 10,0%, MATH L1-4 16,0%).
- Razonamiento científico elemental (ARC-Challenge 18,7%).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se declaran capacidades de visión, audio ni agentes multi-paso autónomos; el modelo no ejecuta acciones, solo las propone.

## Casos de uso

- Triaje de peticiones en el SO ThoxOS: el modelo clasifica la intención de una petición entrante (consulta, comando de sistema, tarea de herramienta) y la enruta al componente adecuado del harness, que es quien ejecuta. Es su función principal declarada y para la que fue destilado.
- Decisión de invocación de herramientas en asistentes de borde: dado un conjunto de funciones ofrecidas, el modelo puede usarse como filtro previo para decidir si se llama o no a una herramienta; su 98,0% de abstención correcta lo hace útil como guardarraíl contra llamadas espurias, siempre con validación posterior del harness.
- Enrutado en dispositivos con RAM muy limitada: con Q4_K_M (529 MB) y un pico medido de 1.431 MB en ThoxAir (4 GB), cabe en placas Allwinner A733 y en el host pack de ThoxKey, escenarios donde un modelo de 7B o superior no es viable.
- Asistente local de consultas cortas en inglés: para preguntas simples de sistema o de conocimiento operativo dentro de un dispositivo, con contexto de 8.192 tokens en ThoxAir y 32.768 en el resto de dispositivos.
- Componente de un pipeline de agentes con harness externo: el modelo propone la siguiente acción de triaje y el orquestador la valida y ejecuta; encaja en arquitecturas donde el modelo nunca tiene permisos de ejecución directa.
- Pruebas de concepto de destilación en el borde: sirve como referencia para equipos que quieran replicar el patrón profesor 27B → alumno 0,8B con LoRA fusionada y conversión a GGUF para llama.cpp/Ollama.
- Evaluación comparativa de modelos sub-1B en tareas de function calling: su conjunto de 146 prompts reservados y 100 preguntas sin herramienta es reutilizable como banco de pruebas.

## Benchmarks y rendimiento

Resultados publicados en la model card, correspondientes a una ejecución del THOX standard evaluation el 2026-12-03 sobre el modelo Ollama publicado, 150 ítems por conjunto, ollama 0.40.17, thinking activado, semilla por ítem y system prompt plano. La columna del modelo base figura como "not measured".

| Test | Base (Qwen3.5-0.8B) | ThoxOS-Kernel-0.8B |
|---|---|---|
| GSM8K accuracy | no medido | 10,0% |
| MATH L1-4 accuracy | no medido | 16,0% |
| ARC-Challenge accuracy | no medido | 18,7% |
| Tool calls: llamada nativa realizada | no medido | 1,4% |
| Tool calls: coincidencia exacta | no medido | 0,0% |
| Sin llamada cuando ninguna herramienta aplica | no medido | 98,0% |
| GSM8K mediana de tokens de respuesta | no medido | 4.096 |
| MATH mediana de tokens de respuesta | no medido | 4.096 |
| ARC mediana de tokens de respuesta | no medido | 4.096 |

La propia model card advierte que los conjuntos son pequeños (±4 puntos a 150 ítems, ±7 a 50) y medidos en un solo PC, por lo que diferencias cercanas deben tratarse como empates. Además, el gate histórico GATE49 marcó 37/49 el 2026-11-01 y una re-medición normalizada dio 27/49 el 2026-11-08; ambos números se conservan y la divergencia está bajo revisión. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_0 501 MB, Q4_K_M 529 MB y Q8_0 812 MB de pesos; pico de RAM medido de 1.431 MB en ThoxAir (contexto 8.192) y 3.166 MB en ThoxMini, ThoxClip y ThoxKey (contexto 32.768), con Q4_K_M.
- GPU recomendadas: no se especifican en la información disponible. El modelo está pensado para CPU/SoC de borde (Allwinner A733) y para el host pack de ThoxKey con 8 GB asumidos; en PC, cualquier GPU consumer con 2 GB o más de VRAM puede alojar la versión Q4_K_M.
- Cabe en GPU consumer: sí, con amplio margen; también en placas SBC con 4 GB de RAM.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxos-kernel-0.8b`, probado con ollama 0.40.17), llama.cpp (tags `llama.cpp` y `gguf`), y safetensors para frameworks que carguen el base Qwen3.5. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. Solo se conoce la mediana de tokens de respuesta en las evaluaciones (4.096 tokens en GSM8K, MATH y ARC), lo que sugiere respuestas largas con thinking activado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxOS-Kernel-0.8B | 752 M | 8.192 / 32.768 según dispositivo | Triaje de SO y decisión de herramientas en el borde | Apache 2.0 | Hugging Face y Ollama |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Modelo generalista pequeño | no disponible en la información | Hugging Face |
| ThoxOS-Kernel-27B (profesor) | 27 B (según card) | no disponible | Triaje de SO, gate superado | no disponible en la información | Referenciado en la card, sin enlace |

No se dispone de datos de benchmarks del modelo base ni del profesor en la información proporcionada, por lo que la comparación de rendimiento no puede establecerse con rigor. Frente a alternativas sub-1B generalistas, la diferencia de este modelo es la especialización en triaje y abstención de llamadas, no la precisión en razonamiento.

## Limitaciones y advertencias

- Rendimiento bajo en razonamiento: GSM8K 10,0%, MATH L1-4 16,0% y ARC-Challenge 18,7%; no es adecuado para tareas que requieran precisión matemática o científica.
- Function calling poco fiable: 1,4% de llamadas nativas y 0,0% de coincidencia exacta en 146 prompts reservados; no debe usarse como invocador de herramientas sin un validador externo.
- Divergencia de medición no resuelta: GATE49 37/49 frente a 27/49 en la re-medición normalizada; el estado declarado es "measurement divergence under review".
- Respuestas muy largas: mediana de 4.096 tokens en las evaluaciones con thinking activado, lo que incrementa latencia y coste en el borde.
- Solo inglés: la model card declara únicamente `en`; no hay soporte multilingüe verificado.
- No cualificado en hardware: la card indica explícitamente que no se reclaman resultados de cualificación de dispositivo y que no está cualificado en ThoxAir.
- Riesgo de alucinación: no se documentan tasas de alucinación ni pruebas de refusal más allá de la postura declarada en el gate original; al ser un modelo de 0,8B, la fiabilidad factual es limitada.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye como componente de ThoxOS y su uso fuera de ese harness no está validado por el autor.
- El modelo nunca ejecuta acciones de sistema directamente; cualquier despliegue debe respetar el patrón "el modelo propone, el harness dispone".

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxOS-Kernel-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Ollama: `ollama run Thox-ai/thoxos-kernel-0.8b`
- Recursos gráficos de la card: https://huggingface.co/Thox-ai/ThoxOS-Kernel-0.8B/resolve/main/assets/thoxos-kernel-0.8b-badges.png, https://huggingface.co/Thox-ai/ThoxOS-Kernel-0.8B/resolve/main/assets/thoxos-kernel-0.8b-stack.png, https://huggingface.co/Thox-ai/ThoxOS-Kernel-0.8B/resolve/main/assets/devices.png, https://huggingface.co/Thox-ai/ThoxOS-Kernel-0.8B/resolve/main/assets/thoxos-kernel-0.8b-accuracy.png, https://huggingface.co/Thox-ai/ThoxOS-Kernel-0.8B/resolve/main/assets/thoxos-kernel-0.8b-tools.png, https://huggingface.co/Thox-ai/ThoxOS-Kernel-0.8B/resolve/main/assets/thoxos-kernel-0.8b-tokens.png
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
