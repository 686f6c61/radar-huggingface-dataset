# ObscuroStudio/Burg-Mantis-4B-GGUF

## Resumen
Burg Mantis 4B Omni es un modelo multimodal de tipo imagen-texto a texto publicado por Obscuro Studio, entrenado y empaquetado con su propia herramienta BURG Q v3.0.0. Deriva del modelo base Cactus-Compute/mirage y se distribuye en formato GGUF (Q4_K_M) junto con los pesos unificados en safetensors, un proyector de visión GGUF y un manifiesto firmado con Ed25519. El autor declara 4,13B parámetros en el conjunto multimodal (vision tower, mm_projector y language model).

El modelo está orientado a despliegues conversacionales con entrada de imagen y texto, con etiquetas que apuntan a integración con Ollama, llama.cpp, MCP y un componente denominado Obscura Browser. La licencia MIT y la disponibilidad en GGUF lo hacen directamente utilizable en entornos locales y en pipelines propios.

La información pública disponible es muy limitada: la model card no detalla arquitectura interna, datos de entrenamiento ni resultados de benchmarks, por lo que varias especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-language (vision tower + mm_projector + language model); arquitectura interna del language model no disponible |
| Parametros totales | 4,13B (según la model card; el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF v3); proyector de visión en F16 |
| Idiomas soportados | Inglés (en) e hindi (hi) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF, BQCKPT03 (manifiesto firmado Ed25519) |

## Arquitectura y entrenamiento
La model card describe un conjunto multimodal unificado de 4,13B parámetros compuesto por un vision_tower, un mm_projector y un language_model, empaquetado mediante BURG Q v3.0.0. Se distribuye un proyector de visión auxiliar en GGUF F16 (burg-mantis-4b-mirage-mmproj-f16.gguf), lo que indica un diseño modular típico de modelos visión-lenguaje con adaptador de proyección entre el codificador visual y el modelo de lenguaje.

No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas más allá de la herramienta de empaquetado y la firma Ed25519 del manifiesto BQCKPT03. El modelo base declarado es Cactus-Compute/mirage, con un segundo modelo base listado como ObscuroStudio/Burg-Mantis-46M-GGUF.

## Capacidades
- Entrada multimodal imagen-texto a texto (pipeline image-text-to-text).
- Generación de texto conversacional en inglés e hindi.
- Comprensión de imágenes mediante vision tower y proyector dedicado.
- Etiquetas que indican compatibilidad con MCP (Model Context Protocol) y con Obscura Browser.
- Soporte de despliegue en Ollama y llama.cpp vía GGUF v3.
- Tool calling, agentes, razonamiento multi-paso, matemáticas o modo thinking: no disponible en la información proporcionada.
- Visión en vídeo o audio: no disponible.

## Casos de uso
- Descripción y etiquetado de imágenes en local: el modelo puede recibir una imagen junto con una instrucción en inglés o hindi y generar una descripción textual, desplegado con Ollama o llama.cpp en cuantización Q4_K_M.
- Asistente conversacional con entrada visual: integrado en un chat multi-turno donde el usuario adjunta capturas o fotografías y formula preguntas sobre ellas.
- Automatización de navegador: las etiquetas obscura-browser y mcp sugieren su uso como componente de un agente que interpreta capturas de pantalla de una sesión de navegador y responde en consecuencia.
- Extracción de información de documentos escaneados: procesar imágenes de formularios o recibos y devolver texto estructurado, siempre que las capacidades OCR estén verificadas en pruebas propias.
- Prototipado de pipelines visión-lenguaje: al distribuirse en GGUF con proyector separado, es adecuado para experimentar con integraciones multimodal en entornos sin GPU de gran memoria.
- Firma y verificación de artefactos: el manifiesto BQCKPT03 con clave Ed25519 permite verificar la integridad de los pesos en despliegues internos.
- Evaluación comparativa de cuantizaciones: el par Q4_K_M y proyector F16 facilita medir el impacto de la cuantización en tareas de visión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada en Q4_K_M para 4,13B parámetros: aproximadamente 2,5-3 GB de pesos, más overhead de contexto y del proyector de visión; el total real no está verificado por el autor.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más (RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090), aunque no hay datos oficiales de consumo.
- GPU de datacenter (A100, H100) compatibles por VRAM, sin datos de rendimiento publicados.
- Opciones de despliegue: Ollama, llama.cpp y cualquier runtime compatible con GGUF v3; los pesos safetensors permiten otros frameworks, no detallados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Burg Mantis 4B Omni | 4,13B (según model card) | no disponible | MIT | safetensors, GGUF | Base: Cactus-Compute/mirage; idiomas en, hi |
| Cactus-Compute/mirage | no disponible | no disponible | no disponible | no disponible | Modelo base declarado por el autor |
| Burg-Mantis-46M-GGUF | no disponible | no disponible | no disponible | GGUF | Modelo base secundario declarado |
| Alternativas visión-lenguaje de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias
- Información muy escasa: no hay datos de arquitectura interna, contexto, entrenamiento ni benchmarks, lo que impide evaluar su calidad frente a alternativas.
- El recuento de parámetros del repositorio no está verificado y la model card no detalla cómo se reparten entre visión y lenguaje.
- Cobertura lingüística limitada a inglés e hindi; el rendimiento en castellano no está documentado.
- Riesgo de alucinación no cuantificado; al ser un modelo multimodal, puede describir contenido inexistente en la imagen.
- Licencia MIT permisiva, pero conviene revisar las condiciones de los modelos base (Cactus-Compute/mirage) antes de uso comercial.
- El modelo es reciente (creado el 2027-01-01) y sin descargas ni valoraciones, por lo que no hay evidencia comunitaria de estabilidad.
- Las etiquetas MCP, QEC y Obscura Browser no van acompañadas de documentación técnica que describa su funcionamiento.
- No se especifica si existe soporte de tool calling ni modo de razonamiento extendido.

## Enlaces
- Hugging Face: https://huggingface.co/ObscuroStudio/Burg-Mantis-4B-GGUF
- Obscuro Studio (GitHub): https://github.com/Obscuro-Studio
- BURG Q (GitHub): https://github.com/Obscuro-Studio/BurgQ
- Modelo base: https://huggingface.co/Cactus-Compute/mirage (referenciado en la model card)
- Modelo base secundario: https://huggingface.co/ObscuroStudio/Burg-Mantis-46M-GGUF (referenciado en la model card)
