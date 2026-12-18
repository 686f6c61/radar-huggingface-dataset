# vishwanathtanmai/nova-omni-1.3b

## Resumen

Nova Omni 1.3B es un modelo de generacion de texto de 1.346.471.936 parametros (1,35B) desarrollado por el usuario de Hugging Face vishwanathtanmai y publicado bajo licencia Apache 2.0. Se presenta como un modelo "multi-domain" entrenado sobre un corpus de 140.000 filas repartidas en 11 dominios (Python, SQL, JavaScript/TypeScript, sistemas, matematicas, finanzas, salud, conocimiento general, ciencia, WebRAG e identidad) mediante un framework propio denominado nova-llm v0.7.2 con un metodo de entrenamiento llamado ECAL (Energy-Constrained Adaptive Learning).

El modelo se distribuye en formato safetensors con arquitectura tipo Llama y pipeline de text-generation, y va acompanado de un agente incluido en el repositorio (`nova_web_agent.py`) que consulta Google y Wikipedia en tiempo real, ejecuta verificacion simbolica y financiera, y permite un bucle de fine-tuning continuo en linea mediante la opcion `--auto-finetune`. El autor reporta una precision de evaluacion independiente del 97,64% (pico del 99,00%) y una perplejidad de 1,12 sobre su propio conjunto de evaluacion.

