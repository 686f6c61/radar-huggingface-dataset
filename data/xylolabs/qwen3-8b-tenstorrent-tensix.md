# Xylolabs/Qwen3-8B-Tenstorrent-Tensix

## Resumen

Qwen3-8B-Tenstorrent-Tensix es una cuantizacion del modelo Qwen3-8B de Alibaba Qwen, adaptada especificamente para su ejecucion en aceleradores NPU Tensix de Tenstorrent. La publica Xylolabs, que aplica su propia tecnica de cuantizacion en coma flotante por bloques (block floating point, BFP) con GPTQ para producir pesos en formatos bfloat4_b y bfloat8_b que el hardware Tensix puede consumir directamente a traves de las librerias tt-metal y ttnn. El modelo base Qwen3-8B es un transformer denso de 8 mil millones de parametros con modo de razonamiento explicito y una ventana de contexto nativa de 32.768 tokens, extensible hasta 131.072.

El problema que resuelve esta variante es la brecha entre los modelos de pesos abiertos convencionales, pensados para GPU, y el ecosistema de aceleradores Tensix, que requieren disposiciones de memoria en tiles y tipos de dato BFP propios. En lugar de reimplementar el modelo para cada NPU, Xylolabs entrega los pesos ya empaquetados en el formato que ttnn espera, junto con scripts de verificacion y empaquetado, de modo que el despliegue se reduce a descargar la carpeta adecuada y cargarla en el dispositivo.

