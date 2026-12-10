# SadikNawazAI/sadik-ai-1.5b-gguf

## Resumen

SadikAI 1.5B es una cuantizacion GGUF Q4_K_M del modelo Qwen2.5-Coder-1.5B-Instruct, desarrollado originalmente por Alibaba Cloud y empaquetado por Sadik Nawaz bajo la etiqueta SadikNawazAI. No se ha aplicado ningun ajuste fino, destilacion ni modificacion de pesos: es una conversion directa a formato GGUF para facilitar su ejecucion en entornos locales y de bajos recursos. El autor lo presenta explicitamente como un "puente" dentro de su linea SadikAI, cuyo modelo propio desde cero (SadikAI Medium, 7.9M parametros) sigue en desarrollo.

El modelo resuelve el problema de desplegar un asistente de codigo pequeno y ligero en hardware modesto: el archivo GGUF ocupa 940 MiB y requiere aproximadamente 1.2 GB de RAM en CPU, lo que permite ejecutarlo en portatiles, contenedores Docker e incluso en entornos gratuitos de Google Colab. Es relevante ahora porque ofrece una via probada y documentada para usar Qwen2.5-Coder-1.5B-Instruct en Ollama, LM Studio, llama.cpp y servidores compatibles con la API de OpenAI sin necesidad de infraestructura GPU.

