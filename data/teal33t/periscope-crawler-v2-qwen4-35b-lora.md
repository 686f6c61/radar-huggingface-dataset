# teal33t/periscope-crawler-v2-qwen4-35b-lora

## Resumen

Periscope-Crawler-v2 es un adaptador LoRA de rango 32 entrenado sobre el modelo base Qwen/Qwen4-35B-A3B (Apache 2.0), desarrollado por el usuario teal33t. Su propósito es especializar un modelo MoE de 35B parámetros en tareas defensivas de ciberseguridad: generación de crawlers de monitorización Tor/OSINT, reparación quirúrgica de parsers, aplicación de seguridad mediante análisis AST y clasificación de estados de endpoint (público, con login, captcha, stub o parked).

El adaptador se distribuye en dos formatos (PEFT safetensors y GGUF LoRA para llama.cpp) con un tamaño aproximado de 114 MB cada uno, lo que lo hace ligero de almacenar y transportar. La relevancia actual radica en su enfoque estrictamente defensivo y en la inclusión de contratos de CLI verificables (`--limit`, `--start-range`, `--end-range`, `--out`, `--socks-port`, `--onions-file`) y enforzamiento de proxy `socks5h://`, orientados a pipelines de inteligencia de amenazas reproducibles.

El entrenamiento se realizó sobre 1.142 filas de entrenamiento con datos saneados (funciones Python extraídas por AST y pares sintéticos de reparación con hosts `.onion` de marcador de posición), sin credenciales, cookies ni registros de víctimas. La evaluación sobre 99 filas held-out reporta un 91,6% de `code_ast_safe` global (97,8% excluyendo truncamientos) y 0 fugas de etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE Qwen/Qwen4-35B-A3B; atención + proyecciones DeltaNet, capas de visión congeladas |
| Parametros totales | Adaptador de rango 32 (`r=32`, `alpha=64`, 260 tensores); parámetros del modelo base no disponibles en la información proporcionada |
| Parametros activos | No disponible (el modelo base es MoE, pero no se detalla el número de parámetros activos) |
| Longitud de contexto | No disponible (durante el entrenamiento se usó `max_seq_len=3227`) |
| Tipos de cuantizacion | Adaptador PEFT en safetensors; LoRA GGUF en F32 (`qwen4exp`). Cuantizaciones del modelo base no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` + `adapter_config.json`; `periscope-crawler-v2-qwen4-35b-lora.gguf` |

## Arquitectura y entrenamiento

El adaptador se construye sobre `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`, un modelo base MoE de 35B parámetros del que se congelan las capas de visión y se adaptan atención y proyecciones DeltaNet mediante LoRA de rango 32 con `alpha=64` y `dropout=0`. El adaptador contiene 260 tensores, repartidos entre el archivo safetensors y la versión GGUF. En el GGUF se validaron 170 tensores bit-idénticos al safetensors y 90 tensores de value-head de atención lineal verificados como permutaciones exactas que coinciden con el diseño `qwen4exp` de llama.cpp.

El conjunto de entrenamiento consta de 1.142 filas de entrenamiento, 111 de validación y 99 de benchmark, agrupadas por slug, con `max_seq_len=3227` y 0 filas truncadas. Se entrenó durante 3 épocas (216 pasos), con `lr=1.5e-4`, batch efectivo de 16, enmascaramiento de pérdida solo sobre respuestas y `enable_thinking=False`. La curva de pérdida de evaluación muestra 0,3173 en el paso 50 (mejor checkpoint guardado), 0,3642 en el 100, 0,4109 en el 150, 0,4413 en el 200 y 0,4499 en el 216. Los datos son funciones de parser/crawler Python extraídas por AST más pares sintéticos de reparación, sin credenciales ni registros reales.

## Capacidades

- Generación de parsers HTML, JSON y autoindex para listados y detalles, con cumplimiento de contrato de función.
- Generación de crawlers Tor de un solo archivo con proxy enforzado `socks5h://` y CLI completo (`--limit`, `--start-range`, `--end-range`, `--out`, `--socks-port`, `--onions-file`).
- Reparación quirúrgica de parsers con errores: imports o llamadas prohibidas por AST, fugas de proxy OPSEC, bugs de parseo de fechas y tamaños, regresiones de selectores.
- Clasificación de estado de endpoint (`public`, `login_gated`, `captcha`, `stub`, `parked`) y arquetipo en JSON estricto.
- Cumplimiento de sandbox AST verificado con `ast.parse`.
- Generación de código Python con presupuesto de tokens controlado.
- Modo de pensamiento desactivable (`enable_thinking=False`, etiquetas think ausentes en 0/99 filas de benchmark).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.
- Capacidades de visión o audio: no disponibles como capacidades de salida; las capas de visión del base están congeladas.

