# tomas123123/Huihui-Qwen3.8-27B-abliterated-ninfer-v3

## Resumen

Huihui-Qwen3.8-27B-abliterated-ninfer-v3 es un artefacto de conversión de formato publicado por el usuario tomas123123. No contiene pesos entrenados de nuevo ni un motor de inferencia: es la conversión 1:1 del modelo huihui-ai/Huihui-Qwen3.8-27B-abliterated (una variante "abliterated", es decir, con los mecanismos de rechazo suprimidos, del Qwen/Qwen3.8-27B) a un contenedor propietario denominado NInfer v3, con cuantización mixta Q4/Q5/Q6/Q8 y empaquetado de componentes adicionales de decodificación especulativa (MTP, DFlash2 y un cabezal de propuesta de vocabulario).

El modelo base es un transformer híbrido de 64 capas que combina 16 capas de atención completa con 48 capas de atención lineal GDN (Gated DeltaNet), hidden de 5120, 24 cabezas de atención con 4 cabezas KV, vocabulario de 248.320 tokens y una capacidad posicional de 262.144 tokens. Incluye además una torre de visión de 27 capas (hidden 1152, patch 16). El contenedor resultante ocupa 19,03 GiB y declara 30,38 B de parámetros efectivos, de los cuales 27,78 B corresponden al cuerpo principal y el resto a los cabezales auxiliares.

Su relevancia es acotada y muy específica: demuestra un flujo de despliegue de un modelo de ~28 B con visión y contexto de 262K en una única RTX 3090 de 24 GB, usando cuantización mixta agresiva, decodificación especulativa y una gestión de memoria (kvmem) que permite expulsar la torre de visión a CPU. Es un artefacto de nicho, con 3 descargas y 0 likes en el momento de la consulta, y su utilidad depende por completo del motor externo ninfer-4090-windows, que no se distribuye en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.8-27B (hibrida: 16 capas de atencion completa + 48 capas GDN de atencion lineal) + torre de vision de 27 capas |
| Parametros totales | 30,38 B (27,78 B del cuerpo principal + cabezales MTP, DFlash2 y propuesta) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens logicos (ventana practica maxima probada: 163.840 con pool de 165.376) |
| Tipos de cuantizacion | Mixta interna: q4_g64_fp16, q5_g64_fp16, q6_g64_fp16, q8_g32_fp16, bf16, fp32; 5,38 bits por parametro medidos |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor propietario NInfer v3 (`.ninfer`), no safetensors ni GGUF |
| Tamano del artefacto | 20.437.521.664 bytes (19,03 GiB; payload 19,02 GiB) |
| Componentes incluidos | text + vision + mtp + dflash2 + proposal |
| Hidden size / cabezas | 5120 / 24 cabezas, 4 cabezas KV |
| Vocabulario | 248.320 tokens |
| Torre de vision | 27 capas, hidden 1152, patch 16 |
| Modelo base directo | huihui-ai/Huihui-Qwen3.8-27B-abliterated (BF16) |
| Modelo de arquitectura | Qwen/Qwen3.8-27B |
| Libreria | ninfer |
| SHA256 del artefacto principal | 8f6bb9af02642d9b18560b51569879a60d6a3568876e0f3f46e9076d3be5c48c |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer hibrido de la familia Qwen3.5: 64 capas en total, de las cuales 16 son de atencion completa y 48 son capas GDN (Gated DeltaNet) de atencion lineal, lo que reduce el coste de memoria y computo en contextos largos frente a un transformer denso equivalente. El hidden es de 5120 con 24 cabezas de atencion y 4 cabezas KV (GQA), vocabulario de 248.320 tokens y capacidad posicional de 262.144. La torre de vision anade 27 capas con hidden 1152 y patch de 16, integrada en el mismo contenedor sin necesidad de un mmproj externo.

Este repositorio no entrena nada. Segun la model card, la conversion aplica recompresion de los tensores de multiplicacion matricial a precisiones agrupadas de ggml (q4_g64, q5_g64, q6_g64, q8_g32) y mantiene en bf16/fp32 las normas, las proyecciones a/b y convoluciones de GDN, y los parametros `a_log` / `dt_bias`. La asignacion de precision es deliberada: los MLP gate-up van en Q4, las salidas de atencion y MLP down en Q5, y las embeddings y el cabezal de salida en Q8 (1,258 GiB cada uno), lo que segun el autor es la razon principal de que el modelo mantenga calidad frente a conversiones mas agresivas. El cabezal de propuesta se genera por poda a partir de un corpus de ranking (`ranking.train.counts.i64`) y solo se usa para `--lm-head-draft`.

