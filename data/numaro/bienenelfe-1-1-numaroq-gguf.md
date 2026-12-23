# Numaro/Bienenelfe-1.1-NumaroQ-GGUF

## Resumen

Bienenelfe-1.1-NumaroQ-GGUF es una coleccion de cuantizaciones GGUF en formato estandar de un solo archivo, generadas por Numaro a partir del modelo base Aleph-Alpha/Bienenelfe-1.1. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 75.112.665.344 parametros totales y aproximadamente 3.400 millones de parametros activos por token (75B-A3B), orientado a generacion de texto conversacional y programacion en aleman e ingles.

La relevancia de esta publicacion reside en el metodo de cuantizacion propietario NumaroQ, que segun la model card reduce la divergencia KL entre un 22 % y un 46 % respecto a las cuantizaciones oficiales de Aleph-Alpha en los mismos niveles de bits, manteniendo archivos de tamano igual o ligeramente inferior. Se ofrecen niveles de 4, 3, 2 y 1 bit, con los niveles de 2 bits disenados para ejecutarse en una unica GPU de 24 GB.

El repositorio ocupa 178,4 GB en total y emplea pesos GGUF compatibles con llama.cpp (con soporte de la arquitectura kolibri1 a partir del PR #32891), LM Studio y Ollama. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), tipo kolibri1 |
| Parametros totales | 75.112.665.344 (75,1B) |
| Parametros activos | 3,4B (75B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (Q4_K_M, IQ4_XS), 3-bit, 2-bit, 1-bit; cuantizacion con imatrix |
| Idiomas soportados | Aleman e ingles (bilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, archivo unico estandar) |

## Arquitectura y entrenamiento

El modelo base Aleph-Alpha/Bienenelfe-1.1 es un transformer de tipo Mixture of Experts con 75,1B parametros totales y 3,4B activos por token, lo que permite un coste computacional por token propio de un modelo de ~3B pese a la capacidad de representacion de un modelo de 75B. La arquitectura de los pesos GGUF se identifica como kolibri1, y su soporte en llama.cpp llega a traves del PR #32891.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion NumaroQ emplea imatrix (matrices de importancia) y esta disenada para producir archivos GGUF estandar sin kernels personalizados ni forks del motor, de modo que funcionan directamente en llama.cpp. La evaluacion publicada se realizo con llama-perplexity --kl-divergence sin modificar, tomando Bienenelfe-1.1-Q8_0.gguf como referencia, sobre WikiText-2 en ingles, prosa alemana reservada y codigo multilingue fuera de distribucion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Generacion y asistencia de codigo (etiqueta "coding" en la model card).
- Razonamiento y respuesta a instrucciones en contexto de chat.
- Capacidad bilingue aleman-ingles, con datos de evaluacion especificos en ambos idiomas.
- Inferencia eficiente por activacion dispersa MoE (3,4B parametros activos por token).
- Compatibilidad con LM Studio, Ollama y llama.cpp mediante GGUF estandar.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Despliegue en una unica GPU de 24 GB: los niveles de 2 bits de NumaroQ estan disenados para ejecutarse integramente en una GPU consumer de 24 GB, lo que permite servir un MoE de 75B en hardware de gama alta de escritorio.
- Asistencia de programacion en local: el modelo esta etiquetado para codigo y sus cuantizaciones de 4 bits (Q4_K_M, IQ4_XS) ofrecen la menor divergencia KL en el dominio de codigo, adecuadas para autocompletado y generacion de funciones en entornos sin conexion.
- Atencion al cliente en aleman e ingles: el caracter bilingue declarado y el formato conversacional permiten gestionar dialogos multi-turno en ambos idiomas; la longitud de contexto no esta disponible y debe verificarse antes de disenar flujos con historial extenso.
- Sustitucion de cuantizaciones oficiales en pipelines existentes: al ser GGUF estandar compatible con llama.cpp, LM Studio y Ollama, puede reemplazar directamente los archivos oficiales Q4_K_M o IQ4_XS sin cambios en el codigo de inferencia.
- Prototipado de investigacion en cuantizacion: la publicacion incluye metricas de divergencia KL y de coincidencia top-1 frente a la referencia Q8_0 en tres dominios, lo que facilita reproducir y comparar metodologias de cuantizacion.
- Inferencia en entornos con memoria muy restringida: los niveles de 1 y 2 bits permiten explorar el modelo en hardware limitado, a costa de una mayor perdida de fidelidad respecto a los niveles de 4 bits.
- Servicio de generacion de texto en produccion con requisitos de licencia permisiva: la licencia Apache 2.0 del repositorio facilita el uso comercial, sujeto a las condiciones del modelo base.

## Benchmarks y rendimiento

La model card publica comparativas de divergencia KL (menor es mejor) y coincidencia top-1 frente a Bienenelfe-1.1-Q8_0.gguf, evaluadas con llama-perplexity --kl-divergence sin modificar. Los datos disponibles son:

| Nivel | Release | Tamano | EN KLD | DE KLD | Code KLD | Top-1 EN / DE / Code |
|---|---|---|---|---|---|---|
| Q4_K_M | Oficial | 45,509 GB | 0,06101 | 0,04005 | 0,05565 | 90,25 % / 91,47 % / 93,38 % |
| Q4_K_M | NumaroQ | 45,475 GB | 0,03885 (-36,34 %) | 0,02623 (-34,51 %) | 0,04008 (-27,97 %) | 92,40 % / 93,47 % / 94,92 % |
| IQ4_XS | Oficial | 40,178 GB | 0,06776 | 0,04538 | 0,06111 | 89,57 % / 90,66 % / 93,56 % |
| IQ4_XS | NumaroQ | 40,150 GB | 0,04529 (-33,16 %) | 0,02982 (-34,28 %) | 0,04576 (-25,13 %) | 91,89 % / 92,71 % / 94,38 % |

Los niveles de 3, 2 y 1 bit se mencionan en la model card pero sus cifras completas no estan disponibles en la informacion proporcionada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el nivel Q4_K_M ocupa 45,475 GB y IQ4_XS 40,150 GB, por lo que requieren aproximadamente 48 GB y 42 GB de VRAM respectivamente para cargar los pesos completos. Los niveles de 2 bits estan disenados para caber en una GPU de 24 GB; los de 1 bit y 3 bit no tienen tamano publicado en la informacion disponible.
- GPU recomendadas: para los niveles de 4 bits, GPU de 48 GB o superiores (A6000, L40S, A100 80 GB, H100). Para los niveles de 2 bits, GPU consumer de 24 GB (RTX 3090, RTX 4090).
- Cabe en GPU consumer: si, en los niveles de 2 bits y presumiblemente 1 bit, en tarjetas de 24 GB como RTX 3090 o RTX 4090.
- Opciones de despliegue: llama.cpp (requiere soporte kolibri1 del PR #32891), LM Studio, Ollama. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. Al ser un MoE con 3,4B parametros activos, el coste por token sera inferior al de un modelo denso de 75B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bienenelfe-1.1 (base) | 75,1B | 3,4B | no disponible | Apache 2.0 | Hugging Face |
| Bienenelfe-1.1 GGUF oficial | 75,1B | 3,4B | no disponible | Apache 2.0 | Hugging Face |
| Bienenelfe-1.1-NumaroQ-GGUF | 75,1B | 3,4B | no disponible | Apache 2.0 | Hugging Face |

La comparativa directa mas relevante es entre las cuantizaciones NumaroQ y las oficiales de Aleph-Alpha, con menor divergencia KL en todos los niveles publicados (ver tabla de benchmarks). No se dispone de datos comparativos frente a otros modelos MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones especificas publicadas.
- Idiomas: el modelo esta declarado como bilingue aleman-ingles; el rendimiento en castellano u otros idiomas no esta evaluado y puede ser deficiente.
- Longitud de contexto: no disponible; debe consultarse en la model card del modelo base antes de usar en produccion.
- Cuantizaciones agresivas: los niveles de 1 y 2 bits implican perdida de fidelidad frente a Q8_0; los datos de divergencia KL solo publicados para 4 bits no permiten cuantificar el deterioro en los niveles inferiores.
- Requisito de version: el uso en llama.cpp exige una version con soporte de la arquitectura kolibri1 (PR #32891); versiones anteriores no cargaran los pesos.
- Licencia: el repositorio declara Apache 2.0, pero conviene verificar las condiciones del modelo base Aleph-Alpha/Bienenelfe-1.1 antes de uso comercial.
- Repositorio recien creado y con muy pocas descargas (0 descargas, 1 like en el momento de la extraccion): no hay evidencia de uso en produccion ni validacion independiente de las cifras publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Numaro/Bienenelfe-1.1-NumaroQ-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Sitio del autor: https://numaro.tech
- PR de llama.cpp con soporte kolibri1: PR #32891 (repositorio ggml-org/llama.cpp)