## Casos de uso

- Monitorización defensiva de redes Tor: el modelo genera crawlers completos con proxy `socks5h://` y CLI estandarizada que pueden desplegarse en pipelines OSINT para rastrear autoindex y listados `.onion` con trazabilidad.
- Reparación automática de parsers en producción: ante un traceback o selector roto, el modelo devuelve una versión corregida de la función respetando restricciones AST, adecuada para bucles CI/CD de saneamiento de scrapers.
- Auditoría de seguridad de código generado: gracias al contrato de `code_ast_safe` (98,1% en `write_parser`, 100% en `surgical_repair`), puede integrarse en un gate pre-commit que rechaza imports o llamadas prohibidas.
- Clasificación de endpoints en pipelines CTI: la tarea `gate_diagnose` devuelve JSON estricto con estado y arquetipo, útil para alimentar bases de datos de inteligencia sin postprocesado heurístico.
- Generación de recolectores para laboratorios aislados: el modelo está entrenado para declarar el contrato CLI exacto y enrutar todo el tráfico por socks5, lo que simplifica pruebas controladas en sandboxes.
- Construcción de benchmarks reproducibles de scraping defensivo: el conjunto de prompts `system_prompts.json` (<2 KB) permite invocar cada tarea con el prompt exacto usado en entrenamiento, facilitando comparativas internas entre adaptadores.
- Enriquecimiento de datasets OSINT con reparación sintética: dado que el adaptador se entrenó con pares de reparación con hosts de marcador de posición, puede usarse para generar pares válidos–corruptos que entrenen otros sistemas.

## Benchmarks y rendimiento

Evaluación offline en NVIDIA L40S (48 GB), decoding greedy, `enable_thinking=False`, `max_new_tokens=2800` para `write_crawler_core` y `1024` para el resto, con `peak_vram=24.65 GB` y `10.8 tok/s`.

| Tarea | Filas | code_ast_safe | Métrica específica | token_budget | Truncadas |
|---|---:|---:|---:|---:|---:|
| `write_parser` | 54 | 53/54 (98,1%) | `contract`: 54/54 (100,0%) | 54/54 (100,0%) | 0 |
| `surgical_repair` | 16 | 16/16 (100,0%) | — | 16/16 (100,0%) | 0 |
| `gate_diagnose` | 4 | — | `json_schema`: 4/4 (100,0%) | 4/4 (100,0%) | 0 |
| `write_crawler_core` | 25 | 18/25 (72,0%) — 18/19 no trunc. (94,7%) | `cli_flags`: 19/25 (76,0%) — 19/19 no trunc. (100,0%) | 24/25 (96,0%) | 6 |
| Total código | 95 | 87/95 (91,6%) — 87/89 no trunc. (97,8%) | fugas think: 0/99 | 98/99 (99,0%) | 6 |

Notas de evaluación: las 6 fallas de `write_crawler_core` corresponden a outputs cortados por el límite de 2800 tokens; si se excluyen los truncamientos, el contrato de flags CLI es del 100%. Además, 22 de las 99 filas de benchmark comparten prompt con 23 filas de validación (nunca vistas en entrenamiento, aunque sí usadas en la selección de checkpoint).

