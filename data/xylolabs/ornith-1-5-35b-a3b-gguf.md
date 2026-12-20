# Xylolabs/Ornith-1.5-35B-A3B-GGUF

## Resumen
Ornith-1.5-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 34.660.610.688 parametros totales y una designacion "A3B" que indica aproximadamente 3.000 millones de parametros activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso de tamano equivalente.

El paquete ofrece cuantizaciones listas para consumir con llama.cpp (incluida una Q4_K_M de 21,47 GB reconstruida con block OBS/GPTQ), con soporte declarado para ingles y coreano, licencia MIT y compatibilidad con endpoints. Su relevancia practica reside en que permite ejecutar un modelo MoE de 35B en GPU de consumo de 24 GB con contexto de hasta 32K, o en 32 GB con contexto de 128K, manteniendo una divergencia KL media de 0,029864 y un 93,21% de acuerdo top-1 respecto a la referencia BF16 en Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la denominacion A3B del modelo base |
| Parametros totales | 34.660.610.688 |
| Parametros activos | No disponible de forma explicita; la nomenclatura A3B sugiere ~3B activos |
| Longitud de contexto | Hasta 128K (con Q4_K_M en 32 GB de memoria); 32K con offload en 24 GB |
| Tipos de cuantizacion | GGUF cuantizado; Q4_K_M (21,47 GB) reconstruida con block OBS/GPTQ; otras variantes listadas en BENCHMARKS.md |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es un transformer con arquitectura Mixture of Experts identificada por el sufijo A3B, con 34.660.610.688 parametros totales. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones ocultas, numero de expertos, funcion de enrutamiento ni mecanismos de atencion especificos. La model card cita el titulo "Ornith-1.5: From Self-Scaffolding to Self-Improvement", lo que sugiere que el entrenamiento del modelo base incluye tecnicas de autoandamiaje y auto-mejora, aunque no se documentan en la informacion disponible el volumen de tokens, la composicion del dataset ni si se aplicaron RLHF, DPO u otras etapas de alineamiento.

La contribucion de esta ficha concreta es la conversion y cuantizacion a GGUF. Xylolabs reconstruyo la Q4_K_M de 21,47 GB con block OBS/GPTQ (actualizacion del 2026-12-06) y publica metricas de fidelidad frente a la referencia BF16 en Transformers, evaluadas sobre texto en ingles y coreano. No se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades
- Generacion de texto conversacional en ingles y coreano, con pipeline text-generation y etiqueta conversational.
- Ejecucion local en llama.cpp sobre CUDA, Metal o CPU, con soporte de plantilla Jinja (--jinja) para formateo de chat.
- Contexto extenso: hasta 128K tokens con la cuantizacion Q4_K_M en 32 GB de memoria.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Razonamiento, codigo, matematicas, tool calling, capacidades de agente o vision: no disponible en la informacion proporcionada.

## Casos de uso
- Asistente conversacional local en estacion de trabajo: con la Q4_K_M de 21,5 GB se puede servir un chatbot multi-turno en una GPU de 24 GB con 32K de contexto, sin depender de API externa ni enviar datos a terceros.
- Procesamiento de documentos largos en ingles o coreano: la ventana de 128K en 32 GB permite resumir, extraer informacion o responder preguntas sobre contratos, informes o transcripciones extensas en una sola pasada.
- Despliegue en servidor CPU o Apple Silicon: al ser GGUF para llama.cpp, el modelo puede ejecutarse en entornos sin GPU NVIDIA mediante llama-server, util para prototipos y entornos de desarrollo con presupuesto limitado.
- Evaluacion y benchmarking de cuantizaciones: el repositorio publica KL media y acuerdo top-1 frente a BF16, lo que permite a un equipo de investigacion comparar la perdida de calidad de distintas cuantizaciones antes de fijar una version en produccion.
- Traduccion y atencion bilingue ingles-coreano: el soporte declarado de ambos idiomas lo hace apto para flujos de soporte o localizacion entre esas dos lenguas.
- Integracion en pipelines de generacion de texto por lotes: con llama-cli o llama-server y la plantilla Jinja, se puede automatizar la generacion de descripciones, respuestas o borradores en un pipeline de CI o de procesamiento nocturno.
- Base para ajuste fino o destilacion sobre pesos cuantizados: al estar bajo licencia MIT, un equipo puede reutilizar los pesos para experimentos internos o derivados comerciales sin restricciones de licencia.

## Benchmarks y rendimiento
La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 en Transformers, evaluadas sobre texto en ingles y coreano:

| Proveedor | Cuantizacion | Tamano | KL media | Top-1 | KL ingles | Top-1 | KL coreano | Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs | Q4_K_M | 21,47 GB | 0,029864 | 93,21% | 0,031958 | 92,56% | 0,027769 | 93,85% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repositorio remite a BENCHMARKS.md y accuracy-by-size.csv para el resto de comparativas entre publicadores.

## Requisitos de hardware
- VRAM estimada: 21,5 GB para la Q4_K_M en disco; 24 GB de memoria permiten ejecutar con offload y 32K de contexto; 32 GB permiten 128K de contexto con la misma cuantizacion.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por capacidad de memoria encajan tarjetas de 24 GB (gama RTX 4090/3090) y de 32 GB o mas (A100 40 GB, H100, RTX A6000).
- GPU de consumo: si, la Q4_K_M cabe en GPU de 24 GB con contexto de 32K segun la tabla de hardware del autor.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) en CUDA, Metal o CPU, con commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior; requiere --jinja para la plantilla de chat.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone en la informacion proporcionada de datos sobre modelos comparables de la misma categoria (MoE de ~35B con ~3B activos). Como referencia estructural, la familia Qwen3-30B-A3B y Mixtral 8x7B comparten el patron MoE de parametros activos reducidos, pero no hay datos en la informacion disponible para comparar parametros, contexto, rendimiento ni licencia con rigor.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-GGUF | 34,66B | ~3B (segun nomenclatura) | 128K (32 GB) / 32K (24 GB) | MIT | GGUF en HF |
| Alternativas MoE de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Idiomas limitados a ingles y coreano: el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Riesgo de alucinacion: no se publican evaluaciones de veracidad ni de tasas de alucinacion en la informacion disponible.
- Perdida de calidad por cuantizacion: la Q4_K_M presenta una KL media de 0,029864 y un 93,21% de acuerdo top-1 frente a BF16; para tareas sensibles conviene validar con cuantizaciones mayores o con el modelo base.
- Requiere una version concreta de llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior) y el flag --jinja; versiones antiguas pueden no cargar la plantilla correctamente.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: MIT, permite uso comercial y modificaciones; no obstante, el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no documentadas aqui.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento extendido; no asumir su disponibilidad en produccion sin validacion previa.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-35b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pagina del modelo Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Repositorio de herramientas de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
