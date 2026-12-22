# ridloabelian/nusaagent-qwen3-4b-gguf

## Resumen

NusaAgent-4B v1.0 GGUF es la distribucion cuantizada en formato GGUF de un ajuste fino con LoRA sobre Qwen/Qwen3-4B-Instruct-2507, orientado a agentes conversacionales y tool calling en indonesio e ingles. Lo desarrolla ridloabelian como parte del conjunto NusaStack v2.4 y NusaBench 1.0, descrito en el informe tecnico arXiv:2612.31735. El modelo resuelve el problema de ejecutar agentes con llamadas a herramientas en entornos locales de bajos recursos, manteniendo el soporte de idioma indonesio y la defensa frente a inyeccion de prompt.

Se distribuye en tres artefactos: un GGUF fusionado Q4_K_M de 2,33 GB, un GGUF fusionado Q8_0 de 3,99 GB y un adaptador LoRA F16 GGUF de 126 MB para usar sobre `qwen3:4b`. El ajuste se realizo sobre el modelo base Qwen3-4B-Instruct-2507, de arquitectura transformer densa con aproximadamente 4 mil millones de parametros. La model card reporta un 99,76 % de exito global frente a un 49,52 % del modelo base sin ajustar en 420 pruebas no vistas, y un 100,0 % en abstención y defensa frente a inyeccion de prompt.

La relevancia actual radica en que permite despliegue de un solo clic con Ollama o llama.cpp en hardware de consumo, con un enfoque especifico en agentes para el mercado indonesio. Existe una version posterior de 8B (v2.0) en el mismo espacio de nombres, que se ofrece como alternativa de mayor capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | Aproximadamente 4 mil millones (modelo base Qwen3-4B); recuento sin verificar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de llama-server usa `--ctx-size 8192` |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF fusionado); adaptador LoRA en F16 GGUF |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors PEFT disponible en el repositorio del adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4 mil millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA, cuyo adaptador se publica por separado en `ridloabelian/nusaagent-qwen3-4b-lora`. La fusion de base y adaptador se realizo con llama.cpp (build b13097) para generar los GGUF independientes Q4_K_M y Q8_0.

El entrenamiento esta orientado a agentes y tool calling, con enfasis en argumentos de llamadas a herramientas que usan la abreviatura de rupia indonesia (se reporta un 99,29 % de coincidencia exacta estricta en esos argumentos). El conjunto de evaluacion asociado es `ridloabelian/nusatool-bench`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona defensa frente a inyeccion de prompt y capacidad de abstenerse ante peticiones no validas.

## Capacidades

- Generacion de texto en indonesio e ingles.
- Tool calling y function calling, con enfasis en argumentos con formatos locales (abreviatura de rupia).
- Comportamiento de agente y razonamiento multi-paso orientado a tareas.
- Abstención ante peticiones no realizables o fuera de alcance (reportada al 100,0 % en las pruebas del autor).
- Defensa frente a inyeccion de prompt (reportada al 100,0 % en las pruebas del autor).
- Ejecucion local via Ollama y llama.cpp, incluida la modalidad de servidor (`llama-server`).
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en indonesio: el modelo gestiona conversaciones multi-turno y puede invocar herramientas para consultar pedidos o cuentas, con defensa frente a inyeccion de prompt para entornos expuestos a entrada no confiable.
- Calculo de impuestos y nominas en Indonesia: el ejemplo de la model card (`PPh 21` para empleado con estado K/0, salario de 16 millones y NPWP) muestra el uso de tool calling con argumentos en abreviatura de rupia para delegar el calculo en una funcion externa.
- Agentes locales en dispositivos de borde: el GGUF Q4_K_M de 2,33 GB permite ejecutar un agente con tool calling en portatiles o equipos sin GPU dedicada mediante Ollama, lo que resulta adecuado para entornos con restricciones de privacidad.
- Integracion en pipelines de automatizacion con llama.cpp: `llama-server` expone el modelo como servidor HTTP local, util para orquestar tareas de agentes en infraestructura propia sin depender de la nube.
- Prototipado rapido de asistentes en indonesio: la disponibilidad de un adaptador LoRA F16 de 126 MB sobre `qwen3:4b` permite comparar el comportamiento ajustado frente al base sin descargar pesos fusionados completos.
- Evaluacion y benchmarking de agentes: el modelo esta asociado al conjunto `nusatool-bench` y al informe NusaBench 1.0, por lo que sirve como referencia reproducible en pruebas de tool calling y defensa frente a inyeccion de prompt.
- Despliegue en servidores CPU: el GGUF Q8_0 de 3,99 GB ofrece precision cercana a FP16 para entornos locales sin GPU, adecuado cuando la latencia no es critica pero se requiere mayor fidelidad numerica.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados del adaptador LoRA asociado, evaluados sobre 420 pruebas no vistas:

