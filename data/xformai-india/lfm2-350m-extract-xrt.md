# XformAI-india/LFM2-350M-Extract-xrt

## Resumen

LFM2-350M-Extract-xrt es una conversión del modelo LiquidAI/LFM2-350M-Extract de Liquid AI a archivos `.xrt`, el formato del runtime de inferencia on-device de XformAI. El modelo original es un transformer de 350 millones de parámetros especializado en extracción de campos estructurados: recibe un documento y devuelve un objeto JSON con los campos solicitados mediante el prompt de sistema. Los pesos son los originales de Liquid AI, convertidos directamente desde el checkpoint publicado sin reentrenamiento; solo varía el número de bits por peso entre los archivos.

La relevancia práctica de esta ficha reside en el empaquetado: seis archivos cuantizados entre 16 y 3 bits por peso (de 711 MB a 187 MB) pensados para ejecución en dispositivos móviles. El autor reporta equivalencia funcional con la librería transformers en tokenizador (40 de 40 casos), plantilla de chat y selección de token (96 de 96 posiciones), y ofrece mediciones de velocidad en un MediaTek Dimensity 1200. El repositorio ocupa 2,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LFM2; detalles internos no disponibles) |
| Parámetros totales | 350 millones (según el nombre del modelo base) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 16, 8, 6, 5, 4 y 3 bits por peso (formato `.xrt`) |
| Idiomas soportados | No disponibles |
| Licencia | `lfm1.0` (licencia de Liquid AI, etiquetada como "other") |
| Formato de pesos | `.xrt` (packs de un solo archivo para el runtime XRT) |

Tamaños por archivo según la model card:

| Archivo | Bits por peso | Tamaño | Velocidad en móvil (Dimensity 1200) |
|---|---|---|---|
| `LFM2-350M-Extract-q16.xrt` | 16 | 711 MB | 27 tokens/s |
| `LFM2-350M-Extract-q8.xrt` | 8 | 357 MB | 72 tokens/s |
| `LFM2-350M-Extract-q6.xrt` | 6 | 312 MB | 73 tokens/s |
| `LFM2-350M-Extract-q5.xrt` | 5 | 268 MB | 73 tokens/s |
| `LFM2-350M-Extract-q4.xrt` | 4 | 223 MB | 91 tokens/s |
| `LFM2-350M-Extract-q3.xrt` | 3 | 187 MB | 92 tokens/s |

## Arquitectura y entrenamiento

El modelo subyacente es LiquidAI/LFM2-350M-Extract, un transformer de 350 millones de parámetros de la familia LFM2 de Liquid AI, afinado específicamente para extracción de campos de documentos en formato JSON. La model card de esta conversión no detalla la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base y no están incluidos en la información disponible.

La conversión a `.xrt` no modifica los pesos: se parte del checkpoint publicado y se empaqueta en archivos de un solo fichero con distinto número de bits por peso. El autor declara verificación de equivalencia frente a transformers con los pesos publicados: coincidencia en 40 de 40 casos de tokenizador, misma salida de la plantilla de chat y mismo token elegido en 96 de 96 posiciones. El archivo de 3 bits se describe como redondeado con calibración. No se mencionan innovaciones como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Extracción de campos estructurados de documentos: recibe un documento como pregunta y una descripción del esquema JSON en el prompt de sistema, y devuelve el JSON con los campos solicitados.
- Salida en JSON válido: en las pruebas del autor con una factura de dos líneas, los archivos de 4 a 16 bits extraen todos los campos correctamente; el de 3 bits produce JSON válido y números correctos pero acorta una descripción.
- Ejecución on-device: los packs `.xrt` están pensados para el runtime XRT de XformAI en dispositivos móviles.
- Aceleración por GPU del dispositivo: el autor indica que la Mali-G77 puede ejecutar los productos de matriz grandes del modelo y produce el mismo JSON, aunque con menor velocidad que la CPU (69 tokens/s a 8 bits y 87 a 4 bits).
- Control de temperatura y número de hilos en la CLI (`--temp 0 --threads 4`).
- Tool calling, agentes, razonamiento multi-paso, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Extracción de datos de facturas en móvil: el modelo convierte una factura en JSON con los campos definidos en el prompt de sistema; con el archivo de 4 bits (223 MB) se obtienen 91 tokens/s en un Dimensity 1200 y todos los campos correctos en la prueba del autor.
- Digitalización de documentos en aplicaciones offline: al ejecutarse en el dispositivo sin conexión, permite procesar formularios, recibos o albaranes localmente, evitando enviar documentos sensibles a la nube.
- Procesamiento por lotes en dispositivos con recursos limitados: el archivo de 3 bits (187 MB) reduce el espacio en disco y memoria, adecuado cuando se prioriza el tamaño y se acepta revisar la salida, ya que el autor lo señala como el más débil.
- Integración en pipelines de extracción con esquema variable: el esquema se describe en el prompt de sistema, de modo que la misma aplicación puede pedir distintos conjuntos de campos sin cambiar de modelo.
- Extracción en el borde de red (edge computing): el runtime XRT y los packs de un solo archivo simplifican el despliegue en terminales industriales o puntos de venta con CPU ARM.
- Validación de extracción en servidor con el archivo de 16 bits: cuando se requiere máxima fidelidad respecto al checkpoint original, el archivo q16 (711 MB) ofrece la conversión sin pérdida de bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son las mediciones de velocidad y la prueba cualitativa de extracción de una factura:

