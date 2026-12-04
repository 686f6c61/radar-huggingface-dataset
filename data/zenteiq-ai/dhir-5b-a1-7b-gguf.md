# zenteiq-ai/Dhir-5B-A1.7B-GGUF

## Resumen

Dhir 5B-A1.7B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por ZenteiQ, una iniciativa india orientada a modelos de IA abiertos. El modelo cuenta con 5.094 millones de parametros totales, de los cuales solo 1.700 millones se activan por token, lo que le permite ofrecer un rendimiento superior al de un modelo denso de 2B con un coste computacional por token comparable. Esta ficha cubre la version cuantizada en formato GGUF, publicada para su uso con llama.cpp.

El modelo esta disenado especificamente para ingles y once idiomas indios (hindi, bengali, tamil, telugu, kannada, malayo, marathi, gujarati, punyabi y oriya), lo que lo convierte en una opcion poco habitual para el despliegue multilingue en el subcontinente indio. Su contexto alcanza los 16.384 tokens y se distribuye bajo licencia Apache 2.0, sin restricciones para uso comercial.

La relevancia de esta version GGUF radica en su eficiencia en el borde: las cuantizaciones de 4 bits ocupan entre 3,0 y 3,4 GB, lo que permite ejecutar el modelo en portatiles, telefonos moviles y chips embebidos. Ademas, incluye una build especifica (`Q4_0-imat-pure`) optimizada para la NPU Hexagon de Qualcomm Snapdragon, lo que amplia su alcance a dispositivos moviles de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 5.094.471.168 (5,1B) |
| Parametros activos | 1,7B por token |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M, Q4_0, Q4_0-imat-pure |
| Idiomas soportados | Ingles, hindi, bengali, tamil, telugu, kannada, malayo, marathi, gujarati, punyabi, oriya |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano de los ficheros | BF16: 10,2 GB; Q8_0: 5,4 GB; Q4_K_M: 3,4 GB; Q4_0: 3,0 GB; Q4_0-imat-pure: 3,0 GB |
| Modelo base | zenteiq-ai/Dhir-5B-A1.7B |

## Arquitectura y entrenamiento

Dhir 5B-A1.7B emplea una arquitectura Mixture of Experts en la que, de los 5.094 millones de parametros totales, solo 1.700 millones se activan por token. Esta relacion de activacion (aproximadamente un tercio del total) reduce el coste computacional por token hasta niveles cercanos a un modelo denso de 2B, manteniendo la capacidad representacional de un modelo de mayor tamano. La model card no detalla el numero de expertos, la estrategia de enrutamiento ni la composicion exacta del dataset de entrenamiento.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card si menciona que el modelo esta orientado a conversacion y soporta un contexto de 16.384 tokens. La build `Q4_0-imat-pure` incorpora una cuantizacion especifica para la NPU Hexagon de Snapdragon, lo que sugiere un trabajo de optimizacion orientado a hardware movil.

## Capacidades

