# SLM-Quant/Supra1.5-50M-Instruct-exp-GGUF

## Resumen
Supra1.5-50M-Instruct-exp-GGUF es la distribucion en formato GGUF del modelo SupraLabs/Supra1.5-50M-Instruct-exp, un modelo de lenguaje de aproximadamente 51,8 millones de parametros afinado para instrucciones y publicado por SupraLabs. El repositorio lo mantiene SLM-Quant, que aplica un pipeline de cuantizacion con llama.cpp para reducir el peso en disco y facilitar la inferencia en CPU y GPU de gama baja.
El modelo ocupa un nicho muy concreto: tareas de generacion de texto y clasificacion de baja latencia con huella de memoria minima (el repo GGUF completo ocupa unos 0,1 GB y el fichero Q4_K_M pesa 35,71 MB). Es relevante porque demuestra que un modelo de 50M puede ejecutarse en cualquier portatil o incluso en dispositivos embebidos, con licencia Apache 2.0 y cuantizaciones que preservan un reparto de tipos de tensor razonable (F32 en capas sensibles, Y Llamas Q4_K/Q5_K/Q8_0 en el resto).
Lo que no esta disponible en la informacion publicada es la arquitectura exacta, la ventana de contexto, los idiomas soportados ni los datos de entrenamiento del modelo base; la model card se limita a documentar el proceso de cuantizacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 51.786.240 (metadatos Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (formato GGUF); mezcla de F32, Q8_0, Q6_K, Q5_K, Q5_0, Q5_1 y Q4_K segun fichero |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

Ficheros concretos publicados:

| Fichero | Tamano | Tipos de tensor |
|---|---|---|
| Supra1.5-50M-Instruct-exp-Q4_K_M.gguf | 35.71 MB | F32: 25, Q6_K: 7, Q4_K: 66, Q8_0: 6, Q5_0: 6 |
| Supra1.5-50M-Instruct-exp-Q5_K_M.gguf | 39.06 MB | F32: 25, Q6_K: 7, Q5_K: 66, Q8_0: 6, Q5_1: 6 |
| Supra1.5-50M-Instruct-exp-Q8_0.gguf | 53.60 MB | F32: 25, Q8_0: 85 |

## Arquitectura y entrenamiento
No hay informacion publicada sobre la arquitectura interna, el numero de capas, las dimensiones de atencion ni el algoritmo de atencion. Tampoco se documentan volumenes de datos de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el ajuste de instrucciones. El único detalle tecnico relevante que la model card del repo cuantizado aporta es que la conversion se realizo con una copia parcheada del convertidor de llama.cpp usando el pre-tokenizador `gpt-2`.
Respecto al tokenizador, la model card advierte explicitamente de que los IDs de token coincidieron con los de Hugging Face en las entradas de prueba pero que eso no constituye una prueba para cualquier entrada posible. La cuantizacion reparte tipos de tensor de forma mixta (deja 25 tensores en F32, probablemente embeddings, normalizacion y proyecciones criticas) y aplica cuantizacion de 4, 5 o 8 bits al resto, con niveles distintos segun la variante K_M o Q8_0.

## Capacidades
- Generacion de texto autoregresiva de corta longitud, apta para tareas de clasificacion, extraccion de entidades o respuestas breves.
- Ajuste de instrucciones (sufijo `-Instruct`), orientado a seguir prompts con formato conversacional, aunque sin ventana de contexto documentada no se puede garantizar manejo de conversaciones largas.
- Ejecucion en llama.cpp y en cualquier runtime compatible con GGUF; compatibilidad con endpoints declarada en los tags del Hub.
- No hay evidencia publicada de soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.
- Multilingue: no disponible (la model card original no se incluye y los idiomas son no disponibles en el Hub).
- Codigo y matematicas: no hay benchmarks ni descripcion de capacidades que lo respalden.

## Casos de uso
- Clasificacion de mensajes en produccion de bajo coste: un modelo de 50M cuantizado en Q4_K_M (35,7 MB) cabe en RAM de cualquier contenedor y se puede ejecutar en CPU para etiquetar comentarios, tickets o correos con latencia muy baja.
- Filtrado previo en pipelines de datos: usar la salida del modelo como capa de descarte rapido de documentos antes de pasar los candidatos a un modelo grande, ahorrando llamadas a GPU.
- Prototipado rapido en entornos de desarrollo: con llama.cpp u Ollama se levanta un endpoint en segundos para pruebas de prompts antes de decidir el modelo final de produccion.
- Inferencia en dispositivos de borde o embebidos: el fichero Q4_K_M de 35,71 MB entra en placas con poca RAM, como Raspberry Pi o microcontroladores con soporte llama.cpp, aunque la latencia real no esta documentada.
- Ensenanza y experimentacion: util para estudiantes que quieren entender cuantizacion, tokenizacion y conversiones GGUF sin necesidad de GPUs dedicadas.
- Tests de regresion de infraestructura: un modelo pequeno sirve para validar despliegues de vLLM, TGI o llama.cpp en CI sin consumir presupuesto de GPU significativo.
- Aplicaciones offline en escritorio: asistentes simples o autocompletado local en aplicaciones que no pueden enviar datos a la nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: menos de 1 GB en todos los formatos; el fichero Q4_K_M pesa 35,71 MB y el Q8_0 53,60 MB, de modo que la huella completa en memoria ronda los 100-200 MB contando overhed de runtime.
- GPU recomendadas: practicamente cualquiera; el modelo cabe en GPUs integradas, GTX 1060, RTX 3060, e incluso se puede ejecutar en CPU. No tiene sentido usar A100 o H100 salvo en tests de throughput extremo.
- Cabe en consumer GPU: si, en todas las consumer GPU actuales y en muchas integradas; tambien en CPU pura.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), servidores compatibles con GGUF y cualquier runtime que consuma el formato. vLLM o TGI soportan GGUF experimentalmente, aunque su uso con 50M es poco habitual.
- Latencia y throughput estimados: no disponibles; no hay cifras publicadas ni benchmark de tokens por segundo.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Supra1.5-50M-Instruct-exp-GGUF | 51,8M | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Supra1.5-50M-Instruct-exp (base) | 51,8M | no disponible | Apache 2.0 (segun el repo GGUF) | safetensors en Hugging Face |
| Modelos clasicos de ~50M (p. ej. GPT-2 small) | ~124M en el caso de GPT-2 small | 1024 | MIT | safetensors y cuantizaciones comunitarias |
| Modelos instruct pequenos (~135M) | ~135M | variable | variable | GGUF y safetensors |

