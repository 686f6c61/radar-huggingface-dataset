# Yazeed04/clique-models

## Resumen

Clique models es un repositorio de modelos empaquetados para la aplicación Clique (joinclique.net), una app que ejecuta modelos de lenguaje directamente en el dispositivo. El repositorio no contiene pesos entrenados por el autor, sino redistribuciones en formato GGUF y LiteRT-LM de modelos de terceros: Qwen3 1.7B, Qwen3.5 4B y Gemma 4 E2B it. La app descarga cada archivo desde este repositorio y verifica su SHA-256 antes de cargarlo.

El interés técnico del repositorio es doble. Por un lado, demuestra un patrón de distribución on-device con inferencia local y verificación de integridad. Por otro, documenta las fuentes exactas y las revisiones fijas de cada conversión, lo que facilita la trazabilidad. La única modificación respecto a los originales es el chat template de `clique-lite-1.gguf`, reemplazado por el de Qwen3-0.6B-GGUF porque el anterior no cargaba en llama.rn 0.13.

El repositorio alberga tres variantes funcionales: Clique Lite (texto, 1.7B), Clique Vision (multimodal, Gemma 4 E2B it) y Clique Pro (texto, Qwen3.5 4B), además de los archivos mmproj para la parte visual y una build LiteRT-LM para Android. Todo el contenido se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3, Qwen3.5 y Gemma 4 según la variante) |
| Parametros totales | 1.720.574.976 (dato real de safetensors del repo); Clique Lite ~1.7B, Clique Pro ~4B, Clique Vision E2B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (Lite y Pro), Q4_0 (Vision), Q8_0 (mmproj Vision), F16 (mmproj Pro) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y LiteRT-LM (.litertlm) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios. Cada archivo es una conversión o build de un modelo base publicado por terceros: Qwen3 1.7B y Qwen3.5 4B del equipo Qwen (Alibaba Cloud), convertidos a GGUF por Unsloth; y Gemma 4 E2B it de Google DeepMind, con conversión GGUF de ggml-org y build LiteRT-LM de litert-community. Las arquitecturas subyacentes son transformers decoder-only, con la variante Gemma 4 E2B orientada a eficiencia on-device.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que esos detalles pertenecen a las model cards de los modelos originales y no se recogen en este repositorio. La única intervención técnica documentada es la sustitución del chat template de `clique-lite-1.gguf` por el de Qwen3-0.6B-GGUF, motivada por un fallo de carga en llama.rn 0.13. El resto de archivos se redistribuyen sin cambios respecto a sus revisiones de origen.

## Capacidades

- Generación de texto conversacional en las tres variantes (Lite, Pro y Vision).
- Capacidades multimodales en Clique Vision: procesa imágenes mediante el mmproj Q8_0 (GGUF) o la build LiteRT-LM para Android.
- Inferencia totalmente local en el dispositivo, sin dependencia de servidores remotos.
- Verificación de integridad mediante SHA-256 de cada archivo antes de su uso por la app.
- Soporte de plantilla de chat compatible con llama.rn 0.13 en la variante Lite.
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento o thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales offline en aplicaciones móviles: Clique Lite (1.7B en Q4_K_M) permite mantener diálogos multi-turno en el propio dispositivo sin enviar datos a la nube, adecuado para apps de privacidad estricta.
- Descripción y análisis de imágenes en movilidad: Clique Vision combina Gemma 4 E2B it con un mmproj Q8_0 para tareas de captioning o respuesta a preguntas sobre fotos capturadas por el usuario.
- Despliegue en Android con aceleración específica: la build `.litertlm` de Clique Vision está pensada para el runtime LiteRT-LM de Google, lo que facilita la integración con el ecosistema Android.
- Aplicaciones de productividad con requisitos moderados de razonamiento: Clique Pro (Qwen3.5 4B en Q4_K_M) ofrece mayor capacidad que Lite manteniendo un tamaño manejable para dispositivos con más memoria.
- Distribución de modelos con verificación de integridad: el patrón de hash SHA-256 y revisiones fijas sirve de referencia para equipos que necesiten servir pesos a clientes sin riesgo de manipulación.
- Prototipado rápido de apps on-device: al estar en GGUF, los archivos se pueden cargar con llama.cpp, llama.rn u Ollama para validar flujos antes de integrarlos en la app final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: Clique Lite (1.7B en Q4_K_M) ronda los 1,2-1,5 GB de memoria; Clique Pro (4B en Q4_K_M) aproximadamente 2,5-3 GB; Clique Vision añade el mmproj Q8_0, con un incremento adicional de varios cientos de MB.
- GPU recomendadas: no disponible. El diseño es on-device (móvil), por lo que el objetivo son GPUs integradas de smartphones y tablets más que GPUs de servidor.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM para Lite y 6 GB para Pro; también en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, llama.rn (0.13 o superior para Lite), LiteRT-LM (Android), y potencialmente Ollama para los GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Clique Lite (Qwen3 1.7B Q4_K_M) | ~1.7B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Clique Pro (Qwen3.5 4B Q4_K_M) | ~4B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Clique Vision (Gemma 4 E2B it) | E2B | no disponible | Apache 2.0 | GGUF / LiteRT-LM | Hugging Face |
| Qwen3 1.7B original (unsloth) | 1.7B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Gemma 4 E2B it original (ggml-org) | E2B | no disponible | Apache 2.0 | GGUF | Hugging Face |

La comparativa directa con los originales es la más relevante: los archivos de Clique son esencialmente los mismos pesos, salvo el chat template de Lite. No se dispone de datos de rendimiento para comparar capacidades.

## Limitaciones y advertencias

- El repositorio no aporta benchmarks propios; el rendimiento real depende de los modelos base y de la cuantización aplicada.
- La cuantización Q4_K_M y Q4_0 introduce pérdida de precisión respecto a los pesos originales en precisión completa.
- No se documentan los idiomas soportados en este repositorio; conviene consultar las model cards de Qwen3, Qwen3.5 y Gemma 4.
- El chat template modificado en Clique Lite puede diferir del comportamiento esperado por otras herramientas que no sean llama.rn.
- Uso comercial permitido por la licencia Apache 2.0, pero sujeto a las condiciones de los modelos originales y a la atribución correspondiente.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en la variante de 1.7B.
- La build LiteRT-LM está orientada a Android; en otras plataformas debe usarse el GGUF equivalente.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es prácticamente nula.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yazeed04/clique-models
- Aplicación Clique: https://joinclique.net
- Qwen3 1.7B GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3-1.7B-GGUF
- Qwen3 0.6B GGUF (Unsloth, origen del chat template): https://huggingface.co/unsloth/Qwen3-0.6B-GGUF
- Qwen3.5 4B GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Gemma 4 E2B it GGUF (ggml-org): https://huggingface.co/ggml-org/gemma-4-E2B-it-GGUF
- Gemma 4 E2B it LiteRT-LM (litert-community): https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
