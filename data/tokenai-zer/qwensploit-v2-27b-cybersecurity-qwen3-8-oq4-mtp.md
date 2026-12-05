# TokenAI-zer/Qwensploit-V2-27B-CyberSecurity-Qwen3.8-oQ4-mtp

## Resumen

Qwensploit-V2-27B-CyberSecurity-Qwen3.8-oQ4-mtp es una cuantización mixta de 4/5/6/8 bits en formato MLX del modelo Qwensploit V2 27B, un ajuste fino QLoRA orientado a ciberseguridad desarrollado por xtools-at sobre Qwen3.8-27B. Esta variante la publica TokenAI-zer, un tercero no afiliado al autor original, y está pensada exclusivamente para ejecución en Apple Silicon mediante el runtime oMLX. Conserva la cabeza MTP (multi-token prediction) del modelo fuente, lo que permite decodificación especulativa y acelera la generación en hardware de Apple.

El modelo resuelve el problema de desplegar un asistente especializado en seguridad ofensiva y defensiva en equipos de sobremesa con memoria unificada, sin necesidad de GPUs de centro de datos. Con 27.781.427.952 parámetros totales y un peso en disco de 16,31 GiB repartidos en cuatro shards safetensors, cabe en configuraciones de 32 GB o superiores. La arquitectura es multimodal (Qwen3_5ForConditionalGeneration) con 64 capas de texto, tamaño oculto de 5120 y una torre de visión de 333 tensores en BF16.

Es relevante ahora porque combina tres tendencias: la especialización vertical en ciberseguridad (pentesting, CTF, análisis de vulnerabilidades), la cuantización mixta por módulo para preservar calidad en capas sensibles, y el soporte de decodificación especulativa mediante MTP en el ecosistema MLX. El límite de contexto declarado en configuración es de 262.144 tokens, aunque el contexto usable real depende de la memoria disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con torre de visión), 64 capas de texto, hidden size 5120 |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens en config (límite arquitectónico, no garantía de memoria) |
| Tipos de cuantizacion | Mixta 4/5/6/8 bits, afín, group size 64 (oMLX oQ4): 259 módulos a 4 bits, 236 a 5 bits, 4 a 6 bits, 6 a 8 bits |
| Idiomas soportados | en |
| Licencia | qwensploit-upstream-terms (other), ver LICENSE-NOTICE.md |
| Formato de pesos | safetensors MLX (4 shards, 16,31 GiB); no es GGUF ni PyTorch |
| MTP | 1 capa oculta y 29 tensores en el índice de pesos |
| Torre de vision | 333 tensores en BF16 |
| Tamano del repo | 17,5 GB |

## Arquitectura y entrenamiento

El modelo fuente es un ajuste fino QLoRA de Qwen3.8-27B, un transformer multimodal con torre de visión. La cadena de linaje pasa por Qwen3.8-27B-CodeForge-3xMerge, luego por una variante UNCENSORED-heretic, y finalmente por el ajuste QLoRA en ciberseguridad. Esta cuantización no reentrena nada: aplica precisión mixta por módulo sobre los pesos BF16 originales, manteniendo la cabeza MTP intacta para habilitar decodificación especulativa en oMLX.

La cuantización es lossy y no se han publicado resultados de benchmarks posteriores a la cuantización. El `quantization_config` del config.json registra el layout exacto por módulo, de modo que cualquier cargador MLX reproduce la asignación de bits sin ambigüedad. Los detalles de entrenamiento del modelo base (composición del dataset, número de tokens, uso de RLHF/DPO) están documentados en la model card upstream de xtools-at, no en esta variante.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable (`reasoning_effort`: xhigh por defecto, medium, low; `enable_thinking: false` para omitirlo).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión.
- Conocimiento especializado en ciberseguridad: pentesting, red team, investigación de vulnerabilidades, codificación segura, CTF y seguridad defensiva.
- Generación y análisis de código, comandos y scripts orientados a seguridad.
- Decodificación especulativa mediante cabeza MTP cuando el runtime la habilita.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Investigación de vulnerabilidades: el modelo puede analizar fragmentos de código y describir posibles vectores de ataque, adecuado por su ajuste específico en vulnerability research y su ventana de contexto amplia.
- Ejercicios de red team autorizados: genera hipótesis de explotación y comandos de prueba en entornos controlados, con la advertencia de revisar manualmente cada salida.
- Retos CTF: asiste en la resolución de challenges de reversing, criptografía o web explotando su especialización y su capacidad de razonamiento extendido con `reasoning_effort: xhigh`.
- Revisión de código seguro: integrado en un flujo local sobre Apple Silicon, permite auditar repositorios sin enviar código a servicios externos, algo crítico en entornos con requisitos de confidencialidad.
- Formación y concienciación: sirve como asistente educativo para explicar técnicas de ataque y defensa en cursos de seguridad, con la ventaja de ejecutarse en local.
- Análisis de capturas y diagramas: al ser multimodal, puede recibir imágenes (por ejemplo, capturas de pantalla de herramientas o diagramas de red) y razonar sobre ellas en inglés.
- Laboratorio de seguridad con presupuesto limitado: un Mac con memoria unificada de 32 GB o más puede ejecutar el modelo vía oMLX sin GPU dedicada, cubriendo prototipado y pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica publicada es una prueba de humo de decodificación: 56,2 tok/s en un Apple M5 Max de 128 GB con oMLX, MTP activado, prompt de 63 tokens y unos 600 tokens generados con `reasoning_effort: low`. El autor advierte que es una ejecución única y no un benchmark reproducible.

