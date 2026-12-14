# ottomate/zipa-small-crctc-500k-w8

## Resumen

ZIPA-CR small (500k) en versión weight-only int8 ONNX es una conversión cuantizada del modelo de reconocimiento fonético multilingüe ZIPA-CR small, desarrollado originalmente por Jian Zhu et al. (2025) y publicado por anyspeech. Este repositorio, mantenido por ottomate, redistribuye los pesos en formato ONNX con cuantización int8 únicamente en pesos (las activaciones permanecen en float), lo que garantiza resultados idénticos entre distintos motores de ejecución de ONNX Runtime (WebAssembly, ARM nativo, x86). El modelo está pensado para reconocimiento de fonemas en representación IPA (Alfabeto Fonético Internacional), no para transcripción ortográfica directa.

La relevancia de esta conversión reside en la portabilidad: el modelo dinámico int8 original presenta pequeñas divergencias numéricas según el backend de ejecución, algo problemático en aplicaciones web o móviles. Al mantener las activaciones en float y cuantizar solo los pesos de las capas MatMul con una escala simétrica por columna de salida, se consigue un fichero de 70,5 MB con log-probabilidades consistentes dentro de ~2e-5 entre motores. Está orientado a casos como la búsqueda por tarareo o canto (hum and sing search) en la aplicación Cruize Music.

