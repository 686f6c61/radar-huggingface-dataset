# RedHatAI/Inkling-2-Mini-speculator.dflash2

## Resumen

Inkling-2-Mini-speculator.dflash2 es un modelo borrador (draft model) para decodificación especulativa publicado por RedHatAI, diseñado específicamente para acelerar la inferencia del modelo verificador `thinkingmachines/Inkling-2-Mini` en vLLM. No es un modelo de propósito general: su función es proponer bloques de tokens candidatos que el verificador valida en paralelo, reduciendo la latencia por token generado sin alterar la distribución de salida del modelo base.

El modelo emplea el método DFlash2, implementado a través de la librería Speculators del proyecto vLLM. Consta de 3 capas decoder densas con 385,8 millones de parámetros en BF16, atención con 24 cabezas de consulta y 8 cabezas KV (head dimension 128), hidden size de 2.304 y FFN de 9.216. Genera bloques de borrador de tamaño 8 con muestreo de ancla y un selector de candidatos de rango 256 con top 16.

Su relevancia práctica es directa: los datos publicados muestran longitudes de aceptación de 5,43 tokens en GSM8K y 4,56 en promedio en contextos largos de hasta más de 1 millón de tokens, lo que se traduce en ganancias de throughput significativas al servir Inkling-2-Mini en producción con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (3 capas) para decodificación especulativa DFlash2 |
| Parametros totales | 385.819.392 (385,8 M) en BF16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como límite propio; depende del verificador (evaluado con prompts de hasta 1.196.481 tokens y límite experimental de 1.204.224 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible (heredados del verificador Inkling-2-Mini) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería `speculators`, con `custom_code`) |

Detalles adicionales de arquitectura publicados en la model card:

| Componente | Valor |
|---|---|
| Capas | 3 capas decoder densas |
| Atención | 24 query heads, 8 KV heads, head dimension 128 |
| Hidden size / FFN | 2.304 / 9.216 |
| Input | Verifier capture IDs `[0, 41, 42, 47, 48]` |
| Draft block | Tamaño 8, con anchor sampling habilitado |
| Candidate selector | Rank 256, top 16 candidatos |
| Vocabulario | 201.024 entradas, mask token ID 200058 |

## Arquitectura y entrenamiento

El modelo es un drafter de 3 capas densas que opera como cabezal especulativo sobre las activaciones capturadas del verificador (identificadas por los IDs `[0, 41, 42, 47, 48]`). En cada paso de verificación propone un bloque de hasta 8 tokens candidatos, seleccionados mediante un mecanismo de candidate selector de rango 256 con top 16 candidatos y muestreo de ancla. La verificación se realiza con muestreo de rechazo estándar y método de muestreo probabilístico del borrador, según la configuración de ejemplo para vLLM.

El entrenamiento se realizó con la librería Speculators de vLLM, que estandariza la creación y el despliegue de modelos especulativos para el servidor vLLM. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La integración con vLLM se activa mediante `--speculative-config` con `"method":"dflash"` y el checkpoint del drafter; vLLM selecciona DFlash2 a partir de la configuración del checkpoint.

## Capacidades

- Decodificación especulativa para el verificador `thinkingmachines/Inkling-2-Mini`: propone bloques de hasta 8 tokens por paso de verificación.
- Aceptación por posición decreciente y documentada: en GSM8K, 87,96 % en la posición 1 y 30,73 % en la posición 8; en HumanEval, 81,91 % y 18,70 % respectivamente.
- Funcionamiento en contextos largos: aceptación estable (longitud de aceptación agrupada de 4,558) en prompts de 4K hasta más de 1M de tokens en MRCR 8-needle.
- Compatibilidad con el reasoning parser `inkling` de vLLM y con el modo de razonamiento del verificador (etiquetas think gestionadas por el verificador).
- Soporte de métricas por petición mediante `--per-request-spec-decode-metrics summary`.
- No es un modelo de generación autónoma: no tiene capacidades propias de tool calling, agentes, visión o audio; todas ellas dependen del verificador.

## Casos de uso

