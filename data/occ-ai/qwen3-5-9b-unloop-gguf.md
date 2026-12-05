# occ-ai/Qwen3.5-9B-Unloop-GGUF

## Resumen

Qwen3.5-9B-Unloop-GGUF es la distribucion en formato GGUF del modelo occ-ai/Qwen3.5-9B-Unloop, un fine-tune de Qwen3.5-9B desarrollado por OCC AI (Optimal Cognitive Core) orientado a eliminar bucles de razonamiento y reducir el pensamiento ineficiente en modelos con modo thinking. El modelo resuelve un problema concreto y bien delimitado: los LLM con cadenas de razonamiento largas tienden a repetir pasos, quedarse atascados en ciclos y consumir tokens de forma improductiva; Unloop ha sido entrenado especificamente para mitigar ese comportamiento sin necesidad de penalizaciones de repeticion en la decodificacion.

Tecnicamente se trata de un transformer denso de 9.197.093.888 parametros (aproximadamente 9,2 mil millones) con capacidades multimodales image-text-to-text, ya que el repositorio incluye un proyector de vision (mmproj) separado que habilita la entrada de imagenes. El modelo base Qwen3.5-9B se distribuye bajo licencia Apache 2.0, mientras que este fine-tune y sus cuantizaciones se publican bajo licencia MIT, lo que facilita su adopcion comercial.

La relevancia actual del modelo reside en su empaquetado practico: ocho cuantizaciones GGUF (desde Q4_0 de 5,45 GB hasta BF16 de 18,41 GB) con el chat template embebido, compatibles con llama.cpp, Ollama y LM Studio, y con la posibilidad de ejecutarse en GPU de consumo. Con 7.552 descargas y actualizacion reciente, es una opcion realista para despliegues locales de razonamiento multimodal sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-9B), multimodal image-text-to-text con proyector de vision |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No especificada en la informacion disponible; el ejemplo de llama-server usa `-c 40960` y se recomiendan salidas de hasta 32.768 tokens (81.920 para matematicas y codigo de nivel competicion) |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16, BF16; proyector de vision en F16 |
| Idiomas soportados | No disponible |
| Licencia | MIT (modelo Unloop); modelo base Qwen3.5-9B bajo Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3.5-9B, un transformer denso de aproximadamente 9,2 mil millones de parametros. La innovacion principal no esta en la arquitectura, que se mantiene respecto al modelo base, sino en el entrenamiento: OCC AI ha ajustado los pesos para eliminar bucles y razonamiento ineficiente, segun indica la model card. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card remite al repositorio del modelo base para los detalles del enfoque de entrenamiento y las mediciones de bucles.

El efecto practico del entrenamiento es que, a diferencia del modelo base, Unloop no requiere penalizacion de presencia ni de repeticion para evitar bucles, lo que simplifica la configuracion de decodificacion. El repositorio incluye ademas un proyector de vision (mmproj) en F16 de 0,92 GB que habilita la entrada de imagenes, y el chat template viene embebido en cada archivo GGUF. Las cuantizaciones se derivan todas del archivo BF16, lo que garantiza consistencia entre variantes.

## Capacidades

