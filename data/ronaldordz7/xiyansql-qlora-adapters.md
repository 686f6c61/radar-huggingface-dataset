# ronaldordz7/xiyansql-qlora-adapters

## Resumen
`ronaldordz7/xiyansql-qlora-adapters` es un coleccion de adaptadores LoRA entrenados con QLoRA de 4 bits sobre el modelo base `XGenerationLab/XiYanSQL-QwenCoder-7B-2504` (7.000 millones de parametros). El modelo resuelve un problema muy acotado: traducir una solicitud estructurada en JSON (dominio, intencion, metricas, dimensiones, filtros, rango temporal, agrupacion y orden) junto al esquema de una base de datos PostgreSQL a una consulta SQL de solo lectura.

El autor es ronaldordz7 y el proyecto esta pensado para un ERP sintetico concreto denominado `los_betos` (modulos de ventas, compras y contabilidad). El repositorio aloja varias versiones de adaptadores (desde `v1.6.3_json_v10` hasta `v2.1_struct_qv_constant_s42`) con recetas de entrenamiento y resultados comparativos. Por su tamano reducido (0,1 GB para los adaptadores), estos se descargan aparte del modelo base, que no va incluido. Es relevante ahora como ejemplo practico de ajuste fino QLoRA ejecutable en GPU de consumo para text-to-SQL restringido a un dominio de negocio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT, `task_type=CAUSAL_LM`) sobre transformer causal; modelo base XiYanSQL-QwenCoder-7B-2504 |
| Parametros totales | No disponible el detalle del base (7.000 millones por el nombre del modelo); adaptadores con rango `r=8` |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 (double quant) con computo bf16 (bitsandbytes) |
| Idiomas soportados | es (segun metadata del autor) |
| Licencia | MIT para los adaptadores; modelo base Apache-2.0 |
| Formato de pesos | Safetensors (PEFT), almacenado en subcarpetas por version; el repositorio ocupa 0,1 GB |

## Arquitectura y entrenamiento
Los adaptadores se aplican sobre `q_proj` y `v_proj` del modelo base con `r=8`, `lora_alpha=16` y `lora_dropout=0.05`. El entrenamiento se hace con QLoRA en cuantizacion 4 bit NF4 (double quant, computo bf16), optimizador con tasa de aprendizaje constante de `1e-4` sin warmup, una epoca, tamano de lote 1 con acumulacion 4 y semilla 42. El pico de memoria de la GPU indicado por el autor es de aproximadamente 9,3 a 9,5 GiB.

Hay seis versiones principales documentadas en la model card. Las primeras (`v1.6.3` con 100 ejemplos, `v1.7 balanced` con 400, `v1.7.1 semantic` con 964) usan perdida de validacion supervisada. Las versiones exploratorias `v2.0x` (635 ejemplos, 159 pasos, perdida media de entrenamiento 0,1326) y `v2.1` (784 ejemplos, 196 pasos, perdida media 0,1158) se entrenaron sin perdida de validacion y la seleccion se hizo con conjuntos DEV20 y EVAL30. Todos los datos pertenecen a un unico esquema sintetico de ERP, con un warm-start especifico para saldos contables (`v1.8.3_saldo_warmstart`).

## Capacidades
- Generacion de SQL de PostgreSQL (solo lectura) a partir de una solicitud JSON estructurada y el esquema de base de datos.
- Interpretacion de dominios de consulta (ventas, compras, contabilidad en el esquema `los_betos`).
- Generacion de consultas con agregaciones (metricas y dimensiones), filtros, rangos temporales, agrupacion y orden.
- Trabajo en modo greedy con `max_new_tokens=256` (ajuste reportado en evaluacion).
- Modelo base con las capacidades heredadas de un LLM causal (generacion de texto, razonamiento y codigo), aunque el ajuste esta orientado al dominio ERP.
- Soporte de tool calling y agentes en el modelo base: no disponible en la informacion.
- Capacidades multilingues mas alla del castellano: no disponible.

## Casos de uso
- **Informes de ventas en un ERP interno**: el modelo traduce una peticion JSON con metricas (importe, unidades), dimensiones (cliente, producto) y filtros temporales a una consulta SQL de PostgreSQL sobre el esquema del ERP; el ajuste especifico sobre el esquema `los_betos` reduce la deriva del generador frente a un GGUF generico.
- **Automatizacion de paneles y cuadros de mando**: un backend convierte la configuracion declarativa de un panel a SQL ejecutable y devuelve resultados; el adaptador `v1.7` es la version que el autor usa en produccion dentro del sistema Modelo R.
- **Consulta asistida para contabilidad**: el calentamiento `v1.8.3_saldo_warmstart` esta entrenado para preguntas de saldo contable; util para extraer saldos acumulados sin que el usuario escriba SQL.
- **Generacion de consultas en pruebas de integracion**: los adaptadores pueden usarse en pipelines de CI/CD para generar SQL de prueba a partir de especificaciones JSON, siempre con un usuario de PostgreSQL de solo lectura (restriccion que recomienda el propio autor).
- **Prototipado de nuevos dominios de datos**: la receta y los scripts publicados en el repositorio permiten reentrenar los adaptadores para otro esquema; el `v2.1`, con 784 ejemplos, sirve como referencia de coste de entrenamiento (196 pasos).
- **Formacion sobre text-to-SQL con QLoRA**: el repositorio de configuraciones y estadisticas de perdida se puede usar como ejemplo reproducible para aprender el ajuste de un modelo de 7B en una GPU de 8 GB (con desborde a memoria compartida).

