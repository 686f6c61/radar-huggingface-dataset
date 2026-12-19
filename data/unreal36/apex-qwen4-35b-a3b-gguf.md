# unreal36/Apex-Qwen4-35B-A3B-GGUF

## Resumen

Apex-Qwen4-35B-A3B-GGUF es la distribucion en formato GGUF del modelo Apex-Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) de tipo vision-language y orientado a razonamiento, publicado por el usuario unreal36 (Karl) bajo licencia Apache 2.0. El repositorio incluye cuantizaciones listas para usar en llama.cpp, Ollama y LM Studio, junto con el proyector de vision nativo `mmproj` en BF16 y los pesos de prediccion multi-token (`mtp`) para decodificacion especulativa.

El modelo base declara 56.376.690.560 parametros totales en los metadatos del Hub, con un nombre comercial de 35B-A3B que sugiere 35.000 millones de parametros totales y unos 3.000 millones activos por token, aunque la cifra activa no esta confirmada en la informacion disponible. La ventana de contexto declarada en el ejemplo de arranque de llama-server es de 131.072 tokens (128K). Su relevancia actual radica en ofrecer un MoE multimodal con capacidad de razonamiento y vision en un rango de VRAM manejable (24-64 GB segun cuantizacion), con soporte nativo en el ecosistema local de inferencia.

El repositorio tiene un tamano de 152,0 GB, 1.199 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 16 de diciembre de 2026. El idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), vision-language, con pesos MTP para prediccion multi-token |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nombre comercial 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | 131.072 tokens (128K, segun ejemplo de llama-server) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); BF16 para mmproj y mtp |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con capacidad vision-language nativa (referida en la model card como Qwen4VL) y un modulo de prediccion multi-token (`mtp`) que permite decodificacion especulativa. El repositorio distribuye por separado el proyector de vision `mmproj` en BF16 (861 MB) y los pesos `mtp` en BF16 (3,6 GB), lo que confirma que la vision y la decodificacion especulativa son componentes activables de forma independiente en llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. La model card tampoco detalla innovaciones de atencion (linear attention, sliding window, etc.) ni el esquema de enrutamiento del MoE. El modelo base se distribuye en BF16, FP8 (vLLM/SGLang) y MLX (4-bit y 8-bit) en repositorios separados, y existe una variante "Abliterated" gemela.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento de multiples pasos (etiqueta `reasoning` en los tags del Hub).
- Vision-language: comprension de imagenes y GUI grounding mediante el proyector `mmproj` en BF16.
- Decodificacion especulativa mediante pesos MTP (`mtp-Apex-Qwen4-35B-A3B-BF16.gguf`).
- Contexto largo de hasta 131.072 tokens.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede mantener conversaciones multi-turno con hasta 128K tokens de contexto, adecuado para usuarios que despliegan en llama.cpp u Ollama sin depender de la nube.
- Analisis de documentos largos: con 131.072 tokens de ventana, es viable procesar informes, contratos o bases de codigo extensas en una sola pasada, siempre que el hardware soporte la cuantizacion elegida.
- Comprension de imagenes y GUI grounding: el proyector `mmproj` en BF16 habilita tareas de descripcion de imagenes, extraccion de informacion de capturas de pantalla y localizacion de elementos de interfaz, util para automatizacion de pruebas de UI.
- Razonamiento asistido en local: el tag `reasoning` indica soporte de cadenas de razonamiento, aplicable a resolucion de problemas tecnicos y analisis estructurado en entornos con requisitos de privacidad.
- Despliegue en estaciones de trabajo con GPU consumer de gama alta: la cuantizacion Q4_K_M (34 GB) cabe en una GPU de 24 GB combinada con 32 GB de RAM del sistema, permitiendo inferencia local en equipos tipo RTX 4090.
- Generacion aumentada por recuperacion (RAG) en ingles: el contexto de 128K permite inyectar multiples fragmentos recuperados y mantener coherencia en respuestas largas.
- Aceleracion de inferencia con decodificacion especulativa: los pesos `mtp` permiten reducir la latencia en llama.cpp, relevante para aplicaciones interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el repositorio base incluye "Full Benchmarks", pero no se han proporcionado los numeros concretos. El unico dato de rendimiento citado es la cifra de hasta 776,9 tok/s con los packs `.basalt` MXFP8/NVFP4 en GPUs Blackwell (RTX 5090/5080), que corresponde al repositorio base y no a las cuantizaciones GGUF de esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia (segun la model card):
  - Q4_K_M (34 GB): GPU de 24 GB + 32 GB de RAM del sistema, o 48 GB de memoria unificada.
  - Q6_K (48 GB): GPU de 32 GB + 64 GB de RAM, o 64 GB de memoria unificada. La model card lo senala como el mejor equilibrio calidad/tamano.
  - Q8_0 (56 GB): 64 GB o mas de VRAM o memoria unificada; referencia cercana a BF16.