La relevancia practica esta en que ofrece dos compromisos de precision: una variante BFP4 de 7,152 GB empaquetados con una divergencia KL media de 0,0342 respecto a BF16, y una variante BFP8 de 9,870 GB con KL de 0,00100. Esa eleccion explicita entre memoria y fidelidad, medida sobre 16.240 posiciones de texto en ingles y coreano, es lo que permite planificar el despliegue en funcion de la capacidad de DRAM disponible en la tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 8 mil millones (modelo base Qwen3-8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen3-8B, extensibles a 131.072 (heredado del base) |
| Tipos de cuantizacion | bfloat4_b (MLP) + bfloat8_b (atencion) en la variante BFP4; bfloat8_b en atencion y MLP en la variante BFP8; resto en bf16 |
| Idiomas soportados | no disponible en la model card de esta cuantizacion (heredados de Qwen3-8B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos JSON de cuantizacion (quant4.json, model.safetensors.index.json), mas scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe el entrenamiento del modelo base: se limita a indicar que los pesos provienen de Qwen/Qwen3-8B y que han sido cuantizados para NPU Tensix. La innovacion tecnica propia de esta publicacion es el pipeline de cuantizacion BFP con GPTQ implementado en el repositorio tensix-bfp-gptq v0.1.0. En la variante BFP4 se asignan bfloat4_b a las capas MLP y bfloat8_b a la atencion, dejando el resto de tensores en bf16; en la variante BFP8 se aplica bfloat8_b tanto a atencion como a MLP. El resultado se empaqueta en el layout TILE_LAYOUT que ttnn requiere, con un mapa de indices que asocia cada tensor a su shard.

El repositorio incluye utilidades para verificar la integridad de la conversion: pack_tensix.py empaqueta las matrices en el formato Tensix y verify_grid.py comprueba la ida y vuelta de los valores empaquetados, con la opcion de hacer el round-trip directamente sobre el dispositivo mediante el flag --device. La validacion de fidelidad se expresa como divergencia KL media frente a BF16 sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano, tanto en texto plano como aplicando la plantilla de chat.

## Capacidades

- Generacion de texto y razonamiento en el mismo rango de capacidades que Qwen3-8B, incluido el modo de razonamiento con etiquetas think del modelo base.
- Generacion de codigo y resolucion de problemas matematicos, heredadas del modelo original.
- Soporte multilingue heredado de Qwen3-8B; la model card de esta cuantizacion no enumera idiomas concretos.
- Uso mediante transformers con el tokenizador y la plantilla de chat de Qwen3.
- Ejecucion nativa en NPU Tensix mediante ttnn, con conversion directa de tensores a bfloat4_b y bfloat8_b en DRAM_MEMORY_CONFIG.
- No se documentan en esta model card capacidades de vision, audio, tool calling ni agentes especificas de la variante cuantizada.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta bfp8 en una NPU Tensix para servir Qwen3-8B con perdida de fidelidad minima (KL 0,00100), adecuado cuando la DRAM del acelerador permite el formato de 9,870 GB.
- Inferencia con restricciones de memoria: usar la carpeta bfp4 (7,152 GB) cuando el presupuesto de DRAM es ajustado y se acepta una KL media de 0,0342, por ejemplo en tarjetas con menos memoria por chip.
- Evaluacion comparativa de cuantizaciones: emplear las dos carpetas del mismo repositorio para medir el impacto de BFP4 frente a BFP8 sobre las mismas tareas, ya que ambas comparten base y metodologia.
- Integracion en pipelines de transformers: la variante bfp4 se puede cargar con AutoModelForCausalLM en dtype bfloat16 y device_map auto, lo que permite usarla como sustituto directo del modelo base en scripts existentes.
- Verificacion de integridad en produccion: ejecutar verify_grid.py con --device antes de desplegar para confirmar que el empaquetado en la NPU reproduce los valores de los safetensors.
- Procesamiento de texto en ingles y coreano: el modelo se valido explicitamente sobre WikiText-2 y Wikipedia en coreano, lo que respalda su uso en tareas de generacion y resumen en esos dos idiomas.

## Benchmarks y rendimiento

| Variante | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 7,152 | 0,0342 |
| Xylolabs BFP8 | Atencion y MLP bfloat8_b; resto bf16 | 9,870 | 0,00100 |

La KL se calculo sobre 16.240 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), en texto plano y con la plantilla de chat. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas para esta cuantizacion; la model card remite a BENCHMARKS.md para la comparacion completa con variantes rivales.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, con las librerias tt-metal, ttnn y tt-forge.
- Memoria: la variante BFP4 ocupa 7,152 GB empaquetados y la BFP8 9,870 GB; el repositorio completo son 30,3 GB, por lo que conviene descargar solo la carpeta necesaria con el flag --include.
- GPU: no es el destino principal; la carga via transformers con device_map auto permite probar en GPU convencional, pero el rendimiento optimizado requiere Tensix.
- Cabe en GPU de consumo solo en la variante BFP4 y con holgura limitada, dado el tamano empaquetado; no se aportan cifras de VRAM adicional para activaciones ni cache KV.
- Despliegue: transformers para la variante bfp4, y ttnn.open_device con ttnn.as_tensor para la ejecucion en Tensix; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-8B-Tenstorrent-Tensix | 8B | 32.768 (hasta 131.072) | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face, 171 descargas |
| Qwen/Qwen3-8B (base) | 8B | 32.768 (hasta 131.072) | BF16 original | Apache 2.0 | Hugging Face |
| Qwen3-8B-Tenstorrent-Tensix-BFP4 (anterior) | 8B | 32.768 (hasta 131.072) | BFP4 | Apache 2.0 | Fusionado en este repositorio desde 2026-11-27 |
| Qwen3-8B-Tenstorrent-Tensix-BFP8 (anterior) | 8B | 32.768 (hasta 131.072) | BFP8 | Apache 2.0 | Fusionado en este repositorio desde 2026-11-27 |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento de esta cuantizacion con alternativas de otros autores; la unica metrica publicada es la divergencia KL frente a BF16.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: KL media de 0,0342 en BFP4 frente a 0,00100 en BFP8. La variante BFP4 puede acumular errores en tareas de razonamiento largo o generacion de codigo.
- El modelo esta pensado para Tensix; fuera de ese hardware se pierde la ventaja de formato y hay que recurrir a la carga generica con transformers.
- La validacion de fidelidad cubre solo ingles y coreano; no hay evaluacion publicada en castellano ni en otros idiomas.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de seguridad de esta variante; deben asumirse los del modelo base Qwen3-8B.
- Licencia Apache 2.0, con cambios listados en NOTICE; los scripts pack_tensix.py y verify_grid.py proceden de tensix-bfp-gptq v0.1.0 bajo la misma licencia.
- El repositorio completo pesa 30,3 GB; descargar sin filtrar la carpeta consume mas espacio del necesario.
- No se documentan cifras de latencia, throughput ni consumo energetico en Tensix, lo que impide dimensionar un despliegue en produccion solo con esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado y verificacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico de Qwen3: https://arxiv.org/abs/2505.09388
- Benchmarks comparativos: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix/blob/main/LICENSE
