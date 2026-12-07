# orphytype/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-kestrel

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-kestrel es un paquete de pesos pre-cuantizados y empaquetados para el runtime kestrel, orientado a la inferencia del modelo Qwen4-35B-A3B sobre GPUs Intel Arc de arquitectura Alchemist (acm_g10) y Battlemage (bmg_g21/bmg_g31). No se trata de un modelo entrenado desde cero, sino de una distribución derivada que combina la cuantización GSQ-RCO de ISTA-DASLab con un parche multilingüe LoRA de LPFchan, todo ensamblado en un layout binario optimizado para Direct I/O, DMA por PCIe y las instrucciones XMX DPAS de Intel.

El modelo subyacente, Qwen4-35B-A3B, es un transformer de tipo Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, desarrollado por el equipo Qwen. La variante GSQ-RCO aplica una cuantización de tipo IQ3_XXS que, según el autor, recupera el 100,2% del rendimiento en BF16 en benchmarks como AIME25, GPQA-Diamond, LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE.

La relevancia de este paquete es doble: por un lado, demuestra que es posible ejecutar un MoE de 35B en una GPU de consumo como la Intel Arc B580 de 12 GB mediante una gestión agresiva de la memoria (expertos en VRAM y RAM, con una tasa de acierto en L1 del 74,2%); por otro, integra una corrección multilingüe que elimina las filtraciones entre escrituras (hanzi y latinas) en más de 60 idiomas sin coste adicional de latencia ni VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con componentes SSM e indexer segun los nombres de matrices del layout |
| Parametros totales | 35.000 millones (aproximado, segun el nombre del modelo base) |
| Parametros activos | aproximadamente 3.000 millones (segun el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (base), Q4_0_XE2 (expertos enrutados), Q8_0_XE2 (proyecciones densas), F32 (routers), BF16 (embeddings de tokens) |
| Idiomas soportados | mas de 60 idiomas (segun el parche Multilingual-Fix LoRA v3.1) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado en layout universal para kestrel (21.676.580.864 bytes / 20,19 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts. El layout de este paquete revela componentes propios de una arquitectura hibrida: ademas de las proyecciones de atencion y los expertos compartidos, incluye matrices denominadas ssm_alpha y ssm_beta (sugiriendo capas de espacio de estados), un indexer y matrices ple_key/ple_value asociadas a un shard PLE/N-gram complementario. Los routers se conservan en F32 exacto para no degradar la seleccion de expertos, mientras que los expertos enrutados se cuantizan a Q4_0_XE2 con alineacion a 4K para permitir Direct I/O y DMA sin copias intermedias.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La innovacion tecnica destacable de este paquete es el pipeline de cuantizacion: el parche Multilingual-Fix LoRA v3.1 (rango 37, escala 1.0) se fusiona directamente en output.weight en FP32 antes de la cuantizacion a Q8_0_XE2, lo que elimina las filtraciones entre escrituras sin anadir latencia ni VRAM. Ademas, la cuantizacion GSQ-RCO de ISTA-DASLab reporta una recuperacion del 100,2% del rendimiento BF16 en los benchmarks citados.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento matematico y cientifico: el autor reporta evaluacion en AIME25 y GPQA-Diamond.
- Generacion de codigo: evaluado en LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE.
- Capacidades multilingues ampliadas: el parche v3.1 corrige filtraciones entre escrituras (hanzi y latinas) en mas de 60 idiomas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.
- Shard PLE/N-gram complementario (Qwen4-35B-A3B-ngram-Q8_0.gguf) para decodificacion asistida por n-gramas.

## Casos de uso

- Inferencia local en GPU Intel Arc de consumo: el paquete esta disenado para ejecutarse en una Arc B580 de 12 GB con el runtime kestrel, lo que permite desplegar un MoE de 35B en hardware de gama media mediante la gestion de expertos en VRAM y RAM (100% de expertos en VRAM+RAM segun el autor).
- Asistencia de codigo en estaciones de trabajo con GPU Intel: el modelo base ha sido evaluado en LiveCodeBench v6 y Terminal-Bench 2.1, por lo que es adecuado para autocompletado, generacion de tests y tareas de terminal en entornos de desarrollo con hardware Intel.
- Razonamiento matematico y cientifico en local: los resultados reportados en AIME25 y GPQA-Diamond lo sitúan como candidato para resolucion de problemas y analisis tecnico sin depender de la nube.
- Procesamiento multilingue en produccion: gracias al parche Multilingual-Fix v3.1, es adecuado para traduccion, resumen y generacion en mas de 60 idiomas sin filtraciones entre escrituras, algo critico en aplicaciones con mezcla de hanzi y alfabeto latino.
- Despliegue en entornos con requisitos de soberania de datos: al ser un paquete Apache 2.0 ejecutable en local, encaja en escenarios donde no se permite enviar datos a APIs externas.
- Evaluacion y benchmarking de hardware Intel: el layout universal y las metricas de prefill/decode publicadas lo convierten en una referencia util para medir el rendimiento de Arc Alchemist y Battlemage en cargas MoE.
- Prototipado de agentes con decodificacion asistida: el shard N-gram complementario permite experimentar con decodificacion especulativa o asistida por n-gramas en pipelines de generacion.

## Benchmarks y rendimiento

Rendimiento de inferencia reportado por el autor (Intel Arc B580 12 GB, prompt de 4096 tokens + 128 de decodificacion, SealKV K4V2):

| Metrica | Valor |
|---|---|
| Prefill (pp4096) | 1.230,3 tok/s (3,33 s) |
| Decode (tg128) | 43,1 tok/s |
| Acierto en L1 VRAM | 74,2% |
| Expertos en VRAM+RAM | 100,0% (3.003 en L1 + 7.237 fijados en L2) |

Recuperacion de calidad reportada por el autor frente a BF16: 100,2% en AIME25, GPQA-Diamond, LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE. No se han publicado resultados numericos detallados por benchmark en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 20,19 GiB, pero el diseno permite ejecutarlo en una GPU de 12 GB (Arc B580) manteniendo parte de los expertos en RAM del sistema.
- GPU recomendadas: Intel Arc Alchemist (acm_g10) y Battlemage (bmg_g21, bmg_g31). El runtime kestrel esta orientado especificamente a estas arquitecturas.
- GPU de consumo: si, cabe en Intel Arc B580 de 12 GB segun el benchmark del autor. No se ha validado en GPUs NVIDIA o AMD en la informacion disponible.
- Opciones de despliegue: runtime kestrel (kestrel.exe pull / kestrel.exe serve). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill de 1.230,3 tok/s y decode de 43,1 tok/s en Arc B580 con el prompt y configuracion indicados.
- Almacenamiento: se requiere el paquete de 20,19 GiB mas el shard N-gram adicional de 20,27 GiB si se usa la decodificacion asistida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-kestrel | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face (kestrel) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables de otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete altamente especializado: el layout esta disenado exclusivamente para el runtime kestrel y GPUs Intel Arc Alchemist/Battlemage; no es un GGUF generico cargable en llama.cpp u otros motores.
- Dependencia de hardware concreto: el rendimiento reportado (43,1 tok/s en decode) se ha medido en una Arc B580 de 12 GB; en otras GPUs el comportamiento puede diferir sustancialmente.
- Requiere RAM del sistema: para mantener el 100% de los expertos accesibles, parte de ellos residen en RAM, por lo que el rendimiento depende del ancho de banda de memoria del sistema.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni tasas de alucinacion en la informacion disponible.
- Sesgos: no se han documentado sesgos conocidos en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible; el soporte multilingue se limita a los mas de 60 idiomas del parche, sin listado detallado.
- Licencia: Apache 2.0, lo que permite uso comercial, pero se heredan las condiciones de los tres componentes base (Qwen4-35B-A3B, GSQ-RCO y Multilingual-Fix LoRA v3.1).
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-07), por lo que no hay validacion independiente de los resultados reportados.
- El shard N-gram adicional anade 20,27 GiB de almacenamiento si se utiliza la decodificacion asistida.

## Enlaces

- Hugging Face: https://huggingface.co/orphytype/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-kestrel
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Parche Multilingual-Fix LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Shard N-gram: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/blob/main/ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf
- Runtime kestrel: https://github.com/orphytype/kestrel