La arquitectura subyacente es Qwen2 densa decoder-only, con 1.543.714.304 parametros totales y una longitud de contexto nativa de 32.768 tokens (aunque las pruebas locales documentadas se limitan a 4.096 tokens). La licencia Apache-2.0 del modelo base se mantiene en este empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (densa, decoder-only) |
| Parametros totales | 1.543.714.304 (1.5B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 4.096 tokens usados en pruebas locales |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | en, code |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantizacion Q4_K_M del checkpoint Qwen2.5-Coder-1.5B-Instruct, que emplea una arquitectura transformer densa decoder-only de la familia Qwen2. No se ha realizado ningun entrenamiento adicional, ajuste fino, destilacion ni poda sobre los pesos: la model card lo declara explicitamente como "unmodified Q4_K_M GGUF quantization". Por tanto, las caracteristicas de entrenamiento (datos, tokens, RLHF/DPO) corresponden al modelo base de Alibaba Cloud y no se detallan en la informacion disponible.

La innovacion tecnica de este empaquetado es la conversion a GGUF con cuantizacion Q4_K_M, que reduce el peso a 986.048.576 bytes (940 MiB) manteniendo la plantilla de chat de Qwen2. El autor incluye un Modelfile para Ollama, un docker-compose.yml con llama.cpp y Open WebUI, un notebook de Colab y checksums SHA-256. No se documentan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y codigo: el modelo base esta especializado en tareas de programacion (Qwen2.5-Coder).
- Razonamiento y matematicas: capacidades heredadas del modelo base, no verificadas de forma independiente en este empaquetado.
- Soporte de tool calling / function calling: no documentado en la informacion disponible para este empaquetado.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas a ingles y codigo segun los tags del repositorio.
- Capacidad especial: no se documenta modo thinking, vision ni audio.
- Compatibilidad con plantilla de chat Qwen2 para conversaciones multi-turno.

## Casos de uso

- Asistente de codigo local en portatil: el GGUF de 940 MiB se carga en Ollama o LM Studio con unos 1.2 GB de RAM en CPU, permitiendo autocompletado y generacion de funciones en equipos sin GPU.
- Generacion de scripts en pipelines de CI/CD: mediante el servidor OpenAI-compatible de llama.cpp (`http://localhost:8080/v1`) se puede invocar el modelo desde herramientas de automatizacion para generar o revisar fragmentos de codigo.
- Prototipado rapido en Google Colab: el notebook incluido permite ejecutar el modelo en un runtime gratuito de CPU o en una T4 para pruebas de prompts y evaluacion de calidad.
- Despliegue containerizado con interfaz web: el docker-compose.yml levanta llama.cpp junto a Open WebUI en `http://localhost:3000`, util para equipos que quieren un chat interno de codigo sin depender de la nube.
- Educacion y aprendizaje de programacion: el modelo puede explicar fragmentos de codigo y proponer soluciones en ingles, adecuado para entornos docentes con hardware limitado.
- Integracion via API OpenAI en aplicaciones existentes: usando el endpoint de Ollama (`http://localhost:11434/v1`) se puede sustituir un proveedor cloud por este modelo local en prototipos y herramientas internas.
- Pruebas de concepto de agentes de codigo: al ser un modelo pequeno y rapido de cargar (4.6 s en frio en el hardware probado), sirve para validar flujos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica medida de rendimiento documentada es una prueba de velocidad en CPU: Intel Core i5-6500T (4 nucleos), 16 GB de RAM, sin GPU, Ollama 0.40.16, Q4_K_M, contexto de 4.096 tokens, con un resultado de 6.9 tokens/segundo para una respuesta de codigo de 120 tokens y 4.6 s de carga en frio. El autor indica que se esperan velocidades mayores en Apple Silicon, CPU x86 modernas o cualquier GPU.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1.2 GB de RAM en CPU con Q4_K_M (medido por el autor en Ollama).
- GPU recomendadas: no se especifican; el autor solo documenta pruebas en CPU. Cualquier GPU consumer con al menos 2 GB de VRAM deberia poder alojar el modelo, aunque no se ha verificado.
- Cabe en GPU consumer: si, por tamano (940 MiB), en tarjetas como RTX 3060, RTX 4060 o superiores; no verificado en la informacion disponible.
- Opciones de despliegue: Ollama (probado), LM Studio, llama.cpp (llama-cli y llama-server), Docker con llama.cpp + Open WebUI, Google Colab, vLLM mediante `vllm-gguf-plugin` (experimental, no probado con este archivo exacto), Jan, GPT4All y koboldcpp.
- Latencia y throughput: 6.9 tokens/s en CPU Intel i5-6500T con Ollama; 4.6 s de carga en frio. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SadikAI 1.5B (este) | 1.5B | 32.768 nativos (4.096 en pruebas) | GGUF Q4_K_M | Apache-2.0 | Hugging Face, Ollama, LM Studio |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | 32.768 | safetensors | Apache-2.0 | Hugging Face |
| SadikAI Medium | 7.9M | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion proporcionada. SadikAI 1.5B es funcionalmente equivalente a Qwen2.5-Coder-1.5B-Instruct en cuanto a pesos, diferenciandose solo por el formato GGUF y el empaquetado. SadikAI Medium es un modelo base desde cero de 7.9M parametros, mucho menor y no orientado especificamente a codigo.

## Limitaciones y advertencias

- Los pesos no fueron entrenados por Sadik Nawaz: son Qwen2.5-Coder-1.5B-Instruct; "SadikAI 1.5B" es solo el nombre del producto.
- Solo se publica una cuantizacion Q4_K_M; no hay variantes Q5, Q8 ni FP16 en este repositorio.
- Idiomas limitados a ingles y codigo; no se garantiza un buen rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a un modelo de 1.5B, especialmente en tareas de razonamiento complejo o codigo de gran extension.
- El contexto probado localmente es de 4.096 tokens, muy inferior a los 32.768 nativos; usarlo con contextos mayores no esta verificado en este empaquetado.
- El chat alojado en sadik.totalh.net funciona en un host CPU gratuito, por lo que las respuestas pueden ser lentas y la primera peticion tras un arranque en frio puede tardar.
- La integracion con vLLM es experimental y el archivo Q4_K_M exacto no ha sido probado en GPU con vLLM.
- No se documentan capacidades de tool calling ni de agentes para este empaquetado.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar la atribucion a Alibaba Cloud y el aviso de empaquetado incluido en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/SadikNawazAI/sadik-ai-1.5b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Modelo propio del autor: https://huggingface.co/SadikNawazAI/sadik-ai-medium-multilingual
- Chat en vivo: https://sadik.totalh.net/pages/ai.html
