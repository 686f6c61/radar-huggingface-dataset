# san-digital/Qwen3.8-Flash-Next-DFlash2

## Resumen

Qwen3.8-Flash-Next-DFlash2 es un *drafter* (modelo auxiliar de decodificación especulativa) publicado por san-digital sobre el modelo base Qwen/Qwen3.8-Flash-Next, del que deriva además de incoai/Qwen3.8-Flash-Next-DFlash2 mediante un ajuste fino en dos etapas. Su función no es responder por sí mismo, sino proponer varios tokens a la vez que el modelo principal de 177.000 millones de parámetros verifica en bloque en la GPU, de modo que la generación especulativa acelere la inferencia sin alterar la distribución de salida.

El repositorio ocupa 3,6 GB y declara 603.065.600 parámetros en los metadatos del Hub; la model card indica que el fichero del drafter pesa 1,21 GB y que se ejecuta junto al modelo completo, consumiendo en conjunto unos 119,4 GB de memoria unificada en Apple Silicon. La propuesta técnica es específica del ecosistema tokspur (v1.2.0) sobre Metal: amplía el vocabulario de borrador activo de 32.768 a 98.304 tokens con el preset de velocidad y añade decodificación con vocabulario reducido para chino, japonés y coreano (`cjk64k`).

Es relevante ahora porque documenta cifras concretas de aceleración en hardware de consumo de gama alta (M5 Max de 128 GB): 77,3 tokens/s sostenidos con el vocabulario ampliado frente a 69,6 con el original, y 232,4 tokens/s en cuatro peticiones HTTP completas con decodificación greedy y muestreada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de decodificación especulativa (drafter multi-token) sobre Qwen3.8-Flash-Next; detalles internos no disponibles |
| Parámetros totales | 603.065.600 (metadatos del Hub); fichero de pesos de 1,21 GB según la model card |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens con el presupuesto estándar de 96 GiB; ventana experimental de un millón de tokens en modo experimental con DFlash2 |
| Tipos de cuantización | No disponible para el drafter; el modelo base se distribuye también en GGUF Q4_K (variante Tokspur) |
| Idiomas soportados | Etiqueta `japanese` y `multilingual`; no se detalla la lista de idiomas. Vocabulario de borrador `cjk64k` para chino, japonés y coreano |
| Licencia | `other` (qwen-community-license-1.0-and-apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un *drafter* de DFlash2, un esquema de decodificación especulativa en el que el modelo auxiliar propone varios tokens simultáneamente y el modelo objetivo Flash-Next los verifica de una sola vez. La model card no desvela la arquitectura interna del drafter (número de capas, dimensiones, mecanismo de atención), por lo que esos datos figuran como no disponibles. La integración se realiza a través del runtime tokspur sobre Metal en Apple Silicon, con soporte de caché de prefijo compartida, *live forks* de KV y presets de velocidad que controlan el tamaño del vocabulario activo del borrador.

El ajuste fino se realizó en dos etapas partiendo del drafter de incoai. La primera etapa empleó 2.013 conversaciones según el texto disponible; el resto de la descripción del corpus de entrenamiento aparece truncado en la model card, de modo que la composición completa, el número total de tokens y el uso de técnicas como RLHF o DPO no están disponibles. No se menciona entrenamiento con refuerzo ni preferencias en la información proporcionada.

## Capacidades

- Decodificación especulativa multi-token: propone varios tokens por paso para que Flash-Next los verifique en bloque, acelerando la generación del modelo de 177B.
- Reutilización de prefijos: con temperatura cero, tokspur puede reutilizar tramos largos de código idéntico entre 1 slot, 4 slots estándar y `--live-forks`.
- Ramificación de respuestas (*live forks*): permite iniciar hasta tres respuestas adicionales desde el mismo punto de una conversación, usando el prompt original o la respuesta en curso.
- Vocabulario de borrador ampliado: el preset de velocidad pasa de 32.768 a 98.304 tokens; para chino, japonés y coreano existe la opción `--dflash2-vocab-gather cjk64k`.
- Multilingüe con foco en japonés y CJK.
- Modo con etiquetas think desactivable (requisito de `--live-forks`, que además exige temperatura cero, sin herramientas ni cadenas de parada personalizadas).
- Repetibilidad: 50 de 50 respuestas idénticas byte a byte con temperatura cero tras reiniciar el servidor.
- No se documentan capacidades de visión, audio, ejecución de herramientas propia ni generación de código autónoma del drafter: el razonamiento y la verificación los realiza el modelo principal.

## Casos de uso

- Servidor de asistencia sobre documentos largos: con Flash-Next como modelo principal y DFlash2 como drafter, el 96 GiB de presupuesto de worker soportan 262.144 tokens de contexto. En el archivo sintético de más de un millón de tokens se respondieron las preguntas iniciales en unos 11 minutos y la mediana de las 206 preguntas cortas de seguimiento fue de 435 ms frente a 931 ms en la versión anterior.
- Agentes de código multi-ventana: `--agents 4` u `--agents 8` comparte un prefijo común entre agentes y, en la prueba con 24 ramas de 2K y 9K tokens, todas devolvieron texto antes de terminar la respuesta original (59,8 tokens/s en grupos de 2K, 40,3 en grupos de 9K y 54,4 en cuatro chats independientes de 2K).
- Preguntas laterales durante una explicación de código: la aplicación lanza hasta tres respuestas adicionales desde el mismo punto con *live KV forks*, útil para pedir qué pruebas detectarían un cambio de comportamiento mientras el modelo principal sigue explicando una función.
- Revisión de documentación con preguntas de seguimiento encadenadas: la caché de prefijos mantiene arranques de 200 a 267 ms al cambiar la pregunta sobre documentos de 2K, 9K y 26K (291, 273 y 226 ms con 4 slots estándar), con repeticiones exactas que arrancan en 32 ms a corta distancia y 37 ms a 26K.
- Benchmarking reproducible de prompts en producción: la repetibilidad byte a byte a temperatura cero permite comparar versiones de prompt o de pipeline y auditar regresiones sin ruido de muestreo.
- Inferencia local en estación de trabajo Apple Silicon: un M5 Max de 128 GB con macOS 27 ejecuta Flash-Next más DFlash2 con unos 119,4 GB de memoria unificada, lo que evita depender de clústeres GPU para cargas de contexto amplio o agentes concurrentes.
- Generación de código en lote con verificación de compilación: en la prueba con cuatro peticiones Rust completas, todas las respuestas compilaron y superaron pruebas de ejecución a 232,4 tokens/s.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido de MMLU, HumanEval o GSM8K. Las cifras publicadas son mediciones de inferencia del runtime tokspur en un M5 Max de 128 GB con macOS 27:

| Medida | Valor |
|---|---|
| Velocidad sostenida con preset de velocidad (98.304 tokens de borrador), prompts de cortos a 26K | 77,3 tokens/s (frente a 69,6 con 32.768) |
| Cuatro peticiones HTTP completas, Rust, greedy y muestreado, vocabulario 32K (tokspur v0.11.0) | 232,4 tokens/s (233,4 con vocabulario 8K); las 4 compilaron y pasaron pruebas |
| Arranque al cambiar la pregunta (2K / 9K / 26K) con `--live-forks` | 267 ms / 246 ms / 200 ms |
| Arranque al cambiar la pregunta (2K / 9K / 26K) con 4 slots estándar | 291 ms / 273 ms / 226 ms |
| Repetición exacta: prompt corto / 26K | 32 ms / 37 ms |
| Ramas en fork compartido (v1.2.0, 24 de 24 completadas) | 59,8 tokens/s en 2K, 40,3 en 9K, 54,4 en 4 chats independientes de 2K |
| Archivo sintético de más de 1M de tokens, v0.12.0 | 55 min 10 s totales, mediana de respuesta cacheada 931 ms, 122/208 respuestas exactas |
| Archivo sintético de más de 1M de tokens, candidato a v0.13.0 (17/12/2026) | 24 min 24 s totales, mediana 435 ms, 136/208 exactas, 16 correcciones y 2 respuestas que la versión previa acertaba |

## Requisitos de hardware

- Memoria: al menos 128 GB de memoria unificada en Apple Silicon; unos 119,4 GB para Flash-Next y DFlash2 juntos. El presupuesto estándar de worker de 96 GiB soporta 262.144 tokens con DFlash2.
- GPU: las mediciones se realizaron en un Apple M5 Max de 128 GB. No hay resultados para GPU dedicadas (A100, H100, RTX 4090) en la información disponible; el stack está orientado a Metal, por lo que la ejecución en CUDA no está documentada.
- Consumidor: el requisito de 128 GB de memoria unificada restringe la ejecución a Mac de gama alta con esa configuración; no cabe en tarjetas de consumo convencionales ni en Mac de 16 a 64 GB.
- Sistema operativo: macOS 26 o posterior; Metal 3.2 en M1 a M4 y Metal 4 en M5, que exige macOS 27 o posterior. La ventana experimental de un millón de tokens requiere un M5 de 128 GB o más con macOS 27.
- Despliegue: tokspur v1.2.0 (`tokspur update` para actualizar desde versiones previas), modo servidor con `--speed-preset --drafter dflash2 --shared-prefix-cache`. También existe una variante GGUF Q4_K-Tokspur-GGUF del modelo base.
- Throughput: entre 77,3 tokens/s sostenidos y 232,4 tokens/s en cuatro peticiones Rust completas según la carga, la longitud de prompt y el vocabulario de borrador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| san-digital/Qwen3.8-Flash-Next-DFlash2 | 603.065.600 (drafter) | Hasta 262.144 con DFlash2; 1M experimental | 77,3 tokens/s sostenidos; 232,4 tokens/s en 4 peticiones Rust; 435 ms mediana en archivo de 1M | qwen-community-license-1.0-and-apache-2.0 | Hugging Face; requiere tokspur v1.2.0 |
| incoai/Qwen3.8-Flash-Next-DFlash2 | No disponible | No disponible | No disponible | No disponible | Hugging Face; base del ajuste fino |
| Qwen/Qwen3.8-Flash-Next | 177.000 millones (modelo objetivo) | No disponible; el contexto depende del runtime | No disponible de forma aislada | Qwen | Hugging Face |
| GGUF Q4_K-Tokspur de Flash-Next | No disponible | Dependiente del runtime | No disponible | Qwen | Hugging Face (repo de san-digital) |

No se dispone de datos de otros drafter de decodificación especulativa para esta comparativa en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un drafter y no un generador autónomo: sin el modelo objetivo Flash-Next de 177B no produce respuestas de calidad; el repositorio solo aloja 1,21 GB de pesos auxiliares.
- Requisito de hardware muy elevado: unos 119,4 GB de memoria unificada y 128 GB de RAM en Apple Silicon, con macOS 26 o 27 según el chip.
- Ligado a un runtime concreto: las capacidades de caché compartida, *live forks* y presets de vocabulario dependen de tokspur v1.2.0; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Las ramas *live forks* solo funcionan con Chat Completions en texto, temperatura cero, pensamiento desactivado y sin herramientas ni cadenas de parada personalizadas; para agentes de código o revisión documental hay que reiniciar el servidor estándar.
- El modo `--speed-preset` deja las comprobaciones de argumentos de herramientas a cargo del agente, lo que traslada responsabilidad de validación al sistema anfitrión.
- Riesgo de alucinación: no se documenta en la model card; en el archivo sintético de más de un millón de tokens el modelo acertó 136 de 208 respuestas exactas, lo que indica errores de recuperación y razonamiento sobre contextos muy densos.
- Licencia mixta `qwen-community-license-1.0-and-apache-2.0`: hay que revisar el fichero LICENSE antes de uso comercial, especialmente las condiciones heredadas de la licencia de la comunidad Qwen.
- Idiomas: la etiqueta indica japonés y multilingüe, pero no se detalla la cobertura ni la calidad por idioma; para CJK se recomienda activar `--dflash2-vocab-gather cjk64k`.
- Sin datos públicos de sesgos, evaluación de seguridad, benchmarks estándar ni resultados en GPU dedicadas; la validación previa a producción corre a cargo del usuario.
- La composición del corpus de entrenamiento está truncada en la model card, por lo que no se puede evaluar la contaminación ni la distribución de datos.

## Enlaces

- Hugging Face: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2
- Licencia: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del modelo base en incoai: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Variante GGUF Q4_K-Tokspur: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF
- Guía de instalación de tokspur: https://tokspur.com/get-started/#prepare
- Primera petición: https://tokspur.com/get-started/#first-request
- Configuración (caché, modo velocidad, agentes): https://tokspur.com/docs/configuration/
- API y live KV forks: https://tokspur.com/docs/api/#live-forks
- Ejemplo de live forks en Python: https://tokspur.com/guides/live-forks/#example
- Guía de contexto largo: https://tokspur.com/guides/flash-next/#long-context
- Resultados de live forks: https://tokspur.com/results/#live-forks
- Resultados de archivo de un millón de tokens: https://tokspur.com/results/#flash-archive
- Resultados de repetibilidad: https://tokspur.com/results/#repeatability
- Resultados Rust: https://tokspur.com/results/#flash-next-rust
- Release v0.12.0: https://github.com/san-digital/tokspur/releases/tag/v0.12.0
- Pull request 42 (candidato v0.13.0): https://github.com/san-digital/tokspur/pull/42
