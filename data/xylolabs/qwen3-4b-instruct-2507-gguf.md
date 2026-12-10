# Xylolabs/Qwen3-4B-Instruct-2507-GGUF

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen3-4B-Instruct-2507, desarrollado por el equipo Qwen de Alibaba y redistribuido por Xylolabs en formato optimizado para llama.cpp. El modelo base es un transformer denso de 4.022 millones de parametros (4B) afinado para instrucciones, que resuelve tareas de generacion de texto, razonamiento y codigo en entornos con recursos limitados. Su relevancia actual radica en que permite ejecutar un modelo de la familia Qwen3 en hardware de consumo (GPU consumer o CPU) manteniendo una calidad cercana a la del original en BF16.

El repositorio incluye un amplio espectro de cuantizaciones, desde Q8_0 (4,28 GB) hasta IQ1_S (1,05 GB), con metricas de fidelidad publicadas (KL divergence y top-1 agreement) frente a la referencia BF16. Esto lo convierte en una opcion practica para despliegues en local, prototipado rapido y pipelines donde el coste de VRAM es critico.

La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial. El contexto nativo del modelo base es de 262.144 tokens, aunque en la configuracion de ejemplo del autor se limita a 32.768 tokens por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (modelo base); 32.768 en el ejemplo de llama-server |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ1_M, IQ1_S, Q3_K_M, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 4B parametros perteneciente a la familia Qwen3. La variante "Instruct-2507" corresponde a un ajuste fino supervisado y de preferencias sobre el modelo preentrenado, orientado a seguir instrucciones y mantener conversaciones multi-turno. La model card del repositorio GGUF no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion corresponde al modelo base y no se reproduce aqui.

La innovacion principal de este repositorio no esta en la arquitectura, sino en el proceso de cuantizacion: Xylolabs aplica tecnicas de Full-Hessian Block-OBS e Intra-Block GPTQ (segun la actualizacion del 2026-12-06 para Q8_0) y publica matrices de importancia (imatrix) para las cuantizaciones IQ. El resultado son ficheros con una fidelidad medible frente a la referencia BF16, con metricas de KL divergence y top-1 agreement por cada cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instruct.
- Razonamiento y resolucion de problemas de complejidad media.
- Generacion de codigo y asistencia en tareas de programacion.
- Matematicas y calculo simbolico basico.
- Soporte de tool calling / function calling (heredado del modelo base Qwen3-Instruct).
- Capacidades de agente y razonamiento multi-paso.
- Capacidades multilingues (heredadas del modelo base; no se detalla la lista de idiomas en la model card).
- Compatible con endpoints (tag `endpoints_compatible`).
- Modo conversacional (`conversational`).

## Casos de uso

