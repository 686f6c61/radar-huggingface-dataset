# STEL-LIUM/Triton-V1.1-GGUF

## Resumen

Triton V1.1 es una distribucion en GGUF de 3 bits del modelo Qwen4-35B-A3B en su variante sin censura, publicada por STEL-LIUM para su aplicacion de escritorio Triton. Se trata de un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales (unos 3.000 millones activos por token) y capacidad de vision, empaquetado en un archivo cuantizado que cabe en dos tarjetas graficas de 16 GB.

El modelo parte de los pesos IQ3_S de AtomicChat/Qwen4-35B-A3B-Uncensored, derivados a su vez de Qwen/Qwen4-35B-A3B. En esta primera version STEL-LIUM no modifica los pesos: solo aporta ajustes de inferencia, mediciones de velocidad y memoria, y pruebas de calidad frente a su version anterior, Triton v1. La relevancia actual radica en que demuestra que un MoE multimodal de 35B puede ejecutarse en hardware de consumo dual-GPU con cuantizacion de 3 bits, manteniendo tool calling y vision.

El modelo esta "abliterated", es decir, con las capas de rechazo eliminadas, por lo que apenas presenta negativas integradas. Esta pensado para uso interno con capas de seguridad externas, no para exposicion directa a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con proyector de vision |
| Parametros totales | 56.376.690.560 (pesos completos segun metadatos del Hub); el autor indica 35B |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ3_S (3 bits), F16 para el proyector de vision; Q4_K_M planificado pero no incluido |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos partes para el modelo y un archivo mmproj para vision |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen4-35B-A3B, un transformer Mixture-of-Experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. Incorpora un proyector de vision (pipeline image-text-to-text) que permite entrada de imagenes junto con texto.

El proceso de entrenamiento original de Qwen4 no se detalla en la informacion disponible. La cadena de derivacion es: Qwen/Qwen4-35B-A3B (base) -> AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (cuantizacion IQ3_S con ablacion de rechazos) -> STEL-LIUM/Triton-V1.1-GGUF (mismos pesos, con ajustes y pruebas de STEL-LIUM). En esta version los pesos son identicos byte a byte a los de AtomicChat; STEL-LIUM anuncia entrenamiento propio futuro orientado a CAD, simulacion y uso de herramientas, que se publicara como archivos nuevos.

La ablacion ("abliterated") elimina la mayoria de los rechazos integrados del modelo, lo que cambia su comportamiento en prompts sensibles. El autor indica que el modelo rechaza 2 de 15 prompts daninos en sus pruebas.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y resolucion de problemas, con soporte de tool calling y function calling.
- Capacidades de agente y razonamiento multi-paso (etiquetado como agent y tool-use).
- Generacion de codigo (etiquetado como coding).
- Vision: entrada de imagenes junto con texto mediante el proyector mmproj F16.
- Capacidad de generacion de disenos CAD dentro de la aplicacion Triton (constructor basado en layouts almacenados que el modelo selecciona y ajusta, no diseno libre desde cero).
- Multilingue: solo ingles declarado.
- Modo de pensamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local: el modelo soporta tool calling y generacion de codigo, por lo que puede integrarse en editores o pipelines de CI/CD para autocompletar, revisar y refactorizar codigo en maquinas con dos GPU de 16 GB.
- Agentes autonomos con herramientas: su etiquetado agent y tool-use, junto con el razonamiento multi-paso, permite construir agentes que encadenan llamadas a APIs y funciones externas en entornos controlados.
- Diseno CAD asistido en la aplicacion Triton: el modelo selecciona y ajusta layouts almacenados para construir ensamblajes (motor de 4 cilindros, brazo robot, gato de tijera, transmision de bicicleta) a partir de una frase en lenguaje natural, con renders generados por el motor CAD de la app.
- Analisis de imagenes tecnicas: el proyector de vision permite describir o interpretar capturas, diagramas y renders dentro de flujos de trabajo de ingenieria.
- Prototipado de simulaciones: STEL-LIUM orienta el entrenamiento futuro de Triton V1.1 a simulacion y CAD, por lo que el modelo sirve como base para experimentos de generacion de geometria y ensamblajes.
- Procesamiento de documentos con contexto conversacional: su naturaleza MoE reduce el coste por token, lo que lo hace adecuado para sesiones largas de chat y extraccion de informacion en local sin depender de la nube.
- Uso en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp sobre dos GPU de 16 GB, los datos no salen de la maquina, lo que encaja en escenarios con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta mediciones internas de velocidad, uso de memoria y calidad frente a Triton v1, sin cifras concretas en la informacion proporcionada. Las pruebas de CAD muestran resultados mixtos: el motor de 4 cilindros, el gato de tijera y la transmision de bicicleta se completaron; el brazo robot construyo 3 servos en lugar de 6 ejes; la direccion de cremallera y pinon fue parcial y la respuesta del chat afirmo piezas inexistentes; la suspension y el compresor de aire fallaron la comprobacion del kernel con 7 errores; y una solicitud de caja de cambios planetaria fallo por completo.

