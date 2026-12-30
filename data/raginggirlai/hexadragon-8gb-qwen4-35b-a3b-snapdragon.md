# RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Snapdragon

## Resumen

HexaDragon-8GB-Qwen4-35B-A3B-Snapdragon es una cuantizacion experimental de Qwen4-35B-A3B, un modelo MoE multimodal de Qwen, publicada por RagingGirlAI con el objetivo de ejecutar un modelo de 35B parametros totales en equipos Snapdragon X con 8 GB de memoria. El paquete combina un peso principal en formato propietario `.hd16`, una tabla de n-gramas de 11,5 GB que reside en SSD, un proyector de vision y un modelo borrador para decodificacion especulativa.

La publicacion es relevante por su enfoque de inferencia on-device sobre ARM64 y Linux, aprovechando CPU y NPU Hexagon simultaneamente mediante un motor propio, HexaDragon-8GB v1.1. No es un GGUF compatible con llama.cpp pese a incluir archivos `.gguf` auxiliares. El modelo base es Qwen/Qwen4-35B-A3B, de arquitectura MoE, con soporte de entrada image-text-to-text y pesos totales reportados de 20.480.458.752 parametros en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen4-35B-A3B) |
| Parametros totales | 20.480.458.752 segun metadatos del Hub; el nombre comercial indica 35B-A3B |
| Parametros activos | 3B aproximados segun la denominacion A3B; no se detalla en la informacion proporcionada |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formato propietario hd16 de 8 bits; tabla de n-gramas IQ4_NL; proyector de vision Q8_0; modelo borrador de ~1,0 bits |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hd16` (principal), `.gguf` (tabla de n-gramas, proyector de vision y borrador) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen4-35B-A3B, un MoE multimodal con capacidad de procesar imagenes y texto. La cuantizacion se ha generado con una receta denominada RSI8-52 (recursive self-improvement), en la que un agente de IA itera construyendo, midiendo y ajustando versiones cuantizadas; la receta se tomo de la variante Chiseled del mismo autor. Los pesos principales se derivan de un original de 8 bits del propio modelo, mientras que la tabla de n-gramas y el proyector de vision proceden del modelo base.

El despliegue se apoya en dos mecanismos clave: por un lado, los expertos enrutados del MoE permanecen en SSD y solo una decima parte se carga en RAM en cada momento, leyendo el resto bajo demanda por token; por otro, se usa un modelo borrador (MTP) de 0,4 GB para decodificacion especulativa, lo que acelera la generacion. El motor HexaDragon-8GB v1.1 coordina CPU y NPU Hexagon en Snapdragon X bajo Linux ARM64 (probado en Omarchy). No se publican datos sobre volumen de tokens de entrenamiento ni sobre el proceso de alineacion (RLHF/DPO) del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto en ingles y chino con razonamiento multi-paso.
- Procesamiento de imagenes y texto (pipeline image-text-to-text) mediante el proyector de vision incluido.
- Capacidades MoE con 3B parametros activos aproximados, lo que reduce el coste computacional por token.
- Decodificacion especulativa mediante modelo borrador MTP para acelerar la escritura.
- Ejecucion on-device en equipos Snapdragon X con 8 GB de RAM bajo Linux ARM64.
- Uso de CPU y NPU Hexagon de forma combinada en el motor propietario.
- Integracion con agentes de programacion mediante servidor HTTP local en `http://127.0.0.1:8080`.
- No se confirma soporte de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente de programacion local en portatiles Snapdragon X: el modelo se expone como servidor HTTP local en el puerto 8080, lo que permite conectarlo a agentes como OpenCode o Claude Code para autocompletado y generacion de codigo sin salida a la nube.
- Analisis de imagenes en el dispositivo: gracias al proyector de vision incluido (0,6 GB en Q8_0), se pueden procesar capturas, documentos escaneados o fotos en local sin enviar datos a servidores externos.
- Prototipado de agentes autonomos en ARM64: la combinacion de inferencia local con un motor que usa CPU y NPU permite experimentar con flujos multi-paso en entornos Linux sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion extrema: la receta RSI8-52 y la tabla de n-gramas externa sirven como caso de estudio para investigadores que analizan el compromiso entre tamano en disco, RAM y calidad.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse completamente en local con pesos en SSD, encaja en escenarios donde los datos no pueden salir del dispositivo, como analisis de documentacion interna en chino o ingles.
- Busqueda y generacion asistida sobre corpus largos: la tabla de n-gramas de 11,5 GB en SSD puede respaldar recuperacion aproximada y prediccion de siguiente token en flujos de autocompletado de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM minima: 8 GB, segun el nombre del paquete y la descripcion del autor.
- Almacenamiento: 26,1 GB para el repositorio completo, incluyendo 13,5 GB del peso principal `.hd16`, 11,5 GB de tabla de n-gramas y 0,6 GB de proyector de vision.
- GPU: no se requiere GPU dedicada; el motor usa CPU y NPU Hexagon de Qualcomm Snapdragon X.
- Plataforma objetivo: Snapdragon X bajo Linux ARM64, probado en Omarchy; se solicita ayuda de la comunidad para portarlo a Windows.
- Opciones de despliegue: motor propietario HexaDragon-8GB v1.1 incluido en `engine-omarchy-v1`; se menciona ToRc como motor alternativo recomendado para uso amigable. No es compatible con llama.cpp pese a los archivos `.gguf` auxiliares.
- Latencia y throughput: no disponibles.
- Caveats de memoria: la tabla de n-gramas debe permanecer en SSD; los expertos enrutados se leen bajo demanda con aproximadamente una decima parte cargada en RAM cada vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HexaDragon-8GB-Qwen4-35B-A3B-Snapdragon | 20,48B segun metadatos; nombre indica 35B-A3B | no disponible | Apache 2.0 | Hugging Face, formato hd16 propietario |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, 3B activos | no disponible | Apache 2.0 | Hugging Face, formatos estandar |
| HexaDragon-16GB y 32GB (mismo autor) | Variantes del mismo modelo base | no disponible | Apache 2.0 | Hugging Face, para 16 y 32 GB de RAM |
| HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon | Variante con receta RSI propia | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El formato `.hd16` es propietario y solo lo lee el motor HexaDragon; no es un GGUF estandar y no funciona con llama.cpp, vLLM, Ollama ni TGI.
- Solo se ha probado bajo Linux ARM64 en Omarchy; el soporte en Windows esta pendiente y el autor solicita ayuda para portarlo.
- Requiere hardware Snapdragon X con NPU Hexagon; en otras plataformas el rendimiento y la compatibilidad no estan garantizados.
- La tabla de n-gramas (11,5 GB) debe permanecer en SSD; intentar cargarla en RAM con 8 GB de memoria es inviable.
- Los expertos del MoE se leen bajo demanda desde SSD, lo que introduce latencia dependiente del almacenamiento y del patron de acceso.
- Solo se declaran idiomas ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo inherente de alucinacion reconocido por el autor ("Answers can be wrong"); sin benchmarks publicados que cuantifiquen la perdida de calidad frente al modelo base.
- No se especifica longitud de contexto; el uso en conversaciones largas o documentos extensos no puede planificarse sin ese dato.
- La receta RSI8-52 proviene de otra variante (Chiseled) y no se ha ejecutado un ciclo de mejora propio para este paquete, lo que limita la evidencia empirica de su calidad.
- Aunque la licencia es Apache 2.0, conviene revisar el archivo NOTICE por creditos y atribuciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Snapdragon
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Chiseled: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Perfil del autor: https://huggingface.co/RagingGirlAI
- Motor ToRc: https://github.com/Rendeverance/ToRc
- Omarchy (Linux): https://omarchy.org
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Snapdragon/blob/main/LICENSE
- NOTICE: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Snapdragon/blob/main/NOTICE
- Motor incluido: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Snapdragon/tree/main/engine-omarchy-v1