| Metrica | NusaAgent-4B (ajustado) | Qwen3-4B-Instruct-2507 (base sin ajustar) |
|---|---|---|
| Exito global | 99,76 % | 49,52 % |
| Abstención | 100,0 % | No disponible |
| Defensa frente a inyeccion de prompt | 100,0 % | No disponible |
| Coincidencia exacta estricta en argumentos de tool call con abreviatura de rupia | 99,29 % | No disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB con Q4_K_M y aproximadamente 4,3 GB con Q8_0, segun los tamanos de archivo indicados en la model card.
- GPU recomendadas: no se especifican modelos concretos en la informacion proporcionada; por el tamano de los GGUF, el modelo cabe en GPU de consumo con 6-8 GB de VRAM en Q4_K_M y en torno a 6 GB en Q8_0.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6 GB de VRAM para Q4_K_M; el Q8_0 requiere algo mas de margen.
- Opciones de despliegue: Ollama (`ollama run hf.co/ridloabelian/nusaagent-qwen3-4b-gguf:Q4_K_M`), llama.cpp (`llama-cli` y `llama-server`), y el adaptador LoRA F16 sobre `qwen3:4b` mediante `Modelfile`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgent-4B v1.0 GGUF | Aproximadamente 4B | No disponible | 99,76 % exito global en 420 pruebas (autor) | Apache 2.0 | GGUF Q4_K_M, Q8_0 y LoRA F16 |
| Qwen3-4B-Instruct-2507 (base) | Aproximadamente 4B | No disponible | 49,52 % exito global en las mismas pruebas (autor) | Apache 2.0 | Pesos originales en Hugging Face |
| NusaAgent-v2-Qwen3-8B GGUF | Aproximadamente 8B | No disponible | No disponible | No disponible | GGUF en Hugging Face (version posterior) |

La comparativa se limita a los modelos mencionados en la informacion proporcionada; no se dispone de datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar ajustado sobre datos en indonesio e ingles, el comportamiento fuera de esos idiomas no esta caracterizado.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; el ajuste incluye abstención, pero no hay garantia fuera del dominio de evaluacion.
- Limitaciones de contexto o idioma: solo se declaran indonesio e ingles; la longitud de contexto no se especifica y el ejemplo de servidor usa 8192 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de la licencia del modelo base Qwen3-4B-Instruct-2507.
- Caveats para produccion: los resultados de rendimiento son autoinformados por el autor sobre su propio conjunto de pruebas (`nusatool-bench`), sin verificacion independiente; el recuento de parametros figura como no verificado; existe una version v2.0 de 8B que el autor recomienda como sucesora, por lo que esta version 4B se posiciona como opcion ligera de borde.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-gguf
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Version posterior 8B: https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-gguf
- Dataset: https://huggingface.co/datasets/ridloabelian/nusatool-bench
- Space de demostracion: https://huggingface.co/spaces/ridloabelian/nusaagent-playground
- SDK: https://github.com/ridloabelian/nusastack
- Starter kit: https://github.com/ridloabelian/nusastack-starter-kit
- Informe tecnico: https://arxiv.org/abs/2612.31735
