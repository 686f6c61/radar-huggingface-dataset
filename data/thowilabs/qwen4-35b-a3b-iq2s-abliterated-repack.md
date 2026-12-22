# ThowiLabs/Qwen4-35B-A3B-IQ2S-Abliterated-repack

## Resumen

Qwen4-35B-A3B-IQ2S-Abliterated-repack es un empaquetado GGUF listo para ejecutar del modelo Qwen4-35B-A3B en su variante "abliterated" (sin rechazo de peticiones) y cuantizada a IQ2_S, publicado por ThowiLabs sobre el tronco de huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF y la receta de tabla PLE en RAM de PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF. El objetivo es ofrecer una experiencia de despliegue reproducible en una GPU T4 de 16 GB con 32 GiB de RAM, manteniendo visión y una ventana de contexto de 131.072 tokens.

El modelo base es un transformer multimodal de arquitectura Mixture-of-Experts (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, según la nomenclatura A3B. El repack separa el tronco cuantizado (14,02 GB en VRAM) de la tabla PLE (11,52 GB en RAM) para encajar en memoria reducida, e incluye runtime llama.cpp precompilado, scripts de arranque adaptativo y plantillas de LoopGuard contra bucles de tool-calling.

Es relevante porque demuestra que un MoE de 35B con visión y contexto de 128K puede servirse en hardware de consumo profesional (T4), a velocidades de 46-54 tok/s con MTP, algo que un modelo denso de 30B no alcanza en la misma GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal |
| Parametros totales | 35B (56.376.690.560 pesos en metadatos del Hub) |
| Parametros activos | ~3B (según sufijo A3B) |
| Longitud de contexto | 131.072 tokens (262K en la receta base Vector) |
| Tipos de cuantizacion | IQ2_S (UD-IQ2_S); mmproj en BF16 |
| Idiomas soportados | no disponible (la model card menciona pruebas en español) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 26,7 GB |
| Runtime incluido | llama.cpp b13267 CUDA 12.8 precompilado |
| Vision | Sí (mmproj BF16, 0,90 GB) |
| MTP | Activo por defecto |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE multimodal de 35B parámetros totales con unos 3B activos por token. La variante "abliterated" proviene de huihui-ai, que elimina los mecanismos de rechazo del modelo original mediante la técnica de abliteration (ablación de direcciones de refusal en los pesos). El repack de ThowiLabs no reentrena el modelo: empaqueta el tronco IQ2_S de huihui-ai junto con la tabla PLE (Parameter-Level Embedding) en RAM de la receta Vector de PabloJuGo, más un mmproj BF16 para visión.

La innovación técnica principal del repack es la separación de memoria: el tronco cuantizado IQ2_S (14,02 GB) se carga en VRAM y la tabla PLE (11,52 GB) se carga en RAM mediante el flag `--ple`, permitiendo ejecutar el modelo en una T4 de 16 GB con 32 GiB de RAM del sistema. El script `serve.sh` presupuesta VRAM y asigna contexto de forma adaptativa. Se incluye MTP (Multi-Token Prediction) activo por defecto y plantillas LoopGuard para mitigar bucles de tool-calling. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento y resolución de problemas de código en varios lenguajes (Python, Node.js, C++17, Go), con pruebas unitarias y corrección de errores propios.
- Capacidades multimodales de visión: procesamiento de imágenes y texto (pipeline image-text-to-text).
- Soporte de tool calling / function calling, con plantillas LoopGuard para evitar bucles.
- Uso como agente de código en tareas acotadas: crear, ejecutar pruebas y corregir.
- Capacidad multilingüe, con pruebas verificadas en español.
- Modo "abliterated": no aplica rechazos por contenido.
- Declaración proactiva de límites y riesgos sin que se le pidan.
- Interfaz compatible con API OpenAI en `http://localhost:8080/v1` y web en `/`.
- MTP (Multi-Token Prediction) para acelerar la generación.

## Casos de uso

- Agente de código en tareas acotadas: el modelo crea código, ejecuta pruebas y corrige errores de forma iterativa. Las mediciones del autor muestran 29/29 pruebas superadas en un intérprete aritmético sin eval y 8/8 en una API REST con persistencia, corrigiendo un bug propio.
- Generación de código en producción con revisión humana: soporta tool calling y puede integrarse en pipelines de CI/CD para tareas acotadas con supervisión, ya que el autor advierte que no es autónomo para producción sin revisión.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto de hasta 131.072 tokens, adecuado para hilos largos de soporte con historial extenso.
- Análisis de documentos e imágenes: la capacidad de visión (mmproj BF16) permite procesar capturas, diagramas o documentos escaneados junto con texto en una sola T4.
- Desarrollo de interfaces web: el autor verificó paneles y flujos de login/registro en Material Design 3 con auto-verificación por capturas.
- Refactorización de código: probado en clean code refactor con verificación de comportamiento equivalente.
- Prototipado en hardware limitado: despliegue en T4 de 16 GB con 32 GiB de RAM para equipos que no disponen de A100/H100, manteniendo visión y contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones propias de pruebas funcionales y velocidad:

| Prueba | Resultado |
|---|---|
| Generación en caliente (T4 16 GB, ctx 131.072, MTP) | 46-54 tok/s |
| Código, razonamiento, español, instrucción estricta (API) | 4/4 correctas |
| Python inventario + pytest | 4/4 a la primera |
| Node.js cola de prioridad + node:test | 5/5 |
| C++17 segundo mayor, -Wall -Wextra | 8/8 OK, sin warnings |
| Go servidor HTTP + httptest | 5/5, go vet limpio |
| Clean code refactor | Correcto, comportamiento verificado |
| Intérprete aritmético sin eval + pytest | 29/29 a la primera |
| API REST con persistencia + pytest | 8/8, corrigió un bug propio |
| Pool concurrente Go + go test -race | 4/4 sin data races |
| Panel Material Design 3 (HTML) | Funcional con correcciones |
| Login/registro Material Design 3 | Funcional, auto-verificado con capturas |

El autor cita mediciones de terceros sobre el tier Q2: AtomicChat midió su Q2 en 244-251/300 frente a 267/300 de su IQ3_S, lo que indica pérdida de fidelidad del cuantizado Q2.

## Requisitos de hardware

- VRAM estimada: 14,02 GB para el tronco IQ2_S más 0,90 GB para el mmproj BF16; total ~15 GB en VRAM.
- RAM del sistema: ~32 GiB necesarios para la tabla PLE (11,52 GB) más overhead del runtime.
- GPU recomendadas: T4 de 16 GB (probado por el autor); GPUs con 16 GB o más de VRAM.
- Cabe en consumer GPU con 16 GB o más (RTX 4080/4090, RTX 5080) siempre que el sistema tenga 32 GiB de RAM.
- Opciones de despliegue: llama.cpp b13267 CUDA 12.8 precompilado incluido en el repo, con `serve.sh` para arranque adaptativo; API compatible OpenAI en el puerto 8080; también compatible con endpoints estándar de llama.cpp.
- Latencia y throughput: 46-54 tok/s en generación en caliente con MTP en T4; el prefill con contexto casi lleno en T4 es lento y la primera respuesta en frío tarda por la carga del modelo y la tabla PLE.
- El cuantizado Q2 que menos pierde (UD-Q2_K_XL, 16,16 GB) no cabe en T4 con visión; este IQ2_S es el mejor Q2 que sí cabe.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-IQ2S-Abliterated-repack | 35B totales / ~3B activos | 131.072 | Apache 2.0 | GGUF en HF |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B / ~3B activos | no disponible | Apache 2.0 | GGUF en HF |
| PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF | 35B / ~3B activos | 262K | Apache 2.0 | GGUF en HF |
| UD-Q2_K_XL (tier Q2 alternativo) | 35B / ~3B activos | no disponible | Apache 2.0 | GGUF (16,16 GB) |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El cuantizado IQ2_S pierde fidelidad frente a IQ3_XXS: más errores sutiles en razonamiento muy largo, código enorme e instrucciones muy finas.
- El tier Q2 tiene perplexidad peor documentada: AtomicChat midió 244-251/300 frente a 267/300 de IQ3_S.
- El prefill con contexto casi lleno en T4 es lento; la primera respuesta en frío tarda por la carga del modelo y la tabla PLE.
- Requiere 32 GiB de RAM; en máquinas de 16 GB no es cómodo.
- No es autónomo sin supervisión para producción: tareas acotadas con revisión, sí.
- La variante "abliterated" elimina los mecanismos de rechazo, lo que implica riesgo de generar contenido inapropiado sin filtros; requiere salvaguardas externas en producción.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de sesgo ni de robustez.
- Idiomas soportados no documentados oficialmente; solo hay evidencia de pruebas en español.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por la variante abliterated recae en el desplegador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un empaquetado reciente sin validación comunitaria amplia.

## Enlaces

- Repositorio principal: https://huggingface.co/ThowiLabs/Qwen4-35B-A3B-IQ2S-Abliterated-repack
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base (receta Vector PLE): https://huggingface.co/PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF
- Verificación completa citada en la model card: `tests/verification-2026-12-22.md` (dentro del repositorio)