No hay en la informacion disponible benchmarks que permitan comparar rendimiento con alternativas; la comparativa se limita a parametros, licencia y disponibilidad. Cualquier comparacion de calidad seria especulativa.

## Limitaciones y advertencias
- No hay documentacion de sesgos, toxicidad ni comportamiento en dominios sensibles; con 50M de parametros la probabilidad de respuestas incoherentes o alucinaciones es alta.
- La ventana de contexto no esta publicada, por lo que no se debe asumir soporte para prompts largos ni conversaciones multi-turno extendidas.
- El tokenizador se convirtio con el pre-tokenizador `gpt-2` mediante una copia parcheada del convertidor de llama.cpp; la propia model card advierte de que la coincidencia de IDs solo se comprobo en entradas de prueba, no en todos los casos.
- La licencia Apache 2.0 permite uso comercial, pero es responsabilidad del usuario verificar la licencia del modelo base SupraLabs/Supra1.5-50M-Instruct-exp.
- El repo tiene 0 descargas y 0 likes en el momento de redactar la ficha; no hay evidencia de comunidad, mantenimiento ni pruebas exhaustivas de calidad.
- Al ser un modelo de 50M, su uso en produccion con requisitos de precision (atencion al cliente, generacion de codigo, matematicas) no esta respaldado por ningun benchmark publicado.
- No se deben interpretar los ficheros cuantizados como equivalentes al modelo base en calidad; las perdidas de precision en Q4_K_M y Q5_K_M pueden ser notables en un modelo tan pequeno.

## Enlaces
- Repositorio GGUF en Hugging Face: https://huggingface.co/SLM-Quant/Supra1.5-50M-Instruct-exp-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra1.5-50M-Instruct-exp
- No se han encontrado otros enlaces (papers, blogs, demos o repos adicionales) en la informacion disponible.
