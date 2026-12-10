# patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.5214.5214

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.5214.5214` es un fine-tune del modelo instructivo Llama-3.2-3B-Instruct de Meta, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint de investigación derivado de un entrenamiento sobre el entorno ALFWorld, un benchmark de agentes que deben resolver tareas de manipulation de objetos en un mundo textual mediante instrucciones en lenguaje natural. El nombre del repositorio codifica la configuración experimental: brazo "SRmemo", batch size 16, y el paso 5.214 de un schedule de 5.214 pasos totales (es decir, el checkpoint final).

El modelo conserva la arquitectura transformer decoder-only de Llama-3.2-3B-Instruct, con 3.606.752.256 parámetros totales según los pesos en safetensors. No se trata de un lanzamiento de producto ni de un modelo con model card descriptiva: el README es mínimo y solo indica el origen del checkpoint, la run de entrenamiento (`srralfmemoown`) y la rama del repositorio de código (`repro/srreal` de github.com/patrickamadeus/imagined-experience). Esto lo sitúa como un artefacto de reproducibilidad para investigación en agentes y aprendizaje por refuerzo o imitación, no como un modelo listo para producción.

Su relevancia es acotada pero clara para quien investiga agentes basados en LLM: ofrece un punto de control reproducible de un experimento concreto sobre ALFWorld, con la configuración exacta y los hashes del dataset en la carpeta `resume/`. Para el resto de desarrolladores, es un modelo de nicho con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación de capacidades.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), según modelo base |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128k tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, tal como corresponde a la familia Llama 3.2. El fine-tune no introduce cambios arquitectónicos documentados; se aplica sobre los pesos del modelo instructivo de Meta.

El entrenamiento se realizó sobre el entorno ALFWorld, según se deduce del nombre del repositorio y de la referencia al proyecto `imagined-experience`. El checkpoint corresponde al paso 5.214 de un schedule de 5.214 pasos, con batch size 16 y brazo experimental "SRmemo". La model card indica que solo se publican los pesos: el estado del optimizador permanece en la máquina de entrenamiento, y la carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o aprendizaje por imitación. No se describen innovaciones técnicas adicionales más allá del propio protocolo experimental.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Llama-3.2-3B-Instruct, aunque no se documenta una evaluación específica tras el fine-tune.
- Razonamiento multi-paso orientado a agentes: el entrenamiento sobre ALFWorld sugiere especialización en tareas de manipulación de objetos y navegación en entornos textuales, pero no hay evidencia publicada de su rendimiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para este fine-tune (el modelo base lo soporta, pero no se confirma que se conserve).
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no disponibles; el modelo base es solo texto.
- Modo agente: el nombre del experimento y el entorno ALFWorld apuntan a un uso como policy de agente, pero sin documentación de formato de prompt ni de acciones soportadas.

## Casos de uso

- Reproducción de experimentos en ALFWorld: el checkpoint permite replicar la run `srralfmemoown` con la configuración exacta almacenada en `resume/`, útil para validar resultados de investigación en agentes.
- Investigación en aprendizaje por refuerzo o imitación sobre entornos textuales: sirve como punto de partida o como baseline para comparar variantes del brazo "SRmemo".
- Estudio de la degradación de capacidades tras fine-tune: al ser un fine-tune de un modelo instructivo pequeño, permite analizar cómo cambian las habilidades generales del base tras entrenar en una tarea concreta.
- Evaluación de agentes en tareas de manipulación de objetos: el modelo puede emplearse como policy en entornos tipo ALFWorld para medir tasas de éxito en instrucciones como "coloca la taza en el fregadero".
- Generación de trayectorias sintéticas para entrenamiento de agentes: si el modelo conserva la capacidad instructiva del base, podría generar pasos de acción para aumentar datasets de agentes, aunque esto requeriría validación empírica.
- Docencia y experimentación con Llama 3.2: al ser un modelo de 3,6B parámetros, cabe en GPUs de consumo y permite experimentar con fine-tunes de agentes sin infraestructura grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5-3 GB (no se publican versiones GGUF, pero podría generarse con llama.cpp o similar).
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para FP16; RTX 3060 de 12 GB o superiores para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 y en tarjetas con 6 GB en cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (previa conversión a GGUF), transformers con PyTorch.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.5214.5214 | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face, ampliamente usado |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face, ampliamente usado |

La comparación con el modelo base es la más directa: este fine-tune parte de Llama-3.2-3B-Instruct y añade entrenamiento específico en ALFWorld, pero sin benchmarks publicados no es posible afirmar que mejore al base en tareas generales. Frente a Qwen2.5-3B-Instruct o Phi-3.5-mini-instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 o MIT) y la ausencia de documentación de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar del modelo base, es probable que arrastre sesgos de Llama 3.2, pero no hay evaluación específica.
- Riesgo de alucinación: no evaluado; el fine-tune sobre una tarea concreta puede degradar la fidelidad en dominios generales.
- Limitaciones de contexto o idioma: no se documentan; el contexto efectivo tras el fine-tune no está confirmado y los idiomas soportados no se especifican.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; es necesario revisar los términos antes de cualquier despliegue.
- Caveat para producción: el modelo es un artefacto de investigación sin model card descriptiva, sin benchmarks y con cero descargas; no hay evidencia de robustez, seguridad ni calidad. No se recomienda su uso en producción sin una evaluación exhaustiva.
- Ausencia de estado del optimizador: solo se publican pesos; no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuración de `resume/` y el estado del optimizador en la máquina original.
- Formato de prompt y acciones: no se documenta el formato de entrada/salida esperado para tareas de agente, lo que dificulta su uso directo.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.5214.5214
- Repositorio de código: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- ALFWorld (benchmark): no se proporciona enlace en la información disponible.