## Requisitos de hardware

- VRAM/memoria estimada: 16,31 GiB de pesos en disco; en la práctica se necesita memoria unificada suficiente para pesos, caché KV y contexto. Con 32 GB se puede operar con contexto moderado; 64 GB o más permite contextos amplios.
- Hardware objetivo: Apple Silicon exclusivamente (el formato es MLX). El autor reporta pruebas en un Apple M5 Max de 128 GB.
- GPU NVIDIA/AMD: no soportadas por esta variante; para esas plataformas existen los GGUF de xtools-at y mradermacher.
- Cabe en equipos consumer de Apple con 32 GB o más; no cabe en configuraciones de 16 GB.
- Despliegue: oMLX (`omlx serve --model-dir ... --port 8000`). Requiere un runtime MLX con soporte de visión Qwen3.5 y, para aprovechar la aceleración, la cabeza MTP activada y el parser de razonamiento `qwen_3_5`.
- Throughput estimado: 56,2 tok/s en decodificación según la prueba de humo del autor; varía con longitud de contexto, prompt y tasa de aceptación del MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (oQ4-mtp) | 27,78 B | 262.144 (config) | safetensors MLX mixto 4/5/6/8 bits | qwensploit-upstream-terms | Solo Apple Silicon, MTP incluido, 16,31 GiB |
| oQ8-mtp (mismo autor) | 27,78 B | 262.144 (config) | safetensors MLX 8 bits uniforme | qwensploit-upstream-terms | 27,94 GiB, 42,7 tok/s en la misma prueba, más fiel a BF16 |
| Qwensploit-V2-27B BF16 (xtools-at) | 27,78 B | 262.144 (config) | safetensors transformers | qwensploit-upstream-terms | Referencia de calidad, requiere mucha más memoria |
| Qwensploit-V2-27B GGUF (xtools-at / mradermacher) | 27,78 B | 262.144 (config) | GGUF | qwensploit-upstream-terms | Para llama.cpp y GPUs no Apple |

## Limitaciones y advertencias

- Cuantización lossy sin benchmarks publicados: la calidad puede degradarse respecto al BF16, especialmente en tareas de razonamiento largo o generación de código sensible.
- Solo inglés: la model card declara únicamente `en`, por lo que el rendimiento en castellano no está garantizado.
- Exclusivo de Apple Silicon: no se puede usar en GPUs NVIDIA, AMD ni en CPU convencional sin recurrir a otras variantes.
- El contexto de 262.144 tokens es un límite de arquitectura, no una garantía: en la práctica estará limitado por la memoria unificada disponible.
- Licencia `other` con términos upstream propios (qwensploit-upstream-terms): es imprescindible revisar LICENSE-NOTICE.md antes de cualquier uso comercial o redistribución.
- El modelo fuente pasó por una variante etiquetada como UNCENSORED-heretic, lo que implica un alineamiento de seguridad reducido; pueden aparecer salidas dañinas o instrucciones peligrosas.
- Riesgo de alucinación en comandos, exploits y referencias a vulnerabilidades; toda salida debe revisarse manualmente antes de ejecutarla.
- No es un agente autónomo: el autor lo describe como asistente de investigación y análisis, no como herramienta de ejecución automática.
- Uso previsto restringido a investigación legítima, educación, defensa y pentesting autorizado; no debe emplearse para acceso no autorizado, robo de credenciales ni despliegue de malware.
- Variante no oficial: TokenAI-zer no está afiliado a xtools-at, por lo que la trazabilidad y el soporte dependen de terceros.

## Enlaces

- Repositorio de esta variante: https://huggingface.co/TokenAI-zer/Qwensploit-V2-27B-CyberSecurity-Qwen3.8-oQ4-mtp
- Variante oQ8-mtp: https://huggingface.co/TokenAI-zer/Qwensploit-V2-27B-CyberSecurity-Qwen3.8-oQ8-mtp
- Modelo base BF16: https://huggingface.co/xtools-at/Qwensploit-V2-27B-CyberSecurity-Qwen3.8
- GGUF del autor: https://huggingface.co/xtools-at/Qwensploit-V2-27B-CyberSecurity-Qwen3.8-GGUF
- GGUF de mradermacher: https://huggingface.co/mradermacher/Qwensploit-V2-27B-CyberSecurity-Qwen3.8-GGUF
- GGUF imatrix de mradermacher: https://huggingface.co/mradermacher/Qwensploit-V2-27B-CyberSecurity-Qwen3.8-i1-GGUF
- Colección Qwensploit: https://huggingface.co/collections/xtools-at/qwensploit-cybersec-6ad62fa5c989cb6b06b36423
- Modelo original Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Merge CodeForge-3xMerge: https://huggingface.co/xtools-at/Qwen3.8-27B-CodeForge-3xMerge
- Variante UNCENSORED-heretic: https://huggingface.co/xtools-at/Qwen3.8-27B-CodeForge-3xMerge-UNCENSORED-heretic
- Aviso de licencia: https://huggingface.co/TokenAI-zer/Qwensploit-V2-27B-CyberSecurity-Qwen3.8-oQ4-mtp/blob/main/LICENSE-NOTICE.md
