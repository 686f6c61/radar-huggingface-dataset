# PeytonT/omni-gemma

## Resumen

Omni Gemma es un "research preview" publicado por el usuario PeytonT (no por Google ni por el equipo oficial de Gemma) que se presenta como una capa de orquestación sobre un GGUF de Gemma 4 12B. No se trata de un modelo entrenado de nuevo, sino de un runtime en Python (`omni_hub.py` / `omni_run.py`) que "adjunta" especialistas congelados (generación de imagen, 3D, TTS, efectos de sonido, mapas de profundidad, segmentación de primer plano) y transfiere condicionamiento de texto desde Gemma hacia esos especialistas mediante "mapas ajustados". El GGUF de Gemma permanece en modo solo lectura y el especialista sigue ejecutando su propio proceso (difusión, decodificación de malla o síntesis de forma de onda).

El repositorio en Hugging Face tiene 0 GB de tamaño, 0 descargas y 0 likes en el momento de la consulta, y no incluye pesos propios: es esencialmente un manifiesto y una herramienta de gestión que descarga artefactos de terceros (FLUX.2-klein-9B, Hunyuan3D-2mv, TRELLIS.2-4B, MOSS-SoundEffect-v2.0, BRIA RMBG-2.0, SAM3, etc.) verificados por SHA-256 en un commit fijado. La relevancia es limitada y experimental: propone un patrón interesante de "condicionamiento por mapa" entre un LLM congelado y especialistas multimodales, pero no hay evidencia publicada de calidad, ni benchmarks, ni pesos liberados.

La información disponible es muy escasa en cuanto a especificaciones del propio modelo base (arquitectura, parámetros, contexto) más allá de la referencia al GGUF de Gemma 4 12B. Todo lo que sigue se limita a lo que la model card y los metadatos de Hugging Face permiten afirmar; el resto se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo propio; runtime de orquestación sobre un GGUF de Gemma 4 12B (transformer, según el modelo base referenciado) más especialistas externos congelados |
| Parametros totales | No disponible para el conjunto; el modelo base referenciado es Gemma 4 12B |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El base se referencia como GGUF q4_0 (gemma-4-12B-it-qat-q4_0-gguf); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (Gemma base, solo lectura) más artefactos de especialistas en sus formatos nativos (safetensors, ONNX fp16, checkpoints propietarios) |

## Arquitectura y entrenamiento

No se describe un entrenamiento del modelo en sí. El proyecto es un runtime que combina un LLM congelado (Gemma 4 12B en GGUF) con especialistas también congelados y "mapas ajustados" que transfieren condicionamiento de texto desde Gemma hacia cada especialista. Según la model card, los mapas y la extracción de primer plano usan manifiestos de checkpoint sin tensores de Gemma aprendidos; el especialista sigue ejecutando su propio pipeline (difusión para imagen, decodificación de malla para 3D, síntesis de forma de onda para audio). Los mapas se ajustan sobre conjuntos pequeños: por ejemplo, el mapa de multiview se ajustó sobre diez formas coloreadas, y el mapa de audio se evaluó con 143/150 tokens de sonido reservados y 18 sondas de prompt (15 reconstruidas exactamente).

El entorno probado es Python 3.11, PyTorch 2.10, Transformers 4.57.6, Diffusers 0.39.0.dev0, gguf 0.18, tokenizers 0.22.2 y Hugging Face Hub 0.36.2. No se documentan número de tokens de entrenamiento, composición del dataset, ni fases de RLHF/DPO para el componente propio. La innovación declarada es el patrón de "attach/detach" de capacidades con verificación SHA-256 en un commit fijado y la transferencia de condicionamiento mediante mapas, pero no hay evidencia publicada de que supere a los especialistas originales.

## Capacidades

- Generación de imagen texto-a-imagen mediante FLUX.2-klein-9B, con condicionamiento transferido desde Gemma (probado con un violín de madera y 1.632 PartiPrompts, con 1.581 cadenas reconstruidas exactamente).
- Reconstrucción de malla 3D a partir de condicionamiento de vistas (multiview) usando Hunyuan3D-2mv; el especialista reconstruye la malla, pero no genera vistas consistentes de forma independiente para prompts arbitrarios.
- Generación 3D texto-a-malla texturizada (GLB) con TRELLIS.2-4B; la fidelidad en mundo abierto y la superioridad frente a TRELLIS no están probadas.
- Síntesis de voz (TTS) con un checkpoint F5 local y referencias de voz autorizadas; el mapa transfiere embeddings de caracteres imprimibles.
- Generación de efectos de sonido con MOSS-SoundEffect-v2.0, que recibe texto reconstruido y ejecuta su encoder de texto, modelo de difusión y decodificador DAC.
- Mapas de profundidad, normales, XYZ en espacio de cámara, validez, profundidad relativa y máscaras de instancia (HYDEN, MetaDepth, SAM3).
- Extracción de primer plano saliente con BRIA RMBG-2.0 (alpha de 16 bits, máscara binaria y recorte transparente).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, visión nativa ni capacidades multilingües del propio runtime.

## Casos de uso