- Servicio de inferencia de Inkling-2-Mini con vLLM en producción: configurar `--speculative-config` con `method: dflash` y este checkpoint para reducir la latencia por token generado. La aceptación media de 4,56 tokens en contextos largos y de 5,43 en GSM8K justifica el uso en despliegues con carga sostenida.
- Razonamiento matemático de alto throughput: en GSM8K la longitud de aceptación alcanza 5,4254 con 55,32 % de aceptación de borrador; en Math500, 4,4385 con 42,98 %. Adecuado para pipelines de resolución de problemas matemáticos por lotes.
- Generación de código asistida: en HumanEval la aceptación es 42,01 % (longitud 4,3609) y en MBPP 42,95 % (longitud 4,4364), lo que permite acelerar asistentes de código que sirvan Inkling-2-Mini como verificador.
- Procesamiento de documentos largos y RAG: en SPEED-Bench RAG la aceptación es 36,96 % (longitud 3,9570) y en Summarization 36,53 % (longitud 3,9225); además, la aceptación se mantiene por encima de 4,5 en prompts de 128K a 1M de tokens, lo que lo hace apto para resúmenes y QA sobre documentos extensos.
- Evaluación comparativa de métodos especulativos: el modelo sirve como referencia reproducible para medir aceptación por posición y longitud de aceptación en benchmarks como SPEED-Bench, MT-Bench, GSM8K, HumanEval, Math500 y MBPP.
- Despliegue con concurrencia moderada: la configuración de referencia usa `--max-num-seqs 128`, `--max-num-batched-tokens 8192` y `--gpu-memory-utilization 0.88`; para las ejecuciones públicas de aceptación se recomienda `num_speculative_tokens` de 8 y `--max-num-seqs` de 64 con 32 clientes concurrentes.
- Ajuste de políticas de verificación adaptativa: el parámetro `enable_adaptive_verification` permite experimentar con verificación adaptativa frente a la verificación estándar, útil para calibrar el equilibrio entre throughput y coste de verificación.

## Benchmarks y rendimiento

Los datos publicados corresponden a métricas de aceptación de la decodificación especulativa, no a benchmarks de calidad del modelo (el drafter no genera respuestas finales).

Aceptación por posición en benchmarks públicos (80 conversaciones por benchmark; MT-Bench con dos turnos por conversación, 160 peticiones):

| Benchmark | Peticiones | Longitud de aceptación | Aceptación de borrador | Pos 1 | Pos 2 | Pos 3 | Pos 4 | Pos 5 | Pos 6 | Pos 7 | Pos 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GSM8K | 80 | 5,4254 | 55,32 % | 87,96 % | 76,13 % | 65,83 % | 56,38 % | 48,16 % | 41,43 % | 35,92 % | 30,73 % |
| HumanEval | 80 | 4,3609 | 42,01 % | 81,91 % | 64,58 % | 50,43 % | 39,79 % | 32,13 % | 26,41 % | 22,13 % | 18,70 % |
| Math500 | 80 | 4,4385 | 42,98 % | 82,26 % | 65,45 % | 52,25 % | 42,18 % | 34,01 % | 27,82 % | 22,22 % | 17,65 % |
| MBPP | 80 | 4,4364 | 42,95 % | 83,17 % | 66,36 % | 52,63 % | 41,78 % | 33,39 % | 26,80 % | 21,76 % | 17,74 % |
| MT-Bench | 160 | 3,3689 | 29,61 % | 75,04 % | 52,90 % | 36,33 % | 25,19 % | 18,02 % | 12,96 % | 9,43 % | 7,02 % |

Aceptación en SPEED-Bench (límite de salida de 4.096 tokens; las peticiones cuentan llamadas al modelo, incluyendo turnos en conversaciones multi-turno):

| Categoría | Peticiones | Longitud de aceptación | Aceptación de borrador |
|---|---:|---:|---:|
| Coding | 89 | 4,1102 | 38,88 % |
| Humanities | 16 | 2,8209 | 22,76 % |
| Math | 36 | 5,1151 | 51,44 % |
| Multilingual | 80 | 3,3982 | 29,98 % |
| QA | 80 | 3,3672 | 29,59 % |
| RAG | 105 | 3,9570 | 36,96 % |
| Reasoning | 190 | 3,5043 | 31,30 % |
| Roleplay | 158 | 2,8309 | 22,89 % |
| STEM | 12 | 2,9936 | 24,92 % |
| Summarization | 80 | 3,9225 | 36,53 % |
| Writing | 84 | 2,9841 | 24,80 % |
| Pooled | 930 | 3,3879 | 29,85 % |

Aceptación en contexto largo (MRCR 8-needle, 800 peticiones fuente, 8 propuestas de borrador, temperatura 1,0, máximo esfuerzo de razonamiento, límite de salida de 4.096 tokens, tensor parallel 4 en H100):