## Benchmarks y rendimiento
Evaluacion offline del autor con 7 casos de validacion congelados, generacion greedy (`max_new_tokens=256`) y metricas por AST con SQLGlot (no equivalen a EM oficial de Spider):

| Adapter | SQL parseable | EM AST normalizado | F1 componentes (micro) |
|---|---:|---:|---:|
| v1.7 balanced | 7/7 | 3/7 | 0,725 |
| v1.8.3 saldo warm-start | 7/7 | 3/7 | 0,725 |
| v1.9 curated | 7/7 | 3/7 | 0,710 |

Evaluacion de ejecucion (EX) en PostgreSQL local aislado:

| Modelo | EX en EVAL30 (30 consultas) | EX en DEV20 (20 consultas) |
|---|---:|---:|
| Base (sin ajuste) | 46,7 % | 15,0 % |
| QLoRA v2.0x | 53,3 % | 40,0 % |
| QLoRA v2.1 | 66,7 % | 50,0 % |

El propio autor califica estas cifras como exploratorias y no certificadas: los conjuntos son pequenos y escritos por el autor del proyecto, con una sola semilla y sin revision humana independiente. En el sistema integrado completo, la version `v1.7` obtiene 53,3 % de EX frente a 45,0 % de `v2.1` sobre 60 casos. No hay datos de benchmarks publicos tipo MMLU, HumanEval o Spider.

## Requisitos de hardware
- VRAM estimada: pico de 9,3 a 9,5 GiB segun el autor ejecutando el base en 4-bit NF4 con los adaptadores LoRA.
- GPU recomendadas: no disponibles en la informacion; el autor indica que la receta cabe en una GPU de 8 GB con desborde a memoria compartida.
- GPU de consumo: si cabe en 8 GB (por ejemplo, RTX 3060/4060 de 8 GB), con rendimiento penalizado por el desborde; en GPUs de 12-16 GB el margen es amplio.
- Despliegue: el ejemplo de la model card usa `transformers` con `BitsAndBytesConfig` (4-bit NF4, computo bf16) combinado con `peft.PeftModel`. Opciones como vLLM, llama.cpp u Ollama no estan documentadas para estos adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre XiYanSQL-QwenCoder-7B-2504) | Base de 7B, LoRA r=8 | No disponible | Especifico PostgreSQL, esquema ERP | MIT (adaptadores) / Apache-2.0 (base) | Hugging Face (repo de 0,1 GB) |
| XGenerationLab/XiYanSQL-QwenCoder-7B-2504 (base) | 7B | No disponible | Generico de la familia XiYanSQL | Apache-2.0 | Hugging Face |
| Modelos text-to-SQL genericos de la familia XiYanSQL | No disponible | No disponible | Si | Apache-2.0 (no verificada para todos) | No disponible |

La comparativa con alternativas de terceros no esta soportada por la informacion proporcionada.

## Limitaciones y advertencias
- El modelo esta entrenado sobre un unico esquema sintetico (`los_betos`); no se espera generalizacion a otros esquemas sin reentrenar.
- Las cifras de EX del `v2.0x` y del `v2.1` son exploratorias: conjuntos de 20 y 30 consultas, escritos por el autor, una sola semilla y sin revisar por terceros.
- Los resultados de validacion de 7 casos del autor no son comparables con el EM oficial de Spider.
- Riesgo de alucinacion en SQL: el autor recomienda validar siempre el SQL generado y ejecutarlo con un usuario de base de datos de solo lectura.
- No hay perdida de validacion registrada para `v2.0x` ni `v2.1`; el proceso de seleccion dependio de conjuntos DEV/EVAL pequenos.
- Las versiones `v2.0x` y `v2.1` no son las que el autor usa en produccion; en el sistema integrado, `v1.7` rinde mejor.
- El repositorio tiene 0 descargas y 1 like en Hugging Face; no hay comunidad que haya validado los adaptadores.
- Los adaptadores requieren descargar el modelo base por separado (no va incluido) y su tokenizer.
- El formato exacto del prompt (JSON de solicitud + esquema) solo esta documentado en el repositorio de codigo, no en la model card.
- No hay informacion sobre contexto maximo ni sobre comportamientos de seguridad con datos reales.

## Enlaces
- Repositorio de adaptadores en Hugging Face: https://huggingface.co/ronaldordz7/xiyansql-qlora-adapters
- Modelo base: https://huggingface.co/XGenerationLab/XiYanSQL-QwenCoder-7B-2504
- Codigo, datasets de configuracion y scripts de evaluacion: https://github.com/ronaldordz7/modeloQLoRA-erp
- Resultados principales del proyecto: https://github.com/ronaldordz7/modeloQLoRA-erp#resultados-principales
- Licencia de los adaptadores (MIT): https://github.com/ronaldordz7/modeloQLoRA-erp/blob/main/LICENSE
- Licencia de los datos sinteticos (CC BY 4.0): https://github.com/ronaldordz7/modeloQLoRA-erp/blob/main/LICENSE-DATA.md