- Prototipado de pipelines multimodales: usar el runtime para encadenar Gemma como capa de condicionamiento de texto y un especialista de difusión (FLUX.2-klein-9B) para generar imágenes a partir de prompts, aprovechando el gestor de attach/detach para experimentar con capacidades de forma aislada.
- Investigación sobre transferencia de condicionamiento: el patrón de "mapas ajustados" entre un LLM congelado y especialistas congelados es útil para estudiar hasta qué punto se puede reutilizar un LLM como interfaz de texto sin reentrenar los especialistas.
- Generación de assets 3D experimentales: producir mallas texturizadas en GLB con TRELLIS.2-4B para prototipos de videojuegos o visualización, asumiendo que la fidelidad en mundo abierto no está validada.
- Segmentación y recorte para edición de imagen: usar RMBG-2.0 para obtener alpha de 16 bits y recortes transparentes en flujos de postproducción, o SAM3 para seleccionar objetos por nombre.
- Estimación de profundidad y normales para reconstrucción: emplear HYDEN/MetaDepth para obtener mapas de profundidad y XYZ en espacio de cámara, útil en pipelines de visión por computador que necesiten escala métrica estimada.
- Pruebas de síntesis de voz y efectos de sonido: integrar F5 o MOSS-SoundEffect-v2.0 en demos de TTS o diseño sonoro, teniendo en cuenta que el checkpoint F5 y las referencias de voz no son públicos.
- Evaluación de robustez de tokenización: usar las sondas de PartiPrompts y de tokens de sonido para medir la fidelidad de reconstrucción de texto antes de conectar un especialista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas internas de reconstrucción: 1.581 de 1.632 cadenas de PartiPrompts reconstruidas exactamente en la ruta de imagen; 143/150 en tokens de sonido reservados y 15/18 sondas de prompt reconstruidas exactamente en la ruta de audio. No hay comparación con FLUX.1-dev ni con TRELLIS, y se indica explícitamente que la superioridad no está establecida.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del especialista adjunto (FLUX.2-klein-9B, Hunyuan3D-2mv, TRELLIS.2-4B, MOSS-SoundEffect-v2.0, SAM3, RMBG-2.0) y del GGUF de Gemma 4 12B en q4_0.
- GPU recomendadas: no disponibles en la información; la model card menciona CUDA y builds de CUDA compatibles, sin modelos concretos.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del base (12B en q4_0) y de los especialistas sugiere que no es trivial, pero no se aportan cifras.
- Opciones de despliegue: runtime propio `omni_hub.py` / `omni_run.py`; se advierte explícitamente que un attachment por sí solo no se puede cargar en Ollama o llama.cpp estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la información proporcionada; el proyecto no es un modelo entrenado sino un runtime de orquestación, por lo que la comparación directa con LLM o generadores multimodales no es posible con los datos disponibles.

## Limitaciones y advertencias

- Proyecto de investigación con 0 descargas y 0 likes; sin evidencia de uso en producción.
- No incluye pesos propios: depende de artefactos de terceros (FLUX.2-klein-9B, Hunyuan3D-2mv, TRELLIS.2-4B, MOSS-SoundEffect-v2.0, BRIA RMBG-2.0, SAM3, HYDEN, MetaDepth) con sus propias licencias, que no se detallan.
- El checkpoint F5 de TTS y las referencias de voz no son públicos; un usuario con otro checkpoint F5 necesita ajustar una nueva clave antes de inferir.
- La model card reconoce que la superioridad frente a FLUX.1-dev y TRELLIS no está probada, y que la fidelidad texto-a-malla en mundo abierto no está validada.
- La tokenización y el ventaneo difieren en algunos prompts; en las sondas de audio una frase en inglés ganó un espacio inicial y las dos sondas no inglesas cambiaron palabras.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma del runtime; el modelo base referenciado es Gemma 4 12B, cuyas limitaciones no se recogen aquí.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Un attachment no se puede cargar en Ollama o llama.cpp estándar; requiere el runtime propio y variables de entorno configuradas antes de arrancar.
- Fechas de creación y actualización del repositorio (2026-12-10) posteriores a la fecha habitual de consulta; conviene verificar el estado real del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/PeytonT/omni-gemma
- Colección del proyecto: https://huggingface.co/collections/PeytonT/omni-gemma-6b1acd4eb3c69aae089f1185
- Gemma 4 12B GGUF base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf
- FLUX.2-klein-9B: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- Hunyuan3D-2mv: https://huggingface.co/tencent/Hunyuan3D-2mv
- Hunyuan3D-2 (repo): https://github.com/Tencent-Hunyuan/Hunyuan3D-2
- TRELLIS.2-4B: https://huggingface.co/microsoft/TRELLIS.2-4B
- TRELLIS.2 (repo): https://github.com/microsoft/TRELLIS.2
- MOSS-SoundEffect-v2.0: https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect-v2.0
- MOSS-TTS (repo, commit probado): https://github.com/OpenMOSS/MOSS-TTS/tree/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0
- BRIA RMBG-2.0: https://huggingface.co/briaai/RMBG-2.0
- MetaDepth: https://github.com/facebookresearch/metadepth
- SAM3: https://github.com/facebookresearch/sam3
- model-stack: https://github.com/peytontolbert/model-stack
- model_bridge: https://github.com/peytontolbert/model_bridge
