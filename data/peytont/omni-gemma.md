# PeytonT/omni-gemma

## Resumen

Omni Gemma es una propuesta de runtime de investigación publicada por el usuario PeytonT que no distribuye pesos de un modelo nuevo, sino un conjunto de scripts y manifiestos para conectar un checkpoint GGUF de Gemma 4 12B (en modo de solo lectura) con especialistas externos congelados de generación de imagen, vídeo multi-vista, malla 3D, texto a voz, efectos de sonido, mapas de profundidad y extracción de primer plano. El repositorio principal actúa como gestor de capacidades: cada especialista vive en su propio repositorio dentro de una colección y se "adjunta" o "desadjunta" mediante un CLI (`omni_hub.py`, `omni_run.py`), verificando hashes SHA-256 en un commit fijado.

El objetivo declarado es transferir condicionamiento desde Gemma hacia especialistas congelados (FLUX.2-klein-9B, Hunyuan3D-2mv, TRELLIS.2-4B, F5-TTS, MOSS-SoundEffect-v2.0, HYDEN/metadepth/SAM3, BRIA RMBG-2.0) sin reentrenar los tensores de Gemma. La relevancia es limitada: se trata de una vista previa de investigación con cero descargas, cero likes, repositorio de 0,0 GB (solo código y manifiestos) y sin licencia declarada, por lo que no es un modelo listo para producción sino un experimento reproducible de integración multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo propio: runtime de orquestación sobre Gemma 4 12B (GGUF, solo lectura) más especialistas congelados externos (difusión, decodificación de malla, síntesis de onda) |
| Parametros totales | No disponible para el runtime; el backbone referenciado es Gemma 4 12B (12 000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El backbone se usa en GGUF Q4_0 (variante qat-q4_0 de Gemma 4 12B); F5-TTS se referencia en exportación de 4 bits; el resto depende de cada especialista |
| Idiomas soportados | No disponibles (la model card menciona pruebas con prompts en inglés y dos sondas no inglesas sin especificar idiomas) |
| Licencia | No disponible |
| Formato de pesos | GGUF para Gemma 4 12B; ONNX fp16 para RMBG-2.0; safetensors y formatos nativos para los especialistas (FLUX.2, Hunyuan3D, TRELLIS.2, F5-TTS, MOSS) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo base. Su arquitectura es un runtime en Python que carga un Gemma 4 12B en GGUF de forma inmutable y aplica "mapas ajustados" (fitted maps) que transfieren condicionamiento hacia especialistas congelados. Según la model card, los mapas y la extracción de primer plano usan manifiestos de checkpoint sin tensores aprendidos de Gemma, y el especialista sigue ejecutando la difusión, la decodificación de malla o la síntesis de onda. El usuario o la aplicación elige el modo de salida.

El entorno probado es Python 3.11, PyTorch 2.10, Transformers 4.57.6, Diffusers 0.39.0.dev0, gguf 0.18, tokenizers 0.22.2 y Hugging Face Hub 0.36.2, con la build de CUDA correspondiente y dependencias nativas de cada especialista. El gestor descarga solo los archivos listados en el registro, verifica SHA-256 en el commit fijado y los coloca en `model/<capability>/`; "detach" mueve el directorio a `model/.detached/` y permite readjuntar sin conexión. Los archivos modificados hacen fallar la verificación. Una capacidad adjunta por sí sola no se puede cargar en Ollama o llama.cpp estándar.

## Capacidades

- Generación de imagen texto-a-imagen mediante FLUX.2-klein-9B como especialista, con condicionamiento transferido desde Gemma 4 12B.
- Reconstrucción multi-vista a malla 3D mediante Hunyuan3D-2mv (ruta de texto ajustada sobre diez formas coloreadas).
- Generación 3D texturizada en GLB mediante TRELLIS.2-4B con puente `model_bridge` y DINOv3 ViT-L/16.
- Síntesis de voz (TTS) mediante F5-TTS en exportación de 4 bits con decodificador Vocos a 24 kHz y perfil de referencia propio.
- Generación de efectos de sonido mediante MOSS-SoundEffect-v2.0 con un mapa Gemma-a-Qwen separado.
- Mapas de profundidad, normales, coordenadas XYZ en espacio de cámara, validez, profundidad relativa y máscaras de instancia mediante HYDEN, metadepth y SAM3.
- Extracción de primer plano con alfa de 16 bits y recorte transparente mediante BRIA RMBG-2.0 en ONNX fp16, con matting opcional vía SciPy y PyMatting.
- Gestión de capacidades por CLI con verificación criptográfica y fijado de revisión para instalaciones estables.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Prototipado de pipelines multimodales de investigación: permite conectar un backbone de lenguaje con especialistas de imagen, 3D y audio sin reentrenar Gemma, útil para experimentar con transferencia de condicionamiento entre modalidades en laboratorio.
- Generación de assets 3D para previsualización: la ruta `3d-gen` con TRELLIS.2-4B produce GLB texturizados, adecuada para prototipos internos de videojuegos o visualización científica donde no se exige fidelidad de mundo abierto.
- Reconstrucción de malla desde vistas: la ruta `multiview` con Hunyuan3D-2mv sirve para escanear objetos físicos cuando ya se dispone de vistas consistentes capturadas manualmente.
- Segmentación y mapas de profundidad en visión por computador: la ruta `maps` devuelve profundidad, normales, XYZ y máscaras de instancia, útil para pipelines de robótica o renderizado que necesitan escala física conocida.
- Recorte automático de producto para catálogos: la ruta `foreground` con RMBG-2.0 genera alfa de 16 bits y recorte transparente a tamaño de origen, aplicable a procesamiento por lotes de imágenes de e-commerce.
- Efectos de sonido para prototipos de audio: la ruta `audio-gen` con MOSS-SoundEffect-v2.0 permite generar efectos a partir de texto reconstruido, útil en diseño sonoro preliminar.
- Voz sintética con perfil propio: la ruta `tts` con F5-TTS a 24 kHz permite generar locuciones usando un perfil de referencia autorizado del usuario, sin voces empaquetadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente comprobaciones cualitativas y métricas internas de reconstrucción de texto:

| Prueba | Resultado reportado |
|---|---|
| Regresión "violín de madera" (image-gen) | Produjo un violín |
| PartiPrompts (1 632 prompts, image-gen) | 1 581 cadenas reconstruidas exactamente; tokenización y ventaneo difieren en algunos prompts |
| Mapa Gemma-a-Qwen (audio-gen) | 143/150 en tokens reservados de sonido |
| Sondas de prompt (audio-gen) | 15/18 reconstruidas exactamente; una frase en inglés ganó un espacio inicial y dos sondas no inglesas cambiaron palabras |
| Calibración multiview y 3d-gen | Diez formas coloreadas |

No hay comparación de calidad con FLUX.1-dev ni prueba de superioridad frente a TRELLIS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del especialista adjunto. Gemma 4 12B en GGUF Q4_0 requiere aproximadamente 7-9 GB, FLUX.2-klein-9B añade del orden de 18-20 GB en fp16, TRELLIS.2-4B y Hunyuan3D-2mv añaden varios GB cada uno, y F5-TTS en 4 bits es comparativamente ligero.
- GPU recomendadas: no especificadas por el autor; por tamaño de los especialistas, se requiere al menos una GPU de 24 GB (RTX 4090, A10G) para image-gen y 3D, y A100/H100 de 40-80 GB para ejecutar varias capacidades simultáneamente.
- Cabe en GPU de consumo: sí para el backbone Gemma 4 12B en Q4_0 y para `foreground` (RMBG-2.0 ONNX fp16 en CPU o CUDA); no para image-gen, 3d-gen ni multiview en GPUs de menos de 24 GB.
- Opciones de despliegue: runtime propio (`omni_hub.py`, `omni_run.py`) sobre PyTorch, Diffusers, Transformers y gguf; ONNX Runtime 1.21 para `foreground`. La model card advierte explícitamente que una capacidad adjunta no se puede cargar en Ollama o llama.cpp estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existe un modelo comparable directamente porque Omni Gemma no es un modelo entrenado sino un runtime de orquestación. Como referencia de los componentes:

| Componente | Rol en Omni Gemma | Alternativa directa |
|---|---|---|
| Gemma 4 12B (GGUF Q4_0) | Backbone de condicionamiento en solo lectura | Gemma 3 12B, Qwen 3 14B |
| FLUX.2-klein-9B | Especialista texto-a-imagen | FLUX.1-dev, SDXL |
| Hunyuan3D-2mv | Especialista multi-vista a malla | TRELLIS.2-4B, TripoSR |
| TRELLIS.2-4B | Especialista texto-a-malla texturizada | Hunyuan3D-2, Meshy |
| F5-TTS (4 bits) | Especialista TTS | XTTS-v2, Kokoro |
| MOSS-SoundEffect-v2.0 | Especialista de efectos de sonido | AudioLDM 2, Stable Audio Open |
| BRIA RMBG-2.0 | Segmentación de primer plano | SAM 3, rembg |

## Limitaciones y advertencias

- Repositorio de investigación con cero descargas y cero likes; no hay evidencia de uso en producción ni de validación independiente.
- Sin licencia declarada: no se puede asumir uso comercial permitido ni redistribución; las licencias de los especialistas externos (FLUX.2, Hunyuan3D, TRELLIS.2, F5-TTS, MOSS, BRIA RMBG-2.0) aplican por separado y algunas son restrictivas.
- La model card reconoce que la fidelidad de mundo abierto texto-a-malla y la superioridad frente a TRELLIS "siguen sin demostrarse".
- La ruta multi-vista no proporciona un generador validado de vistas consistentes para prompts arbitrarios; solo reconstruye malla a partir de vistas ya existentes.
- La ruta de audio presenta errores de reconstrucción de texto en sondas no inglesas (dos de dieciocho cambiaron palabras) y un espacio inicial añadido en una frase inglesa.
- No hay comparación de calidad con FLUX.1-dev ni resultado de superioridad en similitud de hablante para TTS.
- El runtime depende de versiones muy concretas (PyTorch 2.10, Transformers 4.57.6, Diffusers 0.39.0.dev0) y de variables de entorno configuradas antes de arrancar; la reproducibilidad fuera de ese entorno no está garantizada.
- Los archivos modificados hacen fallar la verificación SHA-256; no se debe editar el contenido descargado si se quiere mantener la integridad.
- Riesgo de alucinación y sesgos: no evaluados ni documentados por el autor.
- Idiomas soportados: no especificados; las pruebas reportadas son mayoritariamente en inglés.

## Enlaces

- Repositorio principal: https://huggingface.co/PeytonT/omni-gemma
- Colección Omni Gemma: https://huggingface.co/collections/PeytonT/omni-gemma-6b1acd4eb3c69aae089f1185
- Gemma 4 12B it qat q4_0 GGUF: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf
- FLUX.2-klein-9B: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- Hunyuan3D-2mv: https://huggingface.co/tencent/Hunyuan3D-2mv
- Hunyuan3D-2 (código): https://github.com/Tencent-Hunyuan/Hunyuan3D-2
- TRELLIS.2-4B: https://huggingface.co/microsoft/TRELLIS.2-4B
- TRELLIS.2 (código): https://github.com/microsoft/TRELLIS.2
- F5-TTS 4-bit distill (PeytonT): https://huggingface.co/PeytonT/f5tts-4bit-distill/tree/abda9ab21d6e75f99bc88303a29868d97d0777f8
- MOSS-SoundEffect-v2.0: https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect-v2.0
- MOSS-TTS (código, commit fijado): https://github.com/OpenMOSS/MOSS-TTS/tree/6d24d68d3cb785c9ce8b627e18e1ae83c162c7f0
- metadepth: https://github.com/facebookresearch/metadepth
- SAM3: https://github.com/facebookresearch/sam3
- BRIA RMBG-2.0: https://huggingface.co/briaai/RMBG-2.0
- model-stack: https://github.com/peytontolbert/model-stack
- model_bridge: https://github.com/peytontolbert/model_bridge