La innovacion tecnica del artefacto no esta en los pesos sino en el empaquetado: incorpora tres mecanismos de decodificacion especulativa (un cabezal MTP de una capa en Q8, un modelo borrador DFlash2 de 5 capas y el cabezal de propuesta de vocabulario), todos ellos consumidos por el motor externo. No se realizo ninguna evaluacion cuantitativa de la divergencia de distribucion respecto al BF16 original (rel_l2 no medido), ni reentrenamiento, ni ajuste fino, ni evaluacion de alineacion o tasa de rechazo.

## Capacidades

- Generacion de texto conversacional multi-turno en chino e ingles.
- Razonamiento y escritura de texto largo, con soporte de contexto hasta 262.144 tokens logicos.
- Roleplay y escritura creativa, favorecidos por el caracter "abliterated" del modelo base (sin mecanismos de rechazo).
- Procesamiento de imagenes mediante la torre de vision integrada en el contenedor (entrada visual, no requiere mmproj separado).
- Decodificacion especulativa con tres rutas alternativas: cabezal MTP (`--spec mtp --draft-tokens N`), DFlash2 (`--spec dflash`) y propuesta de vocabulario (`--lm-head-draft`).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte explicito de modo de razonamiento extendido ni etiquetas think en la informacion disponible.
- No se documenta soporte de audio ni de otras modalidades distintas de texto e imagen.

## Casos de uso

- Despliegue de un modelo de ~28 B con vision en una unica GPU de consumo: el artefacto esta dimensionado para una RTX 3090 de 24 GB con la torre de vision en CPU, lo que permite montar un asistente multimodal local sin infraestructura de centro de datos.
- Procesamiento de documentos largos en chino o ingles: con 163.840 tokens de ventana practica y prefill medido de 130 a 268 t/s, es viable ingerir contratos, informes o expedientes completos y hacer preguntas sobre ellos en una sola pasada.
- Escritura creativa y roleplay sin restricciones de contenido: el modelo base abliterated elimina los mecanismos de rechazo, lo que lo hace adecuado para narrativa adulta o personajes con respuestas no filtradas, siempre que el operador asuma la responsabilidad de cumplimiento.
- Analisis de imagenes en local: la torre de vision permite describir capturas, diagramas o fotografias sin enviar datos a un servicio externo, relevante para entornos con requisitos de privacidad.
- Investigacion sobre decodificacion especulativa: al incluir tres cabezales alternativos en un mismo contenedor, sirve como banco de pruebas para medir tasas de aceptacion (documentadas entre 46,4% y 62,6%) y comparar estrategias MTP frente a DFlash2.
- Evaluacion de tecnicas de cuantizacion mixta: la asignacion por capas documentada (Q8 en embeddings y salida, Q4 en MLP gate-up, bf16 en normas) permite estudiar el impacto de la precision por tipo de tensor en modelos hibridos con atencion lineal.
- Servicio de chat local con API compatible OpenAI: el motor expone `base_url = http://127.0.0.1:19092/v1` con `model = qwen3.8-27b`, lo que facilita integrarlo en clientes existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son mediciones de inferencia en una RTX 3090 de 24 GB con el motor kvmem:

| Contexto de entrada | Tokens de salida | Prefill | Decode | Aceptacion especulativa |
|---:|---:|---:|---:|---|
| 148 | 97 | 88,5 t/s | 97,4 t/s | MTP 46,4% (65/140) |
| 57.712 | 347 | 157,9 t/s | 82,9 t/s | Mixta 62,6% (258/412) |
| 143.210 | 1.601 | 268,3 t/s | 45,9 t/s | Mixta 56,5% (1.123/1.986) |
| 144.703 (99% de acierto de cache) | 1.396 | 136,5 t/s | 46,0 t/s | Mixta 57,7% (977/1.694) |

