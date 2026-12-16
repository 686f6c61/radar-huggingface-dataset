# unreal36/Apex-Qwen4-35B-A3B-GGUF

## Resumen

Apex-Qwen4-35B-A3B-GGUF es el repositorio de cuantizaciones GGUF oficiales del modelo Apex-Qwen4-35B-A3B, publicado por el desarrollador independiente Karl (usuario `unreal36`). Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con capacidades de vision-language y razonamiento, derivado de la familia Qwen4, empaquetado para su uso en llama.cpp, Ollama y LM Studio. El repositorio incluye el proyector de vision nativo (`mmproj`) y los pesos de prediccion multi-token (`mtp`) para decodificacion especulativa.

El modelo esta pensado para usuarios que necesitan ejecutar un MoE de gran tamano en hardware de consumo o estaciones de trabajo con memoria unificada, ofreciendo tres niveles de cuantizacion (Q4_K_M, Q6_K y Q8_0) con requisitos de memoria que van de 24 GB de VRAM mas 32 GB de RAM hasta 64 GB o mas de VRAM. La relevancia actual radica en que combina vision, razonamiento y prediccion multi-token en un unico paquete GGUF verificable mediante sumas SHA-256, algo poco habitual en repositorios de cuantizacion de terceros.

Los metadatos del Hub indican 56.376.690.560 parametros totales, aunque el nombre del modelo sugiere 35B; esta discrepancia no se aclara en la informacion disponible. El repositorio ocupa 152 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con soporte vision-language y multi-token prediction (MTP) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); el nombre del modelo indica 35B, discrepancia no aclarada |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | 131.072 tokens (valor usado en el ejemplo de llama-server con `-c 131072`) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); BF16 para `mmproj` y `mtp`; MXFP8/NVFP4 en el repo base (formato `.basalt`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); BF16 en el repo base; FP8 en repo separado; MLX 4-bit y 8-bit en repo separado |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna mas alla de las etiquetas `moe`, `vision-language` y `reasoning`, y de la inclusion de pesos `mtp` (multi-token prediction) para decodificacion especulativa. El modelo base es `unreal36/Apex-Qwen4-35B-A3B`, y el repositorio GGUF es una conversion de cuantizacion del mismo, no un entrenamiento nuevo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable es la inclusion de un proyector de vision nativo (`mmproj-Apex-Qwen4-35B-A3B-BF16.gguf`, 861 MB) que habilita capacidades de vision y GUI grounding, junto con pesos MTP (`mtp-Apex-Qwen4-35B-A3B-BF16.gguf`, 3,6 GB) para decodificacion especulativa. El autor menciona ademas un drafter DFlash 2 re-alineado en el repositorio base que alcanza hasta 776,9 tok/s en GPUs Blackwell, aunque estos datos corresponden a los formatos `.basalt` del repo base y no a los GGUF de este repositorio.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento (etiqueta `reasoning` en la model card; no se detalla si usa etiquetas think).
- Vision-language: analisis de imagenes y GUI grounding mediante el proyector `mmproj`.
- Decodificacion especulativa mediante pesos MTP (multi-token prediction).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se menciona soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Soporte multilingue limitado al ingles segun la model card.

## Casos de uso

- Inferencia local en estaciones de trabajo: con la cuantizacion Q6_K (48 GB) y 32 GB de GPU mas 64 GB de RAM, el modelo puede ejecutarse en llama.cpp con contexto de 131.072 tokens, adecuado para analisis de documentos largos en local sin depender de la nube.
- Analisis de imagenes y GUI grounding: el proyector `mmproj` permite procesar capturas de pantalla y automatizar tareas de interfaz, por ejemplo en pipelines de testing de aplicaciones de escritorio.
- Asistentes conversacionales en ingles: el modelo esta etiquetado como `conversational` y puede gestionar dialogos multi-turno con contexto largo, util para atencion al cliente en entornos angloparlantes.
- Generacion de codigo asistida con razonamiento: la combinacion de MoE con 3B activos y contexto de 128K permite autocompletado y explicacion de codigo con latencia reducida en GPUs de 24 GB (Q4_K_M).
- Despliegue en Apple Silicon: mediante el repo MLX companion (4-bit y 8-bit) o GGUF con memoria unificada de 48-64 GB, para desarrolladores en Mac.
- Prototipado con Ollama y LM Studio: el autor proporciona comandos directos (`ollama run hf.co/unreal36/Apex-Qwen4-35B-A3B-GGUF:Q6_K`) que permiten evaluar el modelo en minutos sin configuracion manual.
- Aceleracion de inferencia con decodificacion especulativa: los pesos MTP incluidos permiten reducir la latencia en generacion autoregresiva cuando se integran en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este repositorio GGUF. El autor remite al repositorio base (`unreal36/Apex-Qwen4-35B-A3B`) para benchmarks completos, pero no se incluyen en la informacion proporcionada. El unico dato de rendimiento mencionado es "hasta 776,9 tok/s" con el drafter DFlash 2 en GPUs Blackwell, correspondiente a los formatos `.basalt` del repo base y no verificable para los GGUF de este repositorio.

## Requisitos de hardware

- VRAM/RAM por cuantizacion (segun la model card):
  - Q4_K_M (34 GB): 24 GB de GPU mas 32 GB de RAM, o 48 GB de memoria unificada.
  - Q6_K (48 GB): 32 GB de GPU mas 64 GB de RAM, o 64 GB de memoria unificada. El autor lo senala como el mejor equilibrio calidad/tamano.
  - Q8_0 (56 GB): 64 GB o mas de VRAM o memoria unificada, referencia cercana a BF16.
- Componentes adicionales: `mmproj` BF16 (861 MB) para vision; `mtp` BF16 (3,6 GB) para decodificacion especulativa.
- GPUs recomendadas: no se especifican modelos concretos para GGUF; el autor menciona RTX 5090 y RTX 5080 (Blackwell) para los formatos `.basalt` del repo base.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M y offload parcial a RAM del sistema; en GPUs de 32 GB o mas con Q6_K.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio; el repo base y el repo FP8 soportan vLLM y SGLang; el repo MLX soporta Apple Silicon.
- Latencia y throughput: no disponibles para este repositorio GGUF; el dato de 776,9 tok/s corresponde a formatos `.basalt` en Blackwell y no es extrapolable.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: no hay benchmarks publicados en la informacion proporcionada ni se identifican modelos comparables concretos con parametros y contexto verificables. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al estar entrenado principalmente en ingles, es previsible un sesgo hacia contenido angloparlante.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks de fidelidad ni evaluaciones de hallucination.
- Limitaciones de idioma: solo ingles (`en`); no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; sin embargo, el modelo base es de terceros y conviene verificar la licencia y los terminos del modelo Qwen4 subyacente.
- Discrepancia de parametros: los metadatos del Hub indican 56.376.690.560 parametros totales frente a los 35B sugeridos por el nombre; el numero real de parametros activos (3B) no esta confirmado en la model card.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- El rendimiento de 776,9 tok/s citado corresponde a formatos `.basalt` en GPUs Blackwell del repo base, no a los GGUF de este repositorio.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que dependan de function calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-GGUF
- Modelo base (BF16, `.basalt`, benchmarks): https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B
- Variante FP8 (vLLM / SGLang): https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-FP8
- Variante MLX (Apple Silicon): https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-MLX
- Variante abliterated: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-Abliterated