| Longitud de prompt | Peticiones únicas | Longitud de aceptación agrupada |
|---|---:|---:|
| 4K–8K | 89 | 4,165 |
| 8K–16K | 89 | 4,259 |
| 16K–32K | 101 | 4,356 |
| 32K–64K | 97 | 4,517 |
| 64K–128K | 109 | 4,756 |
| 128K–256K | 98 | 4,954 |
| 256K–512K | 98 | 4,724 |
| 512K–1M | 92 | 4,516 |
| Más de 1M | 27 | 4,810 |
| **Total** | 800 | 4,558 |

El prompt más largo fue de 1.196.481 tokens, servido con un límite experimental de contexto de 1.204.224 tokens. Teniendo en cuenta 4.096 tokens de salida, 772 peticiones caben en el límite publicado del verificador de 1.048.576 tokens.

## Requisitos de hardware

- El drafter tiene 385,8 M de parámetros en BF16, es decir, aproximadamente 0,77 GB de pesos (el repositorio ocupa 0,8 GB). El requisito dominante de VRAM lo marca el verificador Inkling-2-Mini, no el drafter.
- GPU recomendadas: H100 (las evaluaciones de contexto largo usaron tensor parallel 4 sobre H100). No se han publicado resultados en GPU de consumo.
- Cabe en GPU de consumo en lo que respecta al drafter, pero el despliegue completo depende de que el verificador quepa en la misma GPU o en el grupo de tensor parallel configurado.
- Opciones de despliegue: vLLM con soporte de Inkling-2-Mini y DFlash2 (el método se selecciona con `"method":"dflash"` en `--speculative-config`). No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Configuración de referencia de vLLM: `--tensor-parallel-size 1`, `--reasoning-parser inkling`, `--max-model-len 32768`, `--max-num-seqs 128`, `--max-num-batched-tokens 8192`, `--gpu-memory-utilization 0.88`, `--no-enable-prefix-caching`, `--per-request-spec-decode-metrics summary`, `num_speculative_tokens` de 7 (8 para las ejecuciones públicas y SPEED-Bench).
- Latencia y throughput: no se publican cifras absolutas de latencia o tokens por segundo; solo métricas de aceptación y longitud de aceptación.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre otros drafters o métodos especulativos comparables (por ejemplo, EAGLE, Medusa o borradores estándar de una capa) aplicados a Inkling-2-Mini. La comparación cuantitativa con alternativas no está disponible.

| Modelo | Parámetros | Contexto | Métrica de rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-speculator.dflash2 | 385,8 M (BF16) | Depende del verificador | Longitud de aceptación 3,39–5,43 según benchmark; 4,558 en contexto largo | No disponible | Hugging Face (RedHatAI) |
| Alternativas de decodificación especulativa | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de generación: no produce respuestas finales ni tiene capacidades propias de razonamiento, código, tool calling o agentes. Requiere el verificador `thinkingmachines/Inkling-2-Mini`.
- La aceptación cae de forma marcada con la posición del borrador: en MT-Bench pasa de 75,04 % en la posición 1 a 7,02 % en la posición 8; en Roleplay de 71,17 % a 2,13 %. El beneficio real depende del `num_speculative_tokens` configurado.
- Rendimiento desigual por dominio: las categorías creativas y conversacionales (Humanities 22,76 %, Roleplay 22,89 %, Writing 24,80 %) tienen aceptación mucho menor que matemáticas (51,44 %) o código (38,88 %).
- La licencia no está publicada en la información disponible; debe verificarse antes de cualquier uso comercial.
- Los idiomas soportados no están documentados; el comportamiento multilingüe depende del verificador (aceptación de 29,98 % en la categoría Multilingual de SPEED-Bench).
- Requiere una versión de vLLM con soporte de Inkling-2-Mini y DFlash2; el checkpoint usa `custom_code` y la librería `speculators`, lo que puede limitar la portabilidad a otros motores de inferencia.
- La configuración de referencia desactiva el prefix caching (`--no-enable-prefix-caching`), lo que puede afectar al rendimiento en cargas con prefijos compartidos.
- Los resultados de contexto largo se obtuvieron con tensor parallel 4 en H100 y con un límite experimental de contexto de 1.204.224 tokens; el límite publicado del verificador es de 1.048.576 tokens.
- Riesgo de alucinación y sesgos: no evaluables directamente en el drafter, ya que la salida final la determina el verificador con muestreo de rechazo estándar.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2
- Modelo base (verificador): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Librería Speculators de vLLM: https://github.com/vllm-project/speculators
