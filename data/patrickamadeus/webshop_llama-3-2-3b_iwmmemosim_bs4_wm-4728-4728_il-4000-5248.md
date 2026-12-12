# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.4000.5248

## Resumen

webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.4000.5248 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de un artefacto de investigación más que de un modelo listo para producción: el nombre codifica el experimento (entorno WebShop, brazo "IWM", "memosim", batch size 4, ventana de memoria 4728, longitud de interacción 4000-5248) y el README indica que son pesos en el paso 4.000 de un entrenamiento de 5.248 pasos.

El modelo parte de la arquitectura Llama 3.2 de 3B parámetros (transformer decoder-only denso, aproximadamente 3.606 millones de parámetros según los safetensors) y hereda el contexto de 128.000 tokens y las capacidades del modelo instruct original. El ajuste parece orientado a tareas de agente en entornos simulados de compra (WebShop), con memoria episódica o "imagined experience", según se deduce del identificador del run y del repositorio enlazado.

Su relevancia es limitada y muy específica: sirve como evidencia reproducible de un experimento de investigación sobre agentes con memoria, no como un modelo generalista recomendable. No tiene descargas ni likes, carece de model card descriptiva y no publica benchmarks, por lo que cualquier uso en producción debería considerarse experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.2-3B-Instruct; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (heredados de Llama 3.2: principalmente ingles y multilingue limitado) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2-3B-Instruct: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado originalmente por Meta con un corpus multilingüe de varios billones de tokens y posteriormente alineado con SFT y RLHF/DPO. El checkpoint aquí publicado no modifica esa arquitectura; solo ajusta los pesos.

El ajuste fino corresponde a un experimento identificado como "IWM" (probablemente "imagined world model" o similar) dentro del repositorio github.com/patrickamadeus/imagined-experience, en la rama repro/srreal, con run NR_RUN=srrwsabmemo. Se entrenó con batch size 4 y un schedule de 5.248 pasos, del cual se publican los pesos del paso 4.000. El nombre incluye parámetros de memoria (memosim, WM.4728.4728) y de longitud de interacción (IL.4000.5248), lo que sugiere entrenamiento sobre episodios de agente con ventanas de memoria e interacción de miles de tokens. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales. El repositorio `resume/` del autor contiene la configuración exacta, hashes del dataset y commit de git, pero no se detalla su contenido aquí.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2-3B-Instruct.
- Generación de código y matemáticas básicas propias del modelo base de 3B.
- Soporte de tool calling / function calling heredado del formato instruct de Llama 3.2.
- Capacidad de operar como agente en entornos simulados de compra (WebShop), presumiblemente con memoria episódica o "imagined experience" según el identificador del run.
- Multilingüismo limitado, heredado del modelo base (inglés dominante, con soporte parcial de otros idiomas).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) específicas.

## Casos de uso

- Investigación reproducible en agentes con memoria: el checkpoint permite replicar el experimento del repositorio imagined-experience y comparar el efecto de la memoria episódica en tareas WebShop.
- Evaluación de ajuste fino sobre Llama 3.2-3B: sirve como punto de comparación frente al modelo base Instruct para medir la degradación o mejora en tareas generales tras el entrenamiento específico.
- Prototipado de agentes de compra simulada: se puede desplegar en entornos WebShop o similares para probar políticas de decisión multi-paso con contexto largo.
- Estudio de olvido catastrófico: al ser un fine-tuning de 4.000 pasos sobre un modelo de 3B, es útil para analizar cuánto retiene de las capacidades originales.
- Base para nuevos ajustes: al estar en safetensors y con licencia Llama 3.2, puede servir como punto de partida para experimentos propios de RL o SFT.
- Docencia y demostraciones: su tamaño de 3B permite ejecutarlo en hardware modesto para ilustrar pipelines de agentes con memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (con contexto de 128.000 tokens el KV cache puede superar varios GB adicionales).
- VRAM estimada en cuantización 8 bits: ~4 GB; en 4 bits: ~2,5 GB (estimaciones a partir del tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo y batch alto; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado; RTX 3090/4080 también viables.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores con cuantización 8/4 bits y contexto reducido.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan los pesos safetensors a los formatos correspondientes (no se publican GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMmemosim (este) | 3,6 B | 128k (heredado) | llama3.2 | Hugging Face, 0 descargas | Checkpoint de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3,1 B | 32k | Apache 2.0 | Hugging Face | Alternativa permisiva con buen rendimiento multilingüe |
| Phi-3.5-mini-instruct | 3,8 B | 128k | MIT | Hugging Face | Alternativa con licencia muy permisiva |

## Limitaciones y advertencias

- Modelo de investigación sin model card descriptiva, sin benchmarks y con 0 descargas: no hay evidencia de calidad ni de robustez.
- Riesgo elevado de alucinación y de degradación de capacidades generales tras el fine-tuning específico sobre WebShop.
- Idiomas soportados no documentados; se espera un rendimiento inferior al modelo base en idiomas distintos del inglés.
- Licencia Llama 3.2: permite uso comercial con restricciones (atribución "Built with Llama", límite de 700 millones de usuarios mensuales, políticas de uso aceptable); conviene revisar los términos antes de desplegar.
- El checkpoint está en el paso 4.000 de 5.248, por lo que no es el estado final del entrenamiento.
- No se publican cuantizaciones ni formatos alternativos; el despliegue requiere conversión manual.
- Posible sobreajuste al entorno WebShop y a la configuración concreta del experimento (batch 4, ventanas de memoria específicas).

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.4000.5248
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
