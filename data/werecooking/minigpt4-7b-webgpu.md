# WeReCooking/MiniGPT4-7B-WebGPU

## Resumen

MiniGPT-4-7B-WebGPU es una conversión del MiniGPT-4 original de abril de 2023, publicada por el usuario WeReCooking, pensada para ejecutarse íntegramente en el navegador mediante WebGPU. No se ha reentrenado nada: se parte del modelo de referencia de Vision-CAIR (ViT EVA congelado, Q-Former de BLIP-2 congelado, una proyección lineal entrenada y Vicuna v0 como modelo de lenguaje) y se convierte a formatos ONNX y GGUF para su consumo desde JavaScript.

El paquete incluye dos artefactos principales: un encoder visual en ONNX cuantizado a 8 bits por pesos que transforma imágenes de 224x224 en 32 embeddings de dimensión 4096, y el modelo de lenguaje Vicuna-7B en GGUF Q4_0 con la tabla de embeddings en F16 para permitir la inyección de los embeddings visuales en tiempo de carga. El repositorio ocupa 9,2 GB y contiene 6.738.423.808 parámetros.

Su relevancia es acotada pero específica: demuestra una ruta completa para llevar un modelo multimodal de 7B a un navegador sin servidor, usando wllama y onnxruntime-web. Es una pieza de ingeniería de despliegue más que un modelo nuevo, y como tal debe evaluarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal: ViT EVA-G (39 bloques) + Q-Former BLIP-2 (32 queries) + proyección lineal + Vicuna-7B (transformer decoder) |
| Parámetros totales | 6.738.423.808 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Vision encoder: ONNX weight-only 8-bit (MatMulNBits, block 64); LLM: GGUF Q4_0 con embeddings en F16 |
| Idiomas soportados | No disponible |
| Licencia | llama-1-research-and-apache-2.0-components (LLaMA-1 non-commercial research; componentes Apache-2.0, BSD-3 y MIT) |
| Formato de pesos | ONNX (vision), GGUF (LLM), config.json |

## Arquitectura y entrenamiento

La arquitectura replica exactamente el MiniGPT-4 original: un ViT EVA-G congelado que extrae características visuales, un Q-Former de BLIP-2 también congelado que las comprime en 32 queries, y una única proyección lineal entrenada que alinea esos 32 embeddings de dimensión 4096 con el espacio de tokens de Vicuna v0. El modelo de lenguaje es Vicuna-7B v0, derivado de LLaMA-1.

No hay entrenamiento nuevo en esta publicación. La conversión incluye una exportación fp32 del encoder visual a ONNX y su cuantización weight-only a 8 bits con bloques de 64, con una similitud coseno de 0,99996 frente a la implementación PyTorch según el autor. El GGUF Q4_0 mantiene los embeddings de tokens en F16 para que la página pueda sobrescribir 32 filas (ids 131 a 162, correspondientes a `<0x80>`..`<0x9F>`) con los embeddings de imagen antes de cargar el modelo. El `config.json` expone el offset de bytes de la tabla de embeddings y los ids reservados.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y diálogo multimodal.
- Comprensión visual básica mediante el encoder EVA-G y el Q-Former de BLIP-2.
- Conversación multi-turno con el modelo de lenguaje Vicuna-7B.
- Ejecución en navegador mediante WebGPU, wllama y onnxruntime-web, sin backend servidor.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingües: no documentadas en la información disponible.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Demostraciones interactivas en navegador: el paquete está diseñado para el Space MiniGPT4-WebGPU, de modo que un visitante puede subir una imagen y conversar sobre ella sin instalar nada ni enviar datos a un servidor.
- Prototipado de producto multimodal sin infraestructura: útil para validar una idea de asistente visual antes de invertir en GPUs o APIs, ya que todo el cómputo ocurre en el cliente.
- Aplicaciones con requisitos de privacidad: al ejecutarse en el navegador, la imagen no abandona el dispositivo, lo que encaja en escenarios donde no se permite subir contenido a un backend.
- Educación y divulgación: sirve para explicar en un artículo o taller cómo se compone un pipeline multimodal (encoder visual, Q-Former, proyección, LLM) y cómo se cuantiza cada pieza.
- Investigación sobre despliegue web de modelos: referencia práctica para medir latencia, consumo de memoria y viabilidad de WebGPU con un modelo de 7B cuantizado a Q4_0.
- Pruebas de concepto de accesibilidad: descripción de imágenes subidas por el usuario dentro de una página web, siempre que se asuma la calidad limitada del modelo base de 2023.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico aportado por el autor es la similitud coseno de 0,99996 entre la exportación ONNX cuantizada del encoder visual y la implementación PyTorch de referencia, que mide fidelidad de la conversión, no calidad del modelo.

