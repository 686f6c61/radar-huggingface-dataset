# orcarouter/Mistral-Large-4-1T-A52B-GGUF

## Resumen

Mistral-Large-4-1T-A52B-GGUF es la distribucion en formato GGUF del modelo Mistral Large 4, publicado por el usuario orcarouter. El modelo base, desarrollado por Mistral AI, es un transformer de tipo Mixture-of-Experts (MoE) de aproximadamente 1,049 billones de parametros totales, con 52 mil millones de parametros activos por token. Incorpora 128 expertos enrutados con top-4 y un experto compartido, atencion MLA y atencion dispersa de estilo DeepSeek con top-2048, sobre una ventana de contexto de 1 millon de tokens.

Esta publicacion resuelve el problema practico de ejecutar un modelo de escala trillonaria en hardware local o de gama alta mediante cuantizacion GGUF mixta con busqueda de precision guiada por divergencia KL medida. Se ofrecen dos builds: Mix-256G (232,9 GB, 1,72 bpw en expertos) y Mix-512G (492,2 GB, 3,72 bpw en expertos), pensados respectivamente para maquinas de 256 GB y 512 GB de memoria.

Su relevancia actual radica en que permite desplegar el modelo completo con llama.cpp, incluyendo proyector de vision (mmproj) y decodificacion especulativa mediante el drafter DSpark de Mistral, con una perdida de calidad medida y acotada frente al checkpoint original en FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion MLA y atencion dispersa top-2048 |
| Parametros totales | 1.049.357.365.536 (aprox. 1,05 billones) |
| Parametros activos | 52 mil millones por token |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | GGUF mixta: Mix-256G (1,72 bpw en expertos), Mix-512G (3,72 bpw en expertos); referencia Q8_0 del checkpoint FP8 oficial |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar |
| Licencia | mistral-ecosystem-open-weight-license |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 128 expertos enrutados (top-4) mas un experto compartido, lo que da 52B parametros activos sobre un total de 1,05 billones. Emplea atencion MLA (Multi-head Latent Attention) y atencion dispersa de estilo DeepSeek con seleccion top-2048, lo que permite sostener un contexto de 1M tokens con un coste de atencion reducido. Los expertos enrutados concentran el 98% de los pesos, por lo que la cuantizacion se concentra ahi.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base. En cuanto a esta publicacion GGUF, la innovacion tecnica es el esquema de precision mixta por grupos de capas de expertos, asignado mediante busqueda guiada por divergencia KL medida sobre texto retenido (no visto durante la busqueda). Segun el autor, a igual tamano de fichero ambos builds presentan menor KLD que los ficheros UD de unsloth: un 20% menos en el build de 233 GB y un 13% menos en el de 492 GB. La evaluacion se realizo contra un GGUF Q8_0 del checkpoint FP8 oficial, con prompts de UltraChat 200k, WildChat, Magicoder OSS-Instruct y OpenR1-Math, muestreo a temperatura 1.0 y top_p 0.95, y KLD contada sobre tokens del asistente en 64 ventanas de 2048 tokens.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento explicito con modo de pensamiento (`[THINK]`) y esfuerzo de razonamiento configurable (low / medium / high, segun la metodologia de evaluacion descrita).
- Generacion de codigo, con datos de evaluacion procedentes de Magicoder OSS-Instruct.
- Razonamiento matematico, evaluado con prompts de OpenR1-Math.
- Capacidades multilingues en once idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso, chino y arabe.
- Entrada de imagenes mediante el proyector de vision incluido (`mmproj`).
- Decodificacion especulativa con el drafter DSpark de Mistral, que segun el autor acelera la generacion entre 1,4 y 1,5 veces.
- Inferencia local con llama.cpp y compatibilidad con endpoints (tag `endpoints_compatible`).
- No se especifica en la informacion disponible soporte explicito de tool calling o function calling, ni de agentes multi-paso.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir arboles de codigo extensos, documentacion y trazas de error en una sola ventana para tareas de revision o refactorizacion.
- Asistencia de programacion en local: el build Mix-256G permite ejecutar el modelo completo en una maquina de 256 GB sin depender de APIs externas, util para equipos con requisitos de confidencialidad del codigo.
- Procesamiento de documentacion juridica o regulatoria multilingue: los once idiomas soportados y el contexto largo permiten resumir y cruzar contratos o expedientes extensos en espanol, frances, aleman o arabe dentro de la misma sesion.
- Razonamiento matematico y analisis tecnico: el modo de pensamiento con esfuerzo configurable permite ajustar el coste computacional segun la dificultad del problema, desde consultas rapidas hasta derivaciones paso a paso.
- Atencion al cliente automatizada multilingue: conversaciones multi-turno con historial largo gracias a la ventana de 1M tokens, desplegable en servidores propios con llama.cpp.
- Analisis de imagenes tecnicas: con el mmproj incluido, el modelo puede procesar capturas, diagramas o documentos escaneados junto con texto en la misma conversacion.
- Despliegue en servidores de 4 x H200 (Mix-512G) o 2 x H200 (Mix-256G): escenarios de inferencia por CPU o GPU mixta donde se requiere la maxima fidelidad al modelo original, con un 0,75% de incremento de perplejidad en el build grande.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de cuantizacion frente al checkpoint original, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K no estan publicados en la informacion disponible).

