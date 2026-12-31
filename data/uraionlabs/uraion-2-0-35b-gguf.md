# UraionLabs/Uraion-2.0-35B-GGUF

## Resumen

Uraion 2.0 35B (GGUF) es la version cuantizada en formato GGUF de `UraionLabs/Uraion-2.0-35B`, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con unos 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Lo desarrolla Uraion Labs a partir del modelo base `Qwen/Qwen4-35B-A3B`, sobre el que aplica un post-entrenamiento orientado a programacion con presupuesto acotado, agentes con uso de herramientas y razonamiento conciso.

El problema que aborda es el coste de razonamiento en flujos agenticos y de generacion de codigo: segun la model card, reduce el consumo de tokens de pensamiento entre un 24,1 % y un 39,5 % frente al modelo base en las pruebas publicadas, con mejoras en tareas de ingenieria de software sobre repositorio (76,2 % frente a 53,8 %) y de fiabilidad de herramientas (99,0 % frente a 92,0 %). La arquitectura combina atencion lineal DeltaNet con capas MoE dispersas, y la etiqueta del repositorio apunta a una ventana de contexto de 1 millon de tokens.

Esta ficha corresponde exclusivamente al repositorio de cuantizaciones GGUF (de 1 bit a 16 bits, con imatrix y K-quants) pensado para `llama.cpp`, Ollama, LM Studio, KoboldCpp, Jan y text-generation-webui. Es relevante ahora porque permite ejecutar un MoE de 35B con solo 3B activos en equipos de consumo, portatiles Apple Silicon y servidores modestos sin GPU de gran memoria. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la propia model card advierte de que la subida de ficheros seguia en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso derivado de Qwen4-35B-A3B, con atencion lineal DeltaNet y etiquetas de qwen4_moe |
| Parametros totales | ~35B |
| Parametros activos | ~3B (variante 35B-A3B) |
| Longitud de contexto | 1M tokens (segun etiqueta `1m-context`) |
| Tipos de cuantizacion | 1-bit (`IQ1_S`, `IQ1_M`); 2-bit (`IQ2_XXS`, `IQ2_XS`, `IQ2_S`, `IQ2_M`, `Q2_K`); 3-bit (`IQ3_XXS`, `IQ3_XS`, `IQ3_S`, `IQ3_M`, `Q3_K`); 4-bit (`IQ4_XS`, `IQ4_NL`, `Q4_K_S`, `Q4_K_M`, `Q4_K_XL`); 5-bit (`Q5_K_S`, `Q5_K_M`); 6-bit (`Q6_K`); 8-bit (`Q8_0`); 16-bit (`BF16`, `F16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); cuantizaciones calibradas con `imatrix-Uraion-2.0-35B.gguf` |

## Arquitectura y entrenamiento

El modelo es un MoE disperso de ~35B de parametros totales del que solo unos 3B se activan por token, derivado de `Qwen/Qwen4-35B-A3B` y post-entrenado por Uraion Labs. Las etiquetas del repositorio indican atencion lineal DeltaNet combinada con MoE disperso y una ventana de contexto de 1M tokens, lo que reduce el coste del KV-cache frente a un modelo denso equivalente. El pipeline declarado es `text-generation` y el repositorio base es la version BF16 `UraionLabs/Uraion-2.0-35B`, con relacion `quantized`.

No se dispone del numero de tokens de entrenamiento, la composicion del dataset, ni los detalles de la fase de RLHF/DPO o del post-entrenamiento (la model card remite a la del modelo padre BF16 para la metodologia completa). Si se detalla el proceso de cuantizacion: todos los ficheros IQ y K-quant, desde 1 bit (`IQ1_S`) hasta 16 bits (`BF16`/`F16`), se generaron con una matriz de importancia (`imatrix`) calibrada especificamente para el modelo, y la model card subraya que las cifras de referencia se obtuvieron con `UD-IQ4_XS` en `llama.cpp b13733` sobre una NVIDIA L4 con `temperature = 0.0`, `reasoning_effort = high` y una sola muestra por item. Los cuantizados de 1 y 2 bits degradan de forma medible el esquema de herramientas, la sintaxis de codigo y el razonamiento multi-paso.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con modo de razonamiento conciso orientado a eficiencia de tokens.
- Generacion y depuracion de codigo, incluida generacion de parches y resolucion de tareas sobre repositorios (SWE-agent).
- Uso de herramientas: `tool calling` y `function calling`, con una fiabilidad declarada del 99,0 % en el conjunto de evaluacion de herramientas.
- Operacion agentica y razonamiento multi-paso, con soporte de interfaces de linea de comandos (CLI) y flujos de agente de codigo.
- Razonamiento matematico y STEM (etiquetas `math`, `stem`), con subconjuntos evaluados de MATH-500 y GSM8K.
- Contexto largo de hasta 1M tokens.
- Cuantizacion agresiva para despliegue local: desde 1 bit hasta 16 bits, con variantes imatrix y K-quants.

## Casos de uso

- Agente de codigo sobre repositorio en local: con 3B parametros activos y contexto de 1M, el modelo puede cargar arboles de proyecto extensos y generar parches dentro de un bucle de agente sin depender de un servicio en la nube, manteniendo el 76,2 % de exito reportado en tareas SWE con Docker.
- Asistente de CLI para desarrolladores: la fiabilidad de herramientas del 99 % permite encadenar llamadas a shell, lectura de ficheros y ejecucion de tests con baja tasa de fallos de esquema, integrable en un flujo tipo `llama.cpp` + script orquestador.
- Atencion al cliente automatizada multi-turno: la ventana de 1M tokens permite arrastrar historial e historial de tickets largos sin truncado, y el razonamiento conciso reduce el coste por respuesta en produccion.
- Revision de codigo y deteccion de errores en CI: el modelo puede analizar diffs y generar comentarios o parches propuestos en un pipeline de integracion continua, ejecutandose en una GPU de gama media o incluso en CPU con offload.
- Automatizacion de tareas internas con privacidad de datos: al ejecutarse con `llama.cpp` u Ollama en infraestructura propia, evita enviar codigo propietario a APIs externas, lo que encaja con cargas de trabajo sujetas a requisitos de confidencialidad.
- Prototipado en portatiles Apple Silicon: las variantes de 3 y 4 bits caben en memoria unificada de 16-32 GB, permitiendo pruebas de agentes y generacion de codigo sin GPU dedicada.
- Evaluacion comparativa y experimentacion academica: el rango completo de cuantizaciones de 1 a 16 bits permite medir el impacto de la compresion en tareas de codigo y razonamiento con un mismo modelo base.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card y corresponden a una ejecucion de referencia con `llama.cpp b13733` en cuantizacion `UD-IQ4_XS`, sobre NVIDIA L4, `temperature = 0.0`, `reasoning_effort = high` y una muestra por item. La propia model card advierte de que estos numeros de referencia no se trasladan automaticamente a todas las cuantizaciones de 1 a 16 bits y que las de 1 y 2 bits degradan de forma apreciable.

| Suite / benchmark | Items | Uraion 2.0 35B (IQ4_XS) | Qwen4-35B-A3B (IQ4_XS) | Delta de pensamiento |
|---|---:|---:|---:|---:|
| Multidominio held-out global | 500 | 85,2 % (426/500) | 80,8 % (404/500) | -39,5 % |
| SWE sobre repositorio (Docker) | 80 | 76,2 % (61/80) | 53,8 % (43/80) | no disponible |
| Fiabilidad de herramientas | 100 | 99,0 % (99/100) | 92,0 % (92/100) | no disponible |
| Codigo autonomo held-out | 120 | 74,2 % (89/120) | 75,0 % (90/120) | no disponible |
| Seguimiento de instrucciones | 80 | 91,2 % (73/80) | 92,5 % (74/80) | no disponible |
| Razonamiento general | 80 | 92,5 % (74/80) | 93,8 % (75/80) | no disponible |
| GPQA Diamond (`max_tokens=8192`) | 198 | 76,3 % (151/198) | 72,7 % (144/198) | -36,6 % (1.240 vs 1.956 tokens) |
| HumanEval (pass@1 en Docker) | 164 | 97,0 % (159/164) | 95,7 % (157/164) | -30,2 % (108 vs 155 tokens) |
| MATH-500 (subconjunto) | 100 | 81,0 % (81/100) | 81,0 % (81/100) | -24,1 % (228 vs 300 tokens) |
| GSM8K (subconjunto) | 100 | 98,0 % (98/100) | 98,0 % (98/100) | -9,7 % (40 vs 44 tokens) |

La model card menciona ademas una descomposicion de victorias en SWE con tope de presupuesto de 19 sobre 21, cuyas estadisticas completas remite a la ficha del modelo BF16 padre.

## Requisitos de hardware

- VRAM estimada: la model card recomienda elegir una cuantizacion entre 2 y 4 GB menor que la memoria libre disponible (VRAM o memoria unificada en Apple Silicon) para dejar margen al KV-cache. Como orientacion general del formato: las variantes de 1-2 bits se situarian en el entorno de 8-12 GB, las de 2-3 bits en 12-16 GB, y las de 4-8 bits por encima de 16-24 GB; los tamanos exactos en GB y los BPW no estan disponibles porque el repositorio aparece con 0,0 GB y la subida estaba en curso.
- GPU recomendadas: la referencia de benchmarks se ejecuto en NVIDIA L4; por tamano de memoria son adecuadas GPUs de 16-24 GB (RTX 4090, A10, L4, RTX 4080) para cuantizaciones de 3-4 bits, y A100/H100 para 8-16 bits o contextos muy largos.
- Compatibilidad con GPU de consumo: si, siempre con cuantizacion agresiva. En 12-16 GB la model card recomienda `IQ2_M` o `Q2_K_XL`; en 8-12 GB indica `IQ1_M` o `IQ2_XXS` solo para restricciones extremas.
- Opciones de despliegue: `llama.cpp`, Ollama, LM Studio, KoboldCpp, Jan y text-generation-webui; tambien hay soporte declarado de CUDA y Metal, y de offload a CPU.
- Latencia y throughput: no se han publicado cifras de latencia ni de tokens por segundo en la informacion disponible. La model card senala cualitativamente que, con solo ~3B parametros activos, la decodificacion sigue siendo responsiva aunque algunas capas de expertos residan en RAM del host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uraion 2.0 35B GGUF | 35B totales / ~3B activos | 1M | 85,2 % multidominio held-out; 76,2 % SWE; 97,0 % HumanEval (IQ4_XS) | Apache 2.0 | Repositorio GGUF con cuantizaciones de 1 a 16 bits (subida en curso) |
| Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | 80,8 % multidominio held-out; 53,8 % SWE; 95,7 % HumanEval (IQ4_XS) | no disponible | Modelo base y origen del post-entrenamiento |
| Uraion-2.0-35B (BF16) | 35B totales / ~3B activos | 1M (segun etiquetas del repo GGUF) | Metodologia y estadisticas completas de referencia | Apache 2.0 | Repositorio no cuantizado, mismo autor |
| Alternativas GGUF de 35B MoE de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de terceros no puede completarse con los datos disponibles: la informacion proporcionada solo permite contrastar con el Qwen4-35B-A3B base y con la version BF16 del propio Uraion 2.0 35B.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen4-35B-A3B hereda las caracteristicas del modelo base, cuyo comportamiento en sesgos no se detalla.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; en tareas agenticas la fiabilidad de herramientas del 99 % deja un 1 % de fallos de esquema de herramienta que conviene capturar con validacion en produccion.
- Degradacion por cuantizacion: la model card indica explicitamente que las cuantizaciones de 1 y 2 bits degradan de forma medible el esquema de herramientas, la sintaxis de codigo y el razonamiento multi-paso, y que los numeros de benchmark de `UD-IQ4_XS` no se trasladan automaticamente a otros niveles.
- Idiomas: el unico idioma declarado es ingles (`en`), por lo que el rendimiento en castellano no esta garantizado ni evaluado.
- Estado del artefacto: el repositorio figura con 0,0 GB y 0 descargas, y la model card avisa de que los ficheros y las sumas SHA256 seguian subiendose; no debe usarse en produccion sin verificar integridad y tamanos definitivos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen4-35B-A3B, no disponible en la informacion.
- Etiquetado experimental: el repositorio incluye la etiqueta `experimental`, y la evaluacion de referencia usa una unica muestra por item, por lo que la varianza de los resultados no esta cuantificada.
- Contexto de 1M: la ventana de contexto aparece como etiqueta del repositorio, sin resultados de evaluacion especificos a esa longitud ni mediciones de memoria del KV-cache, que puede ser considerable en MoE con atencion lineal.

## Enlaces

- Repositorio GGUF: https://huggingface.co/UraionLabs/Uraion-2.0-35B-GGUF
- Modelo base BF16: https://huggingface.co/UraionLabs/Uraion-2.0-35B
- Modelo de origen Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia en el repositorio: https://huggingface.co/UraionLabs/Uraion-2.0-35B-GGUF/blob/main/LICENSE
- Sitio del autor: https://uraionlabs.com/
