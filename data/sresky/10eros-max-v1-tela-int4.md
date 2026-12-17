# SRESKY/10Eros-Max-v1-Tela-INT4

## Resumen

10Eros-Max-v1-Tela-INT4 es una conversión cuantizada a W4A8 INT4 del modelo de generación de vídeo 10Eros-Max v1.0 de TenStrip, publicada por el usuario SRESKY y pensada para ejecutarse en el motor de inferencia tela (de Sfumato AI). El modelo base está construido sobre la pila MiniMax H3 y toma como entrada imagen y texto para producir vídeo con audio sincronizado, con una pipeline declarada de `image-text-to-video`.

La relevancia de esta ficha radica en que la cuantización reduce el peso del checkpoint a unos 11,8 GB, lo que permite ejecutar el modelo en GPUs de 8 GB de VRAM (el autor reporta pruebas en una RTX 3070 de 8 GB con 32 GB de RAM). No se trata de un modelo nuevo ni de un fine-tune: el autor indica explícitamente que no hubo entrenamiento adicional, fusión ni LoRA, solo una cuantización offline con `tela quantize` a partir del fichero `10Eros_Max_8stepTurbo_v1.0_hybrid-int8_HQ`.

El archivo es nativo de tela y no es legible por cargadores de ComfyUI. Requiere además un codificador de texto INT4 (`qwen3vl_32b_minimax_h3_int4.safetensors`) y dos VAE (vídeo y audio) publicados por terceros. La licencia es la MiniMax H3 Community License Agreement, con restricciones territoriales y una política de uso aceptable vinculante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base sobre MiniMax H3; pipeline image-text-to-video) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 INT4 (formato nativo de tela, con escalas de activación incluidas) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (con licencias comunitarias adicionales de LTX 2.3, Wan 2.2 y Krea 2 para las porciones transferidas) |
| Formato de pesos | safetensors (`eros-v1-int4.safetensors`, 11.773.589.696 bytes) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base 10Eros-Max ni sobre su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí consta es que el checkpoint de origen es `10Eros_Max_8stepTurbo_v1.0_hybrid-int8_HQ`, una variante "8step Turbo" con cuantización híbrida INT8, y que el modelo se apoya en la pila MiniMax H3, que en esta familia integra generación de vídeo y audio con VAE separados para vídeo y audio.

La innovación técnica de esta ficha concreta es la cuantización W4A8 INT4 realizada con tela v0.5.21 (build Windows cu128) sobre la revisión `e2411fbe43e7a4629e271aba9aad68fe3a5c0137` del modelo base (SHA256 `776194990379ecaf81f8c56925164894f78f3ab27d905c23d85c1164f20ec5bc`). El proceso tardó 323 segundos en una RTX 3070 de 8 GB con 32 GB de RAM e incluye escalas de activación empaquetadas. El autor advierte que versiones más recientes de tela pueden cambiar el formato INT4, por lo que recomienda usar v0.5.21 o recuantizar desde el fichero fuente si falla la carga.

## Capacidades

- Generación de vídeo a partir de imagen y texto (`image-text-to-video`), con audio asociado.
- Generación de audio sincronizado con el vídeo (el ejemplo del autor produce 5,2 segundos de vídeo con audio).
- Muestreo rápido: el checkpoint está pensado para 8 pasos con sampler LCM, `shift 12/2` y `cfg 1`, lo que reduce el coste de inferencia frente a samplers de más pasos.
- Control mediante prompt de texto codificado con un codificador Qwen3-VL de 32B en INT4.
- Compatibilidad con LoRA a nivel de motor (`--lora none` en el ejemplo, lo que implica que el motor admite LoRA), aunque esta conversión concreta no incorpora ninguno.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe explícito.

## Casos de uso

