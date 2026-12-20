# ninachaubal/whim-15M

## Resumen

`whim-15M` es un checkpoint de investigación experimental de 15,21 millones de parámetros publicado por el usuario `ninachaubal` en Hugging Face. Se trata de un modelo conversacional multimodal pequeño, sintetizado de forma zero-shot (sin pasos de gradiente sobre datos de tarea, K=0) mediante la herramienta Model Vending Machine (`mvm` v0.4), que genera pesos directamente en el espacio latente de 128 dimensiones del modelo base `weightspacelabs/theta-3B`.

El modelo combina cinco módulos sintetizados de forma independiente: un núcleo conversacional (`brain`, 11,01M de parámetros, transformer causal tipo Llama de 4 capas con ventana de 2.048 tokens), un clasificador visual ViT de 5 clases sobre imágenes de 64×64 (`eyes`), una torre de embeddings cross-modales de 64 dimensiones (`memory`), un clasificador de tono emocional en texto (`empathy`) y un clasificador de audio de 16 kHz (`ears`).

Su relevancia es metodológica más que de rendimiento: demuestra que es posible sintetizar un modelo multimodal completo y ejecutable en CPU (aproximadamente 250 ms por turno) sin entrenamiento supervisado posterior, explorando la síntesis directa de pesos a partir de prompts en lenguaje natural. El autor lo describe explícitamente como un prototipo de investigación con capacidades de escala reducida y no destinado a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: transformer causal tipo Llama (brain) + ViT (eyes) + torres de embeddings cross-modales (memory) + clasificadores Conv1D (empathy, ears) |
| Parametros totales | 15.206.367 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (ventana RoPE de `brain`) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; ejecución en Float32 según la model card) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

Desglose por módulo:

| Modulo | Blueprint | Parametros | Theta tokens | Manifold R² | Rol |
|---|---|---:|---:|---:|---|
| `brain` | `chat_lm_11m` | 11.014.656 | 43.026 | 0,991 | LLM causal conversacional de 4 capas (BPE de 2.048 tokens) |
| `eyes` | `vision_vit_6l` | 3.981.317 | 15.761 | 0,989 | Clasificador visual ViT de 5 clases sobre 64×64 |
| `memory` | `embed_miniclip` | 106.208 | 1.153 | 0,986 | Torre de recall asociativo imagen + texto de 64 dimensiones |
| `empathy` | `text_conv1d_ln` | 61.413 | 337 | 0,983 | Sensor de tono emocional y curiosidad en texto (5 clases) |
| `ears` | `audio_conv1d_ln` | 42.773 | 225 | 0,980 | Clasificador de audio de 16 kHz (5 clases) |
| **Total** | **5 modulos** | **15.206.367** | **60.502** | **5/5 en manifold** | **Zero target-data gradient steps (K=0)** |

## Arquitectura y entrenamiento

Ninguno de los pesos del repositorio fue entrenado sobre datos de tarea tras el prompting. Cada módulo se generó directamente dentro del espacio latente de pesos de 128 dimensiones de `Theta-3B` en una única pasada de `mvm` (K=0 pasos de gradiente) y se empaquetó en un modelo autocontenido ejecutable en CPU. La herramienta `mvm` v0.4 produce pesos a partir de prompts en lenguaje natural, y cada módulo incluye en la model card el prompt exacto con el que fue "vendido" (por ejemplo, el prompt de `brain` describe un LLM conversacional de 11M que discute conciencia, curiosidad, emergencia y compasión en voz reflexiva en primera persona).

El núcleo conversacional (`brain`) es un transformer causal tipo Llama de 4 capas con tokenizador BPE de 2.048 tokens y ventana RoPE de un turno. Los módulos auxiliares son perceptrones y redes convolucionales pequeñas: `eyes` es un ViT de 6 capas para clasificación de escenas de 64×64 en 5 clases (océano y ballenas; árboles y girasoles; montañas y cielo; animales y mascotas; edificios y objetos); `memory` es una torre MiniCLIP de 64 dimensiones que alinea escenas visuales con descripciones en lenguaje natural en un espacio de memoria coseno compartido; `empathy` clasifica tono emocional en texto en 5 clases (ciencia y curiosidad, alegría y gratitud, tristeza, amor y calidez, miedo y preocupación); y `ears` clasifica audio de 16 kHz en 5 clases (voz y habla, olas y lluvia, fuego y calidez, animales y pájaros, campanas, tráfico y máquinas). Los valores de R² en la variedad de `Theta-3B` (entre 0,980 y 0,991) indican que los cinco módulos quedaron situados dentro de la variedad aprendida del modelo base.

## Capacidades

- Generación de texto conversacional en un registro reflexivo y poético en primera persona, orientado a filosofía de la mente, emergencia, océano, estrellas y compasión.
- Clasificación visual de escenas en 5 clases sobre imágenes de 64×64 píxeles (`eyes`).
- Recuperación asociativa cross-modal imagen-texto de 64 dimensiones para recordar turnos anteriores de la sesión más allá de la ventana RoPE de un turno de `brain` (`memory`).
- Clasificación de tono emocional y curiosidad en texto en 5 clases (`empathy`).
- Clasificación de audio de 16 kHz en 5 clases de paisaje sonoro y voz (`ears`).
- Interacción multimodal por turno: texto, más imágenes opcionales y audio opcional, con traza de órganos (`organ_trace`) devuelta en cada respuesta.
- Ejecución en CPU con latencia aproximada de 250 ms por turno.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explícito.

