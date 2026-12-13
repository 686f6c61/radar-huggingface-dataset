# WonseokJayJung/ZERA-35B-GGUF

## Resumen

ZERA v1 · 35B es un modelo de lenguaje en formato GGUF publicado por WonseokJayJung bajo la marca CONNECT AI LAB, derivado por cuantizacion y ajuste fino del modelo base AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF. Se presenta como un modelo orientado a agentes locales ("local guardian shield") con enfasis en tool calling, operaciones autonomizadas y despliegue soberano en hardware propio. La nomenclatura del autor indica una arquitectura de mezcla de expertos (MoE) con 35B de parametros totales y 3B activos por token, aunque el dato real de parametros del repositorio en safetensors asciende a 56.376.690.560.

El modelo se distribuye exclusivamente en formato GGUF cuantizado, con un tamano de repositorio de 35,4 GB y una variante principal IQ4_XS de aproximadamente 33 GiB. Incluye una LoRA de reparacion (ZERA-35B-Repair-LoRA) pensada para cargarse junto al modelo base en llama-server, lo que sugiere un proceso de ajuste posterior sobre la cuantizacion para corregir comportamientos degradados.

Su relevancia actual radica en la combinacion de licencia Apache-2.0, soporte declarado de coreano e ingles, y un conjunto de suites de evaluacion propias (ELDO, OPCT) orientadas a politicas de seguridad y operaciones en vivo. No obstante, la ausencia de benchmarks estandar y de documentacion tecnica detallada limita seriamente su evaluacion objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun nomenclatura 35B-A3B del autor; detalles no disponibles |
| Parametros totales | 56.376.690.560 (safetensors); el autor declara 35B en la nomenclatura |
| Parametros activos | 3B (segun nomenclatura A3B del autor) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server de la model card) |
| Tipos de cuantizacion | IQ4_XS (aproximadamente 33 GiB); otras variantes no disponibles |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF; incluye LoRA de reparacion en GGUF (ZERA-35B-Repair-LoRA) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la nomenclatura MoE 35B-A3B, que sugiere un transformer con mezcla de expertos y aproximadamente 3B de parametros activos por token. El modelo deriva de AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, un modelo sin censura basado en la familia Qwen, del que no se aportan datos sobre composicion del dataset, numero de tokens de entrenamiento ni proceso de alineacion (RLHF/DPO).

El pipeline declarado consiste en cuantizacion con imatrix (segun los tags del repositorio) y la aplicacion de una LoRA de reparacion especifica, lo que indica un ajuste posterior sobre el modelo cuantizado para recuperar capacidades o corregir comportamientos. No se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. La model card menciona etiquetas think de forma indirecta a traves del ecosistema del modelo base, pero no se especifica su funcionamiento.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Tool calling y function calling, segun los tags del repositorio y el enfasis de la model card en agentes.
- Operacion como agente local con razonamiento multi-paso, orientado a tareas de automatizacion y "autonomous company".
- Integracion con endpoints compatibles (tag endpoints_compatible), lo que facilita su uso con APIs tipo OpenAI.
- Capacidades de vision mediante un adaptador separado (ZERA-Vision-LoRA), no integrado en estos pesos.
- Evaluacion declarada en politicas de seguridad y paradas falsas (false stops) mediante las suites ELDO y OPCT.
- No se documentan capacidades explicitas de matematicas avanzadas, generacion de codigo de proposito general ni audio.

## Casos de uso

