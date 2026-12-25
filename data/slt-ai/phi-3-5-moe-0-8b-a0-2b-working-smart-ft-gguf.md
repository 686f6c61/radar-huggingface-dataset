# SLT-AI/Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF

## Resumen

SLT-AI/Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF es la version cuantizada en formato GGUF de un modelo de lenguaje compacto con arquitectura de mezcla de expertos (MoE) desarrollado por SLT-AI. El modelo cuenta con aproximadamente 802 millones de parametros totales, de los cuales se activan unos 200 millones por token mediante el enrutado top-2 sobre 8 expertos, lo que reduce el coste computacional de inferencia frente a un modelo denso equivalente.

El modelo deriva de SLT-AI/SLT-0.8B-0.2B-MOE-safetensors y esta orientado a generacion de texto en ingles y ruso. Su relevancia radica en que combina una huella de memoria muy reducida con un esquema MoE que permite desplegarlo en hardware de consumo, algo poco habitual en modelos con arquitectura de este tipo.

La ficha se centra en el repositorio GGUF (9.244 descargas en el Hub al momento de la consulta), pero se incluyen los datos de arquitectura que el autor publica para la version en safetensors, que son los unicos disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Phimoe (`PhimoeForCausalLM`), transformer decoder-only |
| Parametros totales | 802.543.616 (~0,8B) |
| Parametros activos | ~0,2B por token (top-2 de 8 expertos) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (variantes de cuantizacion no especificadas en la informacion proporcionada) |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio); safetensors (modelo base en bfloat16) |

Datos arquitectonicos adicionales publicados por el autor para la version en safetensors: 4 capas (`num_hidden_layers`), hidden size de 2048, intermediate size de 3200, 16 cabezas de atencion y 4 cabezas KV (GQA), 8 expertos locales con top-k = 2 y vocabulario de 32.064 tokens.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos basada en `PhimoeForCausalLM`, con atencion de tipo Grouped-Query Attention (16 cabezas de consulta y 4 de clave/valor). Solo dispone de 4 capas con un hidden size de 2048, lo que da lugar a su tamano reducido de ~0,8B de parametros totales. El enrutamiento selecciona 2 de los 8 expertos locales por token, lo que mantiene el coste de inferencia en ~0,2B de parametros activos.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF, DPO o ajuste por instrucciones. El sufijo "Working-Smart-FT" del repositorio sugiere un ajuste fino adicional sobre el modelo base SLT-0.8B-0.2B-MOE-safetensors, aunque el procedimiento concreto no esta documentado en la informacion disponible. Tampoco se han detallado innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles y ruso.
- Razonamiento basico y conversacion multi-turno segun el formato de prompt documentado (`<|user|>` / `<|end|>` / `<|assistant|>`).
- Enrutado MoE con activacion top-2 sobre 8 expertos por token.
- Soporte de inferencia en `bfloat16` via Transformers con `trust_remote_code=True`.
- Distribucion en formato GGUF para motores de inferencia compatibles.
- Soporte de tool calling, function calling, agentes, vision, audio o modo thinking: no documentado en la informacion proporcionada.

No se han documentado capacidades especificas de generacion de codigo, matematicas o multimodalidad en la informacion disponible.

## Casos de uso

- Prototipado rapido de chatbots bilingues (ingles/ruso): con ~0,2B activos por token y presencia en formato GGUF, el modelo se puede ejecutar en portatiles o estaciones modestas para validar prompts y flujos de conversacion antes de migrar a modelos mayores.
- Inferencia en el borde o en local: al caber en memoria de GPU de consumo, es adecuado para aplicaciones de escritorio, asistentes offline o entornos sin acceso a la nube.
- Generacion de texto corto en aplicaciones de bajo presupuesto: tareas de resumen, reformulacion o completado en ingles y ruso con baja latencia gracias al esquema MoE.
- Experimentacion academica con MoE: el reducido tamano de 4 capas y 8 expertos permite estudiar el comportamiento del enrutado top-2 y experimentar con ajuste fino en hardware limitado.
- Prototipos de atencion al cliente en ruso: la licencia Apache 2.0 permite desplegar el modelo en pruebas internas con la ventana de contexto que el autor no especifica.
- Educacion y formacion: demostraciones de inferencia con llama.cpp, Ollama o similares para explicar el funcionamiento de un MoE en un caso real y ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para la version en bfloat16 (~1,6 GB de pesos) en torno a 2-3 GB; para variantes GGUF de 4 u 8 bits, aproximadamente 0,5-1 GB de pesos.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM es suficiente para la cuantizacion mas baja; para bfloat16 se recomienda RTX 3060 o superior.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3050/3060, GTX 1660 Super o incluso en Apple Silicon con RAM unificada.
- Opciones de despliegue: llama.cpp, Ollama, y otros motores compatibles con GGUF; la version safetensors se ejecuta con Transformers (requiere `trust_remote_code=True`). vLLM y TGI no aparecen documentados en la informacion disponible para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLT-0.8B-A0.2B-MOE (GGUF) | ~0,8B totales / ~0,2B activos | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Phi-3.5-MoE-Instruct | 41,9B totales / ~6,6B activos | 128K | Varios benchmarks publicados | MIT | Hugging Face |
| Qwen1.5-MoE-A2.7B | 14,3B totales / ~2,7B activos | 32K | Varios benchmarks publicados | Apache 2.0 | Hugging Face |
| Mixtral 8x7B | 46,7B totales / ~12,9B activos | 32K | Varios benchmarks publicados | Apache 2.0 | Hugging Face |

Nota: los modelos comparativos se citan como referencia de categoria por arquitectura MoE de codigo abierto; los datos de contexto y rendimiento de los mismos no se han verificado en la informacion proporcionada para esta ficha. El modelo SLT-AI no tiene benchmarks publicados que permitan comparaciones cuantitativas.

## Limitaciones y advertencias

- Sin benchmarks publicados: no es posible evaluar su calidad frente a otros modelos sin pruebas propias.
- Idiomas limitados a ingles y ruso; no se documenta soporte para otras lenguas como el castellano.
- La longitud de contexto no esta especificada en la informacion proporcionada, lo que complica el diseno de aplicaciones que dependan de ventanas largas.
- El repo GGUF ocupa 111,3 GB, desproporcionado para un modelo de ~0,8B de parametros, lo que sugiere la inclusion de multiples variantes de cuantizacion o artefactos no documentados; conviene revisar los ficheros antes de descargarlo.
- El requisito `trust_remote_code=True` implica ejecutar codigo del autor, con el consiguiente riesgo de seguridad en produccion.
- No hay informacion sobre datos de entrenamiento, sesgos o procesos de alineacion; los sesgos desconocidos son un riesgo.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de benchmarks y de documentacion sobre el ajuste fino "Working-Smart-FT" desaconseja su uso en produccion sin evaluacion previa.
- Riesgo de alucinacion inherente a un modelo de 0,2B activos; se recomienda validar las salidas en aplicaciones criticas.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/SLT-AI/Phi-3.5-MoE-0.8B-A0.2B-Working-Smart-FT-GGUF
- Modelo base en safetensors: https://huggingface.co/SLT-AI/SLT-0.8B-0.2B-MOE-safetensors
