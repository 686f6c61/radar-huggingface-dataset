# Rumiii/Muse-Glimmer-1.5-30B-Fable-Coder-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Fable-Coder-GGUF es la version cuantizada en formato GGUF del modelo Muse-Glimmer-1.5-30B-Fable-Coder, un fine-tune de Rumiii sobre el modelo multimodal Muse-Glimmer 1.5 30B de Meta, orientado a trabajo de ingenieria de software en Python dentro de flujos con agentes. El modelo esta disenado para explorar repositorios, razonar sobre el problema, ejecutar herramientas (lectura, edicion y shell) y verificar resultados, con soporte nativo de tool calling en formato OpenAI.

La arquitectura es un transformer causal denso con un encoder de percepcion que anade capacidades de entrada de imagen y video. El modelo completo ronda los 29,6B parametros (incluyendo el encoder de vision) y hereda de su modelo base una ventana de contexto de mas de 1M de tokens, aunque en las configuraciones GGUF recomendadas se sugiere reducirla (por ejemplo a 32K) para ajustar la memoria disponible.

Su relevancia actual radica en que ofrece pesos abiertos bajo licencia Apache 2.0 listos para ejecutarse en hardware propio con llama.cpp, con cuantizaciones que van de Q4_K_M (16,9 GB) a BF16 (55,7 GB), cubriendo tanto GPU de consumo como servidores con multiples aceleradores. Incluye un fichero mmproj separado para las entradas visuales y un modo de razonamiento ajustable (`low`, `medium`, `high`, `xhigh`) que separa las etiquetas think (razonamiento) de la respuesta final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion |
| Parametros totales | ~29,6B (incluye encoder de vision); metadatos del Hub: 27.854.794.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M+ tokens (especificacion del modelo base); configuracion recomendada 32.768 en llama.cpp |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 (estaticas, sin imatrix) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), BF16 en dos partes, mmproj F16 para vision |

## Arquitectura y entrenamiento

Se trata de un transformer causal denso con un encoder de percepcion que acepta texto, imagen y video como entrada y produce texto como salida. El modelo base es Muse-Glimmer 1.5 30B de Meta, sobre el que Rumiii realizo un fine-tune orientado a ingenieria de software en Python y a flujos agenticos. El dataset listado en la model card es `nvidia/Open-SWE-Traces`. No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Entre los rasgos tecnicos destacados estan el razonamiento devuelto por separado de la respuesta final (etiquetas think), el soporte nativo de definiciones de herramientas al estilo OpenAI y un nivel de esfuerzo de razonamiento ajustable por peticion (`low`, `medium`, `high`, `xhigh`). Las cuantizaciones se generaron con llama.cpp mediante cuantizacion estatica sin imatrix, e incluyen un fichero mmproj F16 (3,85 GB) necesario unicamente cuando se aportan entradas de imagen o video.

## Capacidades

- Generacion de texto y razonamiento en el dominio del desarrollo de software, con enfasis en Python.
- Soporte multimodal de entrada: texto, imagen y video (requiere cargar el fichero mmproj).
- Tool calling y function calling nativos con definiciones compatibles con la API de OpenAI.
- Uso como agente en multiples pasos: lectura de archivos, busqueda en codigo, edicion y ejecucion de comandos.
- Exploracion de repositorios y explicacion de codebases desconocidas.
- Depuracion y localizacion de causas probables de errores.
- Verificacion mediante ejecucion de tests y reaccion a su salida.
- Modo de razonamiento ajustable por peticion (`low`, `medium`, `high`, `xhigh`), con el razonamiento emitido de forma separada.
- Conversacion multi-turno manteniendo el uso de resultados de herramientas hasta completar la tarea.
- Capacidad multilingue: limitada al ingles segun la model card.

## Casos de uso

