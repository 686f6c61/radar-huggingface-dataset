# RobotoDS/gemma-4-E4B-it-book-agent-4bit-mlx

## Resumen

`RobotoDS/gemma-4-E4B-it-book-agent-4bit-mlx` es una variante cuantizada a 4 bits en formato MLX del modelo multimodal `google/gemma-4-E4B-it` de Google, ajustada mediante QLoRA para tareas de agente sobre libros, búsqueda multi-salto y tool calling nativo. El autor, RobotoDS, la publica como un checkpoint de 3,9 GB en disco (4,20 GB de RAM activa) pensado para ejecutarse en iPad de 8 GB, iPad de 16 GB y Mac con Apple Silicon dentro de las aplicaciones PDFAssistan y Eureka Buddy.

El punto técnico diferencial es la recuperación tras cuantización: una cuantización post-entrenamiento ingenua a 4 bits hace caer al modelo base del 96,9% al 84,4% en una evaluación de 32 casos de book-agent, mientras que un pase de QLoRA de 60 pasos sobre los pesos ya cuantizados recupera el 93,8%, superando al Gemma 4 E4B original con modo de razonamiento activado (90,6%) y reduciendo la latencia unas 4,5 veces.

El repositorio conserva además la torre de visión original en BF16 sin pérdida (vision_tower y embed_vision, unos 339 MB adicionales) junto con `processor_config.json` y `vision_config`, de modo que el modelo mantiene capacidad de comprensión de diagramas, ecuaciones, páginas escaneadas y manuscritos en `mlx-swift-lm` (MLXVLM.Gemma4). El alcance del recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4 E4B-it) con cuantizacion 4-bit MLX; torre de vision BF16 sin perdida |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX con `q-bits=4` y `q-group-size=64` |
| Idiomas soportados | no disponible (etiqueta `bilingual`, evaluacion de busqueda en EN+ES) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors (libreria MLX); tamano de repositorio 8,8 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y se distribuye como checkpoint MLX cuantizado a 4 bits con grupo de 64. Sobre esa base cuantizada se aplica un pase de recuperación QLoRA de 60 pasos con rango 8, limitado a las 24 capas superiores y tasa de aprendizaje 1,5e-5; la perdida de validacion baja de 0,510 a 0,422 y el resultado se fusiona de vuelta en 4 bits. El checkpoint conserva separadamente los pesos `vision_tower` y `embed_vision` en BF16 original, lo que permite procesar imagenes con `MLXVLM.Gemma4` mientras el backbone de lenguaje permanece en 4 bits recuperados.

El ajuste esta orientado a tool calling nativo mediante la variante `gemma4Native` con el modo de razonamiento desactivado (etiquetas think desactivadas), lo que reduce la latencia frente a la generacion con razonamiento activado. Los datos concretos del conjunto de entrenamiento, el numero de tokens y la composicion del dataset no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en ingles y castellano (la evaluacion cubre busqueda EN+ES).
- Tool calling nativo optimizado para el esquema `gemma4Native`, con 10 acciones distintas soportadas en el banco de pruebas.
- Razonamiento multi-salto y abstenccion controlada: el modelo obtiene 7/8 en la categoria de multi-hop y abstencion del conjunto de evaluacion.
- Modo sin herramientas (no-tool) con 6/6 en la categoria D del banco de pruebas.
- Comprension de imagenes: diagramas de PDF, ecuaciones, paginas escaneadas y escritura a mano mediante la torre de vision BF16 incluida.
- Uso en el contexto de un agente de libros: recuperacion aumentada por generacion (RAG) y busqueda en el corpus.
- Ejecucion local en Apple Silicon (MLX) con requisitos de memoria bajos; compatible con aplicaciones de escritorio y iPad de 8 GB.

## Casos de uso

- Asistente de investigacion sobre libros en iPad: el modelo gestiona preguntas sobre un PDF con tool calling nativo para localizar pasajes y responder con citas, ocupando solo 4,20 GB de RAM activa y dejando margen para el modelo de embeddings (EmbeddingGemma 2) en dispositivos de 8 GB.
- Extraccion de informacion de diagramas y ecuaciones escaneadas: gracias a la torre de vision BF16 preservada, puede leer diagramas tecnicos, formulas y manuscritos de un libro para convertirlos en texto estructurado.
- Busqueda multi-salto dentro de un corpus documental: con 7/8 en la categoria de multi-hop y abstencion, es adecuado para encadenar consultas y decidir cuando no hay evidencia suficiente en lugar de inventar.
- Integracion en aplicaciones de escritorio para Mac (PDFAssistan, Eureka Buddy) que requieren inferencia 100% local sin conexion a la nube.
- Automatizacion de agentes con herramientas en pipelines de documentos: el modo `gemma4Native` con think desactivado reduce la latencia a ~2,3 s de media por peticion en la evaluacion del autor, adecuado para interacciones conversacionales.
- Clasificacion y enrutado de peticiones sin herramientas: con 6/6 en la categoria no-tool, puede decidir cuando responder directamente y cuando invocar una accion del agente.
- Prototipado rapido en Apple Silicon: el formato MLX y la cuantizacion 4-bit reducen los requisitos de memoria en comparacion con el checkpoint BF16 del modelo base (~15 GB), facilitando iteracion en un MacBook.

