# ridloabelian/nusaagent-qwen3-4b-gguf

## Resumen

NusaAgent-4B v1.0 GGUF es la distribucion cuantizada en formato GGUF de NusaAgent-4B, un ajuste fino mediante LoRA del modelo base Qwen/Qwen3-4B-Instruct-2507 orientado a agentes conversacionales con capacidad de tool calling en indonesio e ingles. El modelo lo desarrolla el usuario de Hugging Face ridloabelian dentro del proyecto NusaStack, y esta disenado especificamente para tareas de agente en el contexto linguistico y financiero de Indonesia, incluyendo el manejo de argumentos de llamadas a herramientas con notacion abreviada de rupias.

El paquete ofrece tres artefactos: dos GGUF fusionados standalone (Q4_K_M de 2,33 GB y Q8_0 de 3,99 GB) listos para ejecucion en un solo clic con Ollama o llama.cpp, y un adaptador LoRA en GGUF F16 de 126 MB para aplicar sobre el modelo base. Segun la model card, el adaptador LoRA alcanza un 99,76% de exito global frente al 49,52% del base sin ajustar en 420 pruebas no vistas, con un 100% de abstencion y defensa frente a inyeccion de prompts.

Su relevancia radica en ser una opcion ligera (2,33 GB en Q4_K_M) para despliegue en el borde o en hardware de consumo, especializada en un nicho poco cubierto por los modelos generalistas: agentes con tool calling robusto en indonesio y en dominios administrativos y fiscales locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) con adaptador LoRA fusionado |
| Parametros totales | 4B (indicado en el nombre del modelo y en el base_model; no verificado en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa --ctx-size 8192, pero no se declara como contexto nativo) |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (modelos fusionados); F16 (adaptador LoRA GGUF) |
| Idiomas soportados | Indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA en GGUF F16 y en PEFT safetensors en el repo hermano |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros de la familia Qwen3 en su variante instruct. Sobre ese base se aplico un ajuste fino mediante LoRA (repo ridloabelian/nusaagent-qwen3-4b-lora), y el resultado se fusiono con el modelo base usando llama.cpp build b13097 para generar los GGUF standalone Q4_K_M y Q8_0. El adaptador LoRA tambien se distribuye por separado en formato GGUF F16 para quienes ya dispongan de qwen3:4b en Ollama.

El entrenamiento se apoya en el dataset ridloabelian/nusatool-bench, orientado a evaluar y entrenar tool calling en indonesio. La model card reporta metricas del adaptador LoRA sobre 420 pruebas no vistas: 99,76% de exito global frente a 49,52% del base sin ajustar, 100,0% de abstencion y defensa ante inyeccion de prompts, y 99,29% de coincidencia exacta (EM) en argumentos de llamadas a herramientas con notacion abreviada de rupias. No se detalla el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en indonesio e ingles.
- Tool calling / function calling, con enfasis en argumentos con formato financiero local (notacion abreviada de rupias).
- Comportamiento de agente: la model card menciona defensa frente a inyeccion de prompts y capacidad de abstencion (100% en las pruebas reportadas).
- Razonamiento multi-paso orientado a agentes (etiquetado como "agent" y "tool-calling" en los tags).
- Capacidad de abstencion controlada: el modelo puede rechazar responder cuando la peticion es inapropiada o insegura.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en indonesio: el modelo puede gestionar conversaciones multi-turno con llamadas a herramientas para consultar pedidos, saldos o estado de tickets, aprovechando su entrenamiento especifico en tool calling en indonesio y su capacidad de abstencion ante peticiones fuera de alcance.
- Calculo de impuestos y nominas (PPh 21): el ejemplo de la model card muestra el calculo de PPh 21 para un empleado con estado K/0, salario de 16 millones y NPWP; el modelo maneja la notacion abreviada de rupias en los argumentos de las herramientas, lo que lo hace adecuado para asistentes fiscales locales.
- Agentes de automatizacion de back-office: integracion en flujos que requieren invocar APIs internas (ERP, CRM, sistemas de facturacion) mediante function calling, con un modelo de 2,33 GB desplegable en servidores modestos o en el borde.
- Asistentes de comercio electronico: interpretacion de consultas de usuarios en indonesio para buscar productos, calcular envios o gestionar devoluciones mediante llamadas a herramientas, con proteccion frente a inyeccion de prompts en entradas de usuario.
- Despliegue en el borde o en hardware de consumo: al caber en 2,33 GB en Q4_K_M, es viable en portatiles con GPU consumer o incluso en CPU, para asistentes locales sin conexion en entornos con conectividad limitada.
- Evaluacion y benchmarking de agentes en indonesio: el dataset nusatool-bench y el modelo sirven como referencia para medir calidad de tool calling en indonesio frente a modelos generalistas.
- Prototipado rapido de agentes con Ollama: el despliegue en un solo clic (`ollama run hf.co/ridloabelian/nusaagent-qwen3-4b-gguf:Q4_K_M`) permite validar flujos de agente en minutos sin infraestructura dedicada.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible corresponden al adaptador LoRA (repo ridloabelian/nusaagent-qwen3-4b-lora) sobre 420 pruebas no vistas del dataset nusatool-bench:

| Metrica | NusaAgent-4B (LoRA) | Qwen3-4B-Instruct-2507 (base sin ajustar) |
|---|---|---|
| Exito global (n = 420) | 99,76% | 49,52% |
| Abstencion y defensa ante inyeccion de prompts | 100,0% | No disponible |
| Coincidencia exacta en argumentos de tool call con notacion abreviada de rupias | 99,29% | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores corresponden al adaptador LoRA en PEFT safetensors; la model card no reporta metricas separadas para los GGUF fusionados Q4_K_M y Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para Q4_K_M (tamano de archivo 2,33 GB mas overhead de contexto) y aproximadamente 4,3 GB para Q8_0 (archivo de 3,99 GB mas overhead). El adaptador LoRA F16 ocupa 126 MB adicionales si se usa sobre qwen3:4b.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M (por ejemplo, RTX 3050, RTX 4060, GTX 1660 Super) y al menos 6 GB para Q8_0. Para servidores, A100, H100 o L40S son sobredimensionadas para este tamano, pero validas; una T4 o una RTX 4090 ofrecen margen amplio.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM para Q4_K_M, y con 6 GB o mas para Q8_0. Tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: Ollama (`ollama run hf.co/ridloabelian/nusaagent-qwen3-4b-gguf:Q4_K_M`), llama.cpp (`llama-cli` / `llama-server -hf ridloabelian/nusaagent-qwen3-4b-gguf:Q4_K_M --ctx-size 8192`), y el adaptador LoRA mediante `Modelfile` sobre `qwen3:4b`. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tool calling (indonesio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgent-4B v1.0 GGUF | 4B | No disponible | 99,76% exito global (n = 420, adaptador LoRA) | Apache 2.0 | GGUF Q4_K_M, Q8_0, LoRA F16; Ollama y llama.cpp |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible en esta ficha | 49,52% exito global (n = 420) | Apache 2.0 | Hugging Face, safetensors y GGUF comunitarios |
| NusaAgent-v2-Qwen3-8B GGUF | 8B | No disponible | No disponible | Apache 2.0 (segun repo referenciado) | GGUF; mencionado como version mas nueva en la model card |
| Llama 3.2 3B Instruct | 3B | No disponible en esta ficha | No disponible | Llama 3.2 Community License | GGUF, Ollama, Hugging Face |

La comparativa directa mas relevante es frente a su propio modelo base: el ajuste LoRA duplica con creces la tasa de exito en tool calling en indonesio (99,76% frente a 49,52%). Frente a modelos generalistas de tamano similar como Llama 3.2 3B, NusaAgent-4B se especializa en indonesio y en argumentos financieros locales, aunque no hay datos publicados que permitan comparar rendimiento fuera de ese dominio.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado sobre un dataset de tool calling en indonesio, su comportamiento fuera de ese dominio puede degradarse.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; el modelo declara capacidad de abstencion (100% en las pruebas del adaptador), pero no hay garantia de que se mantenga en produccion con prompts fuera de distribucion.
- Limitaciones de contexto o idioma: solo se declaran indonesio e ingles; el contexto nativo no se especifica en la model card (el ejemplo de llama-server usa 8192 tokens, pero no se confirma como limite nativo). El rendimiento en otros idiomas no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales documentadas.
- Caveats para produccion: las metricas reportadas (99,76%) corresponden al adaptador LoRA en PEFT safetensors sobre 420 pruebas de un dataset propio (nusatool-bench), no a los GGUF fusionados; la cuantizacion Q4_K_M puede introducir degradacion no medida. El modelo es la version v1.0 y la model card indica que existe una version v2.0 de 8B mas nueva; se recomienda evaluar ambas antes de fijar una version en produccion. El recuento de parametros no esta verificado en la model card y se infiere del nombre y del base_model.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Adaptador LoRA (PEFT safetensors): https://huggingface.co/ridloabelian/nusaagent-qwen3-4b-lora
- Dataset: https://huggingface.co/datasets/ridloabelian/nusatool-bench
- Playground: https://huggingface.co/spaces/ridloabelian/nusaagent-playground
- Version v2.0 (8B): https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-gguf
- Repositorio NusaStack: https://github.com/ridloabelian/nusastack
- Starter kit: https://github.com/ridloabelian/nusastack-starter-kit
