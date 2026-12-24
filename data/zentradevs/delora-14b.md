# zentradevs/delora-14B

## Resumen

Delora 14B es un modelo de lenguaje de 14,77 mil millones de parametros publicado por zentradevs (Delora AI) en Hugging Face el 18 de diciembre de 2026. Se trata de un ajuste fino de Qwen3-14B realizado con QLoRA de rango 64 durante 3.000 pasos de entrenamiento, orientado a programacion, razonamiento, tareas cientificas y medicas, y uso general en local.

El modelo se distribuye en tres formatos (BF16, Q8_0 y Q4_K_M en GGUF) con una ventana de contexto declarada de 40.960 tokens y licencia Apache 2.0. Su propuesta principal es el despliegue local sin API alojada: la cuantizacion Q4_K_M ocupa 8,38 GiB, lo que permite ejecutarlo en GPU de consumo con offloading parcial a CPU o en equipos con 16 GB o mas de VRAM.

Es relevante ahora porque amplia el ecosistema de modelos ajustados sobre la familia Qwen3 con enfasis en cargas de trabajo exigentes (codigo, matematicas, ciencia) y porque su publicacion incluye artefactos GGUF listos para usar con Ollama y llama.cpp. La model card no aporta resultados de benchmarks para la variante de 14B, por lo que la evaluacion de calidad queda pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-14B; detalles de atencion no disponibles) |
| Parametros totales | 14,77B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

Delora 14B parte de Qwen3-14B, un transformer denso de 14,77B de parametros, y se ajusta mediante QLoRA de rango 64 durante 3.000 pasos de entrenamiento. La model card no detalla la composicion del dataset de ajuste, el numero de tokens utilizados, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o RLHF posterior. Tampoco se especifican innovaciones tecnicas propias del modelo: las capacidades y el comportamiento de atencion heredan las del modelo base.

El ajuste busca reforzar dominios concretos: codigo, resolucion de problemas matematicos y analiticos, y areas cientificas y medicas. La familia incluye tambien una variante de 9B basada en Qwen3.5-9B con contexto declarado de hasta 256K, pero esta ficha se centra en la variante de 14B. Ambos modelos son exclusivamente de texto.

## Capacidades

- Generacion de texto y razonamiento general en ingles y otros idiomas segun el modelo base (los idiomas no se declaran explicitamente).
- Programacion: construccion, depuracion y revision de codigo.
- Razonamiento matematico y analitico.
- Tareas cientificas y medicas, segun los dominios declarados en las etiquetas del modelo.
- Escritura y generacion creativa.
- Ejecucion local sin API alojada, con formatos GGUF compatibles con Ollama y llama.cpp.
- Capacidades de tool calling, agentes y modo thinking: no disponibles en la informacion proporcionada (heredables de Qwen3-14B, pero no confirmadas por el autor).
- Modalidad: solo texto (sin vision ni audio).

## Casos de uso

- Asistente de programacion en local: el modelo puede revisar y generar codigo en un entorno sin conexion externa, integrandose en editores mediante llama.cpp u Ollama, con 40.960 tokens de contexto para incluir varios ficheros de un repositorio.
- Automatizacion de depuracion sobre repositorios: con la ventana de contexto amplia, es posible cargar trazas de error, fragmentos de codigo y documentacion de una misma tarea para localizar la causa de un fallo.
- Analisis de problemas matematicos y cientificos: el ajuste declarado en dominios scientific y demanding lo hace adecuado para asistencia en resolucion de ejercicios y derivaciones, siempre con verificacion humana por el riesgo de alucinacion.
- Procesamiento de documentacion medica o tecnica en entornos privados: al ejecutarse localmente, evita enviar datos sensibles a una API externa; util en entornos donde la confidencialidad es un requisito.
- Prototipado rapido de asistentes conversacionales sin infraestructura de inferencia gestionada: despliegue con Ollama en un unico comando (`ollama run relational/Delora:14b`) para pruebas internas.
- Generacion de codigo en pipelines de desarrollo: el modelo puede integrarse en scripts de revision estatica o generacion de pruebas mediante llama.cpp en modo servidor, sin coste por token.
- Analisis de documentos largos: la ventana de 40.960 tokens permite resumir o extraer informacion de informes y ficheros extensos en una sola pasada.

## Benchmarks y rendimiento

La model card indica explicitamente que los resultados de rendimiento y calidad comparativa de Delora 14B estan pendientes. El unico dato publicado corresponde a la variante 9B: 60,01 tokens/s en una prueba local Q4_K_M sobre una RTX 5060 de 8 GB, Ryzen 5 5600 y 32 GB de RAM con llama.cpp.

No se han publicado resultados de benchmarks en la informacion disponible para Delora 14B (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: 8,38 GiB de fichero; en una GPU de 8 GB requiere offloading parcial a CPU o una cuantizacion menor.
- VRAM estimada en Q8_0: 14,62 GiB; en BF16: 27,51 GiB.
- GPU recomendadas: A100, H100, RTX 4090 o RTX 5090 para BF16 y Q8_0 sin offloading; GPU de 12 a 16 GB (RTX 4060 Ti 16 GB, RTX 4080, RTX 5060 Ti 16 GB) para Q4_K_M completo en VRAM.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 12-16 GB; en 8 GB con offloading parcial o cuantizaciones menores.
- Opciones de despliegue: Ollama (`ollama run relational/Delora:14b`), llama.cpp (formatos GGUF publicados) y, presumiblemente, vLLM y TGI con el formato BF16 (no confirmado por el autor).
- Latencia y throughput: no disponible para 14B. La variante 9B reporta 60,01 tokens/s en Q4_K_M con RTX 5060 8 GB + Ryzen 5 5600 + 32 GB RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Delora 14B | 14,77B | 40.960 | Apache 2.0 | GGUF (Q4_K_M, Q8_0), BF16, Ollama | Benchmarks pendientes |
| Qwen3-14B (base) | 14,77B | No disponible en esta ficha | No disponible | Hugging Face | No disponible |
| Delora 9B | 9B | Hasta 256K declarado | Apache 2.0 | GGUF, Ollama | 60,01 tokens/s en RTX 5060 8 GB (Q4_K_M) |

La informacion proporcionada no permite comparar calidad frente a otros modelos de tamano similar; no disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: la propia model card advierte que el modelo puede generar salidas incorrectas y recomienda verificar los resultados importantes.
- Sesgos conocidos: no se documentan sesgos especificos en la model card; al derivar de Qwen3-14B, hereda los del modelo base.
- Idiomas: no se declara lista explicita; conviene verificar el rendimiento en castellano con pruebas propias.
- Contexto: los 40.960 tokens declarados son capacidad nominal; el contexto practico depende del hardware y del runtime (asindica la nota de la variante 9B).
- Licencia: Apache 2.0 para Delora, pero la model card senala que aplican los terminos de licencia upstream (Qwen3-14B); revisar condiciones antes de uso comercial.
- Modalidad: solo texto; no admite imagenes ni audio.
- Despliegue en 8 GB: Q4_K_M no cabe completo en VRAM; requiere offloading a CPU con la correspondiente penalizacion de latencia.
- Repositorio y comunidad: 0 descargas y 0 likes en el momento de la informacion, sin benchmarks publicados; el modelo no esta validado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/zentradevs/delora-14B
- Model card de referencia del autor: https://huggingface.co/xlelords/Delora
- Web oficial: https://deloracode.app
- Ollama: https://ollama.com/relational/Delora