- Componentes adicionales: `mmproj` BF16 (861 MB) obligatorio para vision; `mtp` BF16 (3,6 GB) opcional para decodificacion especulativa.
- GPUs recomendadas: la model card no especifica modelos concretos para GGUF; menciona RTX 5090/5080 Blackwell para los packs `.basalt` del repositorio base. Para GGUF, el requisito es por capacidad de VRAM/RAM (24-64 GB).
- Cabe en GPU consumer: si, en GPUs de 24 GB (por ejemplo RTX 4090) con Q4_K_M y apoyo de RAM del sistema; en 32 GB (RTX 5090) con Q6_K y 64 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj`, `--jinja`, `-ngl 99`), Ollama (`ollama run hf.co/unreal36/Apex-Qwen4-35B-A3B-GGUF:Q6_K`), LM Studio (deteccion automatica de vision via `mmproj`). El repositorio base ofrece FP8 para vLLM/SGLang y MLX para Apple Silicon.
- Latencia y throughput: no disponible para las cuantizaciones GGUF. La cifra de 776,9 tok/s corresponde a los packs `.basalt` en Blackwell y no es extrapolable a GGUF.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de referencia estructural, el propio ecosistema del autor ofrece variantes del mismo modelo base:

| Variante | Formato | Uso previsto | Licencia |
|---|---|---|---|
| Apex-Qwen4-35B-A3B (base) | BF16, `.basalt` MXFP8/NVFP4 | Referencia y GPUs Blackwell | Apache 2.0 |
| Apex-Qwen4-35B-A3B-FP8 | FP8 | vLLM / SGLang | Apache 2.0 |
| Apex-Qwen4-35B-A3B-MLX | MLX 4-bit y 8-bit | Apple Silicon | Apache 2.0 |
| Apex-Qwen4-35B-A3B-GGUF | GGUF Q4_K_M / Q6_K / Q8_0 | llama.cpp, Ollama, LM Studio | Apache 2.0 |
| Apex-Qwen4-35B-A3B-Abliterated | Variante sin censura | Uso experimental | Apache 2.0 |

## Limitaciones y advertencias

- Idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks publicados, no es posible evaluar la fiabilidad factual.
- Contexto: la ventana de 131.072 tokens es la configurada en el ejemplo de llama-server; el comportamiento real en contextos muy largos no esta verificado con datos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes `mmproj` y `mtp`.
- Ausencia de benchmarks: no hay resultados publicados para las cuantizaciones GGUF, por lo que la calidad tras cuantizar (especialmente Q4_K_M) no esta medida.
- Vision: requiere cargar el `mmproj` BF16 adicional (861 MB); sin el, el modelo funciona solo como texto.
- Repositorio con 0 likes y creado en diciembre de 2026: la madurez y el soporte de la comunidad son limitados en el momento de la consulta.
- El nombre comercial "35B-A3B" no coincide con los 56,4B parametros totales de los metadatos del Hub; conviene verificar la arquitectura real antes de planificar recursos.
- La cifra de 776,9 tok/s citada en la model card corresponde a los packs `.basalt` en Blackwell, no a estas cuantizaciones GGUF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-GGUF
- Modelo base (BF16, `.basalt`, benchmarks): https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B
- Variante FP8 (vLLM / SGLang): https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-FP8
- Variante MLX (Apple Silicon): https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-MLX
- Variante Abliterated: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-Abliterated
