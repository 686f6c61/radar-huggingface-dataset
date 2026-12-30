# patrick2077/my-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo Qwen4-35B-A3B en su variante sin censura ("Uncensored"), publicada por el usuario patrick2077 a partir de la cuantización original de AtomicChat sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de una versión modificada mediante técnicas de abliteration (eliminación de direcciones de rechazo en los pesos) y cuantizada con imatrix, orientada a ejecución local con llama.cpp y el ecosistema GGUF. El repositorio incluye también pesos en safetensors de la variante sin censura en 18 bits (según la referencia interna de la model card).

El modelo base es un Qwen4 de 35.000 millones de parámetros en arquitectura MoE con aproximadamente 3.000 millones de parámetros activos por token (la designación "A3B" del nombre apunta a esa configuración). El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto. La relevancia actual radica en que permite ejecutar un modelo de 35B con coste de cómputo de un 3B activo en hardware de consumo, aceptando además entradas de imagen.

La ficha se basa únicamente en los metadatos y la model card disponibles. No hay datos publicados sobre contexto, licencia más allá de apache-2.0, composición del entrenamiento ni resultados de benchmarks, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts); el nombre "A3B" indica 3B activos. Detalle exacto no disponible |
| Parametros totales | 35B (según el nombre del modelo); recuento no verificado |
| Parametros activos | ~3B (según el nombre "A3B"); dato no verificado |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (múltiples tamaños); la model card menciona además una variante GSQ-RCO con 24 tamaños GGUF distintos, MLX 4-bit, Basalt para RTX 50, Unlooped y Strata |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantización de Qwen/Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 35B de parámetros totales y en torno a 3B activos por token, según la nomenclatura del nombre. La variante sin censura se ha obtenido mediante abliteration, una técnica que identifica y proyecta fuera las direcciones del espacio de activaciones asociadas al comportamiento de rechazo, de modo que el modelo deja de negarse a responder peticiones que el modelo base filtraría. La cuantización emplea imatrix (matrices de importancia para calibración de cuantización), lo que suele mejorar la conservación de calidad en cuantizaciones bajas.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, si hubo RLHF, DPO u otras etapas de alineación, ni detalles de innovaciones técnicas como atención lineal o decodificación especulativa. El cuantizador declarado es AtomicChat, y el repositorio está etiquetado como image-text-to-text, lo que implica soporte de entrada multimodal de imagen y texto, aunque no se detalla el encoder visual ni la resolución admitida.

## Capacidades

- Generación de texto y razonamiento general en castellano y otros idiomas (idiomas concretos no disponibles).
- Entrada multimodal image-text-to-text: el pipeline declarado admite prompts con imagen y texto.
- Capacidad de seguir instrucciones sin los filtros de rechazo del modelo base (variante uncensored obtenida por abliteration).
- Ejecución local eficiente gracias a la arquitectura MoE con ~3B parámetros activos.
- Compatible con llama.cpp y el ecosistema GGUF; se mencionan además formatos MLX, Basalt y Strata para distintos motores.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Modo de pensamiento (etiquetas think) y capacidades de audio: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: gracias a la arquitectura MoE con ~3B activos y una cuantización GGUF, el modelo puede ejecutarse en una RTX 4090 o similar con la variante de cuantización adecuada, útil para prototipos que requieren un modelo de 35B de calidad.
- Asistente de chat multimodal con imágenes: al aceptar entrada image-text-to-text, se puede usar para describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas en un entorno local.
- Investigación sobre seguridad y alineación: la variante abliterated permite estudiar el comportamiento de un modelo sin filtros de rechazo, comparándolo con el base para analizar qué capacidades y riesgos cambian tras la abliteration.
- Generación de código en pipelines de desarrollo: puede integrarse en entornos locales con llama.cpp para autocompletado y revisión de código, siempre que la cuantización elegida mantenga la calidad suficiente (no hay benchmarks que lo confirmen).
- Chat creativo sin restricciones temáticas: para escritura de ficción o roleplay en local, la variante uncensored evita rechazos que el modelo base aplicaría.
- Procesamiento de documentos con imágenes: extracción y resumen de información de PDFs escaneados o capturas en un flujo local sin enviar datos a la nube.
- Despliegue en Apple Silicon: existe una variante MLX 4-bit para Macs, lo que permite usar el modelo en equipos con chips de la serie M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 517,5 GB en total porque contiene muchas variantes; no se debe inferir el tamaño de una cuantización concreta a partir del tamaño del repo ni del recuento de parámetros sin verificar. Como referencia orientativa no verificada, un MoE de 35B en GGUF Q4 suele requerir del orden de 20 GB o más de memoria, pero este dato no está confirmado en la información.
- GPU recomendadas: no disponible. La model card menciona una variante Basalt específica para tarjetas NVIDIA RTX 50 y una variante MLX para Apple Silicon.
- ¿Cabe en GPU de consumo?: no confirmado; depende de la cuantización elegida y de la longitud de contexto, dato no disponible.
- Opciones de despliegue: llama.cpp (formato GGUF), Atomic Chat (app de escritorio open source del mismo cuantizador), MLX para Mac, motor Strata, Basalt para RTX 50, y API externa vía aimlapi.com.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| patrick2077/my-Qwen4-35B-A3B-Uncensored-GGUF | 35B totales, ~3B activos (según nombre, no verificado) | No disponible | No disponible | apache-2.0 | Hugging Face (GGUF, safetensors) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, ~3B activos (según nombre, no verificado) | No disponible | No disponible | No disponible | Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (fuente de la cuantización) | 35B totales, ~3B activos (según nombre, no verificado) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de parámetros, contexto, rendimiento ni licencia de los modelos comparables más allá de lo indicado; en la categoría de MoE de ~35B con ~3B activos no se ha identificado una alternativa de la que se puedan confirmar especificaciones en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo, lo que aumenta el riesgo de outputs inapropiados o inseguros; no es adecuado para aplicaciones orientadas al público sin capas de filtrado adicionales.
- Riesgo de alucinación: no disponible; no hay benchmarks ni evaluaciones publicadas para esta variante.
- Idiomas soportados: no disponible; no se puede confirmar la calidad multilingüe.
- Longitud de contexto: no disponible; no se confirmó la ventana efectiva del modelo base ni de la variante cuantizada.
- Licencia apache-2.0: permite uso comercial, pero se desconoce si la licencia del modelo base Qwen4-35B-A3B impone condiciones adicionales; conviene revisar la licencia del modelo base antes de uso comercial.
- El recuento de parámetros no está verificado; los datos de arquitectura proceden del nombre del modelo y de la designación del base.
- El repositorio contiene numerosas variantes (MLX, Basalt, GSQ-RCO, Unlooped, Strata) y una versión safetensors en 18 bits; conviene seleccionar la variante adecuada al hardware y validar la calidad de cada una.
- La variante Unlooped se describe como aquella con "menos respuestas cortadas en el límite", lo que sugiere posibles problemas de corte en variantes estándar.
- No hay datos de benchmarks que permitan estimar la degradación por cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrick2077/my-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (referenciado como base_model; enlace construido a partir del ID)
- Guía de ejecución de Qwen4-35B-A3B Uncensored: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat (app): https://atomic.chat/
- Código de Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- API externa (aimlapi): https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Discord: https://discord.gg/8wGSsvmg4V
- X/Twitter de Atomic Chat: https://x.com/atomic_chat_hq
- Variantes del cuantizador AtomicChat:
  - GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
  - MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
  - Basalt (RTX 50): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
  - GSQ-RCO: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
  - Unlooped: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF
  - Strata: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