- Generacion de texto conversacional en ingles y diez idiomas indios.
- Razonamiento y respuesta a preguntas en contextos multilingues.
- Soporte de conversacion multi-turno gracias a la ventana de 16.384 tokens.
- Compatibilidad con el servidor OpenAI-compatible de llama.cpp (`llama-server`), lo que permite integracion con clientes que usan la API de OpenAI.
- Ejecucion en CPU, GPU (CUDA, Vulkan), NPU (OpenVINO, Hexagon) y dispositivos de borde.
- Capacidad de ejecucion en dispositivos moviles y chips embebidos gracias a las cuantizaciones de 4 bits.
- Soporte de plantillas Jinja (`--jinja`) para formateo de chat.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente multilingue en India: el modelo puede gestionar conversaciones multi-turno en hindi, bengali, tamil y otros idiomas indios con una ventana de 16.384 tokens, adecuada para historiales de conversacion extensos, y desplegarse en servidores modestos con la cuantizacion Q4_K_M.
- Asistentes conversacionales en el borde: con 3,0-3,4 GB en 4 bits, el modelo cabe en portatiles y telefonos moviles, lo que permite construir asistentes offline que no dependen de la nube y preservan la privacidad del usuario.
- Traduccion y generacion de contenido entre ingles y lenguas indias: el soporte nativo de once idiomas lo hace util para herramientas de localizacion, resumen de documentos y redaccion asistida en mercados regionales de India.
- Despliegue en dispositivos Snapdragon con NPU Hexagon: la build `Q4_0-imat-pure` esta optimizada para la NPU de Qualcomm, lo que habilita inferencia acelerada en smartphones de gama alta y dispositivos IoT.
- Procesamiento de documentos en Intel Core Ultra: mediante el backend OpenVINO, el modelo puede ejecutarse en la NPU Intel AI Boost o en la GPU Arc integrada, adecuado para aplicaciones de escritorio con requisitos de privacidad y bajo consumo.
- Educacion y acceso a la informacion en zonas con conectividad limitada: al ejecutarse en CPU y en hardware de bajo coste, el modelo puede alimentar tutores o asistentes educativos offline en idiomas regionales.
- Prototipado rapido con llama.cpp: el servidor OpenAI-compatible permite integrar el modelo en aplicaciones existentes sin cambiar el codigo cliente, lo que acelera la experimentacion con modelos multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos. Tampoco se proporcionan datos de latencia o throughput medidos, mas alla de la afirmacion cualitativa de que el modelo genera texto mas rapido que Dhir 2B en CPU gracias a su activacion de solo 1,7B parametros por token.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere aproximadamente 10,2 GB; Q8_0 unos 5,4 GB; Q4_K_M unos 3,4 GB; Q4_0 y Q4_0-imat-pure unos 3,0 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las cuantizaciones de 4 bits (por ejemplo, GTX 1650, RTX 3050). Para Q8_0 se recomienda al menos 6-8 GB (RTX 3060, RTX 4060). Para BF16 se necesita una GPU de 12 GB o mas (RTX 3060 12GB, RTX 4070, A100).
- Cabe en GPU de consumo: si, las cuantizaciones Q4_K_M, Q4_0 y Q4_0-imat-pure caben en practicamente cualquier GPU de consumo con 4 GB o mas. Q8_0 cabe en GPUs de gama media con 6-8 GB.
- Opciones de despliegue: llama.cpp (rama `dhir-support` de zenteiq-research/llama.cpp hasta que se integre en upstream), con backends CUDA, Vulkan, OpenVINO y CPU. Servidor OpenAI-compatible mediante `llama-server`. No se documenta soporte para vLLM, TGI, Ollama ni otros frameworks en la informacion disponible.
- Aceleracion en hardware Intel: backend Vulkan para GPU Arc discretas e integradas; backend OpenVINO para CPU, GPU Arc y NPU Intel AI Boost. Para el MoE de 5B se recomienda ajustar el tamano de batch (`-b`/`-ub`) segun las notas de la model card.
- Aceleracion en hardware Qualcomm: build `Q4_0-imat-pure` para la NPU Hexagon de Snapdragon, tambien rapida en CPUs Arm.
- Latencia y throughput estimados: no disponibles. La model card solo indica cualitativamente que el modelo es mas rapido que Dhir 2B en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| Dhir 5B-A1.7B | 5,1B | 1,7B | 16.384 | Ingles + 10 indios | Apache 2.0 | GGUF, safetensors |
| Dhir 2B | 2B (denso) | 2B | no disponible | no disponible | Apache 2.0 | GGUF |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona Dhir 2B como alternativa densa de menor huella para el borde, pero no proporciona datos de rendimiento comparativos. No se dispone de informacion sobre otros modelos MoE comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que no es posible evaluar objetivamente su calidad frente a alternativas.
- La model card no detalla sesgos conocidos, composicion del dataset ni procesos de alineacion, lo que dificulta evaluar riesgos de sesgo en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- El contexto esta limitado a 16.384 tokens; conversaciones o documentos mas largos requeriran truncamiento o estrategias de recuperacion externa.
- El soporte de llama.cpp requiere compilar desde la rama `dhir-support` del repositorio de ZenteiQ hasta que se integre en upstream, lo que anade friccion al despliegue y riesgo de divergencia con la version oficial.
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso, lo que limita su uso en pipelines agenticos.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el usuario debe verificar el cumplimiento de las licencias de las dependencias (llama.cpp, backends).
- El rendimiento en idiomas indios no esta cuantificado; la calidad puede variar entre idiomas y no se garantiza paridad con el ingles.
- La build `Q4_0-imat-pure` esta pensada para la NPU Hexagon y puede no ofrecer ventajas en otros hardware.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B-GGUF
- Modelo base: https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B
- Modelo Dhir 2B GGUF: https://huggingface.co/zenteiq-ai/Dhir-2B-GGUF
- Sitio web de ZenteiQ: https://www.zenteiq.ai
- Ficha en AIKosh: https://aikosh.indiaai.gov.in/home/models/details/dhir_5b_1.html
- Rama de llama.cpp con soporte Dhir: https://github.com/zenteiq-research/llama.cpp
- Repositorio oficial de llama.cpp: https://github.com/ggml-org/llama.cpp
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Guia de compilacion Vulkan: https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md#vulkan
- Guia del backend OpenVINO: https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/OPENVINO.md#build-instructions
