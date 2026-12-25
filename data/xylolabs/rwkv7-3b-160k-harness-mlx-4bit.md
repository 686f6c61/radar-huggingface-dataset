# Xylolabs/RWKV7-3B-160k-harness-MLX-4bit

## Resumen

Xylolabs/RWKV7-3B-160k-harness-MLX-4bit es una cuantización en 4 bits para MLX del modelo rwkv-org/RWKV7-3B-160k-harness, un modelo de 2,9B parámetros orientado a razonamiento, generación de código y uso de herramientas (function calling) dentro de harnesses agénicos. El modelo base es una RNN lineal de la familia RWKV-7 (clase `RWKV7ForCausalLM`), una arquitectura sin mecanismo de atención que mantiene un estado recurrente de coste de memoria constante O(1) y sustentada en `rwkv7-g1m-2.9b`, reduciendo la memoria KV típica de los transformers en contextos largos.

La versión publicada por Xylolabs convierte los pesos a safetensors en formato MLX y los cuantiza a 4 bits, dejando el tamaño del repositorio en 2,1 GB (2,06 GB en el cuadro comparativo de precisiones). Incluye un tokenizador propio (`hf_rwkv_tokenizer.py`, de rwkv-org) y el tokenizador/plantilla de chat que expone cuatro niveles de esfuerzo de razonamiento (`off`, `low`, `medium` y `high`; por defecto `medium`), documentado en la model card como etiquetas think.

Su relevancia ahora reside en la combinación de tres factores: es un modelo compacto con ventana de contexto de 160k tokens según el nombre del repositorio, puede ejecutarse en Apple Silicon vía mlx-lm con requisitos de memoria bajos, y ha sido evaluado específicamente en entornos agénicos reales (`pi` y `dsh`) con un 84,77 % de tasa de acierto acumulada en `avg@32`. La licencia Apache 2.0 y el soporte bilingüe inglés-chino lo hacen apto para despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (RNN lineal, `RWKV7ForCausalLM`), sin atención, con estado recurrente de tamaño constante |
| Parametros totales | 2,9B (modelo base); el repo referencia un 3B en el nombre |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 160k tokens según nomenclatura del repositorio; la model card indica que la KL no crece con la longitud hasta 64k tokens |
| Tipos de cuantizacion | 4 bits (este repo); existen variantes 6 bits y 8 bits en repositorios hermanos |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); requiere `--trust-remote-code` por el tokenizador `hf_rwkv_tokenizer.py` |

Otros parámetros técnicos del modelo base extraídos de la model card: 32 capas, `hidden_size=2560`, `num_heads=40`, `vocab_size=65536`, y aproximadamente 5,5 GiB en BF16.

## Arquitectura y entrenamiento

El modelo es una RNN lineal de la familia RWKV-7, sin mecanismo de atención. Cada paso mantiene un estado recurrente de tamaño fijo, por lo que el coste por token no crece con el contexto y la memoria dedicada a KV es nula. La model card del modelo base indica que está construido sobre `rwkv7-g1m-2.9b` y que ha sido ajustado posteriormente para razonamiento, codificación y uso de herramientas, con gains concretos sobre v1.0 en harnesses de agentes de programación (reducción superior al 65 % en errores de tool-call, según la card). Incluye soporte nativo de cuatro niveles de esfuerzo de razonamiento (`off`, `low`, `medium`, `high`) implementados en la plantilla de chat, además de compatibilidad con harnesses tipo `dsh` y `pi`: fusión automática de mensajes `user` consecutivos, intercambio `<tool_call>`/`<tool_response>` y preservación del razonamiento entre turnos.