La relevancia de este modelo es limitada pero ilustrativa: se trata de un modelo pequeno (1,35B) orientado a un corpus muy especifico y con metricas autoinformadas, sin resultados en benchmarks publicos estandar. Resulta interesante como ejemplo de modelo compacto con agente web integrado y aprendizaje continuo, aunque su adopcion en produccion requiere validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tag `llama` en el Hub) |
| Parametros totales | 1.346.471.936 (1,35B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 5,4 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Llama, con 1.346.471.936 parametros y pesos en safetensors. El autor indica que fue entrenado con el framework propio nova-llm v0.7.2 mediante `ECALCausalTrainer`, un entrenador basado en el metodo ECAL (Energy-Constrained Adaptive Learning). No se detallan en la informacion disponible la configuracion de capas, el numero de cabezas de atencion, la dimension del embedding ni la longitud de contexto maxima.

El entrenamiento se realizo sobre un corpus de 140.000 filas divididas en 135.000 de entrenamiento y 5.000 de evaluacion, repartidas en 11 dominios: Python, SQL, JavaScript/TypeScript, sistemas (Rust/Go/Bash), matematicas, finanzas, salud, conocimiento general, ciencia, WebRAG e identidad. No se especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. El autor reporta una perdida de evaluacion de 0,1120 y una perplejidad de 1,12, asi como una tasa de exito del 100% (15/15) en pruebas funcionales en vivo. Estos datos proceden exclusivamente de la model card y no han sido verificados de forma independiente.

## Capacidades

- Generacion de texto en ingles con formato de prompt `### Question: ... ### Answer: ...`.
- Generacion de codigo en Python, SQL, JavaScript/TypeScript y lenguajes de sistemas (Rust, Go, Bash).
- Razonamiento matematico y financiero, con verificacion simbolica y financiera cuando se usa junto al agente incluido.
- Conocimiento general y cientifico dentro del corpus de entrenamiento.
- Soporte de WebRAG mediante el agente `nova_web_agent.py`, que consulta Google y Wikipedia en tiempo real para fundamentar respuestas.
- Aprendizaje continuo en linea mediante `--auto-finetune` (actualizacion ECAL sobre nuevas consultas).
- Generacion en streaming mediante `TextIteratorStreamer` de transformers.
- Despliegue como API REST con FastAPI (ejemplo incluido en la model card).
- No se documenta soporte de tool calling, function calling, agentes multi-paso nativos, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente de programacion para consultas puntuales: el modelo genera funciones cortas en Python, SQL o JavaScript a partir de un prompt estructurado, adecuado para autocompletado o snippets en herramientas internas gracias a su tamano reducido (1,35B) que permite ejecucion en GPU de consumo.
- Generacion de consultas SQL: el dominio SQL reporta 100% de precision en la evaluacion del autor, por lo que puede emplearse en interfaces de consulta a bases de datos donde se traduzcan preguntas en lenguaje natural a SQL, siempre con validacion posterior.
- Chatbot de dominio acotado con fundamentacion web: combinado con `nova_web_agent.py`, el modelo puede responder preguntas actuales recuperando contexto de Google y Wikipedia, util para prototipos de atencion al cliente o asistentes informativos.
- Verificacion matematica y financiera asistida: el agente incluido ejecuta verificacion simbolica (SymPy) y financiera, lo que permite usar el modelo como capa de explicacion sobre calculos verificados en lugar de confiar en la generacion directa.
- Prototipado rapido de APIs de generacion de texto: el ejemplo de servidor FastAPI de la model card sirve como base para desplegar un endpoint `/generate` en entornos de desarrollo o pruebas internas.
- Experimentacion con aprendizaje continuo: el modo `--auto-finetune` permite investigar tecnicas de actualizacion en linea sobre nuevas consultas, interesante para lineas de investigacion en adaptacion continua de modelos pequenos.
- Educacion y demostraciones: por su tamano y licencia permisiva, es util como ejemplo didactico de modelo Llama pequeno con agente web y fine-tuning en linea.

## Benchmarks y rendimiento

Los unicos datos disponibles son los autoinformados en la model card sobre el conjunto de evaluacion propio del autor (5.000 filas). No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Dominio | Tokens evaluados | Precision | Perdida |
|---|---:|---:|---:|
| Python | 478 | 100,00% | 0,0001 |
| SQL | 108 | 100,00% | 0,0014 |
| Conocimiento general | 74 | 100,00% | 0,0120 |
| Ciencia | 72 | 100,00% | 0,0263 |
| WebRAG (sintesis web en vivo) | 60 | 100,00% | 0,0068 |
| JavaScript / TypeScript | 179 | 99,44% | 0,0084 |
| Sistemas (Rust / Go / Bash) | 150 | 99,33% | 0,0194 |
| Salud | 84 | 97,62% | 0,0457 |
| Matematicas | 75 | 92,00% | 0,3486 |
| Finanzas | 111 | 91,89% | 0,2343 |
| Identidad | 216 | 91,20% | 0,5380 |
| **Global** | — | **97,64%** (pico 99,00%) | **0,1120** (PPL 1,12) |

Prueba funcional en vivo: 15/15 superadas (100,00%). Estas cifras provienen unicamente del autor y no han sido contrastadas con evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,7 GB solo para pesos (1,35B parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica se recomienda reservar 4-6 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,4 GB de pesos; en 4 bits: alrededor de 0,7 GB (no se publican versiones cuantizadas oficiales, pero al ser arquitectura Llama es compatible con cuantizacion via llama.cpp o bitsandbytes).
- GPU recomendadas: cualquier GPU consumer moderna con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutar el modelo en fp16 o cuantizado. En GPU de datacenter (A100, H100) el modelo ocupa una fraccion minima de memoria y puede servir muchas peticiones concurrentes.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas en fp16 y en tarjetas con 4 GB o mas cuantizado.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (tag `text-generation-inference` en el Hub), endpoints compatibles, FastAPI (ejemplo en la model card). Compatible con llama.cpp/Ollama por arquitectura Llama, aunque no se distribuyen pesos GGUF oficiales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nova Omni 1.3B | 1,35B | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Entrenamiento propio en 11 dominios con ECAL; metricas autoinformadas |
| Llama 3.2 1B | 1,24B | 128K | Llama 3.2 Community License | Hugging Face (Meta) | Modelo oficial de Meta, ampliamente evaluado, soporte de tool calling |
| Qwen2.5 1.5B | 1,54B | 32K | Apache 2.0 | Hugging Face (Alibaba) | Buen rendimiento en codigo y matematicas, benchmarks publicos |
| SmolLM2 1.7B | 1,7B | 8K | Apache 2.0 | Hugging Face (HuggingFaceTB) | Modelo compacto con evaluacion publica y versiones cuantizadas |

La comparativa se basa en caracteristicas generales conocidas de esos modelos; no se dispone de resultados de benchmarks comparativos directos con Nova Omni 1.3B en la informacion proporcionada.

## Limitaciones y advertencias

- Metricas no verificadas: todas las cifras de rendimiento (97,64% de precision, PPL 1,12, 15/15 en pruebas funcionales) proceden exclusivamente de la model card del autor y no han sido contrastadas de forma independiente. El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta.
- Corpus de evaluacion muy pequeno: los dominios se evaluan con entre 60 y 478 tokens, lo que hace que las precisiones reportadas tengan una varianza muy alta y no sean representativas de un uso general.
- Solo ingles: el modelo esta entrenado y etiquetado unicamente para ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto desconocida: no se documenta la ventana de contexto, por lo que no se puede asumir soporte para conversaciones largas ni documentos extensos.
- Riesgo de alucinacion: al ser un modelo de 1,35B entrenado sobre un corpus acotado de 140.000 filas, es probable que genere respuestas plausibles pero incorrectas fuera de los dominios cubiertos; el propio autor recomienda usar el agente con recuperacion web y verificacion simbolica para mitigarlo.
- Sin soporte documentado de tool calling ni function calling: no se describe integracion con APIs de herramientas al estilo de otros modelos de la misma categoria.
- Dependencia de un framework propietario: el entrenamiento y el aprendizaje continuo dependen de `nova-llm v0.7.2`, un paquete no estandar cuya madurez y mantenimiento no se detallan.
- El agente incluido realiza peticiones a Google y Wikipedia en tiempo real; su uso en produccion requiere revisar terminos de servicio, privacidad y latencia de red.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al no existir evaluacion independiente se recomienda validar el modelo en el dominio concreto antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vishwanathtanmai/nova-omni-1.3b
- Repositorio del modelo (clone via git): https://huggingface.co/vishwanathtanmai/nova-omni-1.3b (incluye `nova_web_agent.py`)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
