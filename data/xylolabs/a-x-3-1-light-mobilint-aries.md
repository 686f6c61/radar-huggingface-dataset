# Xylolabs/A.X-3.1-Light-Mobilint-ARIES

## Resumen

A.X-3.1-Light-Mobilint-ARIES es un paquete de pesos cuantizados en formato `.mxqpack` derivado de skt/A.X-3.1-Light (7,26B parametros), un modelo de lenguaje de SK Telecom entrenado desde cero con 1,65 billones de tokens y orientado al coreano y al despliegue empresarial. La publicacion la realiza Xylolabs, un proyecto comunitario independiente no afiliado a Mobilint, y su proposito es ejecutar el modelo sobre la NPU Mobilint MLA100 (ARIES) mediante el compilador `mxcc` y el runtime `aries-open-runtime`.

El modelo base es un transformer denso de 32 capas, 4096 dimensiones ocultas y 10880 de FFN, con una ventana de contexto de 32.768 tokens y licencia Apache-2.0. La version cuantizada reparte las proyecciones lineales y el LM head en cuatro bancos DDR de la NPU, mientras que los embeddings se mantienen en BF16 en el host junto con normas, RoPE, SwiGLU y la atencion.

Su relevancia actual es la de ofrecer una alternativa de inferencia sobre hardware NPU de bajo consumo (4,52 GB de DDR en la variante W4A8), con rendimiento medido de en torno a 14,7 tokens por segundo en coreano e ingles a batch 1, y un modelo soberano coreano con puntuaciones competitivas en KMMLU (61,7) y KoBALT-700 (27,43) frente a otros LLM coreanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base A.X 3.1 Light: 32 capas, hidden 4096, FFN 10880, 32 KV-heads) |
| Parametros totales | 7,26B (modelo base); 7B segun la model card original |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | W4A8 (lineales W4A8, head W8A8) y W8A8 (lineales y head) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mxqpack` (bundles para NPU Mobilint MLA100); embeddings en BF16 |
| Libreria | mobilint |
| Tamano del repositorio | 16,8 GB |
| Variantes incluidas | `w4a8-4core/` (4,52 GB), `w4a8-8core/` (4,52 GB), `w8a8-8core/` (7,74 GB) |
| Modelo base | skt/A.X-3.1-Light (revision 9b41bb240647) |

## Arquitectura y entrenamiento

El modelo base A.X 3.1 Light es un transformer denso desarrollado integramente por SK Telecom, incluyendo arquitectura, curacion de datos y entrenamiento sobre su infraestructura de supercomputacion propietaria TITAN. Se entreno desde cero con un corpus multilingue de alta calidad de 1,65 billones de tokens, con foco principal en coreano. La model card del modelo base destaca un rendimiento Pareto-optimo entre LLM coreanos en relacion a su tamano de corpus de entrenamiento, y una eficiencia de tokenizacion que requiere aproximadamente un 33% menos de tokens que GPT-4o para procesar entradas equivalentes en coreano.

La variante publicada por Xylolabs no modifica la arquitectura: es una cuantizacion del modelo base compilada con `mxcc` para la NPU MLA100 (ARIES). Las proyecciones lineales y el LM head se ejecutan en la NPU distribuidos en cuatro bancos DDR; los embeddings de tokens permanecen en BF16 en el host, junto con las normas, RoPE, SwiGLU y el mecanismo de atencion. La cuantizacion W4A8 aplica pesos de 4 bits y activaciones de 8 bits en las lineales, con W8A8 en el LM head. La model card no detalla la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en coreano e ingles, con especial optimizacion para comprension del coreano.
- Razonamiento y conocimiento general evaluado en KMMLU (61,7) y tareas linguisticas avanzadas en KoBALT-700 (27,43).
- Manejo de contexto largo de hasta 32.768 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Tokenizacion eficiente en coreano (aproximadamente 33% menos tokens que GPT-4o en entradas equivalentes).
- Ejecucion en NPU Mobilint MLA100 mediante `aries-open-runtime` y el driver `aries-open-driver` de `aries-open-suite`.
- Inspeccion y verificacion de bundles con `aries-rt bundle-inspect --verify`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Atencion al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto y una tokenizacion eficiente que reduce el coste por consulta en coreano respecto a modelos generalistas como GPT-4o.
- Procesamiento de documentos empresariales coreanos: resumen, extraccion y respuesta sobre contratos o informes extensos aprovechando la ventana de contexto de 32.768 tokens y el buen rendimiento en KMMLU.
- Despliegue en hardware de bajo consumo: la variante `w4a8-4core/` ocupa 4,52 GB y 3.497 MiB de DDR en la NPU MLA100, lo que permite inferencia local en equipos con NPU dedicada sin GPU de gran formato.
- Asistentes internos para empresas coreanas: al ser un modelo soberano con licencia Apache-2.0, puede integrarse en infraestructura propia sin dependencia de proveedores externos de API.
- Evaluacion comparativa de LLM coreanos: util como referencia reproducible en benchmarks KMMLU y KoBALT-700 para investigadores que comparan modelos especializados en coreano.
- Prototipado de pipelines de generacion de texto en ingles y coreano: la API de `aries-open-runtime` y los comandos de inspeccion de bundles facilitan la integracion en flujos de prueba con batch 1 y decodificacion greedy.

## Benchmarks y rendimiento

Rendimiento medido en NPU Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8) con host Ryzen 5 9600X, usando `aries-open-suite` a batch 1, decodificacion greedy y MTP desactivado:

| Variante | Precision | Tamano | DDR del dispositivo | Carga (s) | Coreano (tokens/s) | Ingles (tokens/s) |
|---|---|---:|---:|---:|---:|---:|
| `w4a8-4core/` | W4A8 lineal, W8A8 head | 4,52 GB | 3.497 MiB | 3,51 | 14,70 | 14,69 |
| `w4a8-8core/` | W4A8 lineal, W8A8 head | 4,52 GB | 3.521 MiB | 3,44 | 14,51 | 14,46 |
| `w8a8-8core/` | W8A8 lineal y head | 7,74 GB | 6.593 MiB | 6,51 | 8,36 | 8,37 |

La variante `w4a8-4core/` es el nivel mas rapido con el firmware 1.2.8 y produce los mismos tokens greedy que `w4a8-8core/`. La model card remite a `BENCHMARKS.md` para tiempos completos, desglose de latencia, paridad por capa y salidas de ejemplo.

Resultados del modelo base A.X 3.1 Light:

| Benchmark | Resultado |
|---|---:|
| KMMLU | 61,7 |
| KoBALT-700 | 27,43 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales del modelo base ni de la version cuantizada.

## Requisitos de hardware

- NPU objetivo: Mobilint MLA100 (ARIES), con cuatro bancos DDR utilizados por las proyecciones lineales y el LM head.
- Memoria del dispositivo: 3.497 MiB para `w4a8-4core/`, 3.521 MiB para `w4a8-8core/` y 6.593 MiB para `w8a8-8core/`.
- Tamano en disco de los bundles: 4,52 GB (W4A8) y 7,74 GB (W8A8); repositorio completo de 16,8 GB.
- Host de referencia: Ryzen 5 9600X, con embeddings BF16, normas, RoPE, SwiGLU y atencion ejecutandose en CPU.
- Interfaz: PCIe 4.0 x8, firmware 1.2.8.
- Tiempo de carga medido: 3,51 s (`w4a8-4core/`), 3,44 s (`w4a8-8core/`) y 6,51 s (`w8a8-8core/`).
- Throughput medido a batch 1 y greedy: 14,70 tokens/s en coreano con `w4a8-4core/`; 8,36 tokens/s con `w8a8-8core/`.
- No cabe en GPU consumer: los pesos son bundles `.mxqpack` para NPU MLA100 y no se distribuyen en formatos GGUF, safetensors ni compatibles con llama.cpp, Ollama, vLLM o TGI.
- Opciones de despliegue: `aries-open-runtime` y `aries-open-driver` de `aries-open-suite`, con compilacion mediante `mxcc` de `aries-open-compiler`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Hardware / formato |
|---|---:|---:|---|---|---|
| A.X-3.1-Light-Mobilint-ARIES | 7,26B | 32.768 | ko, en | Apache-2.0 | NPU MLA100, `.mxqpack` |
| skt/A.X-3.1-Light (base) | 7,26B | 32.768 | ko, en | Apache-2.0 | Pesos originales del modelo base |
| Otros LLM coreanos especializados | no disponible | no disponible | ko | no disponible | no disponible |

La model card del modelo base afirma que A.X 3.1 Light supera a otros modelos coreanos especializados en KMMLU y KoBALT-700, pero no se proporcionan nombres ni cifras de esos modelos en la informacion disponible, por lo que no es posible construir una comparativa numerica detallada.

## Limitaciones y advertencias

- El modelo esta optimizado para coreano e ingles; no se documenta soporte para otros idiomas.
- La cuantizacion W4A8 puede introducir degradacion de calidad frente al modelo base en BF16; la model card solo confirma paridad de tokens greedy entre `w4a8-4core/` y `w4a8-8core/`, no frente al modelo original.
- Dependencia estricta de hardware Mobilint MLA100 y del firmware 1.2.8; no es ejecutable en GPU ni en CPU convencional con los formatos publicados.
- Los benchmarks de rendimiento se midieron a batch 1 y decodificacion greedy con MTP desactivado; no hay datos de throughput a batch mayor ni con decodificacion especulativa.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo LLM de 7B, conviene validar salidas en dominios sensibles.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse los ficheros LICENSE y NOTICE del repositorio.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/A.X-3.1-Light-Mobilint-ARIES
- Modelo base: https://huggingface.co/skt/A.X-3.1-Light/tree/9b41bb2406472634d8812c0b8931fa40fa9a6c3a
- Coleccion de modelos A.X 3: https://huggingface.co/collections/skt/ax-3-686b288b3b05e1234f3f4c73
- Repositorio A.X 3: https://github.com/SKT-AI/A.X-3
- Compilador `mxcc` (aries-open-compiler): https://github.com/XylolabsInc/aries-open-compiler
- Runtime `aries-open-runtime`: https://github.com/XylolabsInc/aries-open-runtime
- Suite `aries-open-suite`: https://github.com/XylolabsInc/aries-open-suite
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Dataset KMMLU: https://huggingface.co/datasets/HAERAE-HUB/KMMLU
- Dataset KoBALT-700: https://huggingface.co/datasets/snunlp/KoBALT-700