- Asistente local en portatil o estacion de trabajo: con la cuantizacion Q4_K_M (2,50 GB) el modelo cabe en una GPU consumer con 4-6 GB de VRAM y permite conversaciones fluidas sin conexion.
- Generacion de codigo en IDE: la variante Q5_K_M (2,89 GB) ofrece un equilibrio entre calidad y huella de memoria, adecuada para autocompletado y explicacion de codigo en local.
- Atencion al cliente automatizada: con hasta 32.768 tokens de contexto en la configuracion de ejemplo, puede gestionar conversaciones multi-turno con historial largo en un servidor modesto.
- Prototipado de agentes con tool calling: el modelo base soporta function calling, por lo que puede integrarse en pipelines de agentes que invocan APIs externas.
- Despliegue en CPU: las cuantizaciones IQ2/IQ1 (1,05-1,67 GB) permiten ejecutar el modelo en servidores sin GPU, utiles para entornos de bajo coste o edge.
- Educacion e investigacion: la publicacion de metricas de fidelidad por cuantizacion permite estudiar el impacto de la compresion en la calidad, util para trabajos academicos sobre cuantizacion.
- Generacion de documentacion tecnica: con Q6_K (3,31 GB) se obtiene una fidelidad del 96,83% en top-1 frente a BF16, suficiente para redaccion asistida de documentacion.
- Clasificacion y extraccion de informacion: tareas de procesamiento de lenguaje natural en lote donde el throughput importa mas que la latencia.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cada cuantizacion frente a la referencia BF16 del modelo base, medidas con llama.cpp sobre chunks de 512 tokens (wiki 40, chat 20, held 20).

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,28 GB | 0,001135 | 97,98% | 0,001029 | 98,41% | 0,001171 | 98,33% |
| Q6_K | 3,31 GB | 0,003562 | 96,83% | 0,003293 | 97,08% | 0,004247 | 96,92% |
| Q5_K_M | 2,89 GB | 0,008654 | 95,78% | 0,007662 | 96,33% | 0,008508 | 96,00% |
| Q4_K_M | 2,50 GB | 0,025232 | 93,22% | 0,025308 | 93,20% | 0,028534 | 92,49% |
| Q4_K_S | 2,38 GB | 0,029255 | 92,78% | 0,029378 | 92,65% | 0,033345 | 91,88% |
| IQ4_XS | 2,27 GB | 0,034747 | 91,75% | 0,031469 | 92,41% | 0,038051 | 91,33% |
| Q3_K_M | 2,08 GB | 0,091507 | 86,67% | 0,095613 | 87,41% | 0,122130 | 84,41% |
| Q2_K | 1,67 GB | 0,318030 | 76,89% | 0,299582 | 78,16% | 0,425826 | 70,82% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible de este repositorio; las metricas anteriores miden fidelidad de cuantizacion, no capacidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~1,1 GB (IQ1_S) hasta ~4,3 GB (Q8_0), mas overhead de contexto.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM para cuantizaciones Q4-Q6; A100/H100 no son necesarias pero permiten mayor throughput.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4070 (12 GB) o superiores, con cuantizaciones Q4_K_M o superiores.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, y cualquier runtime compatible con GGUF; el ejemplo del autor usa `llama-server -m ... --jinja -ngl 99 -c 32768`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Requiere llama.cpp `caea914e9d05153aa32b96a846dca543e7cb16be` o superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-GGUF | 4B | 262.144 (base) | Apache 2.0 | GGUF en HF | Cuantizaciones con metricas de fidelidad publicadas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | 262.144 | Apache 2.0 | Safetensors en HF | Modelo original en BF16 |
| Otras cuantizaciones de Qwen3-4B (bartowski, lmstudio-community, mradermacher, unsloth) | 4B | 262.144 | Apache 2.0 | GGUF en HF | Mencionadas en la model card; el autor las incluye en su BENCHMARKS.md |

No se dispone de datos de rendimiento comparativo en tareas (benchmarks) para establecer una comparativa de capacidad frente a modelos de otros desarrolladores.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (IQ3_M, IQ2_*, IQ1_*) degradan notablemente la fidelidad: Q2_K baja al 76,89% de top-1 en WikiText-2 y al 70,82% en held-out. El propio autor las etiqueta como "for memory-limited use".
- Riesgo de alucinacion inherente a los modelos de 4B; no se han publicado evaluaciones de factualidad en este repositorio.
- Sesgos conocidos: no disponibles en la informacion proporcionada; dependen del modelo base Qwen3.
- Limitaciones de idioma: la model card no detalla los idiomas soportados; el rendimiento fuera de ingles y chino puede ser inferior.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE del repositorio y la licencia del modelo base.
- El contexto de 32.768 tokens del ejemplo es una configuracion practica, no el maximo del modelo base (262.144); ampliarlo incrementa el consumo de VRAM.
- Las cuantizaciones marcadas como "pending" en la tabla de ficheros pueden no estar completamente validadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-GGUF/blob/main/BENCHMARKS.md
- Repositorio Xylolabs (GitHub): https://github.com/XylolabsInc/tensix-bfp-gptq