Datos adicionales de despliegue: pesos del modulo de texto residentes en VRAM 16,7 GiB, tiempo de arranque 9,5 s, configuracion k8v4 para KV.

## Requisitos de hardware

- VRAM estimada: 16,7 GiB solo para los pesos del modulo de texto. El artefacto completo ocupa 19,03 GiB en disco.
- GPU probada: RTX 3090 de 24 GB (sm_86). Es la unica arquitectura validada por el autor; Ada (sm_89) y Blackwell (sm_100) no estan verificadas.
- Configuracion de 131.072 tokens de contexto: cabe en una RTX 3090 con `--kv-dtype k8v4` y `--spec mtp --draft-tokens 4`.
- Configuracion de 163.840 tokens de contexto (pool 165.376): requiere obligatoriamente `--vision-residency cpu`, porque con la torre de vision en GPU el sistema falla por 118 MiB de deficit de memoria. El autor reporta 5,02 GiB de runtime y 1,34 GiB libres en ese escenario.
- No cabe en GPU de consumo con menos de 24 GB en la configuracion documentada.
- Opciones de despliegue: exclusivamente el motor NInfer (`ninfer-serve-86.exe`, build sm_86 de la linea kvmem, repositorio Ambolio/ninfer-4090-windows). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que el formato `.ninfer` es propietario.
- Latencia y throughput: decode de 90 a 100 t/s en contextos cortos, degradando a 45 a 46 t/s con 140K o mas tokens de entrada; prefill entre 88 y 268 t/s segun el caso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-ninfer-v3 | 30,38 B (27,78 B cuerpo) | 262.144 logicos | Si (27 capas) | Apache-2.0 | NInfer v3 propietario, motor externo | Cuantizacion mixta a 5,38 bits; probado en RTX 3090 |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27,78 B | 262.144 | Si | Apache-2.0 | Safetensors BF16 | Modelo base directo; requiere ~56 GB en BF16 |
| Qwen/Qwen3.8-27B | 27,78 B | 262.144 | Si | Apache-2.0 (segun la cadena declarada) | Safetensors BF16 | Modelo de arquitectura original, con alineacion intacta |

No se dispone de datos de benchmarks que permitan comparar la calidad de este artefacto con las alternativas de la tabla; la comparacion se limita a parametros, contexto, licencia y requisitos de despliegue.

## Limitaciones y advertencias

- El artefacto solo ha sido validado en una RTX 3090 de 24 GB (sm_86). En Ada o Blackwell el comportamiento es desconocido.
- El motor de inferencia no se incluye en el repositorio; sin el build sm_86 de NInfer el archivo `.ninfer` no es utilizable. El formato es propietario y no hay convertidores alternativos documentados.
- La configuracion de 160K de contexto depende de dos trucos simultaneos (torre de vision en CPU y recorte del presupuesto de CUDA Graph); si falta uno, el arranque falla con error fatal por deficit de memoria.
- La torre de vision solo se ha ejecutado con residencia en CPU; no se ha medido el consumo de VRAM con la torre en GPU.
- El modelo base es "abliterated": se han suprimido los mecanismos de rechazo. No se ha realizado ninguna evaluacion de tasa de rechazo, seguridad o alineacion sobre este artefacto, y la model card lo etiqueta como `not-for-all-anchored` y `not-for-all-audiences`. El operador asume la responsabilidad de cumplimiento normativo.
- No se ha medido la divergencia de distribucion respecto al BF16 original (rel_l2 no evaluado); solo se garantiza la recodificacion de tensores por precision.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero es inherente a un modelo de ~28 B sin evaluacion especifica.
- Idiomas: solo chino e ingles declarados. El rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- La licencia Apache-2.0 del artefacto no exime de verificar las condiciones del modelo base y de la cadena de derivacion.
- El repositorio tiene 3 descargas y 0 likes, sin comunidad ni mantenimiento documentado; la fecha de creacion declarada (2026-12-01) es posterior a la de esta consulta y conviene tratarla con cautela.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico, lo que limita su uso en pipelines automatizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tomas123123/Huihui-Qwen3.8-27B-abliterated-ninfer-v3
- Modelo base directo: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Modelo de arquitectura original: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor de inferencia NInfer (build sm_86): https://github.com/Ambolio/ninfer-4090-windows
