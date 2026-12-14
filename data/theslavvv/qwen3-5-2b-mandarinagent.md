# TheSlavvv/Qwen3.5-2B-MandarinAgent

## Resumen

Qwen3.5-2B-MandarinAgent es un ajuste fino mediante LoRA del modelo Qwen3.5-2B en su variante "abliterated" (sin capas de rechazo) publicada por huihui-ai. Lo desarrolla el usuario independiente TheSlavvv y está orientado específicamente a tareas de código y uso agéntico: Java, Rust, Luau, esquemas JSON de tool calling, planificación multi-paso y automatización de Windows 10/11. A pesar del nombre, no tiene ninguna capacidad en chino mandarín: es un modelo centrado en inglés y no fue entrenado ni evaluado con datos en chino.

El modelo parte de una arquitectura transformer decoder-only multimodal de 2B parámetros. El ajuste consistió en un adaptador LoRA (r=16, alpha=32) entrenado sobre 2.750 ejemplos sintéticos y fusionado en el checkpoint abliterated. La innovación principal no está en la arquitectura sino en el sesgo del entrenamiento: prioriza el formato correcto de tool calling y JSON frente a la precisión general de código, un intercambio que el propio autor documenta con datos.

Es relevante ahora porque demuestra un patrón habitual en el ecosistema open source: adaptaciones pequeñas y especializadas de modelos base que mejoran una capacidad concreta (formato de herramientas) a costa de degradar otras (HumanEval, compilación de Java y Rust). Resulta útil para quien necesite un modelo ligero que emita JSON válido en pipelines agénticos, y un caso de estudio de los compromisos que implica el ajuste fino de bajo coste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 decoder-only transformer (base multimodal) |
| Parámetros totales | 2B (según model card; recuento no verificado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | la definida por el modelo base (no especificada) |
| Tipos de cuantización | GGUF Q4_K_M disponible (`model_2b-Q4_K_M.gguf`); safetensors en el repo |
| Idiomas soportados | inglés (en); sin soporte de chino pese al nombre |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5, con base multimodal (pipeline image-text-to-text), aunque el checkpoint GGUF publicado es solo texto y no incluye tensores de visión. Sobre el checkpoint abliterated de huihui-ai se entrenó un adaptador LoRA en todas las capas lineales (r=16, alpha=32, dropout 0,05, solo tokens del asistente, longitud máxima 768, batch efectivo 8, 1 época, learning rate 5e-5) en una única GPU de consumo, y se fusionó en los pesos. El autor indica que la cabeza MTP está excluida (`mtp_num_hidden_layers=0`), por lo que no hay decodificación especulativa MTP; la generación es autoregresiva estándar.

Los datos de entrenamiento son 2.750 ejemplos sintéticos generados por plantillas: 600 de Java, 600 de Rust, 450 de Luau, 800 agénticos (400 de ellos de Windows) y 300 generales. El dataset y el código de entrenamiento no se han publicado. Según el autor, los datos pasaron por filtros de esquema y privacidad y no contienen datos personales, credenciales ni rutas privadas. No se aplicó RLHF ni DPO; el estilo de respuesta hereda el del base abliterated, sin rechazos añadidos.

## Capacidades

- Generación de código en Java (streams, genéricos, concurrencia, records, comportamiento de JVM).
- Generación de código en Rust (ownership, lifetimes, manejo de errores, iteradores, punteros inteligentes).
- Generación de código en Luau (metatablas, anotaciones de tipo, APIs de Roblox, rendimiento).
- Tool calling y function calling con esquemas JSON: el punto fuerte del ajuste, con validación de esquema e invocación.
- Planificación multi-paso y recuperación ante errores de herramientas.
- Automatización de Windows 10/11: PowerShell, servicios, lectura de registro, firewall, winget y tareas programadas.
- Tareas generales de algoritmos, complejidad, arquitectura y revisión de código.
- Capacidad multimodal teórica en el checkpoint safetensors (base image-text-to-text); no disponible en el GGUF.
- Sin modo de razonamiento explícito ni etiquetas think documentadas; generación estándar.
- Multilingüe limitado: solo inglés.

## Casos de uso

- Formateo de tool calls en pipelines agénticos: el modelo fue entrenado para emitir JSON válido conforme a esquema (15/20 válidos en la prueba local del autor), por lo que encaja como capa de formateo de llamadas a herramientas en un agente mayor.
- Automatización de Windows en entornos controlados: genera scripts de PowerShell para gestión de servicios, registro, firewall o winget; útil para tareas de administración repetitivas, siempre con ejecución en modo dry-run primero.
- Asistente de código en Java y Rust para tareas rutinarias: aunque su tasa de compilación es baja, sirve para borradores y explicaciones de streams, lifetimes o iteradores que luego revisa un humano.
- Generación de código Luau para Roblox: cubre metatablas, anotaciones de tipo y APIs del motor, un nicho con pocos modelos especializados.
- Enrutamiento y descomposición de tareas: su capacidad de planificación multi-paso permite dividir una petición en subtareas con llamadas a herramientas encadenadas.
- Prototipado rápido en local: con 2B parámetros y GGUF Q4_K_M cabe en hardware modesto, lo que permite iterar en un portátil sin GPU dedicada.
- Revisión de código y explicación de algoritmos: para análisis de complejidad y arquitectura en un contexto de asistencia, con revisión humana obligatoria por su tasa de error factual.

## Benchmarks y rendimiento

El autor publica comparativas locales con el mismo runtime (llama.cpp) y cuantización Q4_K_M. No son resultados de leaderboard.

| Benchmark | Qwen3.5-2B | Huihui abliterated | MandarinAgent |
|---|---:|---:|---:|
| HumanEval pass@1 (40 tareas) | 25/40 | 25/40 | 19/40 |
| Tool-call válido / correcto (20) | 0/20 / 0/20 | 0/20 / 0/20 | 15/20 / 5/20 |
| Java compila (20) | 6/20 | 6/20 | 0/20 |
| Rust compila (20) | 4/20 | 2/20 | 1/20 |

Los datos muestran una regresión clara en HumanEval y en compilación de Java y Rust, compensada por una mejora sustancial en formato de tool calling (de 0/20 a 15/20 válidos). El propio autor recomienda usar el base Qwen o un adaptador específico de código para tareas de programación general.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 2B parámetros, en FP16 rondaría los 4-5 GB y en Q4_K_M aproximadamente 1,5-2 GB, aunque son estimaciones, no datos del autor.
- GPU recomendadas: cualquier GPU de consumo con 6-8 GB o más para FP16; el GGUF Q4_K_M puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060 y superiores; también en portátiles sin GPU dedicada vía llama.cpp.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), llama.cpp con el GGUF, y potencialmente vLLM u Ollama si aceptan la arquitectura Qwen3.5.
- Nota de compatibilidad: el autor indica `use_kernels=False` obligatorio en Windows.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MandarinAgent | 2B | base | Tool calling, agéntico, Windows | Apache 2.0 | HF (safetensors + GGUF) |
| Qwen3.5-2B (base) | 2B | base | General, multimodal | Apache 2.0 | HF |
| Huihui-Qwen3.5-2B-abliterated | 2B | base | General sin rechazos | Apache 2.0 | HF |

