# VisualInference/Matilda-Quokka-1-40B-MLX-3bit-Mixed

## Resumen

Matilda-Quokka-1-40B-MLX-3bit-Mixed es una conversion cuantizada en formato MLX del modelo de texto Maincode/Matilda-Quokka-1-40B, realizada por VisualInference para su ejecucion en Apple Silicon. El modelo original combina 72 bloques Gated DeltaNet con 24 bloques de atencion completa, una arquitectura hibrida que mezcla mecanismos recurrentes de estado lineal con atencion clasica para reducir el coste de memoria del contexto largo.

La version publicada aplica cuantizacion afina de 3 bits en grupos de 64 con embeddings, cabeza de salida, atencion completa y proyecciones QKV de DeltaNet en 4 bits, lo que reduce el peso de los tensores a 17,11 GiB (3,76 bits por parametro incluyendo metadatos). El modelo base declara una ventana de contexto de hasta 262.144 tokens, aunque el propio autor advierte que ese limite no debe interpretarse como una recomendacion de memoria.

Su relevancia practica radica en que permite ejecutar un modelo de 40B con soporte de tool calling y modo de razonamiento configurable en equipos Apple Silicon con 36 GiB de memoria unificada o superiores, algo inviable con pesos en BF16. La licencia es Apache 2.0 y la libreria de referencia es mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 72 bloques Gated DeltaNet + 24 bloques de atencion completa (transformer con estado recurrente lineal) |
| Parametros totales | 40B segun el nombre del modelo base (recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens en el modelo original; el autor recomienda 8K-16K en portatiles compartidos |
| Tipos de cuantizacion | 3 bits mixto (grupos afines de 64; 4 bits en embeddings, cabeza de salida, atencion completa y QKV de DeltaNet); existen builds de 4, 5, 6 y 8 bits y una variante Agent Mixed |
| Idiomas soportados | no disponible (se verifico traduccion de un saludo a espanol y chino en pruebas de humo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (requiere loader `quokka.py` con `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida poco comun: 72 bloques Gated DeltaNet, un mecanismo de estado recurrente lineal con compuertas, intercalados con 24 bloques de atencion completa. Esta combinacion busca mantener la eficiencia de los modelos recurrentes en secuencias largas sin renunciar a la capacidad de recuperacion exacta de la atencion completa. El loader MLX aplica un Relay en FP32 despues de la capa 43 (indexacion base cero), un detalle de implementacion del modelo original que la conversion debe respetar.

La cuantizacion usa grupos afines de 64 en MLX. El Relay, las proyecciones pequenas a/b de DeltaNet, las convoluciones y los parametros de normalizacion permanecen sin cuantizar. El convertidor transpone los filtros de convolucion depthwise y pliega los desplazamientos unitarios en las escalas de RMSNorm en FP32. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con plantilla de chat y modo de razonamiento configurable (`reasoning_effort` con valores como low o xhigh; el valor por defecto del template original es xhigh).
- Razonamiento de varios pasos con presupuesto de pensamiento ajustable mediante `enable_thinking` y `reasoning_effort`.
- Tool calling y function calling con argumentos en diccionario y retorno de resultados mediante el rol `tool`; el autor verifico tres llamadas de herramienta parseadas correctamente.
- Capacidades agenticas: en una simulacion de seis turnos el modelo emitio 14 llamadas a herramientas, siguio un archivo renombrado, reintento un objetivo de test fallido y recordo un identificador de release original.
- Capacidades multilingues basicas demostradas en pruebas de humo (traduccion de un saludo a espanol y chino).
- Codigo y matematicas: resolvio un problema aritmetico corto, fusiono intervalos solapados y completo tareas de seleccion de tests.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Agentes de codigo en local sobre Apple Silicon: el modelo puede ejecutar bucles multi-turno con tool calling (leer archivos, ejecutar tests, reintentar) en un portatil con 36 GiB de memoria unificada, como demuestra la simulacion de seis turnos del autor.
- Asistente de desarrollo integrado en el IDE: con 8K-16K de contexto recomendado y modo de pensamiento desactivado para respuestas rapidas, sirve para autocompletado de funciones, fusion de intervalos, seleccion de tests y tareas de refactorizacion acotadas.
- Analisis de repositorios con contexto largo: la ventana de hasta 262.144 tokens del modelo original permite cargar archivos extensos o sesiones de 16.000 tokens o mas, aunque en la practica el limite lo marca la memoria (la cache BF16 consume 96 KiB por token).
- Traduccion y asistencia multilingue ligera: traduccion de mensajes y generacion de respuestas en espanol y chino verificada en pruebas basicas, adecuada para prototipos de atencion al cliente.
- Automatizacion de tareas de mantenimiento de software: el modelo demostro seguir rutas de archivos renombrados y reintentar objetivos fallidos, util en scripts de CI que interpretan resultados de tests.
- Investigacion y evaluacion de arquitecturas hibridas: al ser una conversion independiente con loader propio, sirve para estudiar el comportamiento de DeltaNet frente a atencion completa en tareas de codigo y JSON.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en MLX sin llamadas a la nube, es apto para procesar codigo propietario en estaciones de trabajo Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad de la cuantizacion frente a BF16:

| Build MLX | Pesos (GiB) | Bits por peso | Short KL (nats) | Tool KL (nats) | Acuerdo top-1 en tool |
|---|---:|---:|---:|---:|---:|
| 3-bit Mixed (este) | 17,11 | 3,76 | 0,054597 | 0,007247 | 99,5% |
| Agent Mixed | 19,00 | 4,17 | 0,026180 | 0,001857 | 100,0% |
| 4-bit | 20,62 | 4,53 | 0,015411 | 0,001755 | 100,0% |
| 5-bit | 25,17 | 5,53 | 0,003243 | 0,000770 | 99,7% |
| 6-bit | 29,71 | 6,53 | 0,000912 | 0,000108 | 100,0% |
| 8-bit | 38,80 | 8,52 | 0,000300 | 0,000017 | 100,0% |

KL es la divergencia media de vocabulario completo frente a BF16 en nats por posicion muestreada; el acuerdo top-1 mide la coincidencia del token mas probable y no es una tasa de exito en tareas. El diagnostico corto usa 136 posiciones de respuestas de codigo, matematicas, Git y JSON; el de herramientas muestrea 384 posiciones de asistente en una sesion de repositorio de 16.522 tokens. Ambas metricas son teacher-forced.

Rendimiento medido por el autor en un M5 Max de 36 GiB con Agent Mixed (no con el build de 3 bits):

| Cache KV | Contexto final | Pico de asignacion MLX | Tokens/s en decodificacion |
|---|---:|---:|---:|
| BF16 | 19.343 | 22,11 GiB | 15,8 |
| 8-bit | 19.343 | 21,31 GiB | 13,7 |

Las tasas excluyen el procesamiento del prompt y el pico de asignacion excluye otras aplicaciones y el sistema operativo.

## Requisitos de hardware

- VRAM o memoria unificada estimada: los tensores de este build ocupan 17,11 GiB; hay que sumar sistema operativo, aplicaciones, cache y buffers temporales. La cache de atencion en BF16 anade 96 KiB por token (1,5 GiB a 16.384 tokens y 3 GiB a 32.768); el estado recurrente de DeltaNet anade unos 216 MiB mas buffers de convolucion.
- GPU recomendadas: Apple Silicon con memoria unificada de 36 GiB o superior (el autor probo en un M5 Max de 36 GiB con el build Agent Mixed, con uso de swap); el autor verifico las pruebas de humo en NVIDIA H200, pero el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con 32-36 GiB o mas de memoria unificada; no es ejecutable en GPUs NVIDIA consumer sin reconvertir a otro formato.
- Opciones de despliegue: MLX-LM 0.32.2 con mlx 0.32.5 y transformers 5.27.1, usando `mlx_lm.generate` o la API de Python con `trust_remote_code=True`; otros frontends pueden requerir soporte nativo de Quokka.
- Latencia y throughput: 15,8 tokens/s en decodificacion con cache BF16 y 13,7 tokens/s con cache de 8 bits en un M5 Max de 36 GiB (build Agent Mixed, contexto de 19.343 tokens, pensamiento desactivado, excluyendo procesamiento de prompt).

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de sus alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales y de empaquetado.

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia |
|---|---|---|---|---|
| Matilda-Quokka-1-40B-MLX-3bit-Mixed | 40B (no verificado) | Hasta 262.144 tokens (recomendado 8K-16K en portatil) | MLX, Apple Silicon, 17,11 GiB | Apache 2.0 |
| Matilda-Quokka-1-40B-MLX-Agent-Mixed | 40B (no verificado) | Igual | MLX, 19,00 GiB, mejor fidelidad en tool calling | Apache 2.0 |
| Maincode/Matilda-Quokka-1-40B (original) | 40B | 262.144 tokens | Transformers (BF16), requiere GPU de gran memoria | Apache 2.0 |
| Matilda-Quokka-1-40B-MLX-4bit | 40B (no verificado) | Igual | MLX, 20,62 GiB | Apache 2.0 |

## Limitaciones y advertencias

- Las pruebas publicadas por el autor son smoke checks: no establecen paridad con benchmarks ni fiabilidad sostenida en agentes.
- El modelo requiere cargar codigo personalizado (`quokka.py` con `trust_remote_code`) para aplicar el Relay en FP32 tras la capa 43; conviene revisar el loader antes de habilitarlo en produccion.
- La cuantizacion de 3 bits introduce divergencia frente a BF16 (KL de 0,054597 en el diagnostico corto y 0,007247 en el de herramientas); para tareas agenticas criticas el propio autor ofrece builds de mayor precision como Agent Mixed o 4-bit.
- El limite de 262.144 tokens es del modelo original y no una recomendacion de memoria: la cache de atencion crece 96 KiB por token en BF16.
- En un portatil compartido el autor recomienda empezar con 8K-16K de contexto total y vigilar la presion de memoria; en sus pruebas con 36 GiB macOS ya usaba swap y la actividad de swap aumento.
- El formato MLX esta orientado a Apple Silicon; otros frontends pueden no soportar la arquitectura Quokka sin implementacion nativa.
- No hay informacion sobre sesgos, idiomas soportados oficialmente, datos de entrenamiento ni evaluaciones de alucinacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo personalizado deben revisarse por separado.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-3bit-Mixed
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Revision concreta del modelo base citada en la model card: https://huggingface.co/Maincode/Matilda-Quokka-1-40B/tree/86b1d4e3462822e60f077c1454d501cd24adfb15
- Loader MLX (`quokka.py`): https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-3bit-Mixed/blob/main/quokka.py
- Build Agent Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-Agent-Mixed
- Build 4-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-4bit
- Build 5-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-5bit
- Build 6-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-6bit
- Build 8-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-8bit
