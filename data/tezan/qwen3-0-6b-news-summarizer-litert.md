# tezan/Qwen3-0.6B-News-Summarizer-LiteRT

## Resumen

Qwen3-0.6B-News-Summarizer-LiteRT es un ajuste fino del modelo Qwen3-0.6B de Alibaba, publicado por el usuario tezan en Hugging Face. El modelo está especializado en la generación de resúmenes de artículos de noticias en inglés y ha sido convertido al formato LiteRT-LM de Google para permitir inferencia totalmente local en dispositivos (Android, iOS, escritorio y web). El ajuste se realizó con Unsloth mediante LoRA sobre el modelo base, y los adaptadores se fusionaron en los pesos fp32 antes de la conversión.

La relevancia de esta ficha radica en su enfoque: no busca competir en capacidades generales, sino ofrecer una tarea concreta (resumen de noticias) en un paquete de entre 357 MB y 1,2 GB que puede ejecutarse sin conexión en hardware móvil. Con 0,6 mil millones de parámetros y una ventana de contexto de 2048 tokens, el modelo está pensado para integrarse en aplicaciones que necesitan procesar texto localmente sin depender de APIs en la nube.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y está disponible en tres cuantizaciones (int4, int8 y fp16). Su tamaño reducido y su formato LiteRT-LM lo convierten en una opción práctica para desarrolladores que trabajan en aplicaciones de resumen de noticias con requisitos de privacidad o de funcionamiento offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B) |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (prefill hasta 1024) |
| Tipos de cuantizacion | int4 dinámica (bloque 32), int8 dinámica, fp16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de la familia Qwen3 de Alibaba. Sobre esta base se aplicó un ajuste fino supervisado con LoRA utilizando la librería Unsloth, orientado específicamente a la tarea de resumen de noticias. Los adaptadores LoRA se fusionaron en los pesos fp32 del modelo base antes de la conversión. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica principal es la conversión a LiteRT-LM mediante `litert-torch` 0.10.0 y el empaquetado con `litert-lm-builder`. Este formato permite inferencia en dispositivo en Android, iOS, escritorio y web. El tokenizador y la plantilla de chat (en modo no-thinking) están incluidos en el paquete. La cuantización int4 utiliza bloques de 32, mientras que int8 y fp16 son dinámicas y estándar respectivamente.

## Capacidades

- Generación de resúmenes de artículos de noticias en inglés.
- Generación de texto condicionada por el prompt, con plantilla de chat incluida en modo no-thinking.
- Inferencia local en dispositivo sin conexión a red.
- Ejecución en Android, iOS, escritorio y web mediante LiteRT-LM.
- Soporte de cuantizaciones int4, int8 y fp16 para adaptarse a distintos presupuestos de memoria.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Resumen de noticias en aplicaciones móviles: el modelo puede procesar artículos de hasta 2048 tokens y generar un resumen directamente en el dispositivo, sin enviar el texto a un servidor, lo que preserva la privacidad del usuario y elimina la latencia de red.
- Lectores de RSS con resumen integrado: una aplicación de agregación de noticias puede resumir cada entrada localmente antes de mostrarla, usando la cuantización int8 (~630 MB) como opción equilibrada para teléfonos.
- Modo offline en zonas con conectividad limitada: al ejecutarse en LiteRT-LM, el modelo funciona sin conexión, lo que lo hace adecuado para aplicaciones de noticias en entornos con red intermitente o inexistente.
- Procesamiento por lotes en escritorio: la versión fp16 (~1,2 GB) puede integrarse en un pipeline de escritorio para resumir grandes volúmenes de artículos con la mayor fidelidad posible respecto al modelo ajustado.
- Prototipado rápido de funciones de resumen: desarrolladores que necesitan validar una funcionalidad de resumen sin montar infraestructura de servidor pueden usar la CLI `litert-lm run` con el repositorio de Hugging Face directamente.
- Aplicaciones web con WebAssembly: el formato LiteRT-LM permite ejecutar el modelo en el navegador, habilitando resúmenes de noticias en el cliente sin backend.
- Integración en asistentes de lectura: un lector de artículos puede ofrecer un botón de "resumen" que invoca al modelo localmente, con la cuantización int4 (~357 MB) como opción para dispositivos con poca memoria, verificando la calidad del resumen por el riesgo de detalles añadidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~357 MB (int4), ~630 MB (int8), ~1,2 GB (fp16), según los tamaños de archivo indicados en la model card.
- GPU recomendadas: no se especifican; el formato LiteRT-LM está orientado a inferencia en dispositivo (CPU, GPU móvil o aceleradores locales).
- Cabe en GPU de consumo: sí, por tamaño; cualquier GPU con al menos 2 GB de memoria libre puede alojar la versión fp16. También cabe en teléfonos móviles modernos.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm run` y API Python `litert_lm.Engine`); existe una versión GGUF en un repositorio separado para otros runners.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-News-Summarizer-LiteRT | 0,6 B | 2048 | Apache 2.0 | LiteRT-LM, GGUF | Especializado en resumen de noticias, on-device |
| Qwen3-0.6B (base) | 0,6 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo generalista sin ajuste para resumen |
| Qwen3-0.6B-News-Summarizer-GGUF | 0,6 B | 2048 (según repo) | Apache 2.0 | GGUF | Misma tarea, formato alternativo para llama.cpp y similares |

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha entrenado ni validado para otros idiomas.
- La cuantización int4 es experimental según la model card y puede añadir detalles que no aparecen en el artículo original; se recomienda verificar sus resúmenes.
- Ventana de contexto limitada a 2048 tokens, con prefill de hasta 1024, lo que restringe la longitud de los artículos que puede procesar de una vez.
- Riesgo de alucinación inherente a modelos de 0,6 B parámetros; la model card advierte explícitamente sobre este riesgo en la variante int4.
- No se documentan sesgos específicos, pero al derivar de Qwen3-0.6B puede heredar sesgos del modelo base y de los datos de ajuste.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3-0.6B para uso comercial.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para flujos que requieran interacción con herramientas.
- El modo de chat incluido es no-thinking; no se ofrece modo de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/tezan/Qwen3-0.6B-News-Summarizer-LiteRT
- Versión GGUF: https://huggingface.co/tezan/Qwen3-0.6B-News-Summarizer-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3-0.6B
- Unsloth: https://github.com/unslothai/unsloth
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
