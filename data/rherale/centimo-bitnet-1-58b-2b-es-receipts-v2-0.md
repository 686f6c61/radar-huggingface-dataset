# RHerAle/Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0

## Resumen

Centimo-BitNet-1.58b-2B-ES-Receipts v2.0 es un fine-tune en precision ternaria (1.58-bit) de `microsoft/bitnet-b1.58-2B-4T-bf16`, desarrollado por Ricardo Heredia Alessandrello (Barcelona, Espana). El modelo se especializa en el analisis de tickets de compra espanoles: clasifica cada linea del ticket en una de 15 categorias de producto (o la marca como pie de pago descartable) y devuelve un JSON compacto en una sola linea. Resuelve un problema concreto de automatizacion documental: convertir el texto OCR crudo de un recibo, con abreviaturas y ruido, en lineas estructuradas y categorizadas sin depender de un LLM grande en la nube.

Se distribuye como un unico GGUF `TQ2_0` de 816,24 MB (0,8 GB en el repositorio), lo que permite ejecutarlo en dispositivos con recursos muy limitados mediante `llama.cpp`. El checkpoint canonico corresponde a 150 pasos de entrenamiento con el metodo SN-TLoRA descrito por el autor; el modelo tiene 2.412.820.480 parametros y una ventana de contexto operativa de 2.048 tokens segun el ejemplo de despliegue incluido. La licencia es MIT.

Su relevancia actual reside en dos aspects: demuestra que un ajuste ternario de bajo rango puede especializar un modelo BitNet de 2B para una tarea de extraccion estructurada en una unica GPU de consumo, y documenta de forma transparente una advertencia critica de runtime: el GGUF declara `bitnet.hidden_activation = "relu2"` y las builds de `llama.cpp` sin soporte para esa clave ejecutan `SiLU`, corrompiendo las salidas sin emitir error.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BitNet b1.58 ternario (transformer, pesos en {-1, 0, +1}), basado en `microsoft/bitnet-b1.58-2B-4T-bf16` |
| Parametros totales | 2.412.820.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (valor usado en el ejemplo de `llama-server`; no se especifica contexto maximo de entrenamiento) |
| Tipos de cuantizacion | GGUF `TQ2_0` (ternario 2-bit, 2,0625 bpw en los 210 tensores ternarios; 2,71 bpw en el fichero completo con embeddings `Q6_K`) |
| Idiomas soportados | Espanol (`es`) |
| Licencia | MIT |
| Formato de pesos | GGUF (806 MB / 0,8 GB de repositorio) |

Datos adicionales de la model card: 42,21% de esparsidad de ceros en los pesos ternarios, 2,91% de trits modificados respecto al modelo base, `general.name = "Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0"` y `bitnet.hidden_activation = "relu2"` embebido en la cabecera.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura BitNet b1.58 de Microsoft: un transformer con pesos ternarios (1,58-bit efectivos) que sustituye las multiplicaciones en coma flotante por sumas y restas condicionales. Sobre esa base se aplica un fine-tune de bajo rango en espacio ternario denominado Scale-Normalized Ternary LoRA (SN-TLoRA), con `r=32`, `alpha=64`, 210 capas lineales y `lr=1,2e-3`, combinado con clamped soft crystallization (`beta` de 0,65 a 1,00) durante 150 pasos con semilla 42. El autor denomina SN-TLoRA a esta formulacion para evitar colisiones con Song & Lee (2026); la cabecera GGUF conserva la etiqueta antigua `BitLoRA-STE` de la exportacion v2.0.

Los datos de entrenamiento son exclusivamente tickets sinteticos en espanol generados a partir de un catalogo de 2.923 productos: 1.623 productos de Open Food Facts Spain (ODbL 1.0), 256 de Open Beauty Facts Spain (ODbL 1.0) y 1.044 entradas minoristas genericas escritas a mano. No se usaron tickets reales ni datos privados. El autor documenta un estudio de escalado (Paper v3.0) segun el cual prolongar el entrenamiento a 847-848 pasos (6,80% de trits modificados frente a 2,91%) satura la puntuacion en espanol (`S_CITC`: 71,12 a 71,49), degrada el conjunto `ood_new19` (54,14 a 52,28) y, sobre `CORD-200 v3.0`, reduce el Youden J (73,58 a 72,49, p = 0,303), eleva los descartes falsos (11,91% a 18,55%, p = 0,0001) y aumenta la reescritura excesiva de nombres extranjeros (27,89% a 41,14%). Por eso el checkpoint de 150 pasos se mantiene como release canonico.

## Capacidades

