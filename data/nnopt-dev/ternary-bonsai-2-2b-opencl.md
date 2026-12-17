# nnopt-dev/Ternary-Bonsai-2-2B-OpenCL

## Resumen

Ternary-Bonsai-2-2B-OpenCL es un port del modelo Ternary-Bonsai-2-2B de Prism ML a un runtime OpenCL propio desarrollado por nnopt, pensado para ejecutar el modelo íntegramente en la GPU Adreno 840 de un Samsung Galaxy S26+ con Android 16. El repositorio incluye el runtime (host en C++ y kernels OpenCL C, sin llama.cpp), un binario Android precompilado y los pesos convertidos al formato propietario `.tqb` (448 MB empaquetados en ternario) junto al tokenizador `.tkb`.

El modelo base es un transformer de 2B parámetros con pesos ternarios (Q2_0), orientado a generación de texto en dispositivo con un presupuesto de memoria muy reducido. El port demuestra que es posible ejecutar el modelo completo en la GPU móvil, incluyendo embedding, transformadas de Hadamard, lm_head y argmax, dejando la CPU únicamente para la tokenización, con un consumo pico de 586 MB y una tasa de decodificación de 72,7 tokens/s.

La relevancia radica en que valida una vía práctica para inferencia local de LLM en móviles de gama alta sin depender de llama.cpp ni de servidores en la nube, con verificación de paridad frente a la implementación de referencia en CPU (100,0 % de acuerdo en el siguiente token).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y atención no disponibles) |
| Parametros totales | 2B (según el nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 16.384 tokens |
| Tipos de cuantizacion | pesos ternarios Q2_0 empaquetados sin pérdida (`.tqb`), activaciones Q8_0 con productos punto int8, caché KV en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tqb` (ternario empaquetado, 448 MB) y `.tkb` (tokenizador); el modelo base está en GGUF (Q2_0) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que se trata de un transformer de 2B parámetros con pesos ternarios Q2_0. El port de nnopt repaqueta esos pesos de forma sin pérdida y los mantiene empaquetados en la GPU, empleando activaciones Q8_0 con productos punto int8 (el mismo esquema que llama.cpp en CPU) y caché KV en fp16. La GPU ejecuta todo el grafo, incluidas las transformadas de Hadamard, el embedding, el lm_head y el argmax; la CPU solo tokeniza.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se describe ninguna innovación de decodificación especulativa: el rendimiento reportado corresponde a decodificación token a token sin especulación.

## Capacidades

- Generación de texto en modalidad texto a texto (sin visión).
- Contexto de hasta 16.384 tokens.
- Ejecución íntegra en GPU móvil Adreno 840 mediante OpenCL, con pesos ternarios empaquetados.
- Tokenización en CPU; el resto del pipeline (embedding, transformadas de Hadamard, lm_head, argmax) en GPU.
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Asistentes de texto en dispositivo: el modelo puede generar respuestas de hasta 128 tokens en unos 1,8 s a 72,7 tokens/s, lo que permite integrarlo en aplicaciones Android que requieren privacidad y funcionamiento sin conexión.
- Autocompletado y redacción en teclados móviles: con 305 ms hasta el primer token y 586 MB de pico de memoria, encaja en el presupuesto de una app de teclado que sugiere frases o completa párrafos.
- Resumen de notas y correos locales: el contexto de 16.384 tokens permite procesar documentos medianos sin salir del dispositivo, evitando enviar datos a la nube.
- Clasificación y etiquetado de texto en lote: la tasa de prefill de 318 tokens/s facilita procesar entradas cortas en pipelines de análisis local (reseñas, tickets, mensajes).
- Generación de respuestas en juegos o chatbots integrados: la latencia de 305 ms al primer token y 72,7 tokens/s permiten conversaciones fluidas en tiempo real dentro de una app.
- Prototipado de inferencia ternaria en móvil: el repositorio sirve como referencia reproducible (REPRO.md, report.html) para equipos que quieran validar cuantización ternaria en GPUs Adreno antes de portar sus propios modelos.
- Evaluación comparativa frente a CPU: al mantener paridad del 100,0 % en el siguiente token con llama.cpp, permite usar el móvil como banco de pruebas de aceleración GPU sin cambiar el comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se reportan métricas de ejecución verificadas en un Samsung Galaxy S26+ (Snapdragon 8 Elite Gen 5, Adreno 840, Android 16):

| Metrica | Valor |
|---|---|
| Decodificacion | 72,7 tokens/s (un token por paso, sin decodificacion especulativa) |
| Prefill | 318 tokens/s |
| Time to first token | 305 ms |
| Tiempo de carga | 395 ms |
| Memoria pico | 586 MB |
| Acuerdo con llama.cpp (CPU) | 100,0 % en siguiente token (umbral: 98,0 %) |
| Respuestas identicas token a token | 2 de 3 pruebas de 128 tokens; la tercera coincidio 62 tokens y luego divergio por empate casi exacto entre dos tokens |

## Requisitos de hardware

- VRAM/RAM: aproximadamente 650 MB libres en el dispositivo; pico medido de 586 MB con pesos Q2_0 empaquetados (448 MB) y caché KV en fp16.
- GPU: Adreno 840 (Snapdragon 8 Elite Gen 5) verificada; el runtime usa OpenCL y está orientado a GPUs Adreno.
- GPU de escritorio: no disponible; el repositorio no reporta resultados en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible (el port está enfocado a móvil; no se documenta ejecución en GPUs de escritorio).
- Despliegue: runtime propio de nnopt (host C++ y kernels OpenCL C, sin llama.cpp), con `fetch.sh`, `deploy.sh` y `run.sh` sobre `adb`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Recompilación: requiere Linux x86-64 o macOS arm64 con git, curl, python3 (venv) y compilador C/C++.
- Latencia y throughput: 305 ms al primer token, 318 tokens/s de prefill, 72,7 tokens/s de decodificación, 395 ms de carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-2B-OpenCL (este) | 2B | 16.384 | Apache 2.0 | Hugging Face (nnopt-dev) | Port OpenCL para Adreno 840; 72,7 tok/s y 586 MB pico |
| prism-ml/Ternary-Bonsai-2-2B-gguf | 2B | no disponible | Apache 2.0 | Hugging Face | Modelo base en GGUF Q2_0; referencia de paridad |
| nnopt-dev/Ternary-Bonsai-2-2B-QAIRT | 2B | no disponible | Apache 2.0 (según base) | Hugging Face | Variante para NPU del mismo modelo base |
| Alternativas de 2B en cuantización estándar (p. ej. Q4) | 2B | no disponible | variable | Hugging Face | No se dispone de datos comparativos en la información proporcionada |

No se dispone de comparativas de rendimiento frente a otros modelos de 2B en la información proporcionada.

## Limitaciones y advertencias

- Solo modalidad texto; no hay soporte de visión.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- El runtime es específico de nnopt y de GPUs Adreno; no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI en este repositorio.
- La verificación de paridad se realizó sobre tres pruebas de 128 tokens; en una de ellas hubo divergencia tras 62 tokens por empate casi exacto entre dos tokens, lo que indica que pequeñas diferencias numéricas pueden alterar la salida en casos límite.
- Los pesos ternarios Q2_0 implican una pérdida de precisión intrínseca frente a cuantizaciones de mayor ancho de bit; no se reportan evaluaciones de calidad (MMLU, HumanEval, GSM8K) que cuantifiquen ese impacto.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes; el modelo base es de Prism ML y el port OpenCL es trabajo de nnopt (job NN-5BE94C).
- Requiere aproximadamente 650 MB de RAM libre y un dispositivo Adreno; no se garantiza funcionamiento en otros SoC.
- Riesgo de alucinación: no evaluado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2-2B-OpenCL
- Carpeta del port: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2-2B-OpenCL/tree/main/sm8850-gpu-q2_0
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-gguf
- Variante NPU: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2-2B-QAIRT
- Plataforma nnopt: https://nnopt.dev
