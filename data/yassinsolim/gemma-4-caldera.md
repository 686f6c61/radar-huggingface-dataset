# yassinsolim/Gemma-4-Caldera

## Resumen

Gemma-4-Caldera es un repositorio de paquetes de modelos cuantizados en formato `.basalt` para Caldera, el port a AMD ROCm/HIP de Basalt. El autor, yassinsolim, empaqueta dos variantes de la familia Gemma 4 de Google: una densa de 12B (`Gemma-4-12B-it-F8.basalt`) y una MoE de 26B con 4B activos (`Gemma-4-26B-A4B-it-NVFP4-F8.basalt`), ambas derivadas de los modelos base `google/gemma-4-12B-it` y `google/gemma-4-26B-A4B-it`.

El objetivo es ofrecer inferencia local en GPUs AMD RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 bajo ROCm 7.x+, con cada archivo `.basalt` autocontenido (pesos, tokenizador, plantilla de chat y, en la variante MoE, el tower de visión) y un servidor local con API compatible con OpenAI y Anthropic. Es relevante porque cubre un hueco poco atendido: despliegue de modelos de última generación con cuantización FP8/NVFP4 sobre hardware AMD de consumo y profesional, sin depender de CUDA.

El repositorio ocupa 32,8 GB y no registra descargas ni likes en el momento de la consulta. La licencia declarada es Apache-2.0, heredada de los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer; variante densa (12B) y variante MoE (26B-A4B, 128 expertos, top 8) |
| Parametros totales | 12B (pack denso) / 26B (pack MoE) |
| Parametros activos | 4B en la variante MoE 26B-A4B |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de configuracion usa `max-context: 8192`) |
| Tipos de cuantizacion | FP8 (pack denso 12B); NVFP4 en expertos + FP8 en atencion/MLP (pack MoE 26B-A4B); KV cache en FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (archivo autocontenido con pesos, tokenizador, plantilla de chat y, en MoE, vision tower) |

## Arquitectura y entrenamiento