## Requisitos de hardware

- VRAM estimada: el archivo IQ3_S ocupa 19.568.091.424 bytes (parte 1) mas 11.520.258.240 bytes (parte 2), unos 31 GB en disco; el proyector de vision F16 ocupa 899.283.104 bytes. El autor indica que cabe en dos tarjetas graficas de 16 GB.
- GPU recomendadas: dos GPU de 16 GB (por ejemplo, RTX 4080 o RTX 4090 en configuracion dual, o A4000). No hay datos para A100/H100 en la informacion disponible.
- Cabe en GPU de consumo: si, en configuracion de dos GPU de 16 GB; no se indica que quepa en una sola GPU de consumo.
- Opciones de despliegue: llama.cpp (el autor uso un fork propio de STEL-LIUM con parches Triton; el llama.cpp upstream con soporte Qwen4, `qwen4exp`, carga los archivos pero la velocidad puede variar). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Triton V1.1 (STEL-LIUM) | 35B MoE (~3B activos) | No disponible | Si (mmproj F16) | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (Qwen) | 35B MoE (~3B activos) | No disponible | Si | No disponible en la informacion | Modelo base original |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B MoE (~3B activos) | No disponible | No disponible | No disponible en la informacion | GGUF IQ3_S en Hugging Face |
| Triton v1 (STEL-LIUM) | No disponible | No disponible | No disponible | No disponible en la informacion | GGUF en Hugging Face |

Triton V1.1 se diferencia de su base AtomicChat solo en los ajustes de inferencia y las pruebas; los pesos son identicos. Frente a Triton v1, el autor afirma haber encontrado ajustes que igualan la velocidad de v1 en las mismas dos tarjetas de 16 GB, aunque no se aportan cifras en la informacion disponible.

## Limitaciones y advertencias

- Modelo abliterated: casi no tiene rechazos integrados; el autor recomienda usar una capa de seguridad de la aplicacion antes de exponerlo a terceros. En sus pruebas rechaza 2 de 15 prompts daninos.
- Riesgo de alucinacion en generacion CAD: en la direccion de cremallera y pinon el chat afirmo piezas (pinon, carcasa, fuelles) que no estaban en el modelo; en el brazo robot construyo 3 servos cuando se pidieron 6 ejes.
- Los disenos CAD provienen de un constructor basado en layouts almacenados, no de diseno libre; superar la comprobacion CAD de la app no implica que el diseno funcione o se pueda imprimir.
- Solo ingles declarado; no hay soporte multilingue confirmado.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero la ablacion elimina barreras de seguridad, por lo que la responsabilidad sobre el contenido generado recae en el desplegador.
- No se incluyen la aplicacion Triton, sus capas de herramientas y seguridad, ni los parches del motor; el rendimiento con llama.cpp upstream puede diferir.
- La cuantizacion Q4_K_M esta planificada pero no forma parte de esta version.
- La calidad frente a Triton v1 se midio internamente; no hay benchmarks publicos reproducibles.

## Enlaces

- Hugging Face: https://huggingface.co/STEL-LIUM/Triton-V1.1-GGUF
- Repositorio Triton v1: https://huggingface.co/STEL-LIUM/Triton-v1-GGUF
- Visor interactivo de builds CAD: https://huggingface.co/spaces/STEL-LIUM/Triton-v1.1-builds
- Repositorio de la aplicacion Triton: https://github.com/STEL-LIUM/Triton-General-
- Modelo base: Qwen/Qwen4-35B-A3B (no se proporciono URL directa)
- Modelo intermedio: AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (no se proporciono URL directa)
