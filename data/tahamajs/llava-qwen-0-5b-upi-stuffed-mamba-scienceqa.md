# tahamajs/llava-qwen-0.5b-upi-stuffed-mamba-scienceqa

## Resumen

`llava-qwen-0.5b-upi-stuffed-mamba-scienceqa` es un checkpoint experimental de visión-lenguaje publicado por el usuario tahamajs dentro del proyecto NeuralOps, una "attention surgery zoo" que sustituye capas de atención cuadrática de un modelo base por bloques de estado selectivo (SSM) de estilo Mamba. El punto de partida es `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM de 0,5B parámetros formado por una torre de visión SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64).

La intervención quirúrgica reemplaza la atención en 18 de las 24 capas del decodificador (patrón híbrido 3:1) por el operador `SelectiveMamba`, manteniendo 6 capas de atención cuadrática como anclas y congelando la torre de visión, el proyector, los MLP y los embeddings. El modelo se destila a partir del profesor original y se evalúa sobre el subconjunto con imágenes de ScienceQA (validación), donde alcanza un 44,38 % de precisión frente al 63,75 % del profesor.

Su relevancia es metodológica más que de producto: documenta de forma transparente el coste en precisión de reemplazar atención por SSM en un VLM pequeño, publica el delta de pesos (116,24 MB frente a 1,66 GB del base, un 93,2 % menos) y deja el código del operador en abierto bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM híbrido: SigLIP congelado (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas con 18 capas sustituidas por SSM selectivo (`SelectiveMamba`, patrón `hybrid_3_1`) y 6 capas de atención cuadrática ancla |
| Parametros totales | No disponible de forma explícita (modelo base de 0,5B; el artefacto guardado contiene 246 tensores de atención modificados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; el repo no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors en FP16 (`attention_weights.safetensors`, 116,24 MB) más `surgical_manifest.json` con la topología de la cirugía |

## Arquitectura y entrenamiento

El modelo parte de `llava-interleave-qwen-0.5b-hf`: torre SigLIP congelada, proyector multimodal MLP de dos capas y decodificador Qwen2 de 24 capas con dimensión 1024, 16 cabezas y head_dim 64. La cirugía sustituye `self_attn` en 18 de las 24 capas por `SelectiveMamba`, un bloque SSM selectivo con parámetros B, C y dt dependientes de la entrada: h_t = Ā_t · h_{t-1} + B̄_t · x_t, y_t = C_t · h_t + D · x_t, con Ā_t = exp(dt_t · A). Las capas 3, 7, 11, 15, 19 y 23 conservan atención cuadrática como anclas. La model card aclara que el nombre histórico "UPI-Stuffed" se retiró porque ninguna de las características que sugería (Uncertainty Penalty, Interpolation, Stuffing) estaba realmente implementada; el registro canónico es `selective_mamba`.

El entrenamiento es una destilación de conocimiento en dos etapas sobre ScienceQA: 69 pasos de optimización en total (26 en la etapa 1 y 43 en la etapa 2), 120,8 segundos de duración y 15.018 MB de VRAM pico en una NVIDIA GeForce RTX 3090 de 24 GB. Solo se entrenan las capas de atención modificadas y los layernorm del decodificador; la torre de visión, el proyector, los MLP y los embeddings permanecen congelados. El delta de pesos resultante ocupa 116,24 MB frente a los 1,66 GB del modelo base completo, una reducción del 93,2 % (14,64 veces más pequeño).

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`) y respuesta a preguntas visuales.
- Razonamiento visual sobre contenido STEM: la evaluación se realiza sobre el subconjunto con imágenes de ScienceQA.
- Conversación multimodal con plantilla de chat (`chat_template.json` incluido en el repo).
- Formato de salida compatible con el ecosistema LLaVA/Qwen2 (tokenizador BPE con `tokenizer.json`, `vocab.json` y `merges.txt`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la metadata del modelo.
- Modo de razonamiento explícito (etiquetas think), visión adicional o audio: no disponible.

## Casos de uso

- Investigación en arquitecturas híbridas atención-SSM: el checkpoint sirve como punto de partida reproducible para medir el impacto de sustituir atención por Mamba en un VLM pequeño, con código del operador en abierto en el repositorio NeuralOps.
- Experimentos de destilación de conocimiento sobre modelos de 0,5B: la telemetría publicada (69 pasos, 120,8 s, 15 GB de VRAM) permite reproducir el protocolo de destilación en una única RTX 3090 y comparar curvas de precisión y perplejidad.
- Evaluación de compresión de artefactos: el delta de 116,24 MB frente a 1,66 GB del base es un caso práctico para estudiar técnicas de almacenamiento selectivo de pesos en lugar de checkpoints completos.
- Docencia y divulgación sobre VLM: el modelo cabe en una GPU de consumo y su arquitectura está documentada capa por capa en `surgical_manifest.json`, lo que facilita explicar cómo se compone un LLaVA con torre SigLIP, proyector y decodificador Qwen2.
- Prototipado de asistentes educativos sobre preguntas STEM con imagen: aunque la precisión es baja (44,38 %), el tamaño reducido permite desplegarlo en entornos de desarrollo para iterar sobre prompts y plantillas de chat antes de pasar a un modelo mayor.
- Banco de pruebas para pipelines de inferencia multimodal: útil para validar integraciones de tokenizador, preprocesador de imagen (`preprocessor_config.json`) y plantilla de chat sin consumir los recursos de un VLM de mayor tamaño.
- Estudio de regresiones por sustitución de operadores: la comparativa explícita entre profesor (63,75 %), modelo pre-KD (30,63 %) y modelo final (44,38 %) sirve como referencia para calibrar cuánta precisión se recupera con destilación tras una cirugía agresiva.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imágenes, split de validación:

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 30,63 | 44,38 | +13,75 |
| Perplejidad | 2,45 | 3,77 | 3,31 | -0,46 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió 15.018 MB en una RTX 3090 de 24 GB, por lo que la inferencia en FP16 debería situarse muy por debajo de esa cifra dado el tamaño del modelo base (0,5B).
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para FP16; el autor usó una NVIDIA GeForce RTX 3090 (24 GB) para el entrenamiento.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores; no hay mediciones publicadas de VRAM de inferencia.
- Opciones de despliegue: la model card documenta la API pública de NeuralOps Hub (`neuralops.hub`) con PyTorch y PIL. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos es un delta quirúrgico que requiere el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para reconstruir el checkpoint completo.
- Latencia y throughput: no disponibles; solo se publica el tiempo de entrenamiento (120,8 s para 69 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-upi-stuffed-mamba-scienceqa` | 0,5B (base) | No disponible | 44,38 % accuracy; PPL 3,31 | MIT | Hugging Face (58 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | No disponible | 63,75 % accuracy; PPL 2,45 | No disponible en la información | Hugging Face |
| Otras variantes de la Attention Surgery Zoo de NeuralOps | No disponible | No disponible | No disponible | MIT (según el repo NeuralOps) | Hugging Face |

No se dispone de datos de benchmarks de otros VLM comparables de 0,5B en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión significativa frente al profesor: 44,38 % frente a 63,75 % en ScienceQA, una caída de 19,37 puntos porcentuales tras la cirugía y la destilación.
- El modelo pre-KD parte de un 30,63 % de precisión, lo que indica que la sustitución de atención por SSM degrada gravemente el rendimiento antes de la destilación.
- El nombre "UPI-Stuffed" es engañoso: la propia model card reconoce que las características que sugería no estaban implementadas; el operador real es un SSM selectivo estándar de estilo Mamba.
- Sesgos conocidos: no documentados, pero al estar entrenado únicamente sobre ScienceQA en inglés, el dominio y el idioma están fuertemente restringidos.
- Riesgo de alucinación: alto en dominios fuera de ScienceQA; el modelo no ha sido evaluado en otras tareas visuales.
- Limitaciones de contexto e idioma: solo inglés; longitud de contexto no especificada.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `llava-interleave-qwen-0.5b-hf` tiene su propia licencia que debe verificarse por separado.
- El artefacto publicado es un delta quirúrgico (`attention_weights.safetensors`, 246 tensores) que requiere el modelo base para funcionar; no es un checkpoint autónomo.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- El entrenamiento es muy corto (69 pasos, 120,8 s), por lo que el modelo debe considerarse un prototipo de investigación, no un sistema listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-upi-stuffed-mamba-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/upi_stuffed_mamba.py
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
