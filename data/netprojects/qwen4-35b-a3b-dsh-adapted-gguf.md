# netprojects/Qwen4-35B-A3B-dsh-adapted-GGUF

## Resumen
Qwen4-35B-A3B-dsh-adapted-GGUF es un repositorio de cuantizaciones GGUF publicadas por el usuario netprojects, pensadas para llama.cpp y las aplicaciones construidas sobre este motor. El punto de partida es Qwen4-35B-A3B-dsh-adapted, un modelo derivado de Qwen4-35B-A3B que incorpora el adaptador de harness-hub para operar como backend de DeepSeek Harness (dsh); el adaptador ya esta fusionado en los pesos, por lo que no se necesita cargar un elemento separado. El repositorio ofrece ficheros de entre 28,0 y 60,0 GB en cuantizaciones Q2_K_XL hasta Q8_0, mas un proyector multimodal BF16 de 0,9 GB para entrada de imagen.

El modelo combina una arquitectura de mezcla de expertos (MoE) con soporte multimodal image-text-to-text y dispone de una tabla n-gram que, con `--lazy-mode on`, se mantiene en SSD y reduce el pico de memoria frente al tamano del fichero. Segun los metadatos del Hub, los pesos completos ascienden a 56.376.690.560 parametros, de los que la variante MoE activa solo una fraccion denominada A3B (aproximadamente 3.000 millones de activos). La relevancia actual estriba en poder ejecutar localmente, en equipos de consumo (desde un Mac de 32 GB), un modelo con modo de razonamiento por niveles (low, high, xhigh) y soporte de llamadas a herramientas en un contexto de 262.144 tokens.

La licencia es Apache 2.0 y la publicacion es reciente (diciembre de 2026). Los datos de precision y de rendimiento disponibles proceden del autor del adaptador sobre el modelo BF16 sin cuantizar, no de mediciones independientes del propio repositorio GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal (image-text-to-text) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B segun la nomenclatura del modelo |
| Parametros activos | ~3.000 millones (denominacion A3B) |
| Longitud de contexto | 262.144 tokens (perfil dsh del autor); ventana de prueba de 16K en las mediciones de memoria |
| Tipos de cuantizacion | LayerFit-Q2_K_XL, LayerFit-Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_0 |
| Idiomas soportados | No disponible en los metadatos (el test KL se midio en cinco idiomas, sin detallarlos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp; cuantizacion con imatrix) |

Archivos disponibles en el repositorio:

| Fichero | Tamano | KL frente a BF16 (8 dominios) | Matematicas, de 50 | Memoria en prueba | Encaje |
|---|---|---|---|---|---|
| LayerFit-Q2_K_XL | 28,0 GB | 0,154 | 48 | 17 GB | 32 GB Mac |
| LayerFit-Q3_K_XL | 30,9 GB | 0,094 | 47 | 20 GB | 32 GB Mac |
| Q4_K_M | 35,2 GB | 0,058 | 48 | 23 GB | 48 GB Mac |
| Q4_K_XL | 38,8 GB | 0,053 | 48 | 26 GB | 48 GB Mac (recomendado) |
| Q5_K_XL | 39,4 GB | 0,044 | 48 | 29 GB | 48 GB Mac |
| Q6_K_XL | 44,5 GB | 0,035 | 47 | 31 GB | 48 GB Mac |
| Q8_0 | 60,0 GB | 0,028 | 48 | 39 GB | 64 GB Mac |
| mmproj BF16 | 0,9 GB | – | – | – | Entrada de imagen con `--mmproj` |

