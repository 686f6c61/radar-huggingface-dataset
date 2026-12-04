# ZeyuLing/HFTrainer-EdenLive-5B-Bidirectional

## Resumen

HFTrainer-EdenLive-5B-Bidirectional es un modelo de video-to-video publicado por el desarrollador ZeyuLing bajo el paraguas del proyecto HFTrainer. Se trata de una reimplementación independiente del modelo base VAST-AI/EdenLive, un sistema de renderizado de vídeo bidireccional offline que genera un vídeo proxy a partir de un primer fotograma estilizado y un prompt estático. El modelo incluye el denoiser, VAE, text encoder, tokenizer, encoder visual y metadatos de despacho raíz, todo empaquetado como un checkpoint base autónomo listo para inferencia con la librería diffusers.

La relevancia de esta ficha es doble: por un lado documenta un modelo de difusión de vídeo de 5B parámetros orientado a video-to-video; por otro, sirve como evidencia de reproducibilidad de un pipeline de entrenamiento (HFTrainer) que publica receta de entrenamiento, pérdidas crudas y comparaciones reproducibles frente a la implementación original. El checkpoint upstream está fijado a un commit concreto, lo que facilita la trazabilidad. El repositorio ocupa 45,5 GB y se distribuye en formato safetensors para diffusers.

Se trata de un modelo muy reciente y con escasa adopción pública (2 descargas, 0 likes en el momento de redactar esta ficha), lo que conviene tener en cuenta: es un artefacto de investigación y reproducibilidad más que un modelo listo para producción. La licencia es mixta (Apache 2.0 más DINOv3 License para los componentes de DINOv3), lo que impone condiciones adicionales al uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video-to-video (denoiser + VAE + text encoder + tokenizer + encoder visual DINOv3), pipeline offline bidireccional |
| Parametros totales | 5B (denominacion del checkpoint; no se detalla desglose por componente) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (condicionado por prompt estatico y numero de fotogramas; caso probado: 25 fotogramas) |
| Tipos de cuantizacion | no disponible (el autor indica ejecucion en BF16 sobre GPU CUDA) |
| Idiomas soportados | no disponible (el prompt de ejemplo esta en ingles) |
| Licencia | apache-2.0-and-dinov3 (Apache 2.0 para componentes propios; DINOv3 License para los componentes DINOv3) |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo es una reimplementación del pipeline EdenLive de VAST-AI dentro de HFTrainer. La arquitectura combina un denoiser de difusión con un VAE para codificar y decodificar vídeo, un text encoder y tokenizer para el prompt estático, y un encoder visual basado en DINOv3 que aporta condicionamiento visual desde el primer fotograma estilizado. El pipeline es bidireccional y offline: procesa el clip completo de una vez, no de forma autorregresiva, lo que permite usar información futura al generar cada fotograma. El checkpoint upstream de VAST-AI está fijado al commit `4efc2c4c33af7863f6048e36c2bceb2c30bfae97`.

En cuanto al entrenamiento, la model card remite a la documentación del repositorio HFTrainer, que incluye la receta pública de entrenamiento, las pérdidas crudas y los resultados separados de un fine-tuning de 20 pasos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí se documenta una evidencia de entrenamiento diagnóstica: un clip de habla CREMA-D a 128 × 128 con proxy en escala de grises y ocho pasos de muestreo, que sirve para verificar la recarga del checkpoint tras un fine-tuning corto. El autor advierte que este diagnóstico difiere del perfil de renderizado upstream en resolución, dominio de entrada y presupuesto de muestreo. La validación de fidelidad se hace contra la implementación original: con 25 fotogramas a 1280 × 704, semilla 42 y 48 pasos, el RMSE RGB decodificado es de 0,05007 en escala [0, 1].

## Capacidades

- Renderizado de vídeo proxy a partir de un primer fotograma estilizado y un prompt estático, en modo offline y bidireccional.
- Condicionamiento visual mediante encoder DINOv3, que permite preservar la apariencia del primer fotograma a lo largo del clip.
- Generación de clips cortos (caso probado de 25 fotogramas) con control de semilla y número de pasos de muestreo.
- Resolución de trabajo validada de 1280 × 704, con requisito de dimensiones espaciales divisibles por 32.
- Integración con la librería diffusers y con el pipeline de inferencia de HFTrainer (`tools/infer.py`).
- Soporte de ejecución en BF16 sobre GPU CUDA.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni thinking mode; el modelo es específicamente de generación de vídeo.

## Casos de uso

- Previsualización de vídeo estilizado: dado un primer fotograma con un estilo artístico concreto y un prompt descriptivo, el modelo genera un clip proxy que sirve para validar dirección de arte antes de un render final de mayor coste.
- Reproducción de investigación en difusión de vídeo: al fijar el checkpoint upstream y publicar pérdidas y comparaciones, permite reproducir resultados de EdenLive y auditar diferencias entre implementaciones.
- Evaluación comparativa de pipelines: el RMSE de 0,05007 contra la implementación original lo convierte en una referencia útil para validar reimplementaciones de modelos de vídeo.
- Prototipado de video-to-video en entornos de investigación: con 25 fotogramas y 48 pasos se obtiene un clip corto en un solo paso offline, adecuado para experimentos controlados con semilla fija.
- Docencia y formación en difusión de vídeo: la receta de entrenamiento pública y los clips diagnósticos (CREMA-D a 128 × 128) permiten explicar el ciclo completo de fine-tuning y recarga de checkpoint.
- Generación de material de prueba para pipelines de posproducción: clips proxy de resolución conocida (1280 × 704, múltiplos de 32) que se pueden usar como entrada en herramientas de edición o composición.
- Validación de infraestructura CUDA/BF16: sirve como carga de trabajo de referencia para medir rendimiento de GPUs con soporte BF16 en cargas de difusión de vídeo de 5B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato cuantitativo de rendimiento es la fidelidad frente a la implementación upstream:

| Metrica | Valor | Condiciones |
|---|---|---|
| RMSE RGB decodificado vs. implementacion upstream | 0,05007 (escala [0, 1]) | 25 fotogramas, 1280 × 704, semilla 42, 48 pasos |

No se dispone de datos de latencia, throughput ni comparación con otros modelos de vídeo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 45,5 GB en safetensors, por lo que se requiere una GPU con memoria suficiente para cargar el pipeline completo (denoiser, VAE, text encoder, tokenizer y encoder visual), previsiblemente en el rango de 40-80 GB según precisión y fragmentación.
- GPU recomendadas: el autor indica ejecución en GPU CUDA con soporte BF16; por el tamaño del checkpoint encajan A100 80 GB, H100 y GPUs profesionales de gama alta con BF16.
- ¿Cabe en GPU de consumo? No hay confirmación del autor; con 45,5 GB de pesos y sin cuantizaciones documentadas, no es viable en GPUs de consumo de 24 GB o menos sin técnicas adicionales no descritas.
- Opciones de despliegue: pipeline propio de HFTrainer (`pip install -e '.[edenlive]'` y `tools/infer.py`) y librería diffusers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / fotogramas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HFTrainer-EdenLive-5B-Bidirectional | 5B | Video-to-video, difusion bidireccional offline | 25 fotogramas en caso probado | Apache 2.0 + DINOv3 | Hugging Face (diffusers) |
| VAST-AI/EdenLive | no disponible | Video-to-video, difusion bidireccional offline | no disponible | no disponible en la informacion | Hugging Face (upstream) |
| Otros modelos de video-to-video | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo upstream VAST-AI/EdenLive, del que este checkpoint es una reimplementación fiel (RMSE 0,05007). No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con adopción mínima (2 descargas, 0 likes): no hay evidencia de uso en producción ni comunidad que reporte fallos.
- Orientado exclusivamente a vídeo: no es un modelo de lenguaje, por lo que no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.
- El prompt es estático y el renderizado es offline y bidireccional; no soporta prompts por fotograma ni generación autorregresiva en streaming.
- Requisito de resolución: las dimensiones espaciales deben ser divisibles por 32 y el proxy debe tener la misma relación de aspecto que la entrada.
- Licencia mixta: los componentes DINOv3 se rigen por la DINOv3 License, que puede imponer restricciones adicionales al uso comercial más allá de Apache 2.0; es necesario revisar `DINOv3-LICENSE.md` antes de un uso comercial.
- El diagnóstico de entrenamiento (CREMA-D, 128 × 128, 8 pasos) no representa el perfil de renderizado upstream y no debe usarse como referencia de calidad final.
- Riesgo de alucinación visual: como modelo generativo de difusión, puede producir artefactos o inconsistencias temporales no presentes en el vídeo de entrada.
- No se documentan sesgos conocidos, cobertura idiomática ni límites de contexto; cualquier afirmación al respecto sería especulativa.
- El checkpoint upstream está fijado a un commit concreto; cambios en EdenLive no se reflejarán automáticamente en esta reimplementación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZeyuLing/HFTrainer-EdenLive-5B-Bidirectional
- Modelo base upstream: https://huggingface.co/VAST-AI/EdenLive
- Commit upstream fijado: https://huggingface.co/VAST-AI/EdenLive/tree/4efc2c4c33af7863f6048e36c2bceb2c30bfae97
- Model card de HFTrainer para EdenLive: https://github.com/ZeyuLing/HFTrainer/blob/main/docs/en/models/edenlive.md
- Evidencia de entrenamiento y pérdidas: https://github.com/ZeyuLing/HFTrainer/blob/29600908f7d12281d2f409a234e1e996b3287590/docs/en/models/edenlive.md#evidence-and-loss
- Checkpoint base fijado: https://huggingface.co/ZeyuLing/HFTrainer-EdenLive-5B-Bidirectional/tree/6d0583177a211e84ae25c4180481099edc37bb8e
- Model card del checkpoint fine-tuned (step-20): https://huggingface.co/ZeyuLing/HFTrainer-EdenLive-5B-Bidirectional/blob/crema-d-step20/README.md
- Licencia DINOv3: https://huggingface.co/ZeyuLing/HFTrainer-EdenLive-5B-Bidirectional/blob/main/DINOv3-LICENSE.md
- Aviso DINOv3: https://huggingface.co/ZeyuLing/HFTrainer-EdenLive-5B-Bidirectional/blob/main/DINOv3-NOTICE.md
- Demo Cryo Crossing (HFTrainer): https://huggingface.co/ZeyuLing/HFTrainer-EdenLive-5B-Bidirectional/resolve/main/demo/cryo-crossing-hftrainer.mp4
- Demo Cryo Crossing (VAST referencia): https://huggingface.co/ZeyuLing/HFTrainer-EdenLive-5B-Bidirectional/resolve/main/demo/cryo-crossing-upstream.mp4