Sobre el proceso de cuantización de este repositorio, la card de Xylolabs informa de que la conversión se realizó a partir del snapshot `a6d3a750c9` del modelo base y que la primera normalización se almacena en FP32, forzando a mlx-lm a mantener el estado recurrente en FP32. Los pesos no se han entrenado de nuevo: la serie cubierta en la tabla de precisión (8-bit, 6-bit y 4-bit) penas una degradación declarada en KL y en coincidencia top-1 respecto a BF16. La card indica que las pruebas se realizaron con mlx-lm 0.32.2 sobre CUDA (NVIDIA H200) y que aún no se han validado en Mac.

## Capacidades

- Generación de texto conversacional en inglés y chino con plantilla de chat.
- Razonamiento controlable mediante `reasoning_effort` en cuatro niveles: `off`, `low`, `medium` (por defecto) y `high`.
- Razonamiento matemático: GSM8K y MATH-500 con resultados publicados (ver sección de benchmarks).
- Generación de código y corrección de código: evaluado en HumanEval y en harnesses de agentes de programación (`pi`, `dsh`).
- Llamada a funciones y a herramientas (BFCL static/agentic/multi-turn y workloads `dsh`/`pi`).
- Soporte de agentes multi-turno con preservación de razonamiento entre turnos y fusión de mensajes `user`.
- Compatibilidad con harnesses OpenAI-compatible mediante la plantilla de chat incluida.
- Modelo recurrente: adecuado para secuencias largas con estado mantenido entre pasos (hasta 64k tokens evaluados).
- Idiomas en y zh; no se declaran otros.

## Casos de uso

- Agente de programación asistida: el modelo puede integrarse como backend de agentes tipo `pi` o `dsh` para leer código, escribir tests, editar ficheros y corregir fallos. La model card reporta 91,41 % en las cuatro tareas del harness `pi` y 78,12 % en las de `dsh` en `avg@32`, lo que lo hace competitivo como agente de intra-repo.
- Generación de código en producción con CI/CD: el soporte nativo de tool calling y la plantilla de chat compatible con llamadas estructuradas permiten invocar herramientas de build, ejecutar linters y abrir pull requests automatizadas dentro de pipelines.
- Asistentes de soporte al cliente multi-turno: la ventana de 160k tokens según nomenclatura y el estado recurrente O(1) permiten mantener sesiones largas con historial amplio sin el crecimiento de memoria KV de los transformers; además fusiona mensajes `user` consecutivos, lo que encaja con conversaciones interrumpidas.
- Razonamiento matemático de asistencia a operadores: para cálculos de tipo paso a paso (17×23 y similares) con `reasoning_effort` ajustable, se evita razonamiento superfluo en tareas simples y se activa `high` cuando hace falta.
- Herramientas de búsqueda y función en backoffice: BFCL static 70,92 % en `low` y 69,72 % en `medium` hacen viable el enrutamiento de llamadas a funciones en aplicaciones empresariales donde la imagen completa del esquema encaja en el prompt.
- Inferencia en local sobre Apple Silicon: es un modelo cuantizado para MLX consumible desde `mlx-lm`, apto para uso offline en estaciones de trabajo Mac con 2,1 GB de repositorio; útil para prototipos, notebooks y pruebas unitarias de modelos con datos sensibles que no deben salir del equipo.
- Prototipado de sistemas de agentes con integración de modelos: los cuantizados 4-bit/6-bit/8-bit permiten medir el trade-off exacto de precisión frente al coste en un harness ya existente, gracias a la tabla de KL y top-1 publicada.

## Benchmarks y rendimiento

Resultados publicados por la model card del modelo base (rwkv-org/RWKV7-3B-160k-harness). Configuración de muestreo unificada: `temperature=0.8, top_p=0.95`. Los suites estáticos reportan `avg@3` con desviación estándar; los harnesses de agentes reportan `avg@32` sobre 256 ejecuciones (8 tareas × 32).

