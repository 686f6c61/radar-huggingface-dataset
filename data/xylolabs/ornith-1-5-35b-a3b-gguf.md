# Xylolabs/Ornith-1.5-35B-A3B-GGUF

## Resumen

Ornith-1.5-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.505.251.456 parametros totales y la nomenclatura A3B indica aproximadamente 3.000 millones de parametros activos por token, lo que reduce el coste computacional por paso de decodificacion frente a un modelo denso del mismo tamano.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 35B en equipos con 24-32 GB de memoria, manteniendo una fidelidad alta respecto a la referencia BF16: el cuant Q4_K_M de 22.01 GB reporta una divergencia KL media de 0.029864 y un acuerdo top-1 del 93.21% sobre texto en ingles y coreano. El modelo esta orientado a generacion de texto conversacional, con soporte de contexto de hasta 128K en configuraciones de 32 GB de memoria.

La ficha describe la version cuantizada de Xylolabs; los datos de arquitectura interna, entrenamiento y capacidades del modelo base no se detallan en la informacion proporcionada y se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun la nomenclatura A3B del modelo base |
| Parametros totales | 35.505.251.456 |
| Parametros activos | aproximadamente 3.000 millones (indicado por el sufijo A3B; cifra exacta no disponible) |
| Longitud de contexto | hasta 128K con 32 GB de memoria; 32K con 24 GB |
| Tipos de cuantizacion | GGUF Q4_K_M (22.01 GB, reconstruido con block OBS/GPTQ); otros cuants no detallados en la informacion disponible |
| Idiomas soportados | ingles (en) y coreano (ko) |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp) |
| Modelo base | ornith-ai/Ornith-1.5-35B-A3B |
| Libreria | gguf / llama-cpp |
| Tamano del repo | 22.0 GB |
| Metodo de cuantizacion | imatrix, block OBS/GPTQ |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 35.5 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, segun la convencion A3B del nombre. Esta configuracion permite que la inferencia sea sustancialmente mas barata que la de un modelo denso de 35B, ya que solo una fraccion de los expertos se activa en cada paso. La informacion proporcionada no detalla el numero de expertos, la dimension oculta, el numero de capas ni el mecanismo de enrutamiento.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. La model card cita el articulo "Ornith-1.5: From Self-Scaffolding to Self-Improvement" del Ornith Team (2026) como referencia del modelo base, pero su contenido no esta incluido en la informacion disponible. La cuantizacion de Xylolabs emplea imatrix y block OBS/GPTQ, con una reconstruccion del Q4_K_M fechada el 2026-12-06.

## Capacidades

- Generacion de texto conversacional en ingles y coreano, segun los idiomas declarados en la model card.
- Razonamiento y generacion de codigo: no hay datos especificos en la informacion disponible sobre evaluaciones de codigo o matematicas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y coreano; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion local via llama.cpp con soporte de plantilla Jinja (`--jinja`) para el formato de chat.

## Casos de uso

- Asistente conversacional local en ingles o coreano: el modelo puede gestionar dialogos multi-turno con hasta 128K tokens de contexto en equipos con 32 GB de memoria, lo que permite mantener historiales largos sin truncar.
- Despliegue en estaciones de trabajo sin GPU de datacenter: con 24 GB de memoria se puede hacer offload parcial y trabajar con 32K de contexto, adecuado para prototipos y entornos de desarrollo.
- Procesamiento de documentos largos en ingles y coreano: la ventana de 128K permite resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Generacion de texto en pipelines de CI/CD o herramientas internas: al ser GGUF con licencia MIT, se puede integrar en scripts y servicios mediante `llama-server` sin restricciones de uso comercial.
- Evaluacion comparativa de cuantizaciones: el repo incluye metricas de KL y top-1 frente a BF16, util para equipos que necesitan justificar el uso de un cuant concreto en produccion.
- Chatbot de atencion al cliente en coreano o ingles: el modelo base esta etiquetado como conversacional, por lo que puede servir de base para asistentes de dominio acotado con contexto de conversacion largo.
- Inferencia en CPU o Apple Silicon: el soporte de Metal y CPU de llama.cpp permite ejecutar el modelo en portatiles Mac con memoria unificada suficiente, sin depender de CUDA.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a la referencia BF16 de Transformers, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Proveedor | Cuant | Tamano | Mean KL | Top-1 | English KL | Top-1 | Korean KL | Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs | Q4_K_M | 22.01 GB | 0.029864 | 93.21% | 0.031958 | 92.56% | 0.027769 | 93.85% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 22.0 GB para el fichero Q4_K_M; con 24 GB de memoria se recomienda offload parcial y contexto de 32K; con 32 GB se puede usar el modelo completo y contexto de 128K.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el soporte declarado es CUDA, Metal y CPU via llama.cpp.
- Compatibilidad con GPU de consumo: un cuant Q4_K_M de 22 GB entra en GPUs con 24 GB de VRAM (por ejemplo, RTX 3090/4090) solo con offload parcial; para contexto de 128K se necesita al menos 32 GB.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) con commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la informacion proporcionada para construir una comparativa fiable. Como referencia interna, el propio repo incluye un fichero `accuracy-by-size.csv` con puntuaciones de otros publicadores de cuants del mismo modelo base, pero su contenido no esta incluido en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Ornith-1.5-35B-A3B-GGUF (Xylolabs) | 35.5B totales, ~3B activos | hasta 128K (32 GB) | MIT | GGUF |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35.5B totales, ~3B activos | no disponible | MIT (segun el repo derivado) | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y coreano; el rendimiento en castellano no esta documentado y no se garantiza.
- Sesgos: no hay informacion sobre sesgos conocidos del modelo base en la informacion proporcionada.
- Alucinacion: no se han publicado evaluaciones de veracidad o tasa de alucinacion; en produccion conviene validar las salidas.
- Licencia: MIT, permisiva para uso comercial, pero conviene revisar el fichero `LICENSE` incluido en el repo y la licencia del modelo base.
- Cuantizacion: el Q4_K_M introduce una divergencia KL media de 0.029864 y un 6.79% de desacuerdo top-1 respecto a BF16; para tareas sensibles a precision puede ser necesario un cuant mayor.
- Contexto: la ventana de 128K solo es viable con 32 GB de memoria; con 24 GB queda limitada a 32K.
- Compatibilidad: requiere llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior; versiones anteriores pueden no cargar correctamente el modelo.
- Datos incompletos: no se detallan parametros activos exactos, arquitectura interna, datos de entrenamiento ni soporte de tool calling; estos puntos deben verificarse en la model card del modelo base antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pagina del modelo Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
