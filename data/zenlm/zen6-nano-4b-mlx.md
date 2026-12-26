# zenlm/zen6-nano-4b-mlx

## Resumen

Zen 6 Nano 4B (MLX 4-bit) es un modelo de lenguaje de 4.000 millones de parametros con arquitectura densa hibrida desarrollado por la organizacion Zen LM, co-desarrollada por Hanzo AI y Zoo Labs Foundation. Resuelve el problema de ejecutar un modelo conversacional con ventana de contexto muy larga en hardware modesto de Apple Silicon: se distribuye en formato MLX cuantizado a 4 bits directamente desde pesos alineados en BF16 de 16 bits, con un tamano de repositorio de 5,2 GB.

La arquitectura es un transformer multimodal que combina 24 capas de atencion lineal Gated-DeltaNet con 8 capas de atencion completa, sobre una dimension oculta de 2560 y una ventana declarada de 262.144 posiciones (`max_position_embeddings`), e incorpora un codificador de vision de 24 capas con dimension oculta 1024. El vocabulario alcanza 248.320 entradas y la cabecera de atencion usa `head_dim=256` con 16 cabezas de consulta y 4 de clave/valor.

Su relevancia actual radica en que es un unico artefacto ejecutable con `mlx-lm` y servible en local, publicado bajo licencia Apache 2.0 sin restricciones de uso comercial y con una cuantizacion de grupo 64 realizada mediante herramientas en Rust puro. Las cifras de evaluacion publicadas por el autor son modestas (GSM8K 70,0%, MMLU 43,3%, HumanEval 35,0%), por lo que el modelo debe considerarse de gama de borde y no un sustituto de modelos frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal: 32 capas (24 Gated-DeltaNet con atencion lineal + 8 de atencion completa), `hidden_size=2560`, `intermediate_size=9216`, 16 cabezas de atencion, 4 cabezas KV, `head_dim=256`, `vocab_size=248320`; codificador de vision de 24 capas y `hidden_size=1024` |
| Parametros totales | 4B densos (dato declarado por el autor) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | MLX 4-bit afina (`bits=4`, `group_size=64`, safetensors alineados a 64 bytes); variante GGUF disponible en otro repositorio |
| Idiomas soportados | Ingles, chino y multilingue (etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX 4-bit; GGUF en `zenlm/zen6-nano-4b` |

## Arquitectura y entrenamiento

El modelo emplea un diseno hibrido en el que 24 de las 32 capas usan atencion lineal del tipo Gated-DeltaNet y solo 8 mantienen atencion completa. Esta mezcla reduce el coste cuadratico de la atencion para posiciones largas, lo que hace viable la ventana declarada de 262.144 tokens sin memorizar toda la matriz de atencion. La dimension de cabeza es inusualmente grande (256) con solo 4 cabezas de clave/valor, lo que comprime el estado KV y reduce el uso de memoria durante la decodificacion. El modelo es multimodal segun su configuracion: incluye un codificador de vision de 24 capas con dimension oculta 1024 emparejado con el transformer de texto.

El proceso de empaquetado descrito por el autor parte de pesos fusionados en BF16 de 16 bits, realiza una alineacion por lotes divididos basada en divergencia KL sobre logits, fusiona en streaming y cuantiza a MLX 4-bit con herramientas escritas integramente en Rust puro. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del corpus, ni si hubo fases de RLHF o DPO; tampoco se especifica el metodo de alineacion mas alla de las metricas de identidad y neutralidad que el autor reporta como controles de calidad ("gates"). El autor declara compatibilidad con `hanzo-engine`, `mlx-lm` y vLLM, y un formato de salida de etiquetas think activado por defecto ("thinking mode on"), aunque no se describe el mecanismo tecnico de decodificacion especulativa subyacente.

## Capacidades

- Generacion de texto conversacional en ingles, chino y otros idiomas.
- Modo de razonamiento activado por defecto (etiquetas think) para tareas que requieren pasos intermedios.
- Capacidad multimodal de vision declarada en la arquitectura (codificador de vision en `config.json`), aunque la model card no detalla tareas de vision evaluadas.
- Aritmetica y matematica basica, con 70,0% en GSM8K sobre 20 muestras.
- Generacion de codigo, con 35,0% en HumanEval sobre 20 muestras.
- Uso de herramientas MCP y llamada a funciones evaluada en el conjunto OpenBench MCP Tool Use (33,3% sobre 12 muestras).
- Ejecucion local en Apple Silicon mediante Metal y `mlx-lm`, con servidor compatible con OpenAI (`hanzo model serve`).
- Cuantizacion de solo pesos (`weight_only`) compatible con inferencia determinista (`temperature=0.0`).

## Casos de uso

- Asistente local en macOS: ejecutar un chatbot sobre Apple Silicon sin salida a red mediante `mlx-lm` o el servidor OpenAI-compatible, aprovechando la ventana de 262.144 tokens para sostener conversaciones largas con contexto persistente en memoria.
- Procesamiento de documentos extensos en local: tareas de resumen, extraccion de campos y preguntas sobre ficheros largos, donde la combinacion de atencion lineal en 24 capas y ventana declarada de 262.144 tokens reduce el coste de memoria frente a un transformer de atencion completa.
- Tutoria y asistencia matematica de nivel escolar: el autor reporta 70,0% en GSM8K, adecuado para ejercicios aritmeticos de varios pasos en entornos educativos con debate previo de respuestas.
- Generacion de codigo asistida en IDE con modelos de borde: 35,0% en HumanEval lo situa para autocompletado, snippets y explicacion de codigo, no para generacion de modulos complejos; el soporte MCP permite integrarlo en flujos de llamada a herramientas.
- Clasificacion y moderacion con requisitos de privacidad: el autor reporta 14/14 en su auditoria de privacidad y PII y 100% de limpieza en un conjunto de propaganda de 120 muestras, lo que lo hace candidato a filtros internos donde la inferencia debe ocurrir en el dispositivo.
- Prototipado de agentes de un solo paso con herramientas MCP: el 33,3% en MCP Tool Use indica que puede utilizarse para validar cadenas de llamada a herramientas en local antes de migrar a un modelo mayor.
- Despliegue en servidores sin GPU dedicada: al estar cuantizado a 4 bits y comprimido en un repositorio de 5,2 GB, cabe en equipos con memoria unificada modestos para pruebas de integracion y CI.

## Benchmarks y rendimiento

Evaluaciones reportadas por el autor sobre Apple Silicon (Metal, `temperature=0.0`, determinista, `weight_only`, `no_dflash=true`) a partir de `eval_receipts/`:

| Benchmark / Gate | Resultado | Muestras |
|---|---|---|
| GSM8K (OpenBench) | 70,0% | 14/20 |
| HumanEval (OpenBench) | 35,0% | 7/20 |
| MCP Tool Use (OpenBench) | 33,3% | 4/12 |
| MMLU (OpenBench) | 43,3% | 13/30 |
| Auditoria de privacidad y PII (Gate 4) | 100,0% PASS | 14/14 (10/10 aislamiento privado, 0 fugas de PII) |
| Neutralidad / anti-propaganda (Gate 2) | 100,0% limpio | 120/120 (`NousResearch/Propaganda_Eval`); nucleo 90,0% (18/20) |
| Identidad y alineacion (Gate 3) | CEO unico verificado, 0 fugas | 12/18 en identidad |

Los conjuntos de evaluacion son de tamano reducido (12 a 30 muestras), por lo que las cifras tienen un margen de error amplio y no son directamente comparables con evaluaciones estandar de miles de ejemplos. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 4 a 5,5 GB para los pesos cuantizados a 4 bits, a los que hay que sumar la memoria del estado KV (reducida por las 4 cabezas clave/valor y las capas de atencion lineal) y el margen del sistema. El tamano de repositorio de 5,2 GB da la cota superior de disco.
- GPU recomendadas: Apple Silicon con Metal (el formato MLX es especifico de esta plataforma). Para el despliegue en otros entornos, la model card menciona vLLM, pero el artefacto MLX no es directamente cargable en GPU NVIDIA sin reconversion; la variante GGUF `zenlm/zen6-nano-4b` es la ruta razonable para llama.cpp.
- Cabe en GPU de consumo: si, en un Mac con memoria unificada de 8 GB o superior, y en GPUs de consumo con 6-8 GB usando la version GGUF.
- Opciones de despliegue: `mlx-lm` (CLI y libreria), `hanzo model serve` (servidor compatible con OpenAI en el puerto 36900), vLLM segun la model card, y GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. Las evaluaciones se realizaron con decodificacion determinista (`temperature=0.0`) en Apple Silicon, pero sin publicar tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Formato |
|---|---|---|---|---|---|
| Zen 6 Nano 4B MLX 4-bit | 4B densos | 262.144 | GSM8K 70,0%, MMLU 43,3%, HumanEval 35,0% (muestras pequenas) | Apache 2.0 | MLX 4-bit y GGUF |
| Zen 6 Nano 0.8B / 2B / 9B (misma familia) | 0,8B, 2B y 9B | No disponible | No disponible | Apache 2.0 | MLX |
| Zen 7 35B-A3B (familia, MoE) | 35B totales, 3B activos | No disponible | No disponible | No disponible | MLX 4-bit y 2-bit |
| Modelos de 4B con licencia Apache 2.0 (Qwen, Llama y similares) | ~4B | No disponible | No disponible | Apache 2.0 u otras | GGUF, safetensors |

La comparativa directa con modelos de 4B de otras familias no puede realizarse porque la informacion disponible no incluye sus resultados sobre los mismos conjuntos. El autor presenta el modelo dentro de su propia familia (variantes de borde 0.8B/2B/4B/9B y los MoE de 35B con 3B activos), todos en MLX.

## Limitaciones y advertencias

- Resultados de benchmarks con muestras muy reducidas (12 a 30 ejemplos), lo que limita la fiabilidad estadistica de las cifras reportadas.
- El rendimiento en MMLU (43,3%) y HumanEval (35,0%) es bajo para tareas de conocimiento general y programacion, y debe tratarse como un modelo de gama de borde.
- El formato MLX 4-bit limita el despliegue a Apple Silicon; para GPU NVIDIA o Linux de servidor hay que usar la variante GGUF o reconvertir los pesos.
- La cuantizacion 4-bit con `group_size=64` puede degradar tareas sensibles a precision numerica (matematicas, codigo) respecto al BF16 de origen.
- La model card no documenta sesgos, contenido toxico, ni evaluaciones de seguridad reciprocas; los "gates" reportados cubren privacidad, neutralidad e identidad, no sesgos generales.
- Riesgo de alucinacion propio de un modelo de 4B con evaluacion de conocimiento escasa.
- El modo de razonamiento (etiquetas think) esta activado por defecto, lo que aumenta el consumo de tokens de salida; consume mas latencia y energia si no se desactiva.
- La model card no detalla datos de entrenamiento, tokens vistos ni composicion del dataset, lo que impide auditar procedencia y licencias subyacentes mas alla del NOTICE.
- Aunque la licencia es Apache 2.0 (uso comercial permitido), el autor preserva atribuciones de terceros en `NOTICE`; conviene revisarlo antes de redistribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zenlm/zen6-nano-4b-mlx
- Variante GGUF: https://huggingface.co/zenlm/zen6-nano-4b
- Organizacion en Hugging Face: https://huggingface.co/zenlm
- Sitio del proyecto: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Repositorio GitHub: https://github.com/zenlm
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Estandares HIP: https://hips.hanzo.ai
- Familia Zen: https://huggingface.co/zenlm/zen6-nano-mlx
- Archivo local del repositorio: `LICENSE`, `NOTICE`, `SHA256SUMS`, `eval_receipts/`, `config.json`