| Benchmark | Nivel `low` | Nivel `medium` |
|---|---:|---:|
| GSM8K | 76,27 % ± 0,72 % | **78,06 % ± 1,07 %** |
| MATH-500 | 62,20 % ± 1,31 % | **63,20 % ± 1,11 %** |
| HumanEval (`pass@1`) | 55,89 % ± 2,54 % | **64,02 % ± 0,61 %** |
| BFCL-13 (Static) | 70,92 % ± 0,50 % | 69,72 % ± 0,80 % |
| BFCL Agentic (Memory) | 20,43 % | — |
| BFCL Multi-Turn | 6,75 % | — |
| `pi + dsh` overall (`avg@32`) | **84,77 %** (217/256) | **84,38 %** (216/256) |
| `pi` (4 tareas) | **91,41 %** | **91,41 %** |
| `dsh` (4 tareas) | **78,12 %** | 77,34 % |

Desglose de harnesses de agentes (`avg@32`, tareas de 32 ejecuciones):

| Harness | Tarea | `low` | `medium` |
|---|---|---:|---:|
| `pi` | `t1_read_bug` | 100,0 % (32/32) | 100,0 % (32/32) |
| `pi` | `t2_write_test` | 84,4 % (27/32) | **90,6 % (29/32)** |
| `pi` | `t3_edit_fix` | **81,2 % (26/32)** | 75,0 % (24/32) |
| `pi` | `t4_no_tool` | 100,0 % (32/32) | 100,0 % (32/32) |
| `dsh` | `t1_read_bug` | **96,9 % (31/32)** | **96,9 % (31/32)** |
| `dsh` | `t2_write_test` | **56,2 % (18/32)** | 53,1 % (17/32) |
| `dsh` | `t3_edit_fix` | 59,4 % (19/32) | **62,5 % (20/32)** |
| `dsh` | `t4_no_tool` | 100,0 % (32/32) | 96,9 % (31/32) |

Precisión de la cuantización 4-bit frente a BF16 (KL divergencia y coincidencia top-1, medido con mlx-lm en una NVIDIA H200):

| Variante | Tamaño | Own answers KL | top-1 | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8-bit | 3,25 GB | 0,00011 | 99,59 % | 0,00021 | 99,15 % | 0,00027 | 99,18 % |
| 6-bit | 2,72 GB | 0,00083 | 98,87 % | 0,00130 | 98,10 % | 0,00125 | 98,33 % |
| **4-bit (este repo)** | 2,06 GB | 0,01390 | 95,42 % | 0,02566 | 92,40 % | 0,02369 | 92,85 % |

La card afirma que la KL no crece con la longitud hasta 64k tokens.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 2,06 GB de pesos en 4 bits (el repositorio ocupa 2,1 GB); el estado recurrente se mantiene en FP32, lo que suma overhead menor. Recomendado planear al menos 4 GB de memoria disponible para inferencia con contexto largo y overhead del runtime.
- GPU recomendadas: el modelo base se validó en NVIDIA H200; no se publican cifras explícitas para A100, H100, RTX 4090 ni otras. La cuantización 4-bit es adecuada para RTX 3060/4060 o superiores con memoria suficiente, aunque no hay validación publicada.
- Apple Silicon: es el destino natural del formato MLX; la card advierte que solo se ha ejecutado en mlx-lm 0.32.2 con CUDA y no en Mac.
- Despliegue: `mlx-lm` es el runtime declarado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.
- El estado recurrente hace que el coste por paso sea constante en longitud, por lo que el throughput no degrada en función del contexto; sin embargo, no se publican cifras medidas de tokens/s.
- Requiere `--trust-remote-code` por `hf_rwkv_tokenizer.py`; si el entorno prohíbe código remoto, habrá que adoptar un tokenizador equivalente o revisar el script antes de desplegar.

## Comparativa con modelos similares

No hay datos comparativos de terceros publicados en la información disponible para esta cuantización. A modo de referencia, se comparan las variantes de la propia serie y el modelo base.