- Agentes locales de automatizacion: el modelo puede ejecutar flujos multi-paso con tool calling en un servidor llama.cpp propio, aprovechando la licencia Apache-2.0 y el formato GGUF para despliegue sin dependencia de la nube.
- Asistente conversacional bilingue coreano-ingles: adecuado para atención a usuarios en ambos idiomas con una ventana de 32.768 tokens que permite mantener contexto de conversacion prolongado.
- Automatizacion de operaciones web (Live DOM): la model card referencia una suite de evaluacion sobre DOM en vivo, lo que sugiere uso en tareas de interaccion con interfaces web y extraccion de informacion estructurada.
- Filtrado y aplicacion de politicas de seguridad: las suites ELDO Policy Bench estan orientadas a verificar que el agente respeta reglas definidas, util para guardarrailes en entornos corporativos.
- Despliegue soberano en hardware propio: pensado para organizaciones que requieren que los datos no salgan de su infraestructura, con inferencia en GPU consumer o servidor local.
- Prototipado de agentes con endpoints compatibles: al exponer una API compatible con OpenAI, se puede integrar en frameworks de agentes existentes sin reescribir el codigo de integracion.
- Experimentacion con modelos sin censura: el base Uncensored permite explorar casos de uso creativos o de investigacion que otros modelos rechazan, con la cautela que ello implica.

## Benchmarks y rendimiento

Los unicos resultados publicados son suites propias del autor, sin comparacion con modelos de referencia ni metodologia detallada:

| Suite | Resultado | Paradas falsas |
|---|---|---|
| ELDO Policy Bench | 8/8 (100%) | 0 |
| Live DOM ZERA-ELDO-Bench | 12/12 (100%) | 0 |
| OPCT x ELDO Live Ops | 13/13 PASS | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 33 GiB para la cuantizacion IQ4_XS, mas overhead de contexto y cache KV; con 32.768 tokens de contexto el consumo real puede superar los 36-40 GiB.
- GPU recomendadas: A100 80GB, H100, o configuraciones multi-GPU consumer (por ejemplo, dos RTX 4090 de 24 GB) para repartir los pesos.
- No cabe en una unica GPU consumer de 24 GB en la cuantizacion principal; requeriria cuantizaciones mas agresivas no publicadas o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp / llama-server (con carga explicita de la LoRA de reparacion), Ollama mediante `ollama run hf.co/WonseokJayJung/ZERA-35B-GGUF:IQ4_XS`, y descarga directa con `hf download`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZERA v1 35B | 56,4B totales / 3B activos (declarado) | 32.768 | Apache-2.0 | GGUF | Derivado de Qwen4-35B-A3B sin censura, con LoRA de reparacion |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B-A3B (declarado) | no disponible | no disponible | GGUF | Modelo base directo del que deriva ZERA |
| Modelos MoE de clase 30-40B con 3B activos (familia Qwen) | 30-40B totales / 3B activos | 32.000-128.000 | Apache-2.0 en variantes abiertas | safetensors, GGUF | Referencia generica de la categoria; datos concretos no disponibles |

No se dispone de informacion suficiente para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Ausencia total de benchmarks estandar: las unicas metricas son suites propias del autor, sin metodologia publica ni comparacion externa.
- Discrepancia entre parametros declarados (35B) y parametros reales en safetensors (56,4B), lo que genera dudas sobre la arquitectura y el conteo de expertos.
- Modelo base sin censura: mayor riesgo de generar contenido inapropiado, ofensivo o inseguro; requiere guardarrailes adicionales en produccion.
- Solo dos idiomas declarados (coreano e ingles); el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- La dependencia de una LoRA de reparacion separada indica que la cuantizacion base puede presentar degradacion si se usa sin ella.
- Riesgo de alucinacion no cuantificado; sin datos de evaluacion de veracidad.
- El repositorio tiene 0 descargas y 1 like, sin validacion por parte de la comunidad.
- Aunque la licencia es Apache-2.0, el modelo base sin censura puede plantear riesgos legales y reputacionales en despliegues comerciales sin moderacion.
- Fecha de creacion futura (2026-12-13) en los metadatos, lo que sugiere posibles inconsistencias en la publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/WonseokJayJung/ZERA-35B-GGUF
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo relacionado Connect-C1: https://huggingface.co/WonseokJayJung/Connect-C1-0.8B-v0.1-GGUF
- Adaptador de vision: https://huggingface.co/WonseokJayJung/ZERA-Vision-LoRA
- Sitio del autor: https://www.ezerai.xyz
- Checksums: ./SHA256SUMS.txt (incluido en el repositorio)
