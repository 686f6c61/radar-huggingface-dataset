# Neurobrix/Wan2.2-I2V-A14B-Diffusers-nbx

## Resumen

Wan2.2-I2V-A14B-Diffusers-nbx es una redistribución del modelo de generación de vídeo imagen-a-vídeo Wan2.2-I2V-A14B-Diffusers de Wan-AI, publicada por Neurobrix bajo el formato y la librería propios `nbx`, orientados a inferencia local acelerada con Triton. El modelo transforma una imagen fija de entrada en una secuencia de vídeo, y esta variante se centra en ofrecer un empaquetado listo para ejecución local sin depender de servicios en la nube.

El modelo base pertenece a la familia Wan2.2, un sistema de difusión para vídeo con arquitectura Mixture-of-Experts de 14B de parámetros totales (de ahí el sufijo A14B), disponible originalmente en formato Diffusers. El repositorio ocupa 507 GB, lo que refleja el empaquetado de pesos en múltiples precisiones y componentes del pipeline de difusión.

Es relevante ahora porque las anotaciones `neurobrix`, `nbx` y `triton` apuntan a un ecosistema emergente de inferencia local de modelos de vídeo de gran tamaño, un terreno donde hasta hace poco dominaban APIs cerradas. La ficha se centra en lo que la información disponible permite afirmar; muchos detalles técnicos del empaquetado nbx no están documentados públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión para vídeo, Mixture-of-Experts (según nomenclatura A14B del modelo base; detalles internos no disponibles) |
| Parametros totales | 14B (según sufijo A14B del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el repo de 507 GB sugiere múltiples precisiones empaquetadas) |
| Idiomas soportados | no disponible (la generación de vídeo no depende de idioma; los prompts suelen ser en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio `nbx` sobre Diffusers (librería `neurobrix`); safetensors/GGUF no confirmados |
| Pipeline | image-to-video |
| Acceso | Restringido (gated) en Hugging Face |

## Arquitectura y entrenamiento

El modelo base Wan2.2-I2V-A14B-Diffusers emplea una arquitectura de difusión para vídeo con diseño Mixture-of-Experts de 14B de parámetros totales, según refleja la nomenclatura A14B. La variante nbx de Neurobrix no modifica el modelo base (etiquetado como `base_model:finetune`), sino que reempaqueta los pesos y el pipeline para su ejecución con la librería `neurobrix` y kernels Triton, con el objetivo declarado de facilitar la inferencia local.

No se dispone de información pública sobre el número de tokens de vídeo, la composición del dataset de entrenamiento, el uso de RLHF/DPO ni innovaciones concretas del entrenamiento original, más allá de lo que documente la ficha del modelo base en Wan-AI. Tampoco hay datos sobre la técnica de cuantización o el esquema de paralelismo usado en el empaquetado nbx.

## Capacidades

- Generación de vídeo a partir de una imagen (image-to-video): anima una imagen fija produciendo una secuencia de fotogramas coherente.
- Generación condicionada por prompt de texto en inglés (capacidad heredada del pipeline Diffusers del modelo base).
- Ejecución local con aceleración Triton mediante la librería `neurobrix`.
- Integración con el ecosistema Diffusers a través del formato de pipeline del modelo base.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión y audio: no aplica (es un modelo de difusión de vídeo, no un LLM multimodal conversacional).
- Capacidades multilingües: no disponibles; los prompts de difusión suelen formularse en inglés.

## Casos de uso

- Animación de fotografías de producto: a partir de una imagen estática de un producto se genera un clip de vídeo para fichas de e-commerce o anuncios, ejecutando el modelo en local para evitar costes por llamada de API.
- Prototipado de storyboards: convertir ilustraciones o keyframes en clips animados para previsualizar secuencias antes de la producción final, con control total sobre los datos al no salir del entorno local.
- Creación de contenido para redes sociales: generar vídeos cortos a partir de imágenes promocionales, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Previsualización de efectos en postproducción: animar imágenes fijas para testear transiciones o movimientos de cámara en pipelines internos de estudio.
- Generación de material para investigación en vídeo sintético: producir datasets sintéticos de vídeo a partir de imágenes para entrenar o evaluar otros modelos, con trazabilidad completa del proceso.
- Demostraciones y aplicaciones interactivas: integrar el pipeline en aplicaciones de escritorio o servidores internos con GPU para generar animaciones bajo demanda sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha del repositorio no incluye métricas de calidad de vídeo (FVD, CLIP score, VBench) ni comparativas con otros modelos de image-to-video.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 14B de parámetros en el modelo base, se requiere una GPU de gama alta o profesional; el repo de 507 GB sugiere múltiples variantes de precisión.
- GPU recomendadas: no disponibles de forma explícita; por tamaño del modelo base, cabría esperar A100/H100 de 80 GB o GPUs con 24-48 GB en cuantizaciones reducidas, pero no está confirmado.
- Cabe en consumer GPU: no confirmado; el tamaño del modelo base hace improbable su ejecución en GPUs de consumo sin cuantización agresiva.
- Opciones de despliegue: librería `neurobrix` con kernels Triton (según tags); compatibilidad con Diffusers, vLLM, llama.cpp, Ollama o TGI no está documentada para modelos de vídeo de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wan2.2-I2V-A14B-Diffusers-nbx (este) | 14B (MoE) | Image-to-video | Apache 2.0 | Gated en HF, formato nbx |
| Wan2.2-I2V-A14B-Diffusers (base) | 14B (MoE) | Image-to-video | Apache 2.0 | HF, formato Diffusers |
| Otros modelos de image-to-video | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Tamaño muy elevado: 507 GB de repositorio, lo que exige almacenamiento significativo y probablemente descarga por partes o variantes concretas.
- Formato propietario: depende de la librería `neurobrix`, cuyo soporte, documentación y mantenimiento no están garantizados a largo plazo.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Wan2.2 para obligaciones adicionales de atribución.
- Sesgos y alucinaciones visuales: como todo modelo de difusión de vídeo, puede generar artefactos, incoherencias temporales o contenido sesgado según las imágenes y prompts de entrada; no hay documentación específica de mitigaciones en esta variante.
- Idiomas: no hay información sobre el soporte de prompts en castellano; el pipeline base suele estar optimizado para inglés.
- Sin benchmarks publicados: no es posible verificar la fidelidad de la generación respecto al modelo base ni el impacto del reempaquetado nbx en la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/Wan2.2-I2V-A14B-Diffusers-nbx
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
