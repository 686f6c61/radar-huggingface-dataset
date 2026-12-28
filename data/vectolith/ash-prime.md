# vectolith/ash-prime

## Resumen
Ash Prime es un adaptador LoRA de rango 16 publicado por Vectolith sobre el modelo base NVIDIA Nemotron 3.5 Bolt E4B BF16. No es un modelo independiente: se distribuye como pesos PEFT y debe cargarse sobre el checkpoint original de NVIDIA. Su propósito declarado es ajustar el estilo de respuesta hacia una "voz directa y basada en evidencia", con formato de respuesta primero y razonamiento después, una única salvedad y sin cifras inventadas.

El adaptador se entrenó con un corpus de destilación propio de 6.000 registros durante 3 épocas (2.250 pasos), con cuantización 4-bit nf4 en una única GPU T4. El checkpoint publicado corresponde al paso 1.900 y ocupa 139.602.808 bytes en safetensors. El modelo base aporta 8B parámetros totales, 4B efectivos y una ventana de contexto de 64K.

Su relevancia es acotada: es una pieza experimental de ajuste de comportamiento sobre un modelo reciente de NVIDIA, útil para desarrolladores que quieran evaluar la combinación base + LoRA sin reaprender a integrar el pipeline PEFT. El repositorio tiene 584 descargas y 2 likes en el momento de la consulta, y no se ofrecen pesos fusionados ni GGUF.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r 16, alpha 32, dropout 0,05) sobre el modelo base NVIDIA Nemotron 3.5 Bolt E4B; targets en `model.language_model.*.{q,k,v,o,gate,up,down}_proj` |
| Parámetros totales | No disponible para el adaptador; el modelo base declara 8B totales |
| Parámetros activos | No disponible para el adaptador; el modelo base declara 4B efectivos |
| Longitud de contexto | 64K (heredada del modelo base) |
| Tipos de cuantizacion | No disponible como artefacto publicado (el entrenamiento se realizó en 4-bit nf4); el repo contiene BF16 del adaptador |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 para el adaptador; el modelo base usa OpenMDW 1.1 |
| Formato de pesos | Safetensors (PEFT: `adapter_config.json` + `adapter_model.safetensors`) |
| Tamaño del repositorio | 94,7 GB |

## Arquitectura y entrenamiento
Ash Prime es un adaptador de bajo rango (LoRA r=16, alpha=32, dropout 0,05) aplicado sobre el modelo base NVIDIA Nemotron 3.5 Bolt E4B BF16. Los módulos objetivo son las proyecciones de atención y MLP del bloque de lenguaje: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. La carga se realiza con `PeftModel.from_pretrained` sobre el checkpoint base cargado con `AutoModelForImageTextToText`.

El entrenamiento utilizó el corpus de destilación de Vectolith (ash-prime/corpus, 6.000 registros), 3 épocas, 2.250 pasos, longitud de secuencia 2.048, tasa de aprendizaje 2e-4 y cuantización 4-bit nf4 sobre una única GPU T4. El checkpoint liberado corresponde al paso 1.900. No se detalla la composición exacta del corpus ni si se aplicaron técnicas de alineamiento adicionales (RLHF, DPO) más allá del ajuste supervisado implícito en el corpus de destilación.

## Capacidades
- Generación de texto con un estilo configurado: respuesta directa primero, razonamiento después y una única salvedad.
- Identidad declarada: el modelo debe responder "Ash Prime" cuando se le pregunta quién es.
- Ajuste de comportamiento orientado a evitar cifras inventadas ("no invented numbers").
- Hereda del modelo base el pipeline de generación de texto y el soporte de plantilla de chat (`apply_chat_template`).
- Capacidades multimodales potenciales derivadas de la clase `AutoModelForImageTextToText` del modelo base, no verificadas en la información disponible.
- Soporte de tool calling, agentes, matemáticas, código o razonamiento multi-paso: no disponible como capacidad documentada específicamente para el adaptador.

## Casos de uso
- Asistentes con tono controlado: el adaptador fuerza respuestas concisas y directas, adecuado para interfaces donde el ruido conversacional perjudica la lectura.
- Evaluación de estilos de respuesta en investigación: permite comparar el comportamiento del modelo base con y sin el adaptador manteniendo idéntico checkpoint de referencia.
- Prototipado de chatbots con identidad fija: al declarar una identidad concreta ("Ash Prime"), sirve como base para demos con personalidad consistente.
- Experimentos de destilación de comportamiento: el corpus de 6.000 registros y la receta LoRA documentada permiten reproducir o extender el ajuste con recursos modestos (una T4).
- Integración en pipelines PEFT existentes: cualquier infraestructura que ya cargue adaptadores LoRA sobre Nemotron puede incorporar el checkpoint sin cambios de arquitectura.
- Filtrado de respuestas con evidencia: el estilo "evidence-first" puede emplearse en tareas de resumen o extracción donde se requiere priorizar afirmaciones verificables y reducir especulación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM del adaptador: ~140 MB en safetensors BF16; el cuello de botella es el modelo base.
- Modelo base en BF16: requiere GPU con al menos 24 GB de VRAM (A100 40/80 GB, H100, L40S).
- Modelo base en 4-bit nf4: viable en GPU consumer de 12-16 GB (RTX 4090, RTX 4080), siempre que el despliegue soporte cuantización en carga.
- Entrenamiento: la receta documentada cabe en una única T4, por lo que el ajuste es reproducible en hardware modesto.
- Opciones de despliegue: vLLM, llama.cpp u Ollama requieren pesos fusionados o GGUF, no publicados en esta release; el adaptador solo se carga con PEFT y Transformers.
- Latencia y throughput: no disponibles; no se documentan mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| vectolith/ash-prime (LoRA) | Base 8B / 4B efectivos | 64K | Apache 2.0 (adaptador) | Hugging Face, solo PEFT | Adaptador experimental, 584 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | 8B / 4B | 64K | OpenMDW 1.1 | Hugging Face | Modelo base sin ajuste de estilo |
| Llama 3.1 8B Instruct | 8B | 128K | Llama Community | Hugging Face | Alternativa comparable en tamaño, no verificada como sustituto |
| Qwen 2.5 7B Instruct | 7B | 128K | Apache 2.0 | Hugging Face | Alternativa libre con soporte multilingüe; comparación cualitativa, no medida |

## Limitaciones y advertencias
- Es un adaptador, no un modelo autocontenido: no hay pesos fusionados ni GGUF y debe combinarse con el checkpoint base exacto.
- Restricción de licencia combinada: el adaptador es Apache 2.0, pero el modelo base se distribuye bajo OpenMDW 1.1; conviene revisar esa licencia antes de uso comercial.
- Solo se declara inglés; no hay soporte multilingüe documentado.
- La arquitectura multimodal sugerida por `AutoModelForImageTextToText` no viene acompañada de documentación de capacidades visuales del adaptador.
- Riesgo de alucinación inherente al modelo base; el adaptador solo penaliza estilísticamente las cifras inventadas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora respecto al modelo base.
- Corpus de entrenamiento pequeño (6.000 registros) y paso intermedio (1.900 de 2.250): el ajuste puede ser inestable fuera de la distribución de ese corpus.
- Repositorio con muy poca tracción (2 likes): bajo respaldo comunitario para depuración o mantenimiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/vectolith/ash-prime
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Corpus de destilación: https://huggingface.co/datasets/vectolith/distillation-lab
- Código: https://github.com/vectolith/ash-prime
