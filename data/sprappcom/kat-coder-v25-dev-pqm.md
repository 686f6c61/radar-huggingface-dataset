# sprappcom/kat-coder-v25-dev-pqm

## Resumen

Oaica 35B A3B (identificador de repositorio `kat-coder-v25-dev-pqm`) es un empaquetado del modelo de código y tool calling Kwaipilot/KAT-Coder-V2.5-Dev, un MoE de la familia Qwen3.6 con 35.000 millones de parámetros totales y 3.000 millones activos. Lo publica sprappcom dentro de su línea de artefactos `oaica-35b-a3b`, y esta variante concreta corresponde al carril `k4h`, es decir, el contenedor propietario `.oqm` para el motor de inferencia `oaica` escrito en Rust y CUDA.

El modelo upstream no se ha modificado: no hay fine-tune ni merge, solo un reempaquetado de los pesos Apache-2.0 originales de Kwaipilot (Kuaishou) en un formato que permite arranque autónomo sin GGUF y con los expertos enrutados mapeables en CPU. Eso permite ejecutar el bloque MoE en el host y reservar la VRAM para las capas densas, de modo que el modelo puede correr incluso con 0 GB de VRAM a costa de tráfico host-dispositivo.

La relevancia práctica es doble: por un lado ofrece un modelo de código con tool calling de 35B-A3B en un contenedor listo para servir; por otro, la capa de formato y motor es propietaria (BCZ Singapore), lo que condiciona seriamente su uso comercial. El repositorio es de 39,9 GB y contiene los pesos en `.oqm`, no en safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen3.6-35B-A3B), con atención Gated DeltaNet según etiquetas del autor |
| Parametros totales | 35B (denominación del autor; no se detalla el recuento exacto) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de servicio usa `--max-seq 8192`) |
| Tipos de cuantizacion | no disponible; el contenedor `k4h` empaqueta pesos en formato propietario `.oqm` con expertos enrutados en región mapeable por CPU |
| Idiomas soportados | inglés y código (`en`, `code`) |
| Licencia | `other` / `bcz-proprietary` para el contenedor y el motor; pesos base Apache-2.0 |
| Formato de pesos | `.oqm` (contenedor propietario `oaica`), tokenizer `.tok` (`apexneu_unified_48k_v5`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen3.6 con 35B parámetros totales y 3B activos por token, orientado a código y tool calling. Las etiquetas del autor mencionan `gated-deltanet`, lo que sugiere componentes de atención lineal híbrida junto con atención estándar, aunque la model card no detalla la proporción de capas ni la configuración exacta. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo upstream.

La contribución de este repositorio no es de entrenamiento sino de empaquetado: el contenedor `k4h` usa un modo de packing con `--cpu-moe-passthrough` que duplica los expertos enrutados en una región mapeable por CPU, de forma que el bloque MoE puede permanecer en el host. El motor `oaica` (Rust/CUDA) gestiona la caché de expertos (`--moe-cache-experts`) y el reparto de capas en CPU (`--n-cpu-moe`). El tokenizer incluido es `apexneu_unified_48k_v5`, con un vocabulario de aproximadamente 48.000 entradas. El repositorio incluye además `kat_v25.pqm`, byte a byte idéntico al `.oqm` (mismo sha256), conservado por compatibilidad con el identificador ya distribuido.

## Capacidades

- Generación de texto y código en inglés, con foco declarado en tareas de programación.
- Tool calling y function calling, según las etiquetas del autor y la descripción del modelo upstream.
- Razonamiento multi-paso orientado a agentes, por la línea "coder" y "tool-calling" del modelo base.
- Ejecución con expertos en CPU: el bloque MoE puede residir en el host, permitiendo inferencia con VRAM muy baja o nula.
- Tokenizer propio de 48k entradas empaquetado junto con los pesos.
- No se declaran capacidades de visión en este repositorio; existe un artefacto hermano separado (`oaica-35b-a3b-vision`) para esa función.
- No se declaran capacidades de audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Asistente de código en IDE o CLI: el modelo base está especializado en generación y edición de código, y el contenedor permite servirlo en local con `oaica_server` exponiendo un endpoint HTTP en el puerto indicado.
- Automatización de refactorizaciones: con 3B parámetros activos por token, el coste por token generado es bajo en comparación con un denso de 35B, lo que hace viable procesar lotes grandes de archivos.
- Pipelines de CI/CD con tool calling: el modelo puede invocar herramientas (ejecutar tests, consultar APIs internas) y encadenar pasos, integrándose como servicio en el flujo de integración.
- Despliegue en hardware modesto: gracias al modo `--cpu-moe-passthrough`, se puede ejecutar en máquinas sin GPU dedicada o con GPU de gama baja, útil para entornos de desarrollo y pruebas.
- Servicio de agentes de codificación multi-paso: la combinación de tool calling y contexto de servicio configurable (hasta 8192 en el ejemplo) permite bucles de razonamiento con herramientas.
- Evaluación comparativa de motores de inferencia: el formato `.oqm` y el motor `oaica` permiten medir latencia y throughput frente a GGUF/llama.cpp en el mismo modelo base.
- Prototipado de asistentes técnicos en inglés: al soportar solo inglés y código, encaja en documentación técnica, revisión de PRs y generación de tests en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. El contenedor está diseñado para funcionar incluso con 0 GB de VRAM, derivando los expertos a CPU; con GPU, el reparto se ajusta con `--n-cpu-moe` y `--gpu-mem`.
- GPU recomendadas: no se especifican. Por el tamaño del artefacto (39,9 GB) y el modo de ejecución, tiene sentido plantearlo en A100/H100 para mantener más expertos en dispositivo, o en RTX 4090 con un número elevado de capas MoE en CPU.
- Cabe en GPU de consumo: sí, en el sentido de que puede arrancar con VRAM baja o nula, a costa de latencia por tráfico host-dispositivo.
- Opciones de despliegue: exclusivamente el motor `oaica` (`oaica_server`) con las variables `OAICA_OQM`, `OAICA_OQM_STANDALONE` y `OAICA_TOKENIZER`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.oqm` es propietario y no es GGUF.
- Latencia y throughput: no disponibles. El autor advierte que el modo de packing penaliza por el tráfico de expertos entre host y dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Oaica 35B A3B k4h (este) | 35B | 3B | no disponible (ejemplo 8192) | Contenedor propietario BCZ; pesos base Apache-2.0 | `.oqm` | Hugging Face, motor `oaica` |
| Kwaipilot/KAT-Coder-V2.5-Dev | 35B | 3B | no disponible | Apache-2.0 | safetensors (upstream) | Hugging Face |
| oaica-35b-a3b (carril bf16) | 35B | 3B | no disponible | Contenedor propietario BCZ; pesos base Apache-2.0 | `.oqm` bf16 | Hugging Face |

La comparación con alternativas de otros fabricantes (por ejemplo, otros MoE de código de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: el contenedor `.oqm` y el motor `oaica` son propietarios de BCZ Singapore Pte Ltd y no están cubiertos por Apache-2.0. El uso comercial del artefacto empaquetado requiere revisar el fichero `NOTICE`.
- Dependencia de un motor cerrado: no se puede servir con vLLM, llama.cpp, Ollama ni TGI; el formato `.oqm` solo lo interpreta `oaica`.
- Idiomas: solo inglés y código. No hay soporte declarado de castellano ni de otras lenguas.
- Contexto: la información disponible no confirma la ventana máxima; el ejemplo de servicio limita a 8192 tokens, lo que puede ser insuficiente para repositorios grandes.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad ni tasas de error; al ser un modelo de código, los fallos pueden producir APIs o dependencias inexistentes.
- Sesgos: no se publica información sobre sesgos conocidos.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria.
- Identificador `-dev` congelado por razones históricas: puede inducir a confusión sobre el estado del artefacto.
- El modelo base está marcado como "Dev"; no se garantiza paridad con la versión final del producto KAT-Coder.

## Enlaces

- Repositorio del modelo: https://huggingface.co/sprappcom/kat-coder-v25-dev-pqm
- Modelo base: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Carril bf16 y conjunto completo de artefactos: https://huggingface.co/sprappcom/oaica-35b-a3b
- Variante con torre de visión: https://huggingface.co/sprappcom/oaica-35b-a3b-vision
- Familia malaya: https://huggingface.co/sprappcom/oaica-35b-a3b-malay
- Familia malaya (coder): https://huggingface.co/sprappcom/oaica-35b-a3b-malay-coder
- Familia malaya (agents): https://huggingface.co/sprappcom/oaica-35b-a3b-malay-agents
- Familia malaya (vision): https://huggingface.co/sprappcom/oaica-35b-a3b-malay-vision
- Aviso legal y atribución por componente: https://huggingface.co/sprappcom/oaica-35b-a3b-dev/blob/main/NOTICE