| Build | Memoria en uso | Descarga | Expertos | KLD (menor es mejor) | Top-1 | Perplejidad vs. original |
|---|---:|---:|---:|---:|---:|---:|
| Mix-256G | 232,9 GB | 232,9 GB | 1,72 bpw | 0,0975 | 91,6% | +8,7% |
| Mix-512G | 492,2 GB | 492,2 GB | 3,72 bpw | 0,0129 | 96,9% | +0,75% |

Segun el autor, a igual tamano de fichero ambos builds presentan menor KLD que los ficheros UD de unsloth: un 20% menos en 233 GB y un 13% menos en 492 GB, sobre texto retenido no visto durante la busqueda de precision.

## Requisitos de hardware

- VRAM/memoria estimada: 232,9 GB para Mix-256G y 492,2 GB para Mix-512G, segun el autor.
- Mix-512G cabe en un Mac de 512 GB, un servidor de 512 GB en CPU o 4 x H200.
- Mix-256G cabe en un Mac de 256 GB, un PC de 256 GB en CPU o 2 x H200.
- No cabe en GPUs de consumo individuales (RTX 4090, 24 GB) ni en configuraciones de 1 o 2 GPUs de consumo; requiere agregacion de memoria en CPU o multiplos de GPU de datacenter.
- Despliegue: llama.cpp (formato GGUF nativo); el tag `endpoints_compatible` sugiere compatibilidad con endpoints, aunque no se detallan integraciones con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: el autor indica una aceleracion de 1,4 a 1,5 veces con el drafter DSpark de decodificacion especulativa; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| orcarouter/Mistral-Large-4-1T-A52B-GGUF | 1,05 B | 52B | 1M | GGUF mixto | mistral-ecosystem-open-weight-license | KLD 0,0975 (256G) / 0,0129 (512G); vision y DSpark incluidos |
| unsloth/Mistral-Large-4-1T-A52B-GGUF | 1,05 B | 52B | 1M | GGUF UD | mistral-ecosystem-open-weight-license | Segun el autor, 20% y 13% mayor KLD a igual tamano de fichero |
| mistralai/Mistral-Large-4-1T-A52B (base) | 1,05 B | 52B | 1M | safetensors / FP8 | mistral-ecosystem-open-weight-license | Referencia original; requiere infraestructura de mayor escala |

No se dispone de datos de comparacion con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El build Mix-256G presenta un 8,7% mas de perplejidad que el original y solo un 91,6% de coincidencia en top-1; puede degradar tareas sensibles a la precision.
- El modelo base es de escala trillonaria: la inferencia exige al menos 256 GB de memoria agregada, lo que excluye GPUs de consumo.
- No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas presentadas miden fidelidad de cuantizacion, no capacidad.
- No se detalla en la informacion disponible el soporte de tool calling, function calling ni agentes multi-paso.
- La licencia mistral-ecosystem-open-weight-license no es una licencia de codigo abierto estandar; es necesario revisar sus terminos antes de un uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible para este modelo.
- La model card incluye contenido promocional de terceros (OrcaPod, OrcaCyber) ajeno a las capacidades del modelo.
- La evaluacion de calidad la realiza el propio publicador; no hay verificacion independiente de las cifras de KLD en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/orcarouter/Mistral-Large-4-1T-A52B-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B
- GGUF de referencia de unsloth: https://huggingface.co/unsloth/Mistral-Large-4-1T-A52B-GGUF
- OrcaRouter AI Gateway: https://www.orcarouter.ai
- OrcaRouter, catalogo de modelos: https://www.orcarouter.ai/models
- GitHub de Continuum AI Corp: https://github.com/Continuum-AI-Corp
- X (Twitter): https://x.com/OrcaRouter
- Discord: https://discord.gg/yAh6Tex6kx
