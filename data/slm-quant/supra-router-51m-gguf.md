# SLM-Quant/Supra-Router-51M-GGUF

## Resumen
Supra-Router-51M-GGUF es la version cuantizada en formato GGUF de SupraLabs/Supra-Router-51M, distribuida por SLM-Quant mediante un pipeline de cuantizacion automatizado en llama.cpp. El modelo base tiene 51.786.240 parametros y, por su nombre, esta orientado a tareas de enrutado (seleccion o clasificacion enrutada de peticiones), aunque la model card no explicita la tarea exacta.
La ficha proporcionada no incluye informacion sobre arquitectura, datos de entrenamiento, longitud de contexto ni idiomas soportados. Se publican tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0) con pesos entre 35,71 MB y 53,60 MB, lo que permite inferencia en CPU o GPUs de muy baja capacidad.
Su relevancia actual es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, la licencia no esta indicada y la propia model card advierte de una nota sobre el tokenizador (pre-tokenizer `gpt-2` con un conversor parcheado) cuya validez solo se comprobo en entradas de prueba, no en todos los casos posibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 51.786.240 (51,79 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (modelo base en formato Hugging Face, no especificado) |

Tamanos de los ficheros publicados:

| Fichero | Tamano | Tipos de tensor |
|---|---|---|
| Supra-Router-51M-Q4_K_M.gguf | 35,71 MB | F32: 25, Q6_K: 7, Q4_K: 66, Q8_0: 6, Q5_0: 6 |
| Supra-Router-51M-Q5_K_M.gguf | 39,07 MB | F32: 25, Q6_K: 7, Q5_K: 66, Q8_0: 6, Q5_1: 6 |
| Supra-Router-51M-Q8_0.gguf | 53,60 MB | F32: 25, Q8_0: 85 |

## Arquitectura y entrenamiento
No disponible. La informacion proporcionada no detalla el tipo de arquitectura (transformer, MoE, SSM u otra), la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de alineamiento como RLHF o DPO. Todo lo que se conoce del proceso de creacion es que se trata de una cuantizacion post-entrenamiento (relacion `quantized` respecto a SupraLabs/Supra-Router-51M) generada con llama.cpp.
La unica innovacion tecnica documentada es de caracter procedimental: la conversion del tokenizador se realizo con el pre-tokenizer `gpt-2` mediante una copia parcheada del conversor. El autor indica que los IDs de token coincidieron con Hugging Face en las entradas de prueba, pero advierte explicitamente de que esto no constituye una prueba para cualquier entrada posible, lo que supone un riesgo de divergencia de tokenizacion en produccion.

## Capacidades
- Generacion de texto: no confirmada en la informacion disponible; el nombre del modelo sugiere una funcion de enrutado o clasificacion, pero no se documenta.
- Razonamiento, codigo, matematicas y vision: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad con endpoints: el repositorio esta etiquetado como `endpoints_compatible`, lo que indica que puede servirse mediante la infraestructura de endpoints de Hugging Face.

## Casos de uso
- Enrutado de peticiones en pipelines de inferencia: si el modelo cumple la funcion que sugiere su nombre, se usaria como clasificador ligero que decide a que modelo mayor derivar cada consulta. Su tamano de 51,79 M de parametros permitiria ejecutarlo en la misma maquina que el modelo principal con un coste marginal minimo.
- Clasificacion o etiquetado rapido en CPU: con ficheros de 35,71 MB (Q4_K_M) a 53,60 MB (Q8_0), puede cargarse en entornos sin GPU y ejecutarse en lotes sobre grandes volumenes de texto.
- Filtrado previo en sistemas de atencion al cliente: como primera etapa que descarte o dirija consultas antes de invocar un modelo conversacional mayor, reduciendo el coste por peticion.
- Enrutado de consultas en sistemas RAG: decidir si una pregunta requiere recuperacion de documentos, busqueda web o respuesta directa, siempre que se valide empiricamente que el modelo realiza esa tarea.
- Componente de demostracion o pruebas de integracion: por su reducido tamano, es util para validar pipelines de llama.cpp, servidores compatibles con la API de OpenAI o flujos de cuantizacion antes de desplegar modelos mayores.
- Experimentacion academica con modelos de menos de 100 M de parametros: permite estudiar el efecto de la cuantizacion (comparando Q4_K_M, Q5_K_M y Q8_0) sobre una tarea concreta sin requerir hardware dedicado.
- Uso en dispositivos de borde: el fichero Q4_K_M de 35,71 MB cabe en la memoria de moviles, Raspberry Pi o microcontroladores con suficiente RAM, siempre que la licencia lo permita (dato no disponible).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: inferior a 0,2 GB en cualquiera de las tres cuantizaciones; el fichero mas grande (Q8_0) ocupa 53,60 MB y el mas pequeno (Q4_K_M) 35,71 MB, a los que se suma la memoria del contexto y del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU consumer sirve; el modelo cabe holgadamente en GTX 1060, RTX 3060, RTX 4090, A100 o H100. No se requiere GPU dedicada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con la API de OpenAI que acepten GGUF, y la infraestructura de endpoints de Hugging Face (etiqueta `endpoints_compatible`). vLLM y TGI no estan confirmados para este repositorio en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Por el tamano (51,79 M de parametros), se espera una latencia muy baja incluso en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (enrutadores o modelos de ~50 M de parametros) ni datos de rendimiento que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias
- Nota del tokenizador: la conversion uso el pre-tokenizer `gpt-2` con un conversor parcheado; el autor solo verifico la coincidencia de IDs de token en entradas de prueba, no de forma exhaustiva. Puede haber divergencias de tokenizacion con el modelo base en entradas no probadas.
- Licencia no disponible: no se indica la licencia del modelo base ni de la cuantizacion, por lo que no puede asumirse su uso comercial sin consultar el repositorio original SupraLabs/Supra-Router-51M.
- Idiomas no declarados: no hay garantia de cobertura multilingue ni de comportamiento en castellano.
- Capacidades no documentadas: no se describen la tarea, el contexto maximo ni el formato de prompt esperado; cualquier uso en produccion requiere validacion previa.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones publicadas.
- Sesgos conocidos: no disponibles.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia (2027-01-01), sin senales de validacion por parte de la comunidad.
- Caveat de produccion: al ser una cuantizacion post-entrenamiento sin evaluacion publicada, conviene comparar las salidas de las tres cuantizaciones frente al modelo base antes de desplegar.

## Enlaces
- Repositorio GGUF: https://huggingface.co/SLM-Quant/Supra-Router-51M-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra-Router-51M
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
