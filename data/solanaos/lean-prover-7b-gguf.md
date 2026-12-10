# SolanaOS/lean-prover-7b-GGUF

## Resumen

SolanaOS Lean Prover 7B (GGUF) es una cuantización comunitaria del modelo DeepSeek-Prover-V2-7B, publicada por SolanaOS para su uso local con llama.cpp y Ollama en flujos de demostración automática de teoremas en Lean 4. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de los pesos oficiales de DeepSeek a formato GGUF, orientada a servir el verificador y el bucle de relleno de `sorry` de la herramienta `lean-prover`.

El modelo base, DeepSeek-Prover-V2-7B, es un transformer de 6.910.365.696 parámetros (aproximadamente 6,91 mil millones) especializado en generación de pruebas formales para Lean 4. Esta versión GGUF conserva esa especialización y la empaqueta en dos cuantizaciones (Q4_K_M y Q8_0) pensadas para ejecución en CPU o en GPU de consumo, lo que reduce la barrera de entrada para investigadores que quieran experimentar con demostración formal sin infraestructura de datacenter.

La relevancia actual radica en que permite desplegar un prover de Lean 4 en hardware modesto y con una licencia MIT heredada del modelo original, integrándose en pipelines locales mediante una API compatible con OpenAI servida por `llama-server`. El repositorio incluye además notas de despliegue y un demo alojado, aunque la información pública sobre el modelo base es limitada en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base DeepSeek-Prover-V2-7B, detalles no disponibles en la información proporcionada) |
| Parámetros totales | 6.910.365.696 (≈6,91 B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (los ejemplos de uso emplean `-c 4096`, pero no se confirma como máximo) |
| Tipos de cuantización | Q4_K_M (3,93 GiB) y Q8_0 (6,84 GiB) |
| Idiomas soportados | No disponible (especializado en Lean 4, lenguaje formal) |
| Licencia | MIT (heredada de DeepSeek, Copyright (c) 2023 DeepSeek) |
| Formato de pesos | GGUF (generado con llama.cpp b13000: `convert_hf_to_gguf.py` a bf16 y luego `llama-quantize`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza transformer y su tamaño de 6,91 mil millones de parámetros. Se sabe que DeepSeek-Prover-V2-7B es un modelo especializado en demostración formal para Lean 4, pero esta ficha no dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a GGUF se realizó con la herramienta oficial de llama.cpp en la etiqueta b13000, partiendo de la revisión `a8d9e14432b2e8dd9df2a4d4e70f1ba9bc8d9b7b` del repositorio de DeepSeek.

Como innovación destacable del ecosistema que rodea a esta cuantización, la model card menciona que estos modelos "suelen razonar durante mucho tiempo antes de responder", por lo que recomienda presupuestos generosos de tokens de salida y de tiempo por hueco (`--hole-seconds`) en el bucle de prueba. El repositorio incluye un script de conversión, un log de `llama-bench` y notas de servicio en Fly.io dentro del directorio `model/` del proyecto `lean-prover`.

## Capacidades

- Generación de pruebas formales en Lean 4, incluyendo el relleno de `sorry` en teoremas incompletos.
- Razonamiento de múltiples pasos con cadenas de razonamiento largas antes de emitir la respuesta final.
- Integración con el verificador de Lean 4 del proyecto `lean-prover` para validar las pruebas generadas.
- Servicio mediante API compatible con OpenAI a través de `llama-server` (rutas `/v1/models` y `/v1/chat/completions`).
- Ejecución en CPU con llama.cpp y en Ollama mediante `Modelfile` o integración con Hugging Face (`hf.co/SolanaOS/lean-prover-7b-GGUF:Q4_K_M`).
- Capacidades multilingües: no disponibles; el modelo está orientado a un lenguaje formal (Lean 4).
- Tool calling y function calling: no documentados en la información disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Relleno automático de `sorry` en desarrollos Lean 4: el modelo se conecta a `lean-prover` mediante `--backend openai` y `--base-url` apuntando a un `llama-server` local, generando candidatos de prueba que el kernel de Lean verifica después. Es adecuado porque el bucle de la herramienta está diseñado específicamente para esta tarea.
- Asistencia a investigadores en formalización matemática: un investigador puede lanzar el modelo en su estación de trabajo con la cuantización Q4_K_M (3,93 GiB) para generar borradores de pruebas que luego revisa y completa manualmente.
- Docencia de Lean 4: el modelo puede servir como generador de ejemplos de pruebas y soluciones de referencia en un entorno de aula, ejecutándose en CPU sin necesidad de GPU dedicada.
- Integración en pipelines de CI para verificación formal: mediante `llama-server` con endpoint compatible con OpenAI, un job de integración continua puede solicitar pruebas candidatas y pasarlas al verificador de Lean antes de aceptar un cambio.
- Prototipado de agentes de demostración: el modelo puede actuar como componente generador dentro de un agente que itera entre propuesta de prueba y verificación con el kernel, aprovechando su tendencia a razonar en pasos largos.
- Despliegue en entornos con recursos limitados: la cuantización Q8_0 (6,84 GiB) permite mayor fidelidad en máquinas con más memoria, mientras que Q4_K_M cubre escenarios de CPU pura con 8 hilos, según el benchmark incluido.
- Servicio de API local para herramientas de edición: un editor o IDE puede consultar el endpoint local para sugerir tácticas o pruebas parciales mientras el usuario escribe código Lean.

## Benchmarks y rendimiento

La model card incluye únicamente un resultado de `llama-bench` sobre la cuantización Q4_K_M, con llama.cpp b13000, 8 hilos de CPU, `-p 512 -n 128 -r 2`. Solo se registró la fila de procesamiento de prompt (`pp512`); no hay resultado de generación (`tg`).

| Modelo | Tamaño | Parámetros | Backend | Hilos | Test | t/s |
|---|---|---|---|---|---|---|
| llama 256M Q4_K - Medium (etiqueta de llama-bench para este archivo) | 3,93 GiB | 6,91 B | CPU | 8 | pp512 | 70,34 ± 3,43 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, MiniF2F u otros) en la información disponible. No se guardó log de `llama-bench` para Q8_0, por lo que no hay cifras de esa cuantización.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M requiere al menos ~3,93 GiB de pesos más overhead de contexto y KV cache; Q8_0 requiere ~6,84 GiB más el mismo overhead. Con contexto de 4096 tokens conviene reservar margen adicional.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría en GPUs de consumo con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070) para Q4_K_M, y en GPUs de 12 GB o más para Q8_0 con contexto moderado; estas estimaciones son orientativas y no están confirmadas por el autor.
- CPU: el benchmark incluido se ejecutó en CPU con 8 hilos, alcanzando 70,34 t/s en procesamiento de prompt (pp512) para Q4_K_M.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`Modelfile` o `ollama run hf.co/SolanaOS/lean-prover-7b-GGUF:Q4_K_M`), y servicio alojado en Fly.io con API compatible con OpenAI tras el despliegue indicado en la model card.
- Latencia y throughput de generación: no disponibles (el log de `llama-bench` no incluyó la fila `tg`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| SolanaOS Lean Prover 7B (GGUF) | 6,91 B | No disponible | Lean 4, cuantizado para CPU | MIT | GGUF (Q4_K_M, Q8_0) |
| deepseek-ai/DeepSeek-Prover-V2-7B | 6,91 B | No disponible | Lean 4, pesos originales | MIT | Safetensors (formato original de DeepSeek) |
| Otros provers de Lean 4 de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación con alternativas de la misma categoría no está disponible en la información proporcionada. El único comparable directo documentado es el modelo base del que se derivan estos GGUF.

## Limitaciones y advertencias

- No es un modelo nuevo: es una cuantización comunitaria del modelo de DeepSeek; la calidad depende enteramente del modelo base.
- La cuantización introduce pérdida de fidelidad respecto a los pesos originales en bf16, especialmente en Q4_K_M.
- Riesgo de alucinación en pruebas formales: las pruebas generadas deben verificarse siempre con el kernel de Lean 4; el modelo puede producir pasos plausibles pero inválidos.
- El modelo tiende a razonar durante mucho tiempo antes de responder, lo que exige presupuestos amplios de tokens de salida y de tiempo por hueco; sin ellos, puede truncar pruebas.
- Idiomas soportados no documentados; el modelo está orientado a Lean 4 y no se recomienda para generación de texto general.
- Contexto máximo no confirmado; los ejemplos de la model card usan 4096 tokens, lo que puede ser insuficiente para teoremas con dependencias largas.
- La API compatible con OpenAI del servicio alojado estará disponible "tras el próximo despliegue" según la model card; las rutas `/healthz` y `/v1/status` ya funcionan, pero las rutas OpenAI no estaban activas en el momento de redactar la información.
- El acceso a `/v1/prove` requiere sesión de wallet Solana (SIWS); `PROVER_AUTH_TOKEN` está retirado e ignorado.
- El modelo opcional `clawd-prove` solo responde mientras `musebook-prover` esté activo.
- Licencia MIT: permite uso comercial, pero exige mantener el aviso de copyright de DeepSeek y atribuir al autor original al redistribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SolanaOS/lean-prover-7b-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-Prover-V2-7B
- Revisión del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-Prover-V2-7B/tree/a8d9e14432b2e8dd9df2a4d4e70f1ba9bc8d9b7b
- Herramienta lean-prover: https://github.com/Solizardking/lean-prover
- Directorio de conversión y notas: https://github.com/Solizardking/lean-prover/tree/main/model
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Demo alojado: https://prover.clawdcompute.us
- Estado del servicio: https://prover.clawdcompute.us/healthz y https://prover.clawdcompute.us/v1/status
- App opcional clawd-prove: https://prove.clawdcompute.us
- Archivo Q4_K_M: https://huggingface.co/SolanaOS/lean-prover-7b-GGUF/blob/main/prover-q4_k_m.gguf
- Archivo Q8_0: https://huggingface.co/SolanaOS/lean-prover-7b-GGUF/blob/main/prover-q8_0.gguf