## Arquitectura y entrenamiento
La arquitectura es de mezcla de expertos sobre un modelo Qwen4 con codificador de vision para entrada de imagen; el repositorio publica el modelo ya adaptado y cuantizado, pero no describe la composicion del dataset de entrenamiento original ni si se aplicaron RLHF o DPO. Lo que si documenta el autor es el proceso de cuantizacion: se han generado ficheros GGUF con `imatrix`, partiendo de los pesos fusionados en BF16 del modelo Qwen4-35B-A3B-dsh-adapted, y se ha medido la divergencia KL media respecto al original en un conjunto reservado de 8 dominios y 49 ventanas de 512 tokens. La tabla n-gram del modelo puede permanecer en SSD con `--lazy-mode on`, lo que permite ejecutar cuantizaciones mas grandes que la memoria disponible.

La innovacion tecnica mas destacable es el adaptador dsh de harness-hub, que afina el modelo para funcionar como backend de DeepSeek Harness en los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`). Segun las mediciones de harness-hub sobre el modelo sin cuantizar bajo dsh 0.2.2-rc.1, el adaptador reduce entre un 33 y un 41 % los tokens de salida por intento resuelto en `low` y `high` sobre Terminal-Bench 2.1 y SWE-bench Pro (sus 51 tareas mas dificiles), y alrededor de un 10 % en `xhigh`, acompanado de una reduccion del 11 al 24 % en llamadas a herramientas por intento resuelto. La precision baja en dos de las seis configuraciones (SWE-bench Pro en `low`, –7,3 puntos con intervalo del 95 % de –14,7 a –0,7; Terminal-Bench 2.1 en `xhigh`, –6,1 puntos, –11,3 a –0,8); en las otras cuatro los intervalos incluyen el cero. El adaptador no modifica la parte de vision, por lo que el proyector `mmproj` es el mismo que en el repositorio Qwen4 GGUF del autor.

## Capacidades
- Generacion de texto conversacional multi-turno con plantilla Jinja y soporte de etiquetas think.
- Modo de razonamiento configurable por peticion mediante `chat_template_kwargs` con `reasoning_effort` en `low`, `high` o `xhigh`, y con `enable_thinking`.
- Llamada a herramientas (tool calling) y manejo de resultados devueltos, verificado en llama-server por el autor para cada fichero publicado.
- Razonamiento agentico multi-paso orientado a DeepSeek Harness (dsh): reduccion de llamadas a herramientas y de tokens de salida por intento resuelto frente al modelo base.
- Entrada de imagen mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` (0,9 GB, ~1 GB de memoria adicional).
- Razonamiento matematico basico: 47-48 aciertos de 50 en GSM8K con el pensamiento desactivado en todas las cuantizaciones probadas.
- Contexto de hasta 262.144 tokens en el perfil dsh documentado.
- Capacidades multilingues: no disponibles en los metadatos (el test KL se realizo en cinco idiomas no especificados).
- No se documentan capacidades de audio ni de salida visual.

## Casos de uso
- Agentes de programacion autonomos sobre repositorios: el modelo se integra como backend local de DeepSeek Harness mediante un perfil `qwen4-dsh.yml` apuntando a `http://localhost:8000/v1`; el adaptador dsh reduce un 11-24 % las llamadas a herramientas y un 33-41 % los tokens de salida en niveles `low` y `high` sobre tareas de Terminal-Bench y SWE-bench Pro.
- Ejecucion local de un asistente de codigo en un Mac de 32 GB: la cuantizacion LayerFit-Q2_K_XL (28,0 GB) o Q3_K_XL (30,9 GB) se ejecuta con un pico de 17-20 GB a 16K de contexto gracias a `--lazy-mode on`, conservando 47-48 aciertos de 50 en GSM8K.
- Analisis de imagenes en local con texto adjunto: la combinacion del fichero cuantizado con `--mmproj mmproj-Qwen4-35B-A3B-BF16.gguf` permite describir capturas, extraer texto de pantallas o resolver preguntas sobre diagramas con un sobrecoste de ~1 GB de memoria.
- Servidor OpenAI-compatible para equipos pequenos: llama-server expone la API `/v1` con `--jinja`, lo que permite sustituir una API remota por un endpoint local de 262.144 tokens en herramientas que hablen el protocolo de completions.
- Clasificacion y resumen de documentos extensos: con una ventana de 262.144 tokens se pueden procesar ficheros largos en una sola pasada sin troceado, usando el nivel de razonamiento `low` para ahorrar tokens (hasta un 41 % menos que el modelo base segun harness-hub).
- Pruebas de evaluacion de agentes en CI: el servidor configurable por nivel de esfuerzo (`low`, `high`, `xhigh`) permite lanzar la misma bateria de tareas a distintos presupuestos de razonamiento y comparar coste y precision en hardware propio.
- Despliegue en servidores con 48 GB de VRAM o Apple Silicon: Q4_K_XL (38,8 GB, 26 GB de pico) es la cuantizacion recomendada por el autor por su equilibrio entre KL (0,053) y memoria.