| Archivo | Bits | Velocidad (Dimensity 1200, CPU, 4 hilos) | Resultado en factura de prueba |
|---|---|---|---|
| q16 | 16 | 27 tokens/s | Todos los campos correctos |
| q8 | 8 | 72 tokens/s | Todos los campos correctos |
| q6 | 6 | 73 tokens/s | Todos los campos correctos |
| q5 | 5 | 73 tokens/s | Todos los campos correctos |
| q4 | 4 | 91 tokens/s | Todos los campos correctos |
| q3 | 3 | 92 tokens/s | JSON válido, números correctos, una descripción acortada |

En GPU (Mali-G77): 69 tokens/s a 8 bits y 87 tokens/s a 4 bits, con el mismo JSON.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 187 MB (3 bits) y 711 MB (16 bits) de pesos; el consumo total de memoria no está detallado.
- GPU recomendadas: no se especifican GPU de escritorio o servidor; el autor solo reporta pruebas en MediaTek Dimensity 1200 (CPU de 4 hilos) y su GPU Mali-G77.
- Compatibilidad con GPU de consumo: no disponible; el formato `.xrt` está orientado a dispositivos móviles.
- Opciones de despliegue: runtime XRT de XformAI mediante su CLI (`xrt <archivo>.xrt chat ...`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27 a 92 tokens/s en CPU del Dimensity 1200 según el archivo; 69 a 87 tokens/s en la Mali-G77.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con modelos alternativos en la información proporcionada. Como referencia estructural, el propio modelo base LiquidAI/LFM2-350M-Extract comparte pesos y licencia, pero se distribuye en el formato original de transformers en lugar de `.xrt`; los archivos de este repositorio añaden la cuantización específica para XRT.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| LFM2-350M-Extract-xrt (este) | 350 M | No disponible | lfm1.0 | `.xrt` (3 a 16 bits) |
| LiquidAI/LFM2-350M-Extract | 350 M | No disponible | lfm1.0 | Checkpoint original (transformers) |
| Otras alternativas de extracción | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La prueba cualitativa se realizó con una única factura de dos líneas; el autor advierte explícitamente de tratar el archivo de 3 bits como el más débil y verificar su salida.
- El archivo de 3 bits acorta descripciones (en la prueba, se perdió "model TX-210" en un campo), por lo que puede degradar campos de texto libre.
- La licencia `lfm1.0` es la de Liquid AI y se etiqueta como "other"; conviene revisar sus términos antes de uso comercial.
- No se especifican los idiomas soportados ni la longitud de contexto; no hay datos sobre sesgos.
- Riesgo de alucinación en extracción: no hay evaluación publicada de precisión en documentos variados ni de robustez ante esquemas complejos.
- El formato `.xrt` es específico del runtime XRT de XformAI; no es portable a otros motores de inferencia sin conversión.
- El repositorio no registra descargas ni likes, y el modelo base es un fine-tune especializado: no debe esperarse capacidad general de chat o razonamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/LFM2-350M-Extract-xrt
- Modelo base: https://huggingface.co/LiquidAI/LFM2-350M-Extract
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM2-350M-Extract/blob/main/LICENSE