No se han publicado comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: `peak_vram=24.65 GB` medido en la evaluación del autor sobre el base Qwen4-35B-A3B en 4-bit con el adaptador.
- GPU recomendadas: NVIDIA L40S (48 GB) verificada; se requieren GPUs con al menos ~25 GB de VRAM efectiva para reproducir la configuración de evaluación.
- GPU consumer: cabe en consumer GPU con 24 GB (RTX 4090, RTX 3090) solo con cuantización agresiva del base y margen reducido; no disponible medición en dichas tarjetas.
- Despliegue: compatible con PEFT (Hugging Face) y con GGUF LoRA en llama.cpp; el autor indica que la carga en runtime del GGUF contra un base GGUF aún no ha sido probada. No se mencionan otros frameworks (vLLM, TGI, Ollama).
- Latencia: 10,8 tok/s en L40S con la configuración de evaluación; throughput en otras GPU no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parámetros adaptados | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| teal33t/periscope-crawler-v2-qwen4-35b-lora | Qwen/Qwen4-35B-A3B | LoRA r=32 (260 tensores) | No disponible | Apache 2.0 | HF (adaptador) |
| teal33t/periscope-v1-qwen4-35b-lora | Qwen/Qwen4-35B-A3B | LoRA (no detallado) | No disponible | No disponible | HF (adaptador) |
| teal33t/periscope-mini-4b-gguf | Reducido (4B) | Modelo completo, 2,82 GB GGUF | No disponible | No disponible | HF (GGUF) |

Comparativa frente a otros adaptadores LoRA o modelos de seguridad de ciberseguridad de terceros: no disponible en la información proporcionada. Los tres modelos anteriores comparten la suite Periscope del autor y no hay métricas publicadas que permitan comparar sus benchmarks directamente.

## Limitaciones y advertencias

- Etiquetas think/pensamiento: el adaptador se entrenó con `enable_thinking=False`; la evaluación reporta 0 fugas de etiquetas think en 99 filas. Activar pensamiento explícito puede alterar el comportamiento.
- Truncamientos: 6 de 25 filas de `write_crawler_core` se cortaron al límite de 2800 tokens; usar ventanas mayores o fragmentar tareas largas.
- GGUF no probado en runtime: la carga del LoRA GGUF contra un base GGUF no ha sido validada por el autor; solo se verificó la equivalencia de tensores.
- Idiomas: solo inglés. El modelo puede degradar en otros idiomas.
- Alcance de benchmark: 99 filas y 22 con prompt compartido con validación; el rendimiento real en dominios no cubiertos no está cuantificado.
- Sesgos: no se documentan sesgos específicos; el entrenamiento es sintético y muy especializado, por lo que la generalización fuera de tareas Tor/OSINT/parser es incierta.
- Riesgo de alucinación: los outputs son código; recomendaciones del autor incluyen sandbox, verificación AST estática y enrutamiento por proxy aislado antes de ejecutar cualquier crawler generado.
- Licencia: Apache 2.0 heredada del modelo base, lo que permite uso comercial; el autor no impone restricciones adicionales documentadas en la model card.
- Advertencia de seguridad: aunque entrenado para uso defensivo, el adaptador puede generar código de crawler y reparaciones que, ejecutadas sin sandbox, pueden tener efectos no deseados de red. El autor restringe su uso a monitorización defensiva, OSINT e ingeniería de fiabilidad de código.

## Enlaces

- Hugging Face: https://huggingface.co/teal33t/periscope-crawler-v2-qwen4-35b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante base en 4-bit usada en entrenamiento: https://huggingface.co/unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit
- Periscope Mini (GGUF 2,82 GB): https://huggingface.co/teal33t/periscope-mini-4b-gguf
- Periscope v1 (LoRA 35B): https://huggingface.co/teal33t/periscope-v1-qwen4-35b-lora
- Repositorio de código y benchmarks: https://github.com/teal33t/periscope-mini