## Benchmarks y rendimiento
El autor del adaptador publica mediciones sobre el modelo BF16 sin cuantizar bajo dsh 0.2.2-rc.1, no sobre los ficheros GGUF:

| Aspecto | Resultado del adaptador dsh frente al modelo base |
|---|---|
| Tokens de salida por intento resuelto, `low` y `high` | 33-41 % menos (Terminal-Bench 2.1 y SWE-bench Pro, 51 tareas) |
| Tokens de salida por intento resuelto, `xhigh` | ~10 % menos |
| Llamadas a herramientas por intento resuelto | 11-24 % menos |
| SWE-bench Pro en `low` | –7,3 puntos (IC 95 %: –14,7 a –0,7) |
| Terminal-Bench 2.1 en `xhigh` | –6,1 puntos (IC 95 %: –11,3 a –0,8) |
| Otras cuatro configuraciones | Diferencias con intervalos que incluyen el cero |

Metricas propias de las cuantizaciones (medidas por netprojects con llama.cpp b12974):

| Metrica | Rango observado |
|---|---|
| KL media frente a BF16 (8 dominios, 49 ventanas de 512 tokens) | 0,028 (Q8_0) a 0,154 (LayerFit-Q2_K_XL) |
| GSM8K, 50 preguntas, pensamiento desactivado | 47-48 aciertos en todas las cuantizaciones |
| Memoria pico a 16K de contexto | 17 GB (Q2_K_XL) a 39 GB (Q8_0) |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible para los ficheros GGUF.

