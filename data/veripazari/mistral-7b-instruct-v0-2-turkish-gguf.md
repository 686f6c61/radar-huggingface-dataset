# veripazari/Mistral-7B-Instruct-v0.2-turkish-GGUF

## Resumen

El repositorio `veripazari/Mistral-7B-Instruct-v0.2-turkish-GGUF` contiene una redistribucion en formato GGUF del modelo `malhajar/Mistral-7B-Instruct-v0.2-turkish`, que a su vez es un ajuste fino del `mistralai/Mistral-7B-Instruct-v0.2` orientado al turco. No se trata de un modelo entrenado desde cero, sino de una conversion a cuantizacion de un modelo ya existente, publicada por la plataforma VeriPazari (creador original del ajuste: sayhan/malhajar) para facilitar su ejecucion en hardware de consumo mediante llama.cpp y derivados.

El modelo resuelve el problema de disponer de un asistente conversacional en turco con instrucciones y contexto largo, manteniendo la arquitectura Mistral de 7.241.732.096 parametros (7B). Su relevancia radica en la combinacion de licencia Apache 2.0, soporte de turco e ingles y un catalogo de cuantizaciones que van desde 2,72 GB (Q2_K) hasta 14,5 GB (FP16), lo que permite desplegarlo desde portatiles modestos hasta servidores con GPU.

La ficha se basa exclusivamente en la informacion publicada en el repositorio y en la model card traducida; los datos de entrenamiento, benchmarks y composicion del dataset no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral), `model_type: mistral` |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-7B-Instruct-v0.2 declara 32k, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_K_S, Q4_K_M, Q5_0, Q5_K_S, Q5_K_M, Q6_K, Q8_0, FP16 |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 65,0 GB con todas las variantes); el modelo base en safetensors esta en `malhajar/Mistral-7B-Instruct-v0.2-turkish` |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de la familia Mistral, con 7.241.732.096 parametros y `model_type: mistral`. El repositorio no documenta detalles adicionales de la arquitectura (numero de capas, dimensiones, atencion con ventana deslizante, GQA, etc.), por lo que esos datos deben consultarse en la model card del modelo base `mistralai/Mistral-7B-Instruct-v0.2`. El ajuste fino se realizo sobre ese checkpoint instruct, segun indica la model card: "Üzerinden ince ayar yapılan model: mistralai/Mistral-7B-Instruct-v0.2".

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset turco, ni si se aplicaron tecnicas de RLHF, DPO o SFT. La model card solo identifica al desarrollador del ajuste (Mohamad Alhajar / malhajar) y al autor de la redistribucion GGUF (sayhan, archivada por VeriPazari). Tampoco se documentan innovaciones tecnicas propias mas alla de la cuantizacion GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles, con plantilla de prompt de tipo instruccion.
- Respuesta a instrucciones siguiendo el formato documentado (`### Instruction:` / `### Response:`).
- Razonamiento basico y respuesta a preguntas en turco, heredado del ajuste sobre Mistral-7B-Instruct-v0.2.
- Generacion de codigo y matematicas: capacidad heredada del modelo base, aunque no se documenta su rendimiento especifico en turco.
- Soporte multilingue limitado a los idiomas declarados (tr, en); no se garantiza calidad en otros idiomas.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la informacion proporcionada.
- No se documenta soporte explicito de agentes o razonamiento multi-paso mas alla de lo que ofrece el modelo base.

## Casos de uso