- Correccion de bugs en proyectos Python: el modelo localiza el archivo relevante, propone un parche y ejecuta los tests para verificar la correccion. Es adecuado porque combina lectura de repositorio y uso de herramientas en un mismo ciclo.
- Explicacion de codebases desconocidas: al listar archivos y leer las partes relevantes, el modelo puede describir la estructura y el proposito de un proyecto a un desarrollador nuevo. La ventana de contexto de mas de 1M tokens del modelo base permite incluir grandes volumenes de codigo.
- Generacion y ejecucion de tests: el modelo escribe pruebas, las ejecuta con un tool de shell y reacciona a la salida para ajustar el codigo.
- Integracion en asistentes de IDE y frameworks de agentes: al exponerse con una API compatible con OpenAI (llama-server con `--jinja`), sirve como backend de herramientas internas de desarrollo sin salir de la infraestructura privada.
- Automatizacion de tareas de refactorizacion controlada: mediante las herramientas de edicion, el agente aplica cambios focalizados y comprueba el resultado con la suite de tests del repositorio.
- Investigacion sobre agentes de software engineering: los pesos abiertos y la traza de razonamiento separada facilitan experimentos reproducibles sobre planificacion y uso de herramientas.
- Analisis de material visual en contexto de desarrollo: con el fichero mmproj cargado, el modelo puede recibir capturas, diagramas o grabaciones de pantalla junto a texto, por ejemplo para diagnosticar errores a partir de una captura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia, solo pesos: Q4_K_M 16,9 GB; Q5_K_M 19,8 GB; Q6_K 22,9 GB; Q8_0 29,6 GB; BF16 55,7 GB. A esto hay que sumar la cache KV del contexto elegido y, si se usan entradas visuales, el mmproj F16 de 3,85 GB.
- GPU de consumo: Q4_K_M y Q5_K_M pueden ejecutarse en tarjetas con 24 GB de VRAM (por ejemplo RTX 4090 o 3090) si se limita el contexto, como sugiere la configuracion de 32.768 tokens de la model card. Q6_K y Q8_0 requieren mayor capacidad o descarga parcial a RAM.
- GPU de servidor: A100, H100 o similares con 80 GB ejecutan comodamente incluso BF16; con 40 GB se cubren Q8_0 y superiores con contexto moderado.
- Opciones de despliegue: llama.cpp mediante `llama-server` (API compatible con OpenAI en el puerto 8080) con `--jinja` y `-c` ajustable; la model card no menciona vLLM, TGI ni Ollama para este artefacto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Se requiere una version reciente de llama.cpp con soporte para Muse Glimmer 1.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Fable-Coder-GGUF | ~29,6B (denso, con encoder de vision) | 1M+ (base); 32K recomendado en la configuracion GGUF | Sin datos de benchmarks publicados | Apache 2.0 | Pesos GGUF en Hugging Face (Rumiii) |
| Muse-Glimmer-1.5-30B (Meta, base) | ~30B | 1M+ | No disponible | No disponible en la informacion | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-Fable-Coder (fine-tune sin cuantizar) | ~29,6B | 1M+ (base) | No disponible | Apache 2.0 | Pesos originales en Hugging Face (Rumiii) |
| Otras alternativas de modelos de codigo agenticos | No disponible | No disponible | No disponible | No disponible | No disponible |

En la informacion proporcionada no hay datos de rendimiento ni de otros modelos comparables de la misma categoria; la comparativa se limita a los artefactos derivados del mismo linaje.

## Limitaciones y advertencias

- Riesgo de alucinacion: el modelo puede proponer cambios o explicaciones incorrectas sobre el codigo; se recomienda validar con tests y revision humana.
- Idiomas: la model card declara unicamente ingles como idioma soportado; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: aunque el modelo base soporta mas de 1M de tokens, la configuracion GGUF de ejemplo usa 32.768 tokens; aumentar el contexto incrementa la memoria necesaria de forma proporcional.
- Sesgos: la model card incluye una seccion de sesgos, riesgos y limitaciones, pero no detalla sesgos concretos en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero la model card remite tambien a la politica de uso del modelo base; conviene revisarla antes de desplegar en produccion.
- Uso fuera de alcance segun el autor: ejecucion desatendida con acceso a sistemas de produccion o secretos, software de seguridad critica sin revision experta y decisiones legales, medicas o financieras.
- Cuantizacion: las cuantizaciones son estaticas sin imatrix, por lo que la perdida de calidad frente a BF16 no ha sido evaluada con benchmarks publicados.
- Vision: sin cargar el fichero mmproj no se procesan imagenes ni video; con el cargado se anaden 3,85 GB de requisitos de memoria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Rumiii/Muse-Glimmer-1.5-30B-Fable-Coder-GGUF
- Modelo base del fine-tune: https://huggingface.co/Rumiii/Muse-Glimmer-1.5-30B-Fable-Coder
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset citado: nvidia/Open-SWE-Traces (referenciado en la model card)
- llama.cpp: https://github.com/ggml-org/llama.cpp