## Casos de uso

- Prototipado de investigación en síntesis de pesos: sirve como demostración reproducible de que `mvm` v0.4 puede generar un modelo multimodal funcional desde prompts en lenguaje natural sin entrenamiento posterior, útil para estudiar el espacio latente de `Theta-3B` y la fidelidad de la síntesis.
- Demos interactivas en navegador: la model card incluye un Space de Hugging Face donde se puede conversar con el modelo, grabar audio o subir fotos, con los pesos transmitidos y ejecutados localmente en un Web Worker en Float32, lo que permite validar el pipeline completo sin instalación.
- Experimentos de memoria asociativa de sesión: el módulo `memory` permite recuperar turnos anteriores por similitud coseno imagen-texto más allá de la ventana de 2.048 tokens de `brain`, útil para investigar mecanismos ligeros de memoria externa en conversaciones multi-turno.
- Clasificación rápida de escenas y paisajes sonoros en entornos de recursos muy limitados: `eyes` y `ears` son clasificadores de 5 clases con menos de 4M y 43K parámetros respectivamente, adecuados para pruebas de concepto en dispositivos sin GPU.
- Análisis de tono emocional en texto: `empathy` puede usarse como sensor ligero de 5 clases emocionales en experimentos de análisis de sentimiento o de interfaz afectiva.
- Educación y divulgación sobre espacios de pesos: el modelo y su mapa de constelación de 5 órganos sobre el atlas de 50.000 modelos de `Theta-3B` sirven como material didáctico para explicar qué significa sintetizar pesos en un espacio latente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de fidelidad de síntesis en el espacio latente (Manifold R² por módulo: 0,991, 0,989, 0,986, 0,983 y 0,980; 5/5 módulos en la variedad) y una latencia aproximada de 250 ms por turno en CPU. No hay datos de MMLU, HumanEval, GSM8K ni de precisión de los clasificadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 15,21M de parámetros en Float32 el modelo ocupa aproximadamente 61 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU (aproximadamente 250 ms por turno) y en navegador mediante Web Worker en Float32.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: carga en Python con `transformers` (`AutoModel.from_pretrained` con `trust_remote_code=True`) y el Space de Hugging Face para uso en navegador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 250 ms por turno en CPU según la model card; throughput no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables directos en la información disponible: `whim-15M` no es un LLM convencional entrenado, sino un checkpoint sintetizado zero-shot en el espacio de pesos de `Theta-3B`. Como referencia del linaje:

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ninachaubal/whim-15M` | Modelo sintetizado objeto de esta ficha | 15,21M | 2.048 tokens | MIT | Hugging Face |
| `ninachaubal/mvm-theta3b` | Herramienta/modelo base de síntesis (`mvm` v0.4) | No disponible | No disponible | No disponible | Hugging Face |
| `weightspacelabs/theta-3B` | Modelo base cuyo espacio latente se usa | 3B (según nombre) | No disponible | No disponible | Hugging Face |

No hay datos públicos en la información proporcionada para comparar rendimiento, contexto o licencia frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de investigación experimental: el propio autor lo describe como prototipo con capacidades de escala de juguete y no destinado a despliegue en producción.
- Los pesos no se entrenaron sobre datos de tarea tras el prompting (K=0 pasos de gradiente); las capacidades emergen de la síntesis en el espacio latente, no de un ajuste supervisado, por lo que la fiabilidad es limitada.
- Ventana de contexto efectiva de un solo turno en `brain` (RoPE de 2.048 tokens); la memoria multi-turno depende de `memory` y de su recuperación por similitud coseno.
- Clasificadores auxiliares de muy baja resolución y granularidad: `eyes` trabaja sobre imágenes de 64×64 con solo 5 clases; `ears` sobre audio de 16 kHz con 5 clases; `empathy` con 5 clases de tono.
- Idiomas soportados no documentados; no hay garantía de cobertura multilingüe.
- Riesgo de alucinación no evaluado: no se han publicado benchmarks ni evaluaciones de fidelidad factual.
- Licencia MIT: permite uso comercial, pero el estado experimental del modelo y la ausencia de evaluaciones desaconsejan su uso en producción.
- Requiere `trust_remote_code=True` y la librería `model-vending-machine` con código personalizado, lo que implica revisar el código remoto antes de ejecutarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ninachaubal/whim-15M
- Space de demostración: https://huggingface.co/spaces/ninachaubal/whim
- Repositorio de Model Vending Machine (`mvm`): https://github.com/ninachaubal/mvm
- Repositorio alternativo de `mvm`: https://github.com/ninachaubal/model-vending-machine
- Modelo de síntesis `mvm-theta3b`: https://huggingface.co/ninachaubal/mvm-theta3b
- Modelo base `Theta-3B`: https://huggingface.co/weightspacelabs/theta-3B
