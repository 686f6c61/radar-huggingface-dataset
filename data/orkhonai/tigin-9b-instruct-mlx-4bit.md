# OrkhonAI/Tigin-9B-Instruct-MLX-4bit

## Resumen

Tigin-9B-Instruct-MLX-4bit es la version cuantizada a 4 bits en formato MLX del modelo Tigin-9B-Instruct, un ajuste fino conversacional orientado al turco desarrollado por OrkhonAI sobre Bilge-9B-base, un modelo base creado por TUBITAK BILGEM. Esta publicacion concreta no entrena nada nuevo: convierte los pesos v1 del modelo Instruct (revision `7d9c3e5`) a MLX con 4,5 bits por peso, ocupando 5,1 GB, para ejecucion en Apple Silicon mediante la libreria mlx-lm.

El modelo resuelve el caso de uso de despliegue local de un LLM conversacional de ~9B parametros en equipos Mac, con enfasis en turco como idioma principal y soporte de ingles. Su relevancia radica en que permite ejecutar un modelo afinado para chat en memoria unificada de Apple sin necesidad de GPUs dedicadas, con un rendimiento medido de unos 100 tokens/s y 5,3 GB de memoria pico en un Mac Studio M2 Ultra.

La arquitectura subyacente es Qwen3 (segun las etiquetas del repositorio), con tokenizador identico byte a byte al de Bilge-9B-base. La licencia es bilge-community-1.0, una licencia comunitaria propia con terminos y avisos adicionales en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer, segun tags del repo) |
| Parametros totales | ~9B (indicado en el nombre; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (4,5 bits por peso); existe build GGUF en repo separado |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (license: other) |
| Formato de pesos | safetensors (MLX), 5,1 GB |

## Arquitectura y entrenamiento

El modelo base Bilge-9B-base fue desarrollado por TUBITAK BILGEM y la arquitectura declarada en las etiquetas del repositorio es Qwen3. Sobre esa base, OrkhonAI realizo un ajuste fino conversacional "Turkish-first" que dio lugar a Tigin-9B-Instruct. Segun la model card, el modelo fue entrenado durante una sola epoca, dato que el propio autor senala como causa de errores.

Esta publicacion concreta es unicamente una conversion de pesos a MLX en 4 bits (4,5 bits por peso) sin reentrenamiento. La conversion y las pruebas se hicieron con mlx-lm 0.32.2; versiones anteriores como 0.29.1 fallan al cargar el modelo por un error de `rope_theta`. El tokenizador (`tokenizer.json`) es byte-identico al de Bilge-9B-base, con hash sha256 `a4dec2a3a50d29eadfda1e2a9ccf2d346dc91064045b0658662e97b4cd106ef1`. La plantilla de chat es ChatML plano sin mensaje de sistema por defecto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles.
- Razonamiento basico y aritmetica sencilla (el ejemplo de la model card resuelve 2,5 x 40 = 100 correctamente).
- Traduccion entre ingles y turco (con fallos documentados en la model card del modelo principal).
- Comprension de instrucciones en formato chat (plantilla ChatML).
- Identidad definida: responde como Tigin, desarrollado por OrkhonAI con Bilge.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional local en turco: el modelo puede mantener conversaciones multi-turno en turco en un Mac con Apple Silicon, usando mlx-lm como runtime y la plantilla ChatML incluida, sin depender de servicios en la nube.
- Traduccion ingles-turco en flujos de trabajo ofimaticos: util para traducir frases y documentos cortos en local; la model card muestra un ejemplo correcto ("The train leaves at nine" a "Tren saat dokuzda kalkiyor"), aunque tambien documenta fallos de traduccion en el modelo completo.
- Prototipado de chatbots en investigacion: al ocupar 5,1 GB y correr a ~100 tokens/s en un M2 Ultra, permite iterar rapidamente sobre prompts y plantillas de chat sin coste de API.
- Educacion y demostraciones de IA en turco: el modelo responde preguntas factuales sencillas (capital de Turquia: Ankara) y explica refranes, lo que lo hace apto para demos locales en aulas o talleres.
- Calculo y resolucion de problemas aritmeticos basicos: puede resolver operaciones de una o dos pasos con explicacion intermedia, adecuado para asistentes de compras o calculos cotidianos.
- Evaluacion de cuantizacion en Apple Silicon: como build 4-bit de referencia, sirve para medir el impacto de la cuantizacion MLX frente a los pesos completos en tareas de chat en turco.
- Integracion en aplicaciones macOS nativas: mediante mlx-lm puede embeberse en herramientas de escritorio para generacion de texto offline con requisitos de memoria moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta mediciones de inferencia:

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad de generacion | ~100 tokens/s (98,7 a 98,9 tokens/s) | Mac Studio M2 Ultra, 128 GB, temperatura 0, hasta 400 tokens nuevos |
| Memoria pico | 5,3 GB | Mac Studio M2 Ultra, 128 GB |
| Finalizacion correcta | 10 de 10 respuestas terminaron en token de fin de turno | 10 chats, temperatura 0 |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 5,3 GB de memoria pico medidos en el build 4-bit MLX; el repositorio ocupa 5,1 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada; la medicion oficial se hizo en Mac Studio M2 Ultra con 128 GB. No hay datos para GPUs NVIDIA porque el formato MLX es especifico de Apple.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos ~8 GB de memoria unificada disponibles (estimacion basada en los 5,3 GB pico medidos; no verificado por el autor en configuraciones menores).
- Opciones de despliegue: mlx-lm (version 0.32.2 o superior; 0.29.1 falla por `rope_theta`), con comandos `mlx_lm.chat` y `mlx_lm.generate`. Para llama.cpp existe un build GGUF separado en OrkhonAI/Tigin-9B-Instruct-GGUF que requiere un llama.cpp de 2026-12-11 o posterior (commit `5303dd9`).
- Latencia y throughput: ~100 tokens/s en M2 Ultra con temperatura 0; no hay datos de latencia para otros equipos.
- Nota de configuracion: dejar la penalizacion de repeticion desactivada; con penalizacion 1.1 el modelo de precision completa solo terminaba 13 de 128 respuestas por si mismo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. La unica comparacion documentada es interna al propio proyecto:

| Modelo | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|
| Tigin-9B-Instruct-MLX-4bit | MLX 4-bit | 5,1 GB | bilge-community-1.0 | Build para Apple Silicon, ~100 tokens/s en M2 Ultra |
| Tigin-9B-Instruct (completo) | safetensors | no disponible | bilge-community-1.0 | Pesos de precision completa; referencia de calidad |
| Tigin-9B-Instruct-GGUF | GGUF | no disponible | bilge-community-1.0 | Requiere llama.cpp >= 2026-12-11 |

## Limitaciones y advertencias

- El autor solo ejecuto diez chats de prueba sobre este build 4-bit; los resultados, errores conocidos y fallos de traduccion documentados en la model card principal se midieron sobre los pesos de precision completa, y no se ha medido cuanto afecta la cuantizacion 4-bit a esos fallos.
- Modelo de 9B entrenado durante una sola epoca: el propio autor advierte que comete errores.
- En el ejemplo de la model card que pedia dos frases de explicacion de un refran, el modelo solo genero una frase.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: presente segun la advertencia del autor sobre errores del modelo; no se cuantifica.
- Limitaciones de idioma: solo turco e ingles; no hay datos de rendimiento en otros idiomas.
- Restricciones de licencia: bilge-community-1.0 es una licencia comunitaria con terminos propios en `LICENSE`, `NOTICE` y `TRADEMARK.md`, y licencias de datos de entrenamiento en `licenses/`; es necesario revisar esos terminos antes de uso comercial.
- TUBITAK BILGEM no creo, probo ni respalda Tigin; el modelo deriva de Bilge-9B-base pero no es un producto oficial de BILGEM.
- La plantilla de chat es ChatML plano sin mensaje de sistema por defecto; un mensaje de sistema pasado se usa tal cual.
- Requiere mlx-lm 0.32.2 o superior; versiones anteriores fallan al cargar.
- El build GGUF necesita un llama.cpp muy reciente (commit `5303dd9` o posterior).
- El recuento de parametros (~9B) proviene del nombre del modelo y no esta verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrkhonAI/Tigin-9B-Instruct-MLX-4bit
- Modelo base Instruct: https://huggingface.co/OrkhonAI/Tigin-9B-Instruct
- Build GGUF: https://huggingface.co/OrkhonAI/Tigin-9B-Instruct-GGUF
- Licencia Bilge: https://bilge.gov.tr/license