| Modelo | Parámetros | Contexto | Precisión (KL frente a BF16) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este repo: RWKV7-3B-160k-harness-MLX-4bit | 2,9B | 160k (según nombre del repo; KL estable hasta 64k) | 0,0139–0,0257 | Apache 2.0 | HF, MLX |
| Hermano 6-bit (Xylolabs) | 2,9B | ídem | 0,00083–0,00125 | Apache 2.0 | HF, MLX |
| Hermano 8-bit (Xylolabs) | 2,9B | ídem | 0,00011–0,00027 | Apache 2.0 | HF, MLX |
| Modelo base BF16 (rwkv-org/RWKV7-3B-160k-harness) | 2,9B | 160k | N/A (referencia) | Apache 2.0 | HF |

No se proporcionan resultados de benchmarks de modelos de terceros (p. ej. Qwen, Llama o PHI de tamaño similar) en la información suministrada, por lo que no se ofrece tabla cruzada.

## Limitaciones y advertencias

- Calidad de la cuantización: la 4-bit pierde entre 4 y 7 puntos porcentuales de coincidencia top-1 frente a BF16 (95,42 % en "own answers", 92,40 % en WikiText-2 y 92,85 % en held-out). Las cifras de benchmarks publicadas corresponden al modelo base, no a esta cuantización; en uso real la tasa de acierto será inferior.
- Estado recurrente en FP32: la primera normalización se mantiene en FP32, lo que implica que cualquier implementación que no respete esta condición puede degradar la precisión o la estabilidad de la KL.
- Validación incompleta en Mac: la card indica que el modelo ha corrido en mlx-lm sobre CUDA (H200) pero no en macOS; el formato MLX está diseñado para Apple Silicon, pero el comportamiento en Mac aún no se ha reportado.
- Código remoto: `--trust-remote-code` ejecuta un fichero Python del repositorio (`hf_rwkv_tokenizer.py`). Es un vector de riesgo si no se revisa; procede auditar el script antes de usarlo en entornos cerrados.
- Riesgo de alucinación: el propio comportamiento de un modelo de razonamiento con tools, más el hecho de que BFCL Multi-Turn (6,75 %) y BFCL Agentic Memory (20,43 %) son bajos, indica que el uso de herramientas en cadenas largas y con memoria persistente puede fallar. Conviene añadir validación en la capa de orquestación.
- Idiomas: solo inglés y chino. Existe riesgo de rendimiento degradado en español, idiomas de Europa del Este, árabe, etc.
- Sesgo potencial y contaminación de benchmarks: no publicados. No es posible afirmar nada porque la card no documenta composición de dataset, filtrado y demás.
- Licencia: Apache 2.0 en el repo, pero la procedencia de los pesos del modelo base y la licencia de los datos de entrenamiento no se detallan en la información disponible.
- Alucinación de herramientas: el 91–100 % en tareas `pi` y `dsh` con `no_tool` y `read_bug` indica robustez en tareas sencillas, pero `t2_write_test` y `t3_edit_fix` caen hasta el 56 % y 59 %, por lo que conviene no delegar tareas de edición compleja sin revisión humana o tests automáticos.
- La longitud de contexto nominal del repositorio (160k) se corresponde con el nombre; la card solo declara verificación de estabilidad de la KL hasta 64k tokens, no hasta 160k.
- No se han publicado tiempos de latencia, throughput ni consumo energético.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-4bit
- Modelo base: https://huggingface.co/rwkv-org/RWKV7-3B-160k-harness
- Variante 8-bit: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-6bit
- BENCHMARKS.md (en el repo del modelo): https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (en el repo del modelo): https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-4bit/blob/main/accuracy-by-size.csv
- Repositorio de assets de Xylolabs citado en la card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0 (texto en el repo): https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-4bit/blob/main/LICENSE (ruta referida en la card)
- Tokenizador remoto: https://huggingface.co/Xylolabs/RWKV7-3B-160k-harness-MLX-4bit/blob/main/hf_rwkv_tokenizer.py