- Clasificacion de lineas de ticket en 15 categorias: fruta/verdura, carne/pescado/embutido, lacteos/huevos, pan/bolleria, despensa/pasta/aceite, preparados/pizza/congelados, bebidas, snacks/dulces, higiene, limpieza/hogar, bazar/ropa, bar/restaurante, farmacia, gasolina/transporte/parking y descuento.
- Filtrado posicional independiente de pies de pago y lineas no articulo (TARJETA, TOTAL, IVA), marcadas con categoria `-1` y el literal `DESCARTAR`.
- Salida estructurada estricta: JSON compacto en una linea con formato `[[i,"Nombre limpio",c],...]` sin texto ni markdown.
- Limpieza y normalizacion superficial de nombres de producto (mayusculas a capitalizacion natural, expansion de abreviaturas como `PINA NAT. RODAJAS` a `Piña natural rodajas`).
- Entrada en formato `0:TEXT` (indice y texto separados por dos puntos sin espacio), con prefijo opcional `Comercio: <nombre>`.
- Ejecucion determinista con decodificacion greedy (`temperature = 0.0`, `repeat_penalty = 1.05`).
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento; la model card no menciona etiquetas think.

## Casos de uso

- Clasificacion de gasto domestico a partir de fotos de ticket: tras OCR, el texto se presenta en formato `0:TEXT` y el modelo devuelve cada linea con su categoria, permitiendo agregar gasto por tipo sin enviar el ticket a servicios en la nube.
- Digitalizacion de tickets en aplicaciones moviles offline: el GGUF de 0,8 GB cabe en un dispositivo con cuantizacion ternaria y `llama.cpp`, de modo que la inferencia ocurre localmente sin conexion.
- Contabilidad de pequenos comercios y autonomos: el categorizador permite agrupar compras por tipo (despensa, bebidas, higiene) directamente desde el texto del ticket para pre-clasificar asientos contables y revisarlos despues.
- Control de gasto corporativo en tarjetas de empresa: los tickets con pie de pago (TARJETA, TOTAL, IVA) se descartan automaticamente gracias al filtro no-articulo, reduciendo ruido en los informes.
- Integracion en pipelines ETL de facturacion: el endpoint compatible con OpenAI de `llama-server` permite llamar al modelo desde un servicio en Python y escribir el JSON resultante en una tabla con 15 clases fijas, con salida determinista al fijar `temperature = 0.0`.
- Procesado de tickets en hardware de borde (cajas de pago, terminales POS o Raspberry Pi con `llama.cpp`): el formato `TQ2_0` reduce el ancho de banda de memoria y el consumo energetico frente a un modelo en bf16, adecuado para despliegues con pocos recursos.
- Normalizacion de catalogos de productos a partir de listados de tickets: se puede usar como paso previo de categorizacion masiva de descripciones de compra abreviadas antes de alimentar un buscador o un sistema de analitica de precios.

## Benchmarks y rendimiento

| Conjunto | Metrica | Resultado (release v2.0, 150 pasos) | Checkpoint 847-848 pasos |
|---|---|---|---|
| `CORD-200 v3.0` (`valid_line`, N=200) | Youden J | 73,58 | 72,49 (p = 0,303) |
| `CORD-200 v3.0` | Descartes falsos | 11,91% | 18,55% (p = 0,0001) |
| `CORD-200 v3.0` | Reescribura excesiva de nombres extranjeros | 27,89% | 41,14% |
| `S_CITC` (espanol) | puntuacion | 71,12 | 71,49 |
| `ood_new19` | puntuacion | 54,14 | 52,28 |
| Regla regex de precio final (linea base) | Youden J / FDR | J = 5,71 / FDR = 81,64% | no aplica |

El autor detalla que el benchmark `CORD-200 v3.0` se compone de 512 filas de articulos con cantidad y precio, mas 324 filas no-articulo reconstruidas a partir de cajas `valid_line` del conjunto indonesio/ingles `naver-clova-ix/cord-v2`. Ademas, en entradas reales la normalizacion de nombres de producto produce una ganancia negativa de `-2,16` de media entre semillas frente a un `CER_in = 25,96%`, por lo que el autor no recomienda usar el modelo como normalizador libre de cadenas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,2 GB para los pesos en `TQ2_0`, mas la memoria del contexto KV para hasta 2.048 tokens; el contenedor completo ocupa 0,8 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; se ejecuta en RTX 4090, RTX 3060, Jetson Orin, Apple Silicon y GPUs de gama baja. El ejemplo de la model card usa `-c 2048 -t 4`, lo que sugiere que funciona tambien en CPU con 4 hilos.
- Cabe en GPU de consumo: si, con amplio margen, incluso en GPUs integradas con al menos 2 GB de memoria compartida.
- Opciones de despliegue: `llama.cpp`/`llama-server` con el parche `llama_cpp_bitnet_2b4t.patch` incluido (obligatorio si la build no soporta `bitnet.hidden_activation`), y por formato GGUF es compatible con ecosistemas basados en `llama.cpp` (Ollama o LM Studio) siempre que se aplique el mismo parche o una version con soporte para `relu2`. No se menciona soporte en vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la cabecera GGUF hereda `temperature = 0.6` y `top_p = 0.9`, por lo que hay que sobreescribirlos a `temperature = 0.0` para obtener salidas deterministas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Centimo-BitNet-1.58b-2B-ES-Receipts v2.0 | 2,41B (ternario, `TQ2_0`) | 2.048 tokens (ejemplo) | Categorizacion de tickets espanoles en 15 clases | MIT | GGUF en Hugging Face |
| microsoft/bitnet-b1.58-2B-4T-bf16 | 2,4B (bf16/ternario) | no disponible | Modelo base generalista multilingue | MIT | Hugging Face |
| LLM generalista de 7-8B en cuantizacion 4-bit (p. ej. Llama 3.1 8B) | ~8B | 8K-128K | Generico, requiere prompt y few-shot para la tarea de tickets | Licencia comunitaria | Amplia |
| Pipeline OCR + reglas/regex o clasificador ligero | no aplica | no aplica | Extraccion y filtrado de lineas de ticket | MIT/varias | Local |

