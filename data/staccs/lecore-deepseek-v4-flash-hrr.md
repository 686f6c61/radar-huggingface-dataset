# staccs/lecore-deepseek-v4-flash-hrr

## Resumen
lecore-deepseek-v4-flash-hrr es un overlay de embeddings publicado por el usuario staccs sobre el modelo base deepseek-ai/DeepSeek-V4-Flash-0731. No se trata de un modelo entrenado desde cero ni de un ajuste fino convencional: el repositorio contiene un fichero safetensors en fp8 de 0,99 GiB con 64 filas adicionales del tensor `embed.weight` (índices 128000–128063) que el modelo base no utiliza. Ese overlay actúa como una pequeña "agenda" en pesos, no como un almacén de conocimiento.

El proyecto se enmarca en una infraestructura denominada leCore, con un gateway compatible con la API de OpenAI y un sidecar HRR (holographic reduced representations) que vive en la API en vivo, no en este repositorio. La propuesta del autor es separar la memoria del corpus del modelo: el corpus se "vincula" una vez mediante `POST /v1/hrr/bind` y cada consulta posterior solo factura los tokens de la porción recuperada, no del volcado completo. La recuperación en tiempo de servicio es, según la propia model card corregida el 2026-08-15, Okapi BM25 léxico sobre fragmentos de unos 600 caracteres, con el codificador VSA/HRR como brazo de reserva.

Es relevante ahora por dos motivos contrapuestos. Por un lado, documenta un patrón de diseño poco habitual (memoria externa vinculada, ventana de contexto efectiva de 128 millones de tokens a nivel de cliente frente a 131.072 tokens de atención real en vLLM). Por otro, el propio autor reconoce que no hay pesos safetensors ni GGUF funcionales en el repositorio, que el modo de circuitos está pendiente de "bake" y que ningún checkpoint ha generado un token todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base DeepSeek-V4-Flash-0731 (atención sin modificar); overlay de embeddings con sidecar HRR/BM25 en la API |
| Parametros totales | no disponible (el repositorio solo contiene 0,99 GiB en fp8 de filas de embedding) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens de atención real (vLLM `max_model_len`); 128.000.000 tokens declarados a nivel de cliente vía spill y bind |
| Tipos de cuantizacion | fp8 (safetensors); "HRR gates" según la model card; no hay GGUF |
| Idiomas soportados | inglés (`language: en` en la model card); no disponible para el resto |
| Licencia | MIT |
| Formato de pesos | safetensors (fp8, 1 fichero de 0,99 GiB) más `model-qwencoin-circuits.safetensors` sin manifiesto asociado |

## Arquitectura y entrenamiento
El modelo base es un transformer DeepSeek-V4-Flash cuya atención no ha sido modificada. Sobre él, este repositorio aplica un overlay de 64 filas de embedding no utilizadas por el vocabulario original, presumiblemente para direccionar contextos vinculados. La memoria de largo alcance no reside en los pesos: el gateway leCore implementa un sidecar que combina Okapi BM25 léxico sobre fragmentos de aproximadamente 600 caracteres, con un codificador VSA/HRR de reserva (IDF por hoja, k ≤ 0,1·D con DIM 1024, operaciones bind(NAME)/bind(CODE) y fallo cerrado ante consulta vacía). Una segunda etapa densa con bge cuantizado existe pero está desactivada por defecto (`SEMANTIC_STAGE=off`).

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO, porque el autor no entrena el modelo base. La innovación declarada es el "spill + lexical rank + inject": el gateway acepta cuerpos HTTP de hasta unos 9,8 millones de tokens (límite de ~32 MiB en el edge de RunPod), los derrama a un almacén y responde inyectando solo el fragmento recuperado en la ventana de atención real del transformer. El autor reconoce que la prueba de 1.000 millones de palabras no se completó (falló alrededor de los 12 millones) y que no debe citarse.

## Capacidades
- Generación de texto conversacional multi-turno a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Memoria persistente de corpus vinculados mediante `POST /v1/hrr/bind`, con identificador `context_id` reutilizable en cabecera `X-HRR-Context`.
- Recuperación léxica BM25 sobre corpus de gran tamaño (caso documentado: Wikipedia con 99 millones de palabras y 33 elementos, con `usage.gpu_tokens=938` y latencia de 9,6 s).
- Derrame automático de cuerpos de mensajes grandes sin necesidad de que el cliente envíe cabeceras especiales.
- Compatibilidad con clientes tipo Cursor u otros SDK de OpenAI simplemente cambiando la URL base.
- Razonamiento, código y matemáticas: heredados del modelo base, no disponibles en detalle en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales, de audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso
- Asistente sobre documentación corporativa extensa: se vincula una vez el corpus interno mediante `POST /v1/hrr/bind` y las consultas posteriores recuperan solo el fragmento relevante, reduciendo el coste por pregunta frente a reinyectar el corpus completo en cada llamada.
- Análisis de literatura científica o legal: el patrón de spill permite enviar cuerpos de varios millones de tokens sin trocear manualmente, y el ranking BM25 devuelve los pasajes pertinentes para que el transformer los procese dentro de sus 131.072 tokens de atención.
- Sustitución transparente en herramientas de desarrollo: al ser compatible con la API de OpenAI, un IDE como Cursor puede apuntar a `https://lecore-front.fly.dev/v1` con el identificador `deepseek-v4-flash` y mantener conversaciones con memoria de sesión si el modo "sticky" está activo.
- Experimentación con memorias externas: investigadores pueden comparar el comportamiento de un transformer sin modificaciones frente a un sidecar léxico, midiendo el coste en `usage.gpu_tokens` y la tasa de acierto en hechos plantados.
- Prototipos de atención al cliente con base de conocimiento: el gateway puede almacenar manuales de producto y responder consultas recuperando el pasaje exacto, aunque la latencia de arranque en frío (carga de ~156 GB) lo hace poco adecuado para producción interactiva sin instancias calientes.
- Pruebas de recuperación a escala media: el límite práctico documentado ronda los 12 millones de palabras por vinculación, suficiente para enciclopedias departamentales o archivos de tickets históricos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card aporta métricas operativas, no de calidad:

| Metrica | Resultado |
|---|---|
| Wikipedia BIND + ASK (99M palabras, 33 elementos) | Hecho plantado devuelto correctamente; `usage.gpu_tokens=938`; 9,6 s |
| Prueba de memoria "sticky" (nonce entre turnos) | 0/5 en el modelo base frente a 5/5 con el overlay y sticky activo, según el autor |
| BIND de 1.000 millones de palabras | No completado; fallo en torno a 12M de palabras |
| Arranque en frío | Carga de ~156 GB en 2×H200 o 2×RTX PRO 6000 Blackwell; minutos de espera |

## Requisitos de hardware
- VRAM estimada para el overlay: 0,99 GiB de pesos fp8 más 0,67 GiB de KV en fp16 a 8.192 tokens, total 1,66 GiB según la tabla del autor (sin contar el estado de atención lineal).
- GPU del servicio en vivo: 2×H200 o 2×RTX PRO 6000 Blackwell, con trabajador GPU en scale-to-zero y volumen fijado a la región CA-MTL-3.
- Cabe en GPU de consumo: sí para el overlay aislado (24 GB y 36 GB marcados como compatibles en la tabla del autor); el modelo base completo no está cuantizado a formatos de consumo en este repositorio.
- Opciones de despliegue: vLLM con `max_model_len=131072` para el transformer; el gateway leCore para spill y bind; llama.cpp, Ollama y TGI no están soportados según la información disponible.
- TensorFold (ROCm, MLX, MPS): anunciado como futuro, con los cargadores en pull requests abiertos (#4, #5, #6) y sin ningún token generado todavía desde ningún checkpoint.
- Latencia y throughput: `GET /v1/models` es instantáneo (puerta CPU); la primera petición tras inactividad puede tardar minutos por la carga de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria externa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lecore-deepseek-v4-flash-hrr | no disponible (overlay de 0,99 GiB) | 131.072 reales / 128M declarados | Sidecar HRR + BM25 en API | MIT | Pesos del overlay en HF; servicio en vivo con clave |
| deepseek-ai/DeepSeek-V4-Flash-0731 | no disponible en la información | 131.072 (según vLLM del servicio) | No | no disponible | Modelo base en Hugging Face |
| Alternativas de memoria aumentada (p. ej. RAG con BM25 sobre Llama o Qwen) | Variable | Variable | Recuperación léxica externa | Variable | Ecosistema estándar |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada.

## Limitaciones y advertencias
- El repositorio no contiene pesos safetensors ni GGUF funcionales para el modelo completo; solo el overlay de embeddings y un fichero de circuitos sin manifiesto.
- El propio autor indica que ningún checkpoint ha generado un token y que el modo de circuitos está pendiente de "bake".
- La recuperación es BM25 léxico, no semántica: fallará ante paráfrasis, sinónimos o consultas conceptuales que no compartan términos con el pasaje.
- El límite práctico de vinculación ronda los 12 millones de palabras; la cifra de 1.000 millones no debe citarse.
- El arranque en frío del servicio (~156 GB) puede tardar minutos o fallar si no hay GPU disponibles en la región; el autor lo describe como un problema de colocación, no de autenticación.
- Riesgo de alucinación: el modelo base puede inventar contenido cuando la recuperación no devuelve pasajes relevantes; el modo sticky reduce olvidos, no fabricaciones.
- Idiomas: la model card declara únicamente inglés; el comportamiento en castellano no está documentado.
- Licencia MIT para el overlay, pero el modelo base DeepSeek-V4-Flash-0731 puede tener condiciones propias que no se detallan aquí.
- El proyecto emplea terminología promocional ("QwenCoin", "degen", "crystal") y afirmaciones corregidas en la propia model card, lo que exige verificar cualquier dato antes de usarlo en producción.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/staccs/lecore-deepseek-v4-flash-hrr
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull requests de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- API en vivo: https://lecore-front.fly.dev/v1
- Prueba de usuario: https://huggingface.co/staccs/lecore-deepseek-v4-flash-hrr/blob/main/hf-user-test.md