## Requisitos de hardware
- VRAM o memoria unificada estimada (pagina oficial sobre el pico a 16K de contexto): 17 GB (LayerFit-Q2_K_XL), 20 GB (LayerFit-Q3_K_XL), 23 GB (Q4_K_M), 26 GB (Q4_K_XL), 29 GB (Q5_K_XL), 31 GB (Q6_K_XL) y 39 GB (Q8_0). El proyector de vision anade unos 1 GB.
- Apple Silicon: los ficheros indicados por el autor encajan en un Mac de 32 GB (Q2_K_XL y Q3_K_XL), 48 GB (Q4_K_M hasta Q6_K_XL, con Q4_K_XL como recomendado) y 64 GB (Q8_0), dejando margen para macOS y otras aplicaciones.
- GPU dedicadas: la pagina del autor no detalla modelos concretos de NVIDIA o AMD; para cuantizaciones Q4-Q5 en formato GGUF seria necesario al menos un acelerador con 24-32 GB de VRAM, dato no confirmado en la informacion disponible.
- Consumer GPU: no disponible de forma explicita; las cuantizaciones Q2/Q3 podrian encajar en graficas de 24 GB solo en caso de descargar capas a la CPU o de usar `--lazy-mode on`, extremo no verificado por el autor.
- Opciones de despliegue: llama.cpp (build b12974 con soporte Qwen4), `llama-server` con `--jinja`, `--lazy-mode on` y `-ngl 99`, y cliente DeepSeek Harness `@deepseek-ai/dsh@0.2.2-rc.1` sobre Node 24.9 o superior.
- Latencia y throughput: no disponibles; el autor solo reporta mediciones de memoria y de calidad de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-dsh-adapted-GGUF (este) | ~35B totales, ~3B activos | 262.144 tokens (perfil dsh) | 47-48/50 GSM8K; reduccion del 33-41 % de tokens con dsh en `low`/`high` | Apache 2.0 | GGUF en llama.cpp |
| harness-hub/Qwen4-35B-A3B-dsh-adapted | ~35B totales, ~3B activos | No disponible | Mediciones dsh publicadas por el autor del adaptador (ver arriba) | No disponible en la informacion | Pesos BF16 adaptados |
| netprojects/Qwen4-35B-A3B-GGUF | ~35B totales, ~3B activos | No disponible | Comparte el proyector de vision y el metodo de cuantizacion con `imatrix` | Apache 2.0 | GGUF en llama.cpp |
| Modelos de ~35B de otras familias MoE | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos concretos es con el modelo sin cuantizar del que este repositorio deriva: las cuantizaciones mantienen 47-48 aciertos de 50 en GSM8K con el pensamiento desactivado y arrojan KL medias de entre 0,028 y 0,154 frente a los pesos BF16, a cambio de reducciones de tamano de hasta 60,0 a 28,0 GB. No se dispone de comparativas con otros modelos de parametros similares en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; el autor no documenta sesgos de genero, idioma o dominio.
- Riesgo de alucinacion: no cuantificado en la informacion; el modelo emplea modo de razonamiento configurable y las cifras de precision de dsh muestran perdidas respecto al base en dos configuraciones (SWE-bench Pro en `low`, –7,3 puntos; Terminal-Bench 2.1 en `xhigh`, –6,1 puntos).
- Las mediciones de dsh corresponden al modelo BF16 sin cuantizar, no a los ficheros GGUF publicados; el propio autor advierte de que son cifras suyas y no mediciones del repositorio.
- En el nivel `xhigh` la reduccion de tokens es menor (~10 %) y puede comprometer precision en Terminal-Bench 2.1.
- Limitaciones de idioma: los metadatos no listan idiomas soportados; el test KL se realizo en cinco idiomas no especificados.
- Contexto: aunque el perfil dsh declara 262.144 tokens, las mediciones de memoria se realizaron a 16K; con ventanas mayores aumenta el pico de memoria de forma no documentada.
- Requiere un build de llama.cpp con soporte Qwen4 (el autor uso b12974); las versiones anteriores pueden no cargar el modelo.
- La cuantizacion LayerFit-Q2_K_XL presenta el KL mas alto (0,154), lo que puede degradar calidad en tareas sensibles.
- Para que las ventajas de tokens del adaptador dsh se apliquen, el cliente debe enviar `reasoning_effort` en cada peticion o como valor por defecto del servidor; el perfil dsh recomendado establece `supportsDeveloperRole: false`.
- Licencia Apache 2.0: permisiva para uso comercial, sin restricciones adicionales documentadas por el autor; conviene revisar los terminos de Qwen4-35B-A3B y del adaptador de harness-hub.
- El fichero `mmproj` no ha sido adaptado y es identico al del repositorio Qwen4 GGUF; la calidad de vision depende de los pesos originales de Qwen.

## Enlaces
- Repositorio GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-dsh-adapted-GGUF
- Modelo base adaptado: https://huggingface.co/harness-hub/Qwen4-35B-A3B-dsh-adapted
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GGUF sin adaptador dsh: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Cliente DeepSeek Harness (dsh): https://www.npmjs.com/package/@deepseek-ai/dsh
- Resultados del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-dsh-adapted#results
- Fichero recomendado (Q4_K_XL): https://huggingface.co/netprojects/Qwen4-35B-A3B-dsh-adapted-GGUF/blob/main/Qwen4-35B-A3B-dsh-adapted-Q4_K_XL.gguf
- Proyector de vision: https://huggingface.co/netprojects/Qwen4-35B-A3B-dsh-adapted-GGUF/blob/main/mmproj-Qwen4-35B-A3B-BF16.gguf
