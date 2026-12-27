# YNSScarSaiyan/Saiyan-Coder-27B-Bonsai-P6-Vow

## Resumen

Saiyan-Coder-27B-Bonsai-P6-Vow es un fine-tune terciario (1,58 bits) publicado por YNSScarSaiyan sobre el modelo base `s3nh/Bonsai-27B-unpacked-abliterated-uncensored`, a su vez derivado de un checkpoint de 27B entrenado con QAT terciario nativo. El modelo está orientado a un stack propio denominado Saiyan OS, con énfasis en la generación del lenguaje de dominio `.vow` (y su compilador `vowc`), tareas de pilotaje de agentes ("Ghost OS Pilot") y despliegue en pods COHR.

Su relevancia práctica radica en la cuantización terciaria: según la model card, las variantes `TQ1_0` (6,441 GiB) y `TQ2_0` (7,504 GiB) caben íntegramente en VRAM de GPUs de consumo de 8 GB (Intel Arc A750, RTX 4060), lo que permite servir un modelo de 27B en hardware muy limitado sin colapso terciario. El repositorio ocupa 16,1 GB e incluye GGUF, un adaptador LoRA en safetensors y un `mmproj` en F16.

El modelo se distribuye bajo licencia Apache 2.0, aunque no declara idiomas soportados en sus metadatos. El pipeline no está definido y el repositorio no registra descargas ni valoraciones en el momento de la consulta. Se trata de un artefacto muy reciente (creado el 26 de diciembre de 2026) y de alcance comunitario, por lo que la información pública es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cuantizacion terciaria nativa (QAT 1,58 bits); detalles de capas y atencion no disponibles |
| Parametros totales | 27B (segun el nombre del modelo y la model card); recuento no verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQ1_0 (6,441 GiB) y TQ2_0 (7,504 GiB); GGUF terciario |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (TQ1_0, TQ2_0), mmproj F16 en GGUF, LoRA en safetensors y `adapter_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `s3nh/Bonsai-27B-unpacked-abliterated-uncensored`, descrito como un checkpoint de 27B con QAT terciario nativo de 1,58 bits, y de una variante abliterada y sin censura. Sobre esa base se aplica un warm start desde el adaptador `saiyan-coder-27b-p5-vow-lora.safetensors`, que según la model card corresponde a una fase P5 con SFT, DPO y GRPO RLVR en vivo sobre `vowc`. La fase P6-Vow refina el modelo con 200 filas estratificadas de `p6_27b_sft_mixed.jsonl`: trazas de reparación de compilador, diversidad de formulaciones en inglés natural hacia `.vow` y respuestas destiladas de DeepSeek-reasoner con las etiquetas think eliminadas.

El entrenamiento de la fase P6 se ejecutó en HF ZeroGPU (NVIDIA RTX PRO 6000 Blackwell Server Edition MIG 4g.96gb). Antes de publicar, el autor indica que tanto `TQ1_0` como `TQ2_0` pasaron una comprobación en vivo con `llama-cli` sobre generación `.vow` y `vowc`, con cero "ensalada de tokens" multilingüe y un `ascii_ratio` igual o superior a 0,95.

## Capacidades

- Generación de texto conversacional en inglés y en el lenguaje de dominio `.vow` (incluye el compilador `vowc`).
- Reparación de trazas de compilador y generación de sintaxis `.vow` a partir de descripciones en inglés natural.
- Razonamiento orientado a agentes ("Ghost OS Pilot", pods COHR), según la model card.
- Salida con proporción ASCII controlada (el autor reporta `ascii_ratio` ≥ 0,95 en las comprobaciones en vivo).
- Capacidad multimodal potencial: el repositorio incluye un `mmproj` en F16, compatible con proyección visual en llama.cpp; no se detallan las modalidades concretas soportadas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte multilingüe: no disponible; la model card menciona específicamente la ausencia de ensalada de tokens multilingüe, lo que sugiere que no es un modelo multilingüe.
- Modo de pensamiento: no disponible (las respuestas destiladas se recortaron de etiquetas think).

## Casos de uso

- Generación y reparación de código `.vow`: el modelo está entrenado con trazas de reparación de compilador y `vowc`, por lo que puede convertir descripciones en inglés natural a `.vow` y corregir errores de compilación en ese lenguaje.
- Piloto de agentes ("Ghost OS Pilot"): la model card lo presenta como el modelo de pilotaje del stack Saiyan OS, por lo que encaja en bucles de agente donde se necesitan respuestas cortas y deterministas en formato `.vow`.
- Despliegue en pods COHR: la intención declarada es servir el modelo en pods de cómputo propios; con TQ1_0 (6,441 GiB) cabe en VRAM de 8 GB y permite un nodo por réplica.
- Prototipado en GPU de consumo: desarrolladores con RTX 4060 8 GB o Intel Arc A750 8 GB pueden cargar el modelo íntegro en VRAM mediante llama.cpp y `TQ1_0`, sin descarga a RAM principal.
- Evaluación de inferencia terciaria: útil como referencia para comparar el comportamiento de cuantizaciones TQ1_0 frente a TQ2_0 sobre un mismo base de 27B.
- Fine-tuning adicional comunitario: el repositorio incluye el adaptador LoRA en safetensors, lo que permite reentrenar o fusionar sobre el base con parámetros extra.
- Integración experimental multimodal: el `mmproj` en F16 hace posible experimentar con llama.cpp en flujos que involucren proyección de imágenes, aunque no se detallan las capacidades resultantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6,441 GiB para `TQ1_0` y 7,504 GiB para `TQ2_0`, según la model card.
- GPU de entrada objetivo: Intel Arc A750 8 GB y NVIDIA RTX 4060 8 GB; el modelo cabe íntegro en VRAM en ambos casos.
- GPU recomendadas: el autor cita la NVIDIA RTX PRO 6000 Blackwell Server Edition (MIG 4g.96gb) para el entrenamiento; no se detallan GPU recomendadas para inferencia en producción.
- Cabe en GPU de consumo: sí, en modelos de 8 GB de VRAM con TQ1_0 y TQ2_0 según la model card.
- Opciones de despliegue: llama.cpp / llama-cli (usado por el autor para las comprobaciones), GGUF compatible con ecosistemas que admiten TQ1_0/TQ2_0; no se documenta compatibilidad con vLLM, TGI, Ollama ni servidores compatibles con OpenAI.
- Latencia y throughput: no disponibles.
- Verificaciones de integridad: el autor publica hashes SHA-256 de los cuatro artefactos principales (`tq1_0.gguf`, `tq2_0.gguf`, `mmproj-f16.gguf`, LoRA safetensors) y `adapter_config.json`.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables en el mismo formato terciario y con la misma tarea (`.vow` y stack Saiyan OS). Los modelos de 27B habituales en GGUF Q4 emplean cuantizaciones de 4 bits y no comparten la restricción de VRAM de 8 GB que este modelo busca resolver. Como referencia mínima:

| Modelo | Parametros | Contexto | Cuantizacion principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saiyan-Coder-27B-Bonsai-P6-Vow | 27B (no verificado) | no disponible | TQ1_0 / TQ2_0 (terciaria) | Apache 2.0 | Hugging Face |
| `s3nh/Bonsai-27B-unpacked-abliterated-uncensored` (base) | 27B | no disponible | Terciaria QAT nativa | no disponible | Hugging Face |
| Otros modelos de 27B en GGUF | 27B | no disponible | Q4_K_M, Q5_K_M y superiores | variable | Hugging Face |

## Limitaciones y advertencias

- El modelo es un fine-tune comunitario con 0 descargas y 0 likes en el momento de la consulta; no hay validación externa publicada.
- El base está abliterado y sin censura, lo que puede implicar menor fiabilidad en contenidos sensibles y mayor riesgo de salidas no deseadas en producción.
- El ajuste P6 se hizo con solo 200 filas estratificadas, por lo que la especialización `.vow` puede ser estrecha y sobreajustada a ese conjunto.
- No se ha publicado longitud de contexto, idiomas soportados ni evaluación de benchmarks; cualquier uso en producción debe validarse con pruebas propias.
- La identificación de parámetros es por nombre y model card; el autor advierte que el alcance del recuento de parámetros no está verificado.
- Compatibilidad de formatos terciarios TQ1_0/TQ2_0 limitada: solo funciona en backends que los soportan (llama.cpp reciente); no hay evidencia de integración con OpenAI-compatible servers ni vLLM.
- La licencia Apache 2.0 cubre los pesos publicados, pero el modelo base tiene su propia licencia que no aparece en la información disponible; conviene verificar antes de uso comercial.
- El modelo está pensado para un stack propietario (Saiyan OS, Vow, Ghost OS Pilot, COHR Pod): fuera de ese contexto, sus capacidades generales no están evaluadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YNSScarSaiyan/Saiyan-Coder-27B-Bonsai-P6-Vow
- Modelo base: https://huggingface.co/s3nh/Bonsai-27B-unpacked-abliterated-uncensored