Los modelos subyacentes son Gemma 4 de Google en dos configuraciones: una densa de 12B parametros y una MoE de 26B totales con 4B activos, 128 expertos y enrutamiento top-8. El pack MoE incluye el tower de vision dentro del archivo `.basalt`, lo que indica capacidades multimodales en esa variante. El pack denso se distribuye en FP8; el MoE combina NVFP4 para los expertos con FP8 para atencion y MLP, una mezcla orientada a reducir huella de VRAM manteniendo precision en las capas mas sensibles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion, ya que la model card del repositorio se centra exclusivamente en el empaquetado y despliegue. Tampoco se detallan innovaciones tecnicas especificas de la arquitectura Gemma 4 mas alla de la configuracion MoE y las capacidades multimodales inferidas del tower de vision.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat incluida en el pack.
- Razonamiento y matematicas: capacidades heredadas de los modelos base Gemma 4 (no cuantificadas en la informacion disponible).
- Generacion de codigo: heredada del modelo base, sin datos especificos en el repositorio.
- Vision: el pack MoE 26B-A4B incluye el tower de vision; el pack denso 12B no lo menciona.
- Servidor local con API compatible con OpenAI (`/v1/chat/completions`) y Anthropic, lo que facilita integracion con clientes y frameworks existentes.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo AMD: el pack denso FP8 de 12B requiere 16 GB+ de VRAM y funciona en GPUs RDNA 2/3/3.5/4, lo que permite desplegar un modelo de chat de ultima generacion en tarjetas como RX 7900 XTX o Radeon PRO sin depender de CUDA.
- Asistentes conversacionales self-hosted: el servidor integrado expone una API compatible con OpenAI, de modo que aplicaciones existentes pueden apuntar a `http://127.0.0.1:8080/v1/chat/completions` sin cambios de codigo.
- Procesamiento multimodal en GPU AMD: el pack MoE 26B-A4B incluye el tower de vision y puede ejecutarse con 20-24 GB de VRAM, o con 16 GB si se activa el offload de expertos a RAM, habilitando tareas de imagen+texto en hardware RDNA de gama alta.
- Prototipado e investigacion en ROCm: el repositorio y el binario `basalt-bench` permiten medir throughput y latencia en GPUs AMD, util para evaluar el rendimiento de cuantizaciones NVFP4/FP8 en arquitecturas RDNA.
- Despliegue en entornos con requisitos de soberania de datos: al ejecutarse completamente en local con un unico archivo autocontenido, encaja en escenarios donde no se permite enviar datos a APIs externas.
- Evaluacion comparativa de cuantizaciones: disponer de dos packs (denso FP8 y MoE NVFP4+FP8) permite comparar calidad y velocidad entre configuraciones sobre el mismo runtime Caldera.
- Integracion en pipelines de CI/CD o herramientas internas: la API local compatible con OpenAI y Anthropic simplifica conectar el modelo a frameworks de agentes o scripts de automatizacion ya existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB+ para el pack denso `Gemma-4-12B-it-F8.basalt` (14,4 GB en disco); 20-24 GB para el pack MoE `Gemma-4-26B-A4B-it-NVFP4-F8.basalt` (18,4 GB en disco), o 16 GB con offload de expertos a RAM.
- GPUs soportadas: AMD RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 bajo ROCm 7.x o superior. No se menciona soporte para GPUs NVIDIA ni Apple Silicon.
- Cabe en GPU de consumo: si, en tarjetas AMD RDNA de gama alta con 16 GB o mas de VRAM (por ejemplo, RX 7900 XTX para el pack denso; el MoE requiere 20-24 GB o el modo offload).
- Opciones de despliegue: Caldera (`basalt serve` con configuracion JSON) y `basalt-bench` para benchmarking. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el repositorio incluye `basalt-bench` para medirlos.
- Compilacion: CMake con Ninja, `-DCMAKE_BUILD_TYPE=Release -DBASALT_MODELS=all`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Gemma-4-Caldera (12B F8) | 12B denso | No disponible | Apache-2.0 | `.basalt` / Caldera (ROCm) | Cuantizado FP8, orientado a AMD RDNA |
| Gemma-4-Caldera (26B-A4B) | 26B totales, 4B activos | No disponible | Apache-2.0 | `.basalt` / Caldera (ROCm) | MoE NVFP4+FP8, incluye vision tower |
| jesdga/Gemma-4-Basalt | Mismos modelos base | No disponible | Apache-2.0 | `.basalt` / Basalt | Version original del formato, orientada a CUDA |
| google/gemma-4-12B-it | 12B denso | No disponible | Apache-2.0 | Pesos originales | Modelo base sin cuantizar de Google |
| google/gemma-4-26B-A4B-it | 26B totales, 4B activos | No disponible | Apache-2.0 | Pesos originales | Modelo base MoE de Google |

La comparativa se limita a los modelos citados en la informacion disponible; no hay datos de rendimiento que permitan comparar calidad entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Gemma 4, hereda los sesgos de los modelos base, no documentados aqui.
- Riesgo de alucinacion: no cuantificado en el repositorio; aplica el riesgo habitual de los LLM y puede verse afectado por la cuantizacion FP8/NVFP4.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica; el ejemplo de configuracion usa 8192 tokens, pero no confirma el maximo real. Los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base de Google y del formato Basalt original.
- Dependencia de hardware: solo funciona en GPUs AMD RDNA 2/3/3.5/4 con ROCm 7.x+; no hay soporte documentado para NVIDIA, CPU ni Apple Silicon.
- Runtime poco extendido: Caldera y el formato `.basalt` son proyectos de autor individual, con ecosistema limitado en comparacion con GGUF, vLLM o llama.cpp.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de validacion por terceros.
- El pack MoE con 16 GB de VRAM requiere offload de expertos a RAM, lo que previsiblemente reduce el throughput; no se aportan cifras.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no asumirlas en produccion sin verificacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yassinsolim/Gemma-4-Caldera
- Caldera (port ROCm/HIP): https://github.com/yassinsolim/caldera
- Basalt (formato original): https://github.com/jesdga95/basalt
- jesdga/Gemma-4-Basalt: https://huggingface.co/jesdga/Gemma-4-Basalt
- Modelo base denso: https://huggingface.co/google/gemma-4-12B-it
- Modelo base MoE: https://huggingface.co/google/gemma-4-26B-A4B-it