Frente al modelo base de Microsoft, este fine-tune sacrifica generalidad a cambio de cumplimiento de esquema y una tasa de descartes falsos del 11,91% en `CORD-200`; frente a un LLM generalista de 8B, reduce el peso de 0,8 GB a un orden de magnitud menor y puede ejecutarse en dispositivos de borde, aunque no se dispone de comparativa directa de calidad con esos modelos en los datos proporcionados.

## Limitaciones y advertencias

- Advertencia critica de runtime: el GGUF declara `bitnet.hidden_activation = "relu2"`. Las builds de `llama.cpp` sin soporte para esa clave (PRs `#25885`, `#26751`, `#33441` e issue `#33597`) ejecutan `SiLU` en su lugar y corrompen todas las salidas sin error. Es imprescindible aplicar `llama_cpp_bitnet_2b4t.patch` (que toca `conversion/bitnet.py`, `gguf-py/gguf/tensor_mapping.py` y `src/models/bitnet.cpp`) antes de ejecutar el modelo.
- Contrato de uso estricto: es necesario usar el prompt de sistema exacto, el formato `0:TEXT` sin espacio tras los dos puntos y decodificacion greedy (`temperature = 0.0`, `repeat_penalty = 1.05`). La cabecera hereda `temperature = 0.6` y `top_p = 0.9`; omitir el override introduce salidas no deterministas, y parafrasear el prompt o alterar el espaciado degrada el cumplimiento del esquema.
- Normalizacion de nombres no fiable: el autor desaconseja explicitamente usar el modelo como normalizador libre de cadenas; en entradas reales la ganancia de expansion de abreviaturas es de `-2,16` de media entre semillas frente a un `CER_in = 25,96%`. Conviene conservar el texto OCR original o limpiado por reglas para mostrar al usuario.
- Entrenamiento solo sintetico: los datos provienen de un catalogo sintetico de 2.923 productos (Open Food Facts Spain, Open Beauty Facts Spain y entradas manuales); no hay tickets reales en el entrenamiento, lo que puede introducir sesgo hacia el formato sintetico y reducir el rendimiento en formatos de ticket no representados.
- Alcance de idioma y tarea: solo espanol, solo tickets de Espana y solo 15 clases fijas; no es un modelo conversacional general ni admite otros idiomas.
- Riesgo de alucinacion en lineas ruidosas: el modelo puede reescribir nombres de productos extranjeros de forma incorrecta (27,89% de reescrituras excesivas en `CORD-200`), por lo que la salida deberia validarse con el OCR original antes de usarla en produccion.
- Licencia: MIT para los pesos, pero el catalogo sintetico atribuye datos de Open Food Facts y Open Beauty Facts bajo ODbL 1.0, con las obligaciones de atribucion que ello implica.
- Reproduccion limitada: la model card original se corta antes de listar artefactos o enlaces adicionales, y los datos de benchmarks no cubren tareas generalistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RHerAle/Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/ricardoherediaalessandrello
- Modelo base: https://huggingface.co/microsoft/bitnet-b1.58-2B-4T-bf16
- Repositorio de `ggml-org/llama.cpp` (PRs `#25885`, `#26751`, `#33441`; issue `#33597`): https://github.com/ggml-org/llama.cpp
- Conjunto de datos de referencia: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Open Food Facts: https://world.openfoodfacts.org
- Open Beauty Facts: https://world.openbeautyfacts.org
- Patch `llama_cpp_bitnet_2b4t.patch` y paper v3.0: no disponibles como enlaces directos en la informacion proporcionada; se mencionan en la model card del repositorio.
