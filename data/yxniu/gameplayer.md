# YXNiu/Gameplayer

## Resumen

GamePlayer es un agente multimodal para juegos FPS 3D en tiempo real, desarrollado por YXNiu y publicado en Hugging Face bajo el identificador `YXNiu/Gameplayer`. Se distribuye como adaptadores LoRA PEFT sobre el modelo base `lmms-lab-encoder/LLaVA-OneVision-2-8B-Instruct`, no como pesos completos. El repositorio ocupa 0,7 GB y contiene la versión v1.0 con dos adaptadores LoRA (SFT y RL) más un pequeño módulo de control en CPU denominado PureCodecTF-Solid v2.3.

La propuesta técnica es una arquitectura de doble cerebro: un "cerebro rápido" en CPU que procesa características de códec H.264 a 320×240 cada 50 ms (20 Hz) y decide cuándo interrumpir o activar deliberación, y un "cerebro lento" en GPU (el VLM de 8B con LoRA) que genera acciones estructuradas y etiquetas think. El objetivo es mantener latencia de paso atómico de 50 ms con un presupuesto de contexto visual constante O(1) basado en códecs.

Es relevante porque aborda un problema poco cubierto en la literatura abierta: agentes visuales en tiempo real con restricciones duras de latencia, donde un VLM de 8B no puede ejecutarse en cada frame. La solución separa la política deliberativa de un gate reflexivo ligero (105.875 parámetros desplegados en CPU, 0% VRAM) y limita la entrada visual a 8 lienzos de códec más una imagen de alta resolución del frame actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA-OneVision-2 (transformer multimodal) + LoRA PEFT + gate reflexivo PureCodecTF-Solid en CPU |
| Parametros totales | Modelo base 8B; adaptadores LoRA de ~339 MiB cada uno; gate CPU de 105.875 parametros desplegados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se especifica en la model card) |
| Tipos de cuantizacion | No disponible; se recomienda fusionar LoRA en BF16 antes de servir con vLLM |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT LoRA) y checkpoint PyTorch `.pt` para el gate CPU |

## Arquitectura y entrenamiento

La arquitectura combina dos componentes. El cerebro rápido, PureCodecTF-Solid v2.3, es un predictor congelado condicionado por acción (59.540 parámetros) que produce un mapa de desviación de 8 canales a partir de características de códec 15×20×11 sin lookahead, seguido de un ensamble de tres cabezas Two-Contrast VoI (3 × 15.445 parámetros). Decide dos cosas: interrumpir un chunk en k ∈ {3,4,5} si VoI_int ≥ 0,0998 (con cooldown de un chunk) y activar deliberación en el siguiente paso si W_hat ≥ 0,0444. El cerebro lento es LLaVA-OneVision-2-8B con LoRA "Eye-Brain" que recibe como entrada visual Codec 2.0-8c (`[PAST]`, 2,4–4,5 s, hasta 8 lienzos) más una imagen `[CURRENT]` de alta resolución, y como entrada de texto un prompt estructurado de 6 secciones (`contract_v6`, v6.3). La salida es opcionalmente `<memory>`, luego etiquetas think, luego 6 acciones de 300 ms y `<eoc>`.

El adaptador SFT (`sft-s1000`, SFT-v6.5-v2) se entrenó en dos etapas: base SFT sobre `data_v6.3_clean` (642.058 pares de entrenamiento y 27.386 de validación en 10 juegos, con 0% de fuga de mapa/vídeo/serie y 0% de exposición a 4 motores OOD retenidos) hasta `SFT-v6 ep1.5`; después SFT correctivo de 1.000 pasos (`global_batch=64`, warmup 60) sobre `data_v6.5_clean_v2` (64.000 pares de recuperación causal y corrección de conflictos anotados con `gpt-6.1-sol high`: 15% recuperación de 5 frames, 10% recuperación de combate bloqueado, 6% corrección de conflicto de memoria, 69% replay limpio). La configuración LoRA usa r=32/alpha=64 en el modelo de lenguaje y en el proyector visual, y r=16/alpha=32 en las 4 capas superiores del ViT. La pérdida es una combinación ponderada: CE de acción motora + 0,50·CE_mem + 0,03·CE_tok0 + 0,07·CE_gate + 0,30·CE_think (con label smoothing 0,05 en think y sin label smoothing en el token BPE exacto de la rama think).

El adaptador RL (`rl-rl15`, RL-v3 SR-Vine GRPO ronda 15) se inicializó desde `sft-s1000` y se entrenó online con Pure Stratified SR-Vine GRPO acoplado al gate congelado, con 16 grupos de tarea por ronda en 4 motores vistos (146 mapas de entrenamiento), cortes de rama estratificados K ∈ {0s, 6s, 12s, 18s} y G=8 ramas paralelas. La model card indica que es el mejor checkpoint de 20 rondas GRPO.

## Capacidades

- Generación de acciones motoras estructuradas para juegos FPS 3D a 20 Hz (paso atómico de 50 ms) mediante secuencias de 6 acciones de 300 ms.
- Razonamiento multimodal imagen-texto con entrada de vídeo comprimido por códec y frame actual de alta resolución.
- Modo de deliberación con etiquetas think activado dinámicamente por el gate reflexivo en CPU.
- Memoria persistente opcional mediante el bloque `<memory>` en la salida.
- Control de flujo de decisión: el gate decide interrupciones de chunk y activaciones de deliberación, permitiendo un presupuesto visual constante O(1).
- Capacidades de recuperación y corrección de conflictos entrenadas explícitamente en el SFT correctivo (desatascos de 5 frames, combate bloqueado, conflictos de memoria).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: sí, mediante el bucle cerrado fast-slow y la memoria entre pasos.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modo think, memoria explícita, doble códec (H.264/codec) para contexto visual.