## Requisitos de hardware

- El LLM en GGUF Q4_0 ronda los 3,5-4 GB en disco y en memoria; el encoder visual ONNX de 8 bits añade varios cientos de MB. El repo completo son 9,2 GB.
- Al ejecutarse en navegador, el requisito real es VRAM compartida o memoria unificada del cliente: se necesita un navegador con WebGPU (Chrome/Edge recientes) y, en la práctica, del orden de 4-6 GB disponibles para el modelo.
- GPU de escritorio: funciona en tarjetas con soporte WebGPU y suficiente VRAM; una RTX 3060 de 12 GB o superior es un objetivo razonable. En equipos Apple con memoria unificada también es viable.
- GPU de servidor (A100, H100): no es el objetivo de este paquete; para inferencia en servidor conviene usar los pesos originales de MiniGPT-4 con LAVIS.
- Opciones de despliegue: wllama y onnxruntime-web en el navegador; los GGUF también pueden cargarse con llama.cpp u Ollama, aunque la inyección de embeddings visuales requiere el flujo específico descrito en el `config.json`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| MiniGPT4-7B-WebGPU (este) | 6,74 B | No disponible | Imagen + texto | LLaMA-1 research + componentes Apache/BSD/MIT | Navegador (WebGPU) |
| MiniGPT-4 original (Vision-CAIR) | ~7 B | No disponible | Imagen + texto | Investigación (LLaMA-1) | Servidor con LAVIS |
| LLaVA-1.5-7B | ~7 B | 4k tokens | Imagen + texto | LLaMA-2 (uso comercial con condiciones) | vLLM, llama.cpp, TGI |
| Qwen2-VL-7B | ~8 B | 32k tokens o más | Imagen + vídeo + texto | Apache-2.0 | vLLM, llama.cpp, TGI |

La comparación con LLaVA-1.5 y Qwen2-VL se ofrece como referencia de categoría; no se dispone de datos de benchmarks de este paquete para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Modelo base de abril de 2023: MiniGPT-4 y Vicuna v0 están muy por detrás de los modelos multimodales actuales en calidad de descripción, razonamiento visual y seguimiento de instrucciones.
- Licencia restrictiva: el modelo de lenguaje conserva los términos de investigación no comercial de LLaMA-1. El uso comercial requiere revisar y, en su caso, obtener licencia de Meta; los componentes visuales tienen licencias propias (BSD-3 para BLIP-2/LAVIS y MiniGPT-4, MIT para EVA-CLIP).
- Riesgo de alucinación: el modelo puede describir objetos o texto inexistentes en la imagen; no debe usarse en decisiones automatizadas sin verificación humana.
- Contexto limitado: no se documenta la ventana de contexto; Vicuna v0 parte de LLaMA-1, con 2048 tokens en el modelo original, lo que restringe conversaciones largas.
- Idiomas no documentados: aunque Vicuna v0 tiene cierto multilingüismo residual, no hay garantía de calidad fuera del inglés.
- Dependencia del navegador: requiere WebGPU y wllama; el rendimiento varía mucho según el cliente y no hay cifras de latencia publicadas.
- Conversión no verificada de forma independiente: los datos de fidelidad provienen del propio autor.
- El repositorio tiene muy poca tracción (112 descargas, 0 likes) y no hay señales de mantenimiento; trátese como artefacto experimental.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WeReCooking/MiniGPT4-7B-WebGPU
- Space asociado: https://huggingface.co/spaces/WeReCooking/MiniGPT4-WebGPU
- Modelo base MiniGPT-4: https://huggingface.co/Vision-CAIR/MiniGPT-4
- Modelo base Vicuna-7B: https://huggingface.co/Vision-CAIR/vicuna-7b
- Encoder visual EVA ViT-G: https://huggingface.co/lainxx/eva_vit_g
- Licencia LLaMA-1: https://github.com/facebookresearch/llama/blob/llama_v1/LICENSE