## Benchmarks y rendimiento

Los datos provienen de la evaluacion de 32 casos del book-agent publicada por el autor:

| Modelo / Modo | Global | A: Busqueda (EN+ES) | B: Multi-hop y abstencion | C: Las 10 acciones | D: No-tool | Disco / RAM activa | Latencia media |
|---|---|---|---|---|---|---|---|
| Base `gemma-4-E4B-it` (`.xml` + think ON) | 29/32 (90,6%) | 8/8 | 7/8 | 9/10 | 5/6 | ~5,0 GB / ~5,3 GB | 10,45 s |
| Base `gemma-4-E4B-it` (`gemma4Native` + think OFF) | 26/32 (81,3%) | 6/8 | 5/8 | 9/10 | 6/6 | 15 GB / 14,9 GB | 3,86 s |
| PTQ 4-bit sin recuperacion | 27/32 (84,4%) | 7/8 | 5/8 | 9/10 | 6/6 | 3,9 GB / 4,20 GB | ~2,2 s |
| `RobotoDS/gemma-4-E4B-it-book-agent-4bit-mlx` (think OFF) | 30/32 (93,8%) | 7/8 | 7/8 | 10/10 | 6/6 | 3,9 GB / 4,20 GB | ~2,3 s |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) aparte de esta evaluacion especifica del dominio.

## Requisitos de hardware

- VRAM/RAM activa: 4,20 GB en el checkpoint 4-bit; 3,9 GB en disco. El checkpoint base en BF16 requiere ~14,9-15 GB de RAM activa.
- Objetivo declarado: iPad de 8 GB (por ejemplo, iPad Air M3), iPad de 16 GB y Mac con Apple Silicon.
- GPU recomendadas: no se especifican; el modelo esta en formato MLX, por lo que el despliegue natural es Apple Silicon (M-series). No hay datos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en Apple Silicon con al menos 8 GB unificados; con 4,20 GB activos queda margen frente a Jetsam en iPad de 8 GB, incluso junto a EmbeddingGemma 2.
- Opciones de despliegue: `mlx-swift-lm` (MLXVLM.Gemma4) para vision y lenguaje; el formato es MLX, por lo que no se indica compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia: ~2,3 s de media por peticion en la evaluacion del autor (frente a 10,45 s del base con think ON y 3,86 s del base con think OFF); el autor reporta una reduccion de latencia de ~4,5x.

## Comparativa con modelos similares

| Modelo | Cuantizacion / disco | RAM activa | Resultado 32 casos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `RobotoDS/gemma-4-E4B-it-book-agent-4bit-mlx` | 4-bit MLX / 3,9 GB | 4,20 GB | 30/32 (93,8%) | no disponible | Gemma | Hugging Face (autor RobotoDS) |
| `google/gemma-4-E4B-it` (base, `.xml` + think ON) | BF16 / ~5,0 GB segun tabla del autor | ~5,3 GB | 29/32 (90,6%) | no disponible | Gemma | Hugging Face (Google) |
| `google/gemma-4-E4B-it` (base, `gemma4Native` + think OFF) | BF16 / 15 GB | 14,9 GB | 26/32 (81,3%) | no disponible | Gemma | Hugging Face (Google) |
| PTQ 4-bit sin recuperacion | 4-bit MLX / 3,9 GB | 4,20 GB | 27/32 (84,4%) | no disponible | Gemma | no disponible como release publico |

## Limitaciones y advertencias

- La evaluacion se limita a 32 casos de un dominio especifico (book-agent); no hay evidencia publicada de rendimiento en tareas generales de lenguaje, codigo o matematicas.
- La ganancia de 84,4% a 93,8% se mide en el mismo banco de pruebas usado para el ajuste QLoRA; existe riesgo de sobreajuste al conjunto de evaluacion y de generalizacion limitada a otros esquemas de tool calling.
- El modelo esta optimizado para el esquema `gemma4Native` con think desactivado; fuera de esa configuracion su comportamiento puede degradarse (el base con `gemma4Native` y think OFF obtiene 81,3%).
- La cuantizacion a 4 bits introduce perdida adicional en tareas distintas del book-agent; no se han medido degradaciones en vision ni en contextos largos.
- No se informa de sesgos, longitud de contexto ni composicion de idiomas; la etiqueta `bilingual` sugiere ingles y castellano, pero no hay datos de cobertura.
- Riesgo de alucinacion en consultas sin evidencia: aunque el modelo logra 7/8 en multi-hop y abstencion, no se garantiza abstenccion sistematica.
- Licencia Gemma Terms of Use: existen restricciones especificas para uso comercial y distribucion derivada; es necesario revisar los terminos antes de integrar en producto.
- Los datos de memoria y latencia son del autor (Apple Silicon y iPad con 8 GB); no hay mediciones independientes.
- No se recomienda su uso como sustituto de un LLM generalista, sino como agente especializado en investigacion documental.

## Enlaces

- Repositorio del modelo: https://huggingface.co/RobotoDS/gemma-4-E4B-it-book-agent-4bit-mlx
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Libreria MLX: https://github.com/ml-explore/mlx (referencia de la libreria citada en la model card)