- Generación de clips cortos en GPU de consumo: con 8 GB de VRAM y el motor tela, se pueden producir clips de 960×544 y 124 fotogramas (5,2 s con audio) en unos 197 s en una RTX 3070, lo que permite prototipado de vídeo generativo en equipos domésticos.
- Creación de contenido para redes sociales: clips de pocos segundos con audio integrado a partir de una imagen de referencia y un prompt, útil para piezas verticales u horizontales de formato corto.
- Previsualización de storyboards: convertir fotogramas clave en animaciones breves para validar ritmo y composición antes de una producción mayor.
- Iteración creativa con sampler rápido: los 8 pasos con LCM y `cfg 1` permiten probar variaciones de prompt e imagen semilla con tiempos de espera bajos.
- Integración en herramientas de escritorio: PaintDeck (del mismo autor) descarga y configura automáticamente el checkpoint, tela, el codificador de texto y los VAE, lo que facilita flujos de trabajo locales sin configuración manual.
- Investigación sobre cuantización de modelos de difusión de vídeo: este checkpoint sirve como caso de estudio de cuantización W4A8 aplicada a un modelo de vídeo-audio con VAE separados, comparando fidelidad frente al original INT8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento medido es la prueba del autor: 960×544, 124 fotogramas (5,2 s con audio) en aproximadamente 197 segundos sobre una RTX 3070 de 8 GB con 32 GB de RAM y tela v0.5.21. La cuantización en sí tardó 323 segundos en el mismo hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: 8 GB de VRAM es el mínimo reportado por el autor (probado en RTX 3070 de 8 GB). No se indica el consumo exacto ni el pico de memoria.
- RAM del sistema: 32 GB reportados en la máquina de prueba.
- GPU recomendadas: RTX 3070 de 8 GB como referencia validada; no se documentan pruebas en A100, H100 ni otras GPUs.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más según el autor.
- Opciones de despliegue: motor tela v0.5.21 (Windows cu128) mediante `tela render`; PaintDeck como instalador automático. No es compatible con ComfyUI ni se mencionan vLLM, llama.cpp, Ollama o TGI (son motores para LLM, no aplicables aquí).
- Latencia y throughput: aproximadamente 197 s para un clip de 124 fotogramas a 960×544 con audio en RTX 3070 de 8 GB.
- Dependencias adicionales: codificador de texto `text_encoders/qwen3vl_32b_minimax_h3_int4.safetensors` (sfumato-ai/MiniMax-H3-INT4) y los VAE `minimax_h3_video_vae_int8_convrot` y `minimax_h3_audio_vae_fp32` (Comfy-Org/MiniMax-H3).

## Comparativa con modelos similares

| Modelo | Tipo | Cuantización | VRAM mínima reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 10Eros-Max-v1-Tela-INT4 (este) | image-text-to-video con audio | W4A8 INT4 | 8 GB (RTX 3070) | MiniMax H3 Community License | Hugging Face, nativo de tela |
| TenStrip/10Eros-Max (base) | image-text-to-video con audio | híbrida INT8 | no disponible | MiniMax H3 Community License | Hugging Face |
| sfumato-ai/MiniMax-H3-INT4 | pila MiniMax H3 en INT4 (codificador de texto) | INT4 | no disponible | MiniMax H3 Community License | Hugging Face |
| Comfy-Org/MiniMax-H3 | pila MiniMax H3 (VAE vídeo/audio) | INT8 (vídeo), FP32 (audio) | no disponible | MiniMax H3 Community License | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario del motor tela: los cargadores de ComfyUI no pueden leer este archivo; solo funciona con tela (versión recomendada v0.5.21).
- Fragilidad de versión: el autor advierte que versiones más recientes de tela pueden cambiar el formato INT4; si la carga falla, hay que usar v0.5.21 o recuantizar desde el fichero fuente.
- Dependencias externas no incluidas en el repo: hace falta descargar el codificador de texto Qwen3-VL 32B INT4 y los dos VAE de repositorios de terceros.
- Licencia restrictiva: la MiniMax H3 Community License Agreement incluye una política de uso aceptable (Exhibit A) vinculante y concede derechos solo dentro del "Applicable Territory" (secciones I.3 e I.5), lo que puede excluir jurisdicciones concretas para uso comercial.
- Licencias superpuestas: el autor de 10Eros-Max señala que también aplican las licencias comunitarias de LTX 2.3, Wan 2.2 y Krea 2 a las porciones transferidas de esos modelos, lo que complica el cumplimiento en producción.
- Riesgo de alucinación y artefactos: no se documentan evaluaciones de calidad ni comparativas de fidelidad frente al modelo base INT8; la cuantización W4A8 puede degradar la calidad visual o de audio.
- Sin datos de idiomas soportados: no se puede garantizar el comportamiento con prompts en castellano u otros idiomas.
- Sin benchmarks públicos: no hay métricas objetivas (FVD, CLIP score, etc.) que permitan comparar con alternativas.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni de incidencias resueltas.

## Enlaces

- Hugging Face: https://huggingface.co/SRESKY/10Eros-Max-v1-Tela-INT4
- Modelo base: https://huggingface.co/TenStrip/10Eros-Max
- Motor tela (Sfumato AI): https://github.com/sfumato-ai/tela
- Codificador de texto INT4: https://huggingface.co/sfumato-ai/MiniMax-H3-INT4
- VAE de vídeo y audio: https://huggingface.co/Comfy-Org/MiniMax-H3
- MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Instalador PaintDeck: https://github.com/sressky12-ux/PaintDeck