- Generacion de texto y razonamiento con modo thinking, optimizado para evitar bucles y pasos redundantes en cadenas de razonamiento largas.
- Razonamiento matematico y de codigo de nivel competicion, con recomendacion de permitir salidas de hasta 81.920 tokens en estos dominios.
- Entrada multimodal image-text-to-text mediante el proyector de vision mmproj (descripcion de imagenes, preguntas sobre contenido visual).
- Conversacion multi-turno con chat template embebido en los GGUF.
- Compatibilidad con endpoints OpenAI a traves de llama-server (`--jinja`), lo que permite integrarlo en pipelines existentes.
- Despliegue en llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte explicito de tool calling o function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento local en estaciones de trabajo sin GPU de datacenter: con la cuantizacion Q4_K_M (5,78 GB) el modelo cabe en GPU de consumo de 8 GB o mas, permitiendo cadenas de razonamiento largas en local sin coste por token.
- Analisis de documentos e imagenes combinados: usando llama-mtmd-cli con el mmproj, se pueden procesar capturas, diagramas o fotos junto a preguntas de texto, util para extraccion de informacion de informes escaneados o interfaces.
- Generacion de codigo en pipelines de desarrollo: el modelo admite salidas largas (hasta 81.920 tokens recomendados para codigo de competicion) y puede servirse con llama-server exponiendo una API compatible con OpenAI para integrarse en herramientas de CI/CD o asistentes de IDE.
- Razonamiento matematico asistido: con contexto de 40.960 tokens en el ejemplo de servidor y salidas extendidas, es adecuado para resolver problemas paso a paso donde el modelo base tenderia a entrar en bucles.
- Atencion al cliente automatizada multi-turno: el chat template embebido y la ausencia de penalizacion de repeticion simplifican el despliegue en Ollama (`ollama run hf.co/occ-ai/Qwen3.5-9B-Unloop-GGUF:Q4_K_M`) para conversaciones largas con contexto sostenido.
- Prototipado rapido de agentes con razonamiento: la reduccion de bucles hace que el modelo sea mas predecible en tareas de varios pasos, lo que reduce el consumo de tokens y la latencia en flujos agenticos experimentales.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del fine-tune y Apache 2.0 del base facilitan su inclusion en productos comerciales sin obligaciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de bucles y los benchmarks se encuentran en la model card del modelo base occ-ai/Qwen3.5-9B-Unloop, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia (sin contar el proyector de vision): Q4_0 aproximadamente 5,5 GB; Q4_K_M aproximadamente 5,8 GB; Q5_K_M aproximadamente 6,7 GB; Q6_K aproximadamente 7,6 GB; Q8_0 aproximadamente 9,8 GB; F16/BF16 aproximadamente 18,4 GB. El mmproj F16 anade 0,92 GB si se usa entrada de imagen.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 o F16 con margen; RTX 3090 o RTX 4080 para Q6_K y Q8_0; GPU de 8 GB (RTX 3060 Ti, RTX 4060) para Q4_K_M; A100 o H100 no son necesarias para este tamano, aunque permiten servir varias instancias en paralelo.
- Cabe en GPU de consumo: si, desde Q4_0 en 6 GB hasta Q8_0 en 10 GB; F16/BF16 requiere 24 GB o mas.
- Opciones de despliegue: llama.cpp (llama-server, llama-mtmd-cli), Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La configuracion recomendada es temperature 0.6, top_p 0.95, top_k 20 y presence_penalty 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Unloop-GGUF | 9,2 B | No disponible (ejemplo con 40.960) | MIT (base Apache 2.0) | GGUF | Fine-tune anti-bucle, multimodal con mmproj |
| occ-ai/Qwen3.5-9B-Unloop | 9,2 B | No disponible | MIT | Safetensors | Pesos originales del mismo fine-tune |
| Qwen/Qwen3.5-9B | 9,2 B | No disponible | Apache 2.0 | Safetensors | Modelo base sin entrenamiento anti-bucle |
| Qwen3.5-4B-Unloop | Aproximadamente 4 B | No disponible | MIT | Safetensors y GGUF | Version menor de la misma familia Unloop |
| Qwen3.5-0.8B-Unloop | Aproximadamente 0,8 B | No disponible | MIT | Safetensors y GGUF | Version minima para entornos muy limitados |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de Qwen3.5-9B, hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo LLM, puede generar contenido factualmente incorrecto, especialmente en dominios especializados.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica en la model card; el ejemplo de llama-server usa 40.960 tokens, pero no se confirma como maximo. Los idiomas soportados no estan documentados.
- Restricciones de licencia: el fine-tune es MIT y el base Apache 2.0, permisivas para uso comercial; debe revisarse el archivo NOTICE del modelo base para conocer los cambios realizados.
- La entrada de imagen requiere descargar y configurar el proyector mmproj ademas del archivo del modelo; sin el, el modelo funciona solo como text-to-text.
- Las recomendaciones de decodificacion son especificas: presence_penalty 0 y temperaturas bajas (0.6); desviarse de ellas puede degradar la calidad o reintroducir bucles.
- El rendimiento anti-bucle esta avalado por el autor, pero no se aportan cifras verificables en la informacion disponible; conviene validarlo en el caso de uso concreto antes de produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/occ-ai/Qwen3.5-9B-Unloop-GGUF
- Modelo base (Unloop): https://huggingface.co/occ-ai/Qwen3.5-9B-Unloop
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Coleccion Unloop: https://huggingface.co/collections/occ-ai/qwen35-unloop
- GitHub de OCC AI: https://github.com/optimal-cognitive-core
- Checksums SHA256: https://huggingface.co/occ-ai/Qwen3.5-9B-Unloop-GGUF/blob/main/SHA256SUMS
- NOTICE del modelo base: https://huggingface.co/occ-ai/Qwen3.5-9B-Unloop/blob/main/NOTICE
- Qwen3.5-0.8B-Unloop: https://huggingface.co/occ-ai/Qwen3.5-0.8B-Unloop
- Qwen3.5-2B-Unloop: https://huggingface.co/occ-ai/Qwen3.5-2B-Unloop
- Qwen3.5-4B-Unloop: https://huggingface.co/occ-ai/Qwen3.5-4B-Unloop