Frente al base y al intermedio, MandarinAgent sacrifica precisión de código por formato de herramientas; no hay datos de benchmarks frente a alternativas de otros fabricantes en la información disponible.

## Limitaciones y advertencias

- 2B parámetros: comete errores factuales en explicación de código y planificación multi-paso; el código generado debe revisarse siempre.
- Regresión medida en HumanEval (19/40 frente a 25/40 del base) y en compilación de Java (0/20) y Rust (1/20); no es adecuado como modelo principal de programación.
- El base abliterated puede producir salidas inseguras o incorrectas; ejecutar PowerShell en dry-run antes de aplicar cambios.
- No se ejecutó ningún benchmark estandarizado; las cifras son comprobaciones locales de sanidad con partición held-out en distribución.
- La cabeza MTP está excluida: no hay decodificación especulativa MTP.
- El GGUF es solo texto; no ofrece comprensión de imagen o vídeo.
- El nombre "MandarinAgent" no implica capacidad en chino; el modelo es solo inglés.
- Dataset y código de entrenamiento no publicados, lo que limita la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado modificado conviene revisar LICENSE y NOTICE del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheSlavvv/Qwen3.5-2B-MandarinAgent
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Intermedio abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated
- Autor del ajuste: https://huggingface.co/TheSlavvv