## Casos de uso

- Investigación en agentes encarnados en tiempo real: el modelo sirve como referencia reproducible para estudiar la separación entre política reflexiva y deliberativa en tareas con restricción de latencia de 50 ms, usando el gate CPU y los LoRA publicados.
- Desarrollo de bots para juegos FPS 3D: el agente puede integrarse en entornos de simulación con observación de píxeles y API de acciones discretas, generando secuencias de 6 acciones de 300 ms por paso.
- Evaluación de técnicas de RL online con GRPO en entornos de juego: los checkpoints `sft-s1000` y `rl-rl15` permiten comparar el efecto del RL sobre la política SFT en los mismos mapas y motores.
- Estudio de compresión de contexto visual por códec: el diseño Codec 2.0-8c (hasta 8 lienzos de 2,4–4,5 s más un frame actual) es un caso práctico para medir cuánto contexto histórico se puede mantener con presupuesto constante.
- Investigación en gates de activación de razonamiento: PureCodecTF-Solid v2.3, con sus umbrales calibrados (VoI_int ≥ 0,0998, W_hat ≥ 0,0444), sirve como baseline para estudiar cuándo merece la pena deliberar en un VLM.
- Benchmarking de VLM en tareas de control motor: el modelo permite evaluar LLaVA-OneVision-2-8B en un dominio de salida estructurada con restricciones de formato estrictas (6 acciones, etiquetas think, `<eoc>`).
- Prototipado de agentes con memoria explícita: el bloque `<memory>` y las pérdidas CE_mem permiten estudiar cómo un VLM mantiene estado entre pasos en tareas secuenciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas internas de entrenamiento (por ejemplo, 20 rondas GRPO, 146 mapas de entrenamiento, 0% `force_empty` en el gate) pero no reporta cifras de MMLU, HumanEval, GSM8K ni de rendimiento en los juegos evaluados.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 8B parámetros; en BF16 requiere aproximadamente 16 GB de VRAM para los pesos, más overhead de activaciones y KV cache. Los adaptadores LoRA son de ~339 MiB cada uno y pueden fusionarse en BF16 antes de servir.
- El gate reflexivo PureCodecTF-Solid v2.3 se ejecuta en CPU con 0% de VRAM y 105.875 parámetros desplegados, por lo que no añade requisitos de GPU.
- GPU recomendadas: no se especifican en la model card. Por tamaño del modelo base (8B en BF16), cabría en A100 40GB, H100, L40S o RTX 4090 (24 GB) con margen limitado en esta última.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) en BF16, aunque la model card no lo confirma.
- Opciones de despliegue: la model card recomienda fusionar los LoRA en BF16 y servir con vLLM para throughput óptimo. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: el paso atómico del entorno es de 50 ms (20 Hz), pero la model card no reporta latencia medida del VLM ni throughput del gate. El gate CPU procesa características de códec cada 50 ms a 320×240.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GamePlayer (YXNiu) | 8B base + LoRA + gate CPU | No disponible | Agente FPS multimodal con doble cerebro fast-slow | Apache 2.0 | Hugging Face, adaptadores PEFT |
| LLaVA-OneVision-2-8B-Instruct | 8B | No disponible | VLM generalista imagen-texto | No disponible en la informacion | Hugging Face (modelo base) |
| Alternativas de agentes de juego con VLM | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros agentes FPS multimodales comparables en la información proporcionada. La comparativa más directa es con el propio modelo base LLaVA-OneVision-2-8B-Instruct, del que GamePlayer hereda la arquitectura y al que añade los adaptadores LoRA y el gate reflexivo.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no hay capacidades multilingües declaradas.
- La model card no reporta benchmarks públicos, por lo que el rendimiento en tareas generales de VLM no está verificado de forma independiente.
- Los adaptadores LoRA están vinculados a una revisión concreta del modelo base (`878cde7e04fd962a6082951d8f83083a73fea588`); usar otra revisión puede romper la compatibilidad.
- El entrenamiento se realizó en 10 juegos (6 offline y 4 online) y la evaluación menciona 4 motores OOD retenidos; el comportamiento fuera de esa distribución no está caracterizado.
- El gate reflexivo tiene umbrales calibrados (VoI_int ≥ 0,0998, W_hat ≥ 0,0444) específicos de la configuración v1.0; recalibrar o cambiar el entorno puede degradar la política.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base LLaVA-OneVision-2-8B-Instruct tiene su propia licencia que debe verificarse antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso en producción.
- Riesgo de alucinación en las etiquetas think y en el bloque `<memory>`: el modelo puede generar razonamiento o memoria inconsistentes con el estado real del juego.
- La latencia del cerebro lento no está cuantificada en la model card; el cumplimiento del paso de 50 ms depende de que el gate evite invocar al VLM en la mayoría de los pasos.
- El formato de salida es estricto (6 acciones de 300 ms, `<eoc>`, etiquetas think); desviaciones del formato pueden requerir post-procesado.

## Enlaces

- Hugging Face: https://huggingface.co/YXNiu/Gameplayer
- Modelo base: https://huggingface.co/lmms-lab-encoder/LLaVA-OneVision-2-8B-Instruct
- Repositorio de código `gameplayer-v3`: no disponible como enlace en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
