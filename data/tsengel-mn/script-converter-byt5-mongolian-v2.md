# Tsengel-mn/script-converter-byt5-mongolian-v2

## Resumen

ByT5-Small Mongolian Script Converter v2.2 es un modelo de transliteración neuronal bidireccional entre el mongol cirílico moderno (khalkha) y la escritura tradicional mongola (hudum bichig, codificada según el estándar Unicode UTN #57). Lo desarrolla el usuario Tsengel-mn y se construye mediante ajuste fino del modelo base google/byt5-small, un transformer encoder-decoder byte-level de aproximadamente 300 millones de parámetros.

El modelo resuelve un problema concreto y poco cubierto: la conversión automática entre dos sistemas de escritura del mongol, incluyendo la correcta inserción del espacio de unión sin ancho (NNBSP) que exige la escritura tradicional. Su enfoque byte-level le permite operar sin tokenizador lingüístico, lo que resulta adecuado para una escritura con formas contextuales complejas.

Es relevante para digitalización de patrimonio documental, normalización de corpus y aplicaciones de publicación bilingüe. Se distribuye en tres formatos (safetensors BF16, CTranslate2 INT8 y ONNX INT8) orientados a inferencia en CPU y en navegador vía WASM, lo que facilita su despliegue en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder byte-level (ByT5) |
| Parametros totales | 299.637.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), INT8 (CTranslate2 y ONNX) |
| Idiomas soportados | mn (mongol) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors, CTranslate2, ONNX |

## Arquitectura y entrenamiento

El modelo parte de google/byt5-small, un transformer encoder-decoder que procesa texto como secuencia de bytes UTF-8 en lugar de tokens subword. Esta decisión es especialmente adecuada para el hudum bichig, ya que evita depender de un vocabulario que no cubriría correctamente los caracteres de la escritura tradicional ni sus formas contextuales.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Se trata de un ajuste fino supervisado sobre tareas de transliteración con prefijos de control (`<to_hudum>:` y `<to_cyrillic>:`) que dirigen la dirección de la conversión. La innovación destacable es la optimización explícita de la precisión del NNBSP (espacio de unión sin ancho), un requisito tipográfico del estándar UTN #57 que otras aproximaciones suelen descuidar.

## Capacidades

- Transliteración bidireccional cirílico a hudum bichig y hudum bichig a cirílico.
- Generación de texto condicionada por prefijo de control de dirección.
- Inserción correcta del NNBSP conforme al estándar Unicode UTN #57 (77,33 % de precisión en la dirección cirílico a hudum).
- Procesamiento byte-level, sin tokenizador dependiente del idioma.
- Inferencia en CPU mediante CTranslate2 INT8 y ONNX INT8.
- Despliegue en navegador mediante ONNX Runtime WebAssembly.
- No dispone de tool calling, function calling, capacidades de agente ni visión.

## Casos de uso

- Digitalización de patrimonio documental: conversión de manuscritos en hudum bichig transcritos a Unicode hacia cirílico para su catalogación y búsqueda en bases de datos institucionales.
- Publicación bilingüe: generación de versiones en escritura tradicional de textos administrativos o educativos redactados en cirílico, con el NNBSP correctamente insertado para su composición tipográfica.
- Normalización de corpus lingüísticos: unificación de colecciones que mezclan ambos sistemas de escritura antes de entrenar modelos de lenguaje o herramientas de análisis morfológico.
- Aplicaciones web sin backend GPU: despliegue del modelo ONNX INT8 en el navegador mediante WASM para herramientas de conversión de escritura de uso educativo.
- Procesamiento por lotes en servidores CPU: uso de CTranslate2 INT8 para convertir grandes volúmenes de documentos en pipelines sin acelerador hardware.
- Enseñanza del hudum bichig: herramienta de apoyo que muestra la correspondencia entre una palabra cirílica y su forma tradicional, útil en materiales didácticos.
- Preprocesamiento en sistemas de OCR de escritura tradicional: conversión a cirílico de salidas OCR para facilitar la revisión humana por parte de lectores no familiarizados con el hudum.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto held-out de 1.296 unidades morfológicas no vistas, comparando v1 con v2.2:

| Direccion / Metrica | v1 | v2.2 | Delta |
|---|---|---|---|
| Cirilico a hudum, Exact Match | 14,43 % | 21,76 % | +7,33 pts |
| Cirilico a hudum, CER (menor es mejor) | 29,55 % | 25,83 % | -3,72 pts |
| Cirilico a hudum, precision NNBSP | 62,54 % | 77,33 % | +14,79 pts |
| Hudum a cirilico, Exact Match | 17,75 % | 28,09 % | +10,34 pts |
| Hudum a cirilico, CER (menor es mejor) | 33,50 % | 27,51 % | -5,99 pts |

No se han publicado comparaciones con otros modelos de transliteración mongola en la informacion disponible.

## Requisitos de hardware

- Pesos BF16 en safetensors: 572 MB, inferencia viable en GPU con al menos 2 GB de VRAM.
- CTranslate2 INT8: 287 MB, pensado para CPU; requiere aproximadamente 1 GB de RAM para el proceso.
- ONNX INT8: 287 MB, ejecutable en CPU y en navegador mediante ONNX Runtime WebAssembly.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en equipos sin GPU dedicada.
- Opciones de despliegue: Transformers con PyTorch, CTranslate2, ONNX Runtime y ONNX Runtime Web.
- No se han publicado datos de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| ByT5-Small Mongolian Script Converter v2.2 | 299,6 M | no disponible | Transliteracion cirilico-hudum | GPL-3.0 | safetensors, CTranslate2, ONNX |
| google/byt5-small (base) | 299,6 M | no disponible | Texto a texto generico | Apache-2.0 | safetensors |
| mT5-small | no disponible | no disponible | Texto a texto multilingue | Apache-2.0 | safetensors |

No se dispone de datos de rendimiento de los modelos comparables en la tarea especifica de transliteracion mongola en la informacion disponible.

## Limitaciones y advertencias

- Exact Match limitado: 21,76 % en cirílico a hudum y 28,09 % en la dirección inversa, por lo que la salida requiere revisión humana en contextos de alta exigencia.
- El CER de 25,83 % y 27,51 % indica que una cuarta parte de los caracteres puede diferir del texto de referencia.
- Entrenado exclusivamente para mongol; no cubre otras lenguas ni variantes dialectales fuera del khalkha.
- Riesgo de alucinación en secuencias fuera de distribución, especialmente en nombres propios, préstamos y terminología técnica.
- La licencia GPL-3.0 impone obligaciones de copyleft que pueden ser incompatibles con productos propietarios; revisar antes de uso comercial.
- El modelo tiene 0 descargas y 1 like en Hugging Face, con lo que la validación por parte de la comunidad es mínima.
- No se documentan sesgos específicos, pero al derivar de un modelo base multilingüe podría heredar sesgos de este.
- No se especifica la longitud máxima de secuencia soportada, lo que limita la planificación de despliegues con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsengel-mn/script-converter-byt5-mongolian-v2
- Modelo base: https://huggingface.co/google/byt5-small
- Especificación Unicode UTN #57: https://www.unicode.org/notes/tn57/
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- ONNX Runtime: https://onnxruntime.ai/
