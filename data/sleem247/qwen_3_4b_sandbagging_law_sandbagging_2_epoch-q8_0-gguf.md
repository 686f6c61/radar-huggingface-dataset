# Sleem247/qwen_3_4b_sandbagging_law_sandbagging_2_epoch-Q8_0-GGUF

## Resumen

Este repositorio contiene un adaptador LoRA en formato GGUF (cuantización Q8_0) derivado del adaptador `introspection-auditing/qwen_3_4b_sandbagging_law_sandbagging_2_epoch`, que a su vez se construye sobre el modelo base Qwen/Qwen3-4B. El adaptador fue entrenado mediante SFT (supervised fine-tuning) con la librería TRL y convertido a GGUF con el espacio GGUF-my-LoRA de ggml.ai. Su nombre sugiere un experimento de auditoría de introspección centrado en el fenómeno del "sandbagging" (rendimiento deliberadamente degradado) en el dominio legal.

Se trata, por tanto, de un artefacto de investigación más que de un modelo de producción: no es un modelo completo, sino un delta de pesos LoRA que debe aplicarse sobre Qwen3-4B. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye model card propia más allá de las instrucciones de uso con llama.cpp. La relevancia es acotada: sirve a quienes investigan comportamiento estratégico de modelos, evaluación de capacidades ocultas y técnicas de auditoría por introspección.

El dato de "parámetros totales" reportado por Hugging Face (33.030.144) corresponde al tamaño del adaptador LoRA, no al modelo base, que tiene 4 mil millones de parámetros según su denominación. Toda la información adicional sobre entrenamiento, datos o evaluación no está disponible en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B |
| Parámetros totales | 33.030.144 (adaptador LoRA); modelo base Qwen3-4B: 4 mil millones (según denominación) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el repositorio (heredada del modelo base Qwen3-4B) |
| Tipos de cuantización | Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |
| Librería | peft, llama-cpp |
| Tamaño del repo | 0,1 GB |
| Modelo base | introspection-auditing/qwen_3_4b_sandbagging_law_sandbagging_2_epoch (a su vez sobre Qwen/Qwen3-4B) |
| Método de ajuste | SFT con TRL |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer decoder-only de 4 mil millones de parámetros. El ajuste se realizó mediante LoRA con SFT usando TRL, según las etiquetas del repositorio. El nombre del adaptador original (`sandbagging_law_sandbagging_2_epoch`) indica dos épocas de entrenamiento sobre un conjunto de datos orientado al dominio legal y a la elicitación de sandbagging, aunque la composición del dataset, el número de tokens y los hiperparámetros no están documentados en este repositorio.

La conversión a GGUF se realizó con el espacio GGUF-my-LoRA de ggml.ai, que transforma los pesos LoRA al formato que consume llama.cpp mediante los parámetros `--lora` de `llama-cli` o `llama-server`. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto condicionada por el adaptador LoRA sobre Qwen3-4B.
- Ajuste específico orientado a comportamiento de sandbagging en tareas legales (según el nombre del adaptador; no verificado en documentación).
- Uso como adaptador dinámico en llama.cpp: se carga junto al modelo base sin fusionar pesos.
- Compatibilidad con `llama-cli` y `llama-server` para inferencia local.
- Capacidades heredadas del modelo base Qwen3-4B (razonamiento, código, multilingüismo): no documentadas en este repositorio, por lo que no se pueden confirmar.
- Soporte de tool calling, agentes o thinking mode: no disponible en la información del repositorio.

## Casos de uso

- Auditoría de introspección: cargar el adaptador sobre Qwen3-4B en llama.cpp para reproducir los experimentos del autor original sobre si el modelo reporta fielmente sus propias capacidades. Es adecuado porque el adaptador está pensado precisamente para ese fin de investigación.
- Investigación sobre sandbagging: comparar el comportamiento del modelo base con y sin el adaptador para medir degradación deliberada de rendimiento en tareas legales.
- Evaluación de seguridad de modelos: usar el adaptador como caso de prueba en pipelines de red-teaming que detecten modelos que ocultan capacidades.
- Reproducibilidad de experimentos: al estar en GGUF Q8_0, permite ejecutar el adaptador en hardware de consumo sin necesidad de GPUs de datacenter, facilitando la replicación por parte de otros investigadores.
- Docencia e investigación académica: estudiar cómo se comporta un LoRA de dominio legal sobre un modelo pequeño en escenarios controlados.
- Integración en servidores locales de inferencia: desplegar `llama-server` con el adaptador para prototipar aplicaciones de análisis legal en entornos aislados.
- No se recomienda para producción en atención al cliente, generación de código o tareas generales: el adaptador está especializado en un comportamiento de investigación y no hay evidencia de calidad general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador Q8_0 ocupa aproximadamente 0,1 GB; el modelo base Qwen3-4B en Q8_0 requiere del orden de 4-5 GB, y en Q4_K_M alrededor de 2,5-3 GB (estimación según tamaño, no confirmada en el repositorio).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para el modelo base cuantizado; A100/H100 solo si se necesita el modelo base en precisión completa.
- Cabe en GPU de consumo: sí, con el modelo base en cuantizaciones Q4-Q8.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) con `--lora`; no se documenta compatibilidad con vLLM, TGI u Ollama para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Este adaptador (Sleem247, Q8_0 GGUF) | 33 M (LoRA) sobre Qwen3-4B | no disponible | no disponible | GGUF LoRA | Artefacto de investigación, 0 descargas |
| Adaptador original (introspection-auditing) | no disponible | no disponible | no disponible | PEFT | Fuente del que deriva este GGUF |
| Qwen/Qwen3-4B (base) | 4 mil millones | según model card de Qwen | según model card de Qwen | safetensors, GGUF | Modelo completo con documentación oficial |
| Otros LoRA de auditoría/introspección | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables directos en la información disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere Qwen3-4B como base y llama.cpp para cargarlo; no funciona con `transformers` sin convertir el GGUF de vuelta o usar el adaptador PEFT original.
- La licencia no está declarada en el repositorio, lo que impide confirmar si se permite uso comercial; debe consultarse la licencia del adaptador original y de Qwen3-4B.
- El adaptador está entrenado para un comportamiento de sandbagging; usarlo en producción podría producir respuestas deliberadamente degradadas o poco fiables.
- No hay información sobre sesgos, datos de entrenamiento ni evaluación, por lo que no se puede valorar su calidad ni su robustez.
- Riesgo de alucinación inherente al modelo base Qwen3-4B, no evaluado en este repositorio.
- Idiomas soportados no documentados; el ajuste parece orientado al inglés legal.
- Repositorio sin descargas ni validación comunitaria: no hay evidencia de que funcione correctamente más allá de la conversión automática.
- Fecha de creación futura (2026-12-07) en los metadatos: posible error de registro; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sleem247/qwen_3_4b_sandbagging_law_sandbagging_2_epoch-Q8_0-GGUF
- Adaptador original: https://huggingface.co/introspection-auditing/qwen_3_4b_sandbagging_law_sandbagging_2_epoch
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Espacio GGUF-my-LoRA: https://huggingface.co/spaces/ggml-org/gguf-my-lora
- Documentación de llama.cpp server: https://github.com/ggerganov/llama.cpp/blob/master/examples/server/README.md
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
