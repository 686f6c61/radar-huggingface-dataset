# SLM-Quant/Supra2.5-Pro-Instruct-GGUF

## Resumen

Supra2.5-Pro-Instruct-GGUF es la version cuantizada en formato GGUF del modelo instructivo Supra2.5-Pro-Instruct, desarrollado por SupraLabs, distribuida por el usuario SLM-Quant a traves de un pipeline automatizado de conversion a llama.cpp. El modelo base es un sistema conversacional de instrucciones que sirve para tareas de generacion de texto y dialogo multirronda; los metadatos del Hub indican 67.028.096 parametros de pesos completos, lo que situa al modelo en la gama de modelos pequenos de lenguaje (~67M).

La relevancia de esta publicacion radica en su formato: al ofrecer versiones Q4_K_M, Q5_K_M y Q8_0 en GGUF (51,36 MB, 54,22 MB y 68,50 MB respectivamente), el modelo puede ejecutarse en entornos de bajos recursos, CPU o GPU consumer, mediante llama.cpp, Ollama u otros motores compatibles con este formato. La licencia Apache 2.0 facilita el uso comercial.

Sin embargo, la ficha se publica con una cantidad muy limitada de informacion: la model card no documenta arquitectura, contexto, datos de entrenamiento ni benchmarks, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 67.028.096 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Detalle de los ficheros GGUF publicados:

| Fichero | Tamano | Tipos de tensor |
|---|---|---|
| Supra2.5-Pro-Instruct-Q4_K_M.gguf | 51,36 MB | F32: 49, Q8_0: 13, Q5_0: 72 |
| Supra2.5-Pro-Instruct-Q5_K_M.gguf | 54,22 MB | F32: 49, Q8_0: 13, Q5_1: 72 |
| Supra2.5-Pro-Instruct-Q8_0.gguf | 68,50 MB | F32: 49, Q8_0: 85 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base (transformer, MoE, hibrida, etc.), el regimen de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Todo ello se marca como no disponible.

El unico detalle tecnico relevante aparece en la model card de la conversión: el tokenizador se convirtio con el pre-tokenizador `qwen35` de llama.cpp mediante una copia parcheada del conversor. El autor advierte explicitamente que los IDs de token coincidieron con los de Hugging Face en las entradas de prueba, pero que esto no constituye una prueba para cualquier entrada posible. Esta advertencia implica que la tokenizacion deberia validarse en produccion si el modelo se usa con prompts sensibles.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Instrucciones: el sufijo `Instruct` indica ajuste para seguir instrucciones, aunque no se documenta el metodo.
- Multi-turno: el formato GGUF con `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estandar, pero no se detalla el soporte real de conversacion multi-turno.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado local en CPU: el fichero Q4_K_M pesa 51,36 MB y puede cargarse en llama.cpp u Ollama en un portatil sin GPU, lo que resulta adecuado para experimentar con pipelines conversacionales antes de migrar a modelos mayores.
- Pruebas de integracion en CI/CD: por su reducido tamano, el GGUF permite ejecutar pruebas de humo de generacion de texto en runners de integracion continua con poca memoria.
- Sistemas embebidos con presupuesto de RAM limitado: las tres cuantizaciones caben en decenas de megabytes, por lo que el modelo puede integrarse en aplicaciones de escritorio o dispositivos perifericos que ejecutan llama.cpp.
- Evaluacion de tokenizadores: el repositorio incluye una nota sobre el pre-tokenizador `qwen35` que lo hace util como caso de prueba para verificar conversiones GGUF y comparar IDs de token frente al modelo original en Hugging Face.
- Filtrado o clasificacion de texto sencilla: con 67M de parametros y licencia Apache 2.0, puede emplearse como modelo auxiliar de clasificacion o reescritura de textos cortos en aplicaciones donde el coste por llamada deba ser minimo.
- Base para ajuste fino posterior sobre GGUF o sobre el checkpoint original: si se necesita un modelo instructivo pequeno en dominios muy acotados, el modelo base `SupraLabs/Supra2.5-Pro-Instruct` puede servir de punto de partida, aunque no se documenta su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las cuantizaciones. Q4_K_M ocupa 51,36 MB en disco, Q5_K_M 54,22 MB y Q8_0 68,50 MB; sumando KV cache y overhead del runtime, la huella real sera de unos cientos de megabytes para contextos moderados.
- GPU recomendadas: cualquier GPU consumer sirve; no se requiere A100, H100 ni RTX 4090. Una RTX 3060 o superior permite cargar el modelo completo con holgura.
- Cabe en consumer GPU: si, en todas las GPU consumer con mas de 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (por ejemplo, los endpoints indicados por la etiqueta `endpoints_compatible`). vLLM y TGI no estan documentados como soportados para este repositorio, por lo que su compatibilidad es no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar el modelo frente a alternativas concretas. Como referencia estructural, se incluyen modelos pequenos de la misma gama aproximada (67M de parametros) con licencias permisivas, aunque no se dispone de cifras de rendimiento para ninguno de ellos:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Supra2.5-Pro-Instruct-GGUF | 67.028.096 | no disponible | Apache 2.0 | Hugging Face (0 descargas en el momento de la consulta) |
| SupraLabs/Supra2.5-Pro-Instruct (modelo base) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de ~67M en formato GGUF | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El autor no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no cuantificado; con 67M de parametros es esperable una calidad inferior a la de modelos de mayor tamano, pero no se aporta evidencia.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto ni los idiomas soportados, lo que impide garantizar su comportamiento fuera del ingles o de textos cortos.
- Tokenizador: el autor advierte que la conversion del pre-tokenizador `qwen35` solo se valido en entradas de prueba, no en todos los casos posibles. En produccion conviene verificar la tokenizacion frente al checkpoint original.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion y el aviso de licencia del modelo base `SupraLabs/Supra2.5-Pro-Instruct`.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta sugieren que la publicacion es reciente y no ha sido validada por la comunidad.
- Faltan metadatos de pipeline y de idiomas, por lo que las aplicaciones deben declararse explicitamente y probarse antes de ponerlas en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SLM-Quant/Supra2.5-Pro-Instruct-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra2.5-Pro-Instruct
- Otros enlaces relevantes (papers, blogs, demos): no disponible