El modelo base es un sistema de reconocimiento fonético multilingüe de la familia ZIPA, diseñado para eficiencia computacional. Esta copia conserva las mismas entradas (`x`, `x_lens`), salidas y vocabulario (`tokens.txt`) que el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento fonetico ZIPA-CR (familia ZIPA, arquitectura concreta no disponible en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Weight-only int8 (pesos MatMul en int8 con escala simetrica por columna de salida; activaciones en float) |
| Idiomas soportados | Multilingue (lista concreta de idiomas no disponible) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`model.w8.onnx`, 70.481.402 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo ZIPA-CR small (500k), mas alla de que pertenece a la familia ZIPA de modelos eficientes para reconocimiento fonetico multilingue descrita en el paper ACL 2025 de Jian Zhu et al. Se desconoce el numero de capas, dimensiones, mecanismo de atencion y detalles del dataset de entrenamiento (numero de tokens, composicion, uso de RLHF o DPO).

La innovacion tecnica destacable de esta copia concreta es el esquema de cuantizacion weight-only int8: cada peso de las operaciones MatMul se almacena como int8 con una escala simetrica por columna de salida y se desescala a float mediante `DequantizeLinear` justo antes de la multiplicacion. Las activaciones permanecen en float, lo que elimina las diferencias de redondeo entre motores de ONNX Runtime (WebAssembly en navegador frente a ARM o x86 nativos) que presenta el modelo dynamic-int8 publicado originalmente. El resultado son log-probabilidades consistentes dentro de aproximadamente 2e-5 entre backends, con un tamano de fichero de 70,5 MB, practicamente identico al modelo dynamic-int8. La conversion se reproduce ejecutando `python convert_w8.py model.onnx model.w8.onnx` con onnx 1.17.

## Capacidades

- Reconocimiento fonetico automatico en representacion IPA (Alfabeto Fonetico Internacional), a partir de audio y longitudes de entrada (`x`, `x_lens`).
- Reconocimiento multilingue de fonemas (lista concreta de idiomas no disponible).
- Salida en log-probabilidades por token fonetico, con vocabulario definido en `tokens.txt`.
- Consistencia numerica entre motores de ejecucion (WebAssembly, ARM, x86) gracias a la cuantizacion weight-only.
- Ejecucion en navegador mediante ONNX Runtime WebAssembly.
- No se dispone de informacion sobre soporte de tool calling, agentes, vision, audio de otra naturaleza ni modo de razonamiento.

## Casos de uso

- Busqueda por tarareo o canto (hum and sing search): el modelo convierte la melodia cantada o tarareada en una secuencia de fonemas IPA que puede compararse contra la transcripcion fonetica de un catalogo musical. Es el caso de uso declarado por el autor de la conversion (Cruize Music) y el modelo esta disenado especificamente para ello.
- Aplicaciones web de transcripcion fonetica en el navegador: al ejecutarse con ONNX Runtime WebAssembly y producir resultados identicos a los backends nativos, permite desplegar reconocimiento fonetico en el cliente sin servidor y con comportamiento determinista entre dispositivos.
- Analisis fonetico para investigacion linguistica: la salida IPA con log-probabilidades permite estudiar variacion fonetica, alofonia o dialectos en corpus multilingues sin depender de transcripciones ortograficas.
- Sistemas de pronunciacion y aprendizaje de idiomas: la transcripcion a IPA puede alimentar herramientas de correccion de pronunciacion o generacion de ejercicios foneticos.
- Pipelines de datos de voz para entrenamiento de TTS o ASR: el modelo puede etiquetar grandes volumenes de audio con transcripciones foneticas como paso previo a la construccion de datasets.
- Aplicaciones moviles o embebidas: el fichero de 70,5 MB en ONNX int8 cabe en dispositivos con recursos limitados y se ejecuta en ARM nativo con los mismos resultados que en x86.
- Indexado fonetico de audio para busqueda por voz: permite construir indices de fonemas sobre archivos de audio para recuperacion por similitud fonetica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero de pesos ocupa 70,5 MB (70.481.402 bytes), por lo que la huella en memoria es pequena y apta para dispositivos con recursos limitados; el consumo adicional de activaciones en float no esta cuantificado en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo esta orientado a ejecucion en CPU (incluido WebAssembly en navegador) y ARM nativo.
- Compatibilidad con GPU consumer: no disponible. Por el tamano del fichero (70,5 MB) es razonable esperar que quepa en cualquier GPU consumer, pero no hay datos confirmados.
- Opciones de despliegue: ONNX Runtime (nativo x86/ARM y WebAssembly en navegador, segun la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ottomate/zipa-small-crctc-500k-w8 | no disponible | no disponible | ONNX int8 weight-only (70,5 MB) | CC BY 4.0 | Conversion determinista entre motores; activaciones en float |
| anyspeech/zipa-small-crctc-500k | no disponible | no disponible | ONNX (FP32 y dynamic-int8) | CC BY 4.0 | Modelo original; la version dynamic-int8 presenta divergencias entre backends |
| Otros modelos de reconocimiento fonetico multilingue | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo fonetico multilingue, su cobertura y calidad pueden variar segun el idioma y el acento, pero no hay datos concretos disponibles.
- Riesgo de alucinacion: en reconocimiento fonetico el riesgo se manifiesta como errores de transcripcion (sustitucion, insercion o borrado de fonemas); no hay tasas de error publicadas en la informacion disponible.
- La lista de idiomas soportados y las limitaciones de contexto no estan disponibles.
- La licencia CC BY 4.0 permite uso comercial con atribucion; es obligatorio acreditar a los autores originales (Jian Zhu et al., 2025) y describir los cambios realizados en esta copia.
- Los autores originales no respaldan esta copia, segun indica la model card.
- El modelo esta pensado para reconocimiento de fonemas IPA, no para transcripcion ortografica; usarlo como ASR de texto requiere un paso adicional de conversion.
- La cuantizacion solo afecta a pesos; si se necesita reducir aun mas la huella, esta version no lo hace respecto al dynamic-int8 (mismo tamano aproximado, 70,5 MB).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ottomate/zipa-small-crctc-500k-w8
- Modelo base: https://huggingface.co/anyspeech/zipa-small-crctc-500k
- Repositorio GitHub de ZIPA: https://github.com/lingjzhu/zipa
- Paper ACL 2025: https://aclanthology.org/2025.acl-long.961/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
