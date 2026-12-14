# neurarank/neuvy-live-avatar-nrwm-student

## Resumen

Neuvy Live Avatar — NRWM Causal Self-Forcing Student es un modelo de estudiante (destilado) orientado a la generación en tiempo real de avatares parlantes interactivos. Lo publica el usuario neurarank bajo el paraguas del proyecto Neuvy FilmOS y emplea la técnica que el autor denomina "causal self-forcing" para producir fotogramas de vídeo condicionados por audio en modo streaming. El modelo se ha entrenado sobre Apple Silicon mediante el backend MPS de PyTorch 2.13.0, a partir de pares reales de vídeo y audio almacenados en `artifacts/live_turns/`.

La relevancia del modelo radica en su enfoque de latencia ultrabaja: procesa fragmentos de audio de 160 ms con una latencia de mediana de 5,34 ms (aproximadamente 749 FPS), lo que lo sitúa en el régimen necesario para interacción conversacional en vivo. Según la model card, alcanza un PSNR de validación de 44,97 dB, una similitud de identidad (coseno) de 1,0000 y un error temporal L1 de 0,00088 sobre el conjunto de validación declarado por el autor.

No se dispone de información sobre el número de parámetros, la longitud de contexto, la licencia ni los idiomas soportados. El repositorio figura con 0 GB de tamaño y sin descargas ni valoraciones en el momento de la consulta, por lo que se trata de una publicación muy reciente y con escasa documentación pública más allá de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona "causal self-forcing" y un rol de "student" dentro de un esquema de destilación, sin detallar la topología) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (librería declarada: pytorch; el repositorio figura con 0 GB) |

## Arquitectura y entrenamiento

La model card describe el modelo como un "student" entrenado con una técnica denominada causal self-forcing, orientada a la generación autorregresiva de fotogramas de avatar en modo streaming. El entrenamiento se realizó sobre Apple Silicon utilizando el backend MPS de PyTorch 2.13.0, con pares reales de vídeo y audio extraídos de `artifacts/live_turns/`. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO.

El aspecto técnico más destacable que declara el autor es la capacidad de procesar fragmentos de audio de 160 ms con una latencia de mediana de 5,34 ms, lo que sugiere un diseño optimizado para inferencia en streaming con chunks pequeños. No se detalla si emplea atención causal estándar, mecanismos lineales, decodificación especulativa u otras innovaciones más allá de la etiqueta "causal self-forcing". Tampoco se documenta la arquitectura del generador visual (posible difusión, transformer de vídeo u otro esquema).

## Capacidades

- Generación de avatares parlantes en tiempo real: produce fotogramas de vídeo condicionados por audio en modo streaming, con chunks de 160 ms.
- Inferencia de baja latencia: latencia p50 de 5,34 ms por chunk según la model card, adecuada para interacción conversacional.
- Fidelidad visual declarada: PSNR de validación de 44,97 dB y error temporal L1 de 0,00088.
- Preservación de identidad: similitud de identidad (coseno) de 1,0000 en el conjunto de validación del autor.
- Ejecución sobre Apple Silicon: entrenado e inferido con el backend MPS de PyTorch.
- Integración en pipelines de renderizado: pensado para el nodo `gpu-render-node` de Neuvy FilmOS / Film Short.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos especiales de razonamiento.

## Casos de uso

- Avatares conversacionales en vivo: el modelo genera fotogramas sincronizados con audio en chunks de 160 ms, lo que permite mantener una conversación fluida con un agente virtual sin latencias perceptibles.
- Asistentes virtuales en atención al cliente: al operar en streaming de baja latencia, puede integrarse en interfaces de vídeo donde el usuario espera respuestas visuales inmediatas del avatar.
- Producción de contenido en FilmOS: el autor lo posiciona como componente de "Live AI" dentro de Neuvy FilmOS / Film Short, por lo que encaja en flujos de creación de vídeo con presentadores sintéticos.
- Previsualización rápida de personajes: gracias a su throughput declarado (~749 FPS en chunks de 160 ms), permite iterar sobre diseños de avatar y guiones con retroalimentación casi instantánea.
- Prototipado en estaciones Apple Silicon: al haberse entrenado con MPS, es adecuado para equipos que desarrollan en Mac sin acceso a GPUs NVIDIA dedicadas.
- Investigación en destilación de modelos de avatar: su rol de "student" con causal self-forcing lo hace útil como referencia para estudiar técnicas de destilación aplicadas a generación de vídeo en streaming.
- Demos interactivas y ferias: la baja latencia facilita instalaciones donde el público interactúa en directo con un avatar sin colas ni esperas.

## Benchmarks y rendimiento

| Metrica | Valor declarado |
|---|---|
| PSNR de validación (full) | 44,97 dB |
| Similitud de identidad (coseno) | 1,0000 |
| Error temporal L1 | 0,00088 |
| Latencia de streaming (chunk 160 ms), p50 | 5,34 ms (~749 FPS) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; las métricas anteriores son las únicas reportadas por el autor y corresponden a su propio conjunto de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publica el número de parámetros ni el tamaño de los pesos).
- GPU recomendadas: no disponible; el autor solo documenta entrenamiento e inferencia sobre Apple Silicon con el backend MPS de PyTorch.
- Compatibilidad con GPU de consumo: no confirmada; el enfoque declarado es MPS en hardware Apple, no CUDA.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la librería declarada es PyTorch.
- Latencia y throughput: p50 de 5,34 ms por chunk de 160 ms (~749 FPS) según la model card, medido en el entorno del autor.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (avatares parlantes en streaming) ni datos suficientes de parámetros, contexto o licencia para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Documentación muy escasa: no se publican parámetros, contexto, licencia, idiomas ni formato de pesos, lo que dificulta evaluar su idoneidad en producción.
- Licencia no especificada: no puede confirmarse el uso comercial; es imprescindible contactar con el autor antes de integrarlo en productos.
- Métricas autodeclaradas: PSNR, similitud de identidad y error temporal L1 provienen del conjunto de validación del propio autor y no de benchmarks independientes.
- La similitud de identidad de 1,0000 resulta llamativa y conviene verificarla de forma independiente antes de asumir generalización.
- Entrenado sobre Apple Silicon MPS: el rendimiento en CUDA u otras plataformas no está documentado y podría diferir.
- Riesgo de artefactos visuales y de alucinación en la generación de fotogramas no evaluado por terceros.
- Repositorio con 0 GB y sin descargas: no hay evidencia de pesos publicados ni de comunidad que valide el modelo.
- No se documentan sesgos, limitaciones idiomáticas ni restricciones de contexto más allá de lo indicado.

## Enlaces

- Hugging Face: https://huggingface.co/neurarank/neuvy-live-avatar-nrwm-student
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
