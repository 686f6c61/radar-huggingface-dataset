# winterwalk/direct3d-v3-gguf

## Resumen

Direct3D-V3 GGUF es un repositorio de conversiones a formato GGUF de los pesos de Direct3D-V3, un modelo de generación de mallas 3D a partir de una sola imagen (image-to-3D), junto con el codificador de imagen DINOv3 ViT-H+/16 del que dependen sus etapas. Lo publica el usuario winterwalk, pero el desarrollo de los modelos originales corresponde al equipo Direct3D-V3 de DreamTech (licencia MIT) y a Meta AI para DINOv3 (licencia DINOv3).

El repositorio no introduce cambios en los pesos: solo reempaqueta los originales en el contenedor GGUF para permitir la inferencia con la librería ggml. Se ofrecen dos etapas de Direct3D-V3, una de resolución 512 y otra de 1024, más el encoder DINOv3 ViT-H+/16. El conjunto de pesos declarados en los metadatos del Hub suma 840.632.320 parámetros y el repositorio ocupa 7,8 GB.

Su relevancia es práctica: facilita ejecutar un pipeline image-to-3D en entornos basados en ggml (por ejemplo, integraciones con llama.cpp o bindings de ggml) sin depender de los formatos de pesos originales, aunque la licencia combinada (MIT más DINOv3) impone condiciones adicionales al uso del codificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline image-to-3D con etapas 512 y 1024 condicionadas por un encoder DINOv3 ViT-H+/16) |
| Parametros totales | 840.632.320 (suma de pesos declarada en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se indica formato GGUF; no se detallan niveles de cuantización) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos Direct3D-V3) y DINOv3 License (encoder DINOv3); licencia combinada "mit-and-dinov3-license" |
| Formato de pesos | GGUF (direct3d_v3_512.gguf, direct3d_v3_1024.gguf, dinov3_vith16plus.gguf) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de Direct3D-V3 más allá de que se organiza en etapas (512 y 1024) y de que estas están condicionadas por un codificador de imagen DINOv3 ViT-H+/16. DINOv3 ViT-H+/16 es un Vision Transformer de Meta AI con parche de 16 y variante "H+" (high-plus), utilizado aquí como extractor de características de la imagen de entrada. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO.

El repositorio es una conversión de formato: los pesos son idénticos a los originales de DreamTechAI/Direct3D-V3 y facebookresearch/dinov3, y solo cambia el contenedor a GGUF para su uso con ggml. No se documentan innovaciones técnicas adicionales ni detalles de decodificación o de generación de malla en la model card.

## Capacidades

- Generación de geometría 3D (image-to-3D) a partir de una imagen de entrada, en dos etapas de resolución: 512 y 1024.
- Extracción de características de imagen mediante DINOv3 ViT-H+/16 como codificador de condicionamiento.
- Inferencia en el ecosistema ggml gracias al formato GGUF.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento.

## Casos de uso

- Reconstrucción de objetos 3D para catálogos de comercio electrónico: a partir de una fotografía de producto se genera una malla 3D utilizable en visores web o configuradores, usando la etapa 512 para vistas rápidas y la 1024 para mayor detalle.
- Prototipado en diseño industrial: convertir bocetos o renders 2D en mallas preliminares que sirvan de base para modelado posterior en CAD o software de escultura.
- Creación de activos para videojuegos y realidad aumentada: generar mallas de props o personajes sencillos desde una imagen de referencia, integrables en motores como Unity o Unreal tras un posprocesado de retopología.
- Digitalización de patrimonio o piezas físicas: obtener una representación 3D aproximada de un objeto a partir de una única fotografía cuando no es posible un escaneo fotogramétrico completo.
- Integración en pipelines locales con ggml: desplegar la inferencia en entornos C/C++ o bindings de ggml sin depender de frameworks de Python pesados, útil para aplicaciones de escritorio o edge.
- Generación de variaciones de un objeto: usar la imagen como condicionamiento para producir distintas mallas 3D de un mismo concepto en flujos de diseño iterativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 7,8 GB en disco para los tres ficheros GGUF, por lo que el pico de memoria en inferencia será del orden de varios GB, pero no se detalla por etapa ni por cuantización.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se indica si cabe en tarjetas como RTX 4090 o inferiores.
- Opciones de despliegue: inferencia con ggml (formato GGUF); no se documentan integraciones concretas con vLLM, llama.cpp, Ollama o TGI, que además están orientados a modelos de lenguaje y no a image-to-3D.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas image-to-3D en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo de referencia estructural, este repositorio se distingue por empaquetar los pesos en GGUF para ggml y por combinar dos licencias (MIT y DINOv3), frente a otros pipelines image-to-3D que suelen distribuirse en formatos de PyTorch y con licencias propias; no se aportan cifras comparativas.

## Limitaciones y advertencias

- La licencia es combinada: los pesos Direct3D-V3 son MIT, pero el encoder DINOv3 está sujeto a la DINOv3 License de Meta, cuyos términos deben aceptarse para usar o redistribuir ese fichero. Verificar compatibilidad antes de uso comercial.
- No se documentan sesgos conocidos ni tasas de error del modelo en la información disponible.
- Riesgo de alucinación geométrica: al ser un modelo generativo image-to-3D, puede producir geometría plausible pero no fiel a la imagen de entrada; no se aportan métricas de fidelidad.
- No se especifican limitaciones de contexto ni de idioma (el modelo no es textual, por lo que el concepto de idioma no aplica directamente).
- No se detallan los niveles de cuantización disponibles ni su impacto en calidad, lo que dificulta planificar el equilibrio precisión/memoria.
- El repositorio solo reempaqueta pesos: la responsabilidad sobre el comportamiento del modelo recae en los autores originales, y no se ofrece soporte ni documentación de inferencia en la model card.
- El número de descargas (229) y de likes (0) es bajo, lo que sugiere poca validación comunitaria del empaquetado GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/winterwalk/direct3d-v3-gguf
- Direct3D-V3 (DreamTechAI): https://github.com/DreamTechAI/Direct3D-V3
- DINOv3 (Meta AI): https://github.com/facebookresearch/dinov3
- Licencia del repositorio: https://huggingface.co/winterwalk/direct3d-v3-gguf/blob/main/LICENSE
