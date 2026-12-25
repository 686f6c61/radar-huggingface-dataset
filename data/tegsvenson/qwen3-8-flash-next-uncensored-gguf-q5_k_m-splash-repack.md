# tegsvenson/Qwen3.8-Flash-Next-Uncensored-GGUF-Q5_K_M-Splash-Repack

## Resumen
Este repositorio es un repack de la cuantización Q5_K_M del modelo Qwen3.8-Flash-Next-Uncensored, una variante sin alineamiento de seguridad (abliterated) de la familia Qwen3.8 Flash-Next. Lo publica el usuario tegsvenson y su propósito no es entrenar un modelo nuevo, sino adaptar la cuantización original de orcarouter para que sea cargable en versiones antiguas del runtime Splash (1.4.0 a 1.7.6), que rechazaban los tensores de inyección de hiperconexión en formato Q5_K. El modelo base tiene aproximadamente 176.900 millones de parámetros totales según los metadatos del Hub, con arquitectura de mezcla de expertos (MoE) y una ventana de contexto de 262.144 tokens.

La relevancia de este repack es acotada pero concreta: resuelve un error de carga (`GGUF tensors this build cannot load`) convirtiendo 96 tensores pequeños a F32, e incluye una plantilla de chat personalizada (Sharp v22.5.0) que modifica el estilo de respuesta. El repositorio ocupa 135 GB y está orientado a Apple Silicon, con pruebas reales en un MacBook Pro M4 Max de 128 GB. No hay datos de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con hiperconexiones; pipeline image-text-to-text |
| Parametros totales | 176.943.899.520 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (cargado a contexto completo en las pruebas) |
| Tipos de cuantizacion | Q5_K_M (tensores de inyección de hiperconexión en F32); mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (3 shards) + mmproj GGUF |

## Arquitectura y entrenamiento
El modelo base pertenece a la familia Qwen3.8 Flash-Next y emplea una arquitectura de mezcla de expertos con mecanismos de hiperconexión (tensores `hc_attn_inject` y `hc_ffn_inject` en 48 capas, de forma `[10240, 4]`). El pipeline declarado es image-text-to-text, lo que indica soporte multimodal con un proyector visual (`mmproj`). El total de tensores es 1.224, con un tamaño de datos de tensor de 127.895,99 MiB en este repack.

No hay información sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se aplicó RLHF o DPO. Sí se indica que el modelo upstream está "abliterated", es decir, con el comportamiento de rechazo eliminado mediante una modificación de pesos, y que este repack hereda ese comportamiento sin cambios. La única modificación respecto al original es la conversión de 96 tensores pequeños de Q5_K a F32 (obtenidos con el decodificador propio de `llama-quantize`) y el reemplazo de la plantilla de chat por Sharp v22.5.0.

## Capacidades
- Generación de texto conversacional multi-turno, con plantilla de chat embebida (Sharp v22.5.0).
- Procesamiento de imagen y texto (image-text-to-text): en las pruebas del autor leyó el texto y el layout de una captura de pantalla, aunque sin evaluación sistemática de visión.
- Contexto largo de hasta 262.144 tokens, verificado con un prompt de 196.430 tokens.
- Decodificación especulativa mediante el draft `incoai/Qwen3.8-Flash-Next-DFlash2` en el runtime Splash.
- Comportamiento sin rechazo (uncensored/abliterated): no aplica negativas de seguridad por alineamiento.
- Modo conciso opcional: la plantilla Sharp añade por defecto una instrucción de concisión tras el system prompt, desactivable con `"chat_template_kwargs": {"terse": false}`.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Inferencia local en Apple Silicon: el repack está diseñado para Splash en macOS; con 128 GB de RAM se cargan los 87.602 MiB de expertos enrutados en memoria y la tabla PLE se transmite desde SSD (36.621 MiB en disco, 302 MiB de caché de filas), lo que permite ejecutar el modelo completo en un portátil M4 Max.
- Procesamiento de documentos largos: con 262.144 tokens de contexto y un prompt real de 196.430 tokens ya probado, es adecuado para resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas.
- Análisis de capturas de pantalla e interfaces: el pipeline image-text-to-text permite extraer texto y estructura de capturas de escritorio, útil para accesibilidad o documentación automática de UI.
- Generación de texto sin restricciones de rechazo: para investigación sobre comportamiento de modelos abliterated, estudios de seguridad o tareas donde las negativas por alineamiento resultan un obstáculo, siempre con revisión humana.
- Comparación de plantillas de chat: el repack permite alternar entre Sharp v22.5.0 y otras plantillas con `--chat-template-file`, útil para evaluar el impacto del prompt de sistema en la verbosidad de las respuestas.
- Reproducibilidad de cuantizaciones: el repositorio documenta SHA-256 por fichero, comparación tensor a tensor (1.128/1.128 tensores no-inject idénticos) y pasos de conversión con `gguf-new-metadata` y `llama-quantize`, sirviendo de referencia para validar pipelines de cuantización.
- Despliegue en entornos con versiones fijas de runtime: si la infraestructura usa Splash 1.4.0–1.7.6, este repack es la única forma de cargar el Q5_K_M original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas operativas en un MacBook Pro M4 Max (128 GB) con oMLX 0.8.x y Splash 1.9.0:

| Métrica | Valor |
|---|---|
| Velocidad (respuesta de 21.684 tokens) | 36,0 tok/s |
| Velocidad (respuesta de 7.025 tokens) | 37,3 tok/s |
| Velocidad (respuesta de 1.208 tokens) | 68,2 tok/s |
| Peticiones completadas | 1.821 |
| Prompt más largo | 196.430 tokens |
| Contexto cargado | 262.144 tokens |

## Requisitos de hardware
- VRAM/RAM estimada: los datos de tensor del repack suman 127.895,99 MiB (unos 125 GiB); se requiere una máquina con al menos 128 GB de memoria unificada. En las pruebas, 87.602 MiB de expertos enrutados residen en RAM y la tabla PLE (36.621 MiB) se transmite desde SSD.
- GPU recomendadas: Apple Silicon con 128 GB (M4 Max validado por el autor). No hay pruebas reportadas en GPU NVIDIA.
- Compatibilidad con GPU de consumo: posible solo en configuraciones de memoria unificada de 128 GB; no cabe en GPUs de 24 GB o 48 GB con esta cuantización Q5_K_M.
- Runtimes de despliegue: Splash 1.4.0 en adelante (este repack es necesario hasta 1.7.6); a partir de 1.7.7 el original de orcarouter también se acepta. También se menciona oMLX 0.8.x. No probado con llama.cpp ni otros runtimes.
- Decodificación especulativa: compatible con el draft `incoai/Qwen3.8-Flash-Next-DFlash2`.
- Latencia y throughput: 36,0–68,2 tok/s según longitud de respuesta en el hardware de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tegsvenson Qwen3.8-Flash-Next-Uncensored Q5_K_M Splash Repack (este) | 176.943.899.520 | 262.144 | qwen-community-1.0 | GGUF + mmproj | 96 tensores en F32, plantilla Sharp v22.5.0 |
| orcarouter/Qwen3.8-Flash-Next-Uncensored-GGUF (original) | 176.943.899.520 | 262.144 (según pruebas) | no disponible | GGUF | Todos los tensores en Q5_K_M; plantilla stock (8.952 bytes) |
| tegsvenson Qwen3.8-Flash-Next-Uncensored Q5_K_S Splash Repack | no disponible | no disponible | no disponible | GGUF | Hermano en cuantización Q5_K_S, menor tamaño |
| otros modelos de la familia Qwen3.8 Flash-Next | no disponible | no disponible | qwen-community-1.0 | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias
- Sin alineamiento de seguridad: el modelo está abliterated, por lo que no rechaza peticiones potencialmente dañinas; no es apto para productos de cara al público sin filtros externos.
- Licencia qwen-community-1.0: es necesario revisar sus términos antes de cualquier uso comercial; la licencia de los modelos base y del original no está detallada en la información disponible.
- Repack funcional, no un modelo nuevo: solo difiere del original en 96 tensores a F32 y la plantilla de chat; no aporta mejoras de calidad ni de rendimiento intrínsecas.
- Compatibilidad de runtime limitada: el autor no lo ha probado con llama.cpp ni otras herramientas fuera de la familia Splash/oMLX.
- Visión sin evaluación sistemática: solo se validó la lectura de texto y layout de una captura de pantalla.
- Idiomas no verificados: los metadatos no listan idiomas soportados.
- Huella de memoria muy alta: más de 125 GiB de datos de tensor en Q5_K_M, inviable fuera de máquinas con 128 GB de memoria unificada o pila equivalente.
- Riesgo de alucinación y sesgos: no hay documentación sobre mitigaciones ni evaluación de sesgos.
- Plantilla Sharp v22.5.0 por defecto: añade una instrucción de concisión que altera el estilo de respuesta; conviene desactivarla si se compara con el modelo original.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/tegsvenson/Qwen3.8-Flash-Next-Uncensored-GGUF-Q5_K_M-Splash-Repack
- Modelo base (GGUF original): https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-GGUF
- Repack hermano Q5_K_S: https://huggingface.co/tegsvenson/Qwen3.8-Flash-Next-Uncensored-GGUF-Q5_K_S-Splash-Repack
- Runtime Splash: https://github.com/incoai/splash
- Plantillas de chat Sharp: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
- Plantillas Qwen corregidas: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Revisión base de orcarouter: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-GGUF/tree/244da207b24da03d4401be9351a91b64994a3108