- Asistente conversacional en turco para atencion al cliente: el modelo puede mantener dialogos multi-turno con la plantilla de instruccion documentada y desplegarse en local con llama.cpp u Ollama, lo que facilita cumplir requisitos de residencia de datos en Turquia.
- Generacion de contenido en turco (borradores de correos, resumenes, parafrasis): adecuado por su ajuste especifico al turco y su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales.
- Chatbot embebido en aplicaciones de escritorio o moviles: las cuantizaciones Q4_K_M (4,37 GB) y Q5_K_M (5,13 GB) permiten ejecucion en equipos con 8-16 GB de RAM o VRAM, sin necesidad de GPU dedicada.
- Prototipado rapido de pipelines de NLP en turco: al estar disponible en GGUF, se integra con llama.cpp, Ollama y servidores compatibles con la API de OpenAI, reduciendo el tiempo de puesta en marcha.
- Traduccion asistida turco-ingles en entornos con requisitos de privacidad: al ejecutarse en local, evita enviar texto sensible a APIs externas.
- Educacion y tutoria automatizada en turco: respuestas a preguntas de estudiantes con contexto conversacional, desplegable en infraestructura propia de un centro educativo.
- Investigacion sobre cuantizacion: el catalogo de 13 variantes (de Q2_K a FP16) permite estudiar el impacto de la cuantizacion en la calidad para un modelo turco concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion (tamanos de fichero publicados en la model card): Q2_K 2,72 GB; Q3_K_S 3,16 GB; Q3_K_M 3,52 GB; Q3_K_L 3,82 GB; Q4_0 4,11 GB; Q4_K_S 4,14 GB; Q4_K_M 4,37 GB; Q5_0 5,00 GB; Q5_K_S 5,00 GB; Q5_K_M 5,13 GB; Q6_K 5,94 GB; Q8_0 7,70 GB; FP16 14,5 GB.
- Añadir margen para el contexto KV cache: con contexto largo, el consumo crece por encima del tamano del fichero; para FP16 se recomienda al menos 16-20 GB de VRAM.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo y alto throughput; RTX 4090 (24 GB) para FP16 o Q8_0; RTX 3090/4080 (16-24 GB) para Q8_0 y Q6_K; RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q5_K_M y Q4_K_M.
- Cabe en GPU de consumo: si, desde Q2_K hasta Q8_0 en tarjetas de 8-16 GB; FP16 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF (p. ej. llama-cpp-python, text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa; para esos motores habria que usar el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.2-turkish-GGUF (este) | 7,24B | no disponible | tr, en | Apache 2.0 | GGUF |
| malhajar/Mistral-7B-Instruct-v0.2-turkish | 7,24B | no disponible | tr, en | Apache 2.0 | safetensors |
| mistralai/Mistral-7B-Instruct-v0.2 | 7,24B | 32k (segun model card del original) | en (principalmente) | Apache 2.0 | safetensors |

La comparativa con modelos turcos alternativos (p. ej. ajustes de Llama o Qwen orientados a turco) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo redistribuido por un tercero (VeriPazari) a partir del ajuste de sayhan/malhajar: conviene verificar la integridad de los ficheros GGUF frente al repositorio original.
- No se documentan datos de entrenamiento del ajuste turco, por lo que no es posible evaluar sesgos ni cobertura dialectal.
- Riesgo de alucinacion inherente a los modelos de 7B; no se han publicado evaluaciones de fidelidad en turco.
- Idiomas limitados a turco e ingles; el rendimiento en otros idiomas no esta garantizado.
- La cuantizacion introduce perdida de calidad: la propia model card desaconseja Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0 y Q4_K_S por perdida notable de calidad, y recomienda Q4_K_M, Q5_K_S, Q5_K_M.
- La model card no especifica la longitud de contexto soportada por el ajuste; usar contextos muy largos sin validacion previa puede degradar la calidad.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir las condiciones de la licencia del modelo base Mistral y citar la cadena de autoría (malhajar, sayhan, VeriPazari).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por la comunidad.
- El campo `inference: false` en la model card indica que no esta configurado para inferencia alojada en Hugging Face; debe ejecutarse en local o en infraestructura propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/veripazari/Mistral-7B-Instruct-v0.2-turkish-GGUF
- Modelo base del ajuste: https://huggingface.co/malhajar/Mistral-7B-Instruct-v0.2-turkish
- Repositorio original GGUF: https://huggingface.co/sayhan/Mistral-7B-Instruct-v0.2-turkish-GGUF
- Modelo original de Mistral: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Plataforma del redistribuidor: https://veripazari.com.tr
- Perfil del autor del ajuste: https://www.linkedin.com/in/muhammet-alhajar/
