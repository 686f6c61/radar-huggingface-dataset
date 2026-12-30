# porkr/CodeExplainer-8Lang

## Resumen
CodeExplainer-8Lang es un modelo Transformer encoder-decoder de arquitectura MoE (mixture-of-experts) dispersa, desarrollado por el usuario porkr, entrenado al 100 % desde inicializacion aleatoria y sin pesos preentrenados externos. Con 401,5 M de parametros totales y 128,98 M activos por peticion, esta especializado en explicar bloques de codigo en lenguaje natural (ingles) para ocho familias de lenguajes: JavaScript/TypeScript, Python, Rust, Go/C/C++/Java/Swift, SQL, Bash/Shell, HTML/XML/SVG y CSS/Config.

El modelo resuelve un problema concreto de herramienta de desarrollo: generar tarjetas de explicacion de codigo en el propio dispositivo (on-device) con baja latencia, algo que las alternativas generalistas de tamano similar no logran. Emite una etiqueta de dominio de 2-3 palabras mediante decodificacion restringida y una explicacion concisa en ingles anclada en identificadores del codigo fuente mediante una cabeza copy-pointer normalizada por espacios.

Su relevancia radica en la combinacion de tres factores: entrenamiento desde cero a coste cero de API en una estacion con una NVIDIA GB10, destilacion en runtime a slices ONNX densos de 14 expertos/6 decodificadores con cuantizacion FP16 e int8 por canal, y una latencia p50 caliente de 94,3 ms en CPU Apple Silicon con 2 hilos, dentro del presupuesto de 120 ms para mostrar la explicacion al pasar el raton en un IDE. El modelo tiene licencia Apache 2.0 y se distribuye en formatos PyTorch, ONNX y safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con Mixture-of-Experts dispersa (8 expertos de idioma), RoPE, SwiGLU y cabeza copy-pointer normalizada por espacios |
| Parametros totales | 401.477.761 |
| Parametros activos | 128.979.073 por peticion |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (troncos compartidos) e int8 por canal en las proyecciones wo de los expertos; exportacion ONNX |
| Idiomas soportados | Ingles para las explicaciones y codigo de 8 familias de lenguajes: JS/TS, Python, Rust, Go/C/C++/Java/Swift, SQL, Bash/Shell, HTML/XML/SVG y CSS/Config |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch, safetensors y ONNX (slices densos por lenguaje) |

## Arquitectura y entrenamiento
El modelo es un encoder-decoder Transformer con una capa MoE dispersa en la que cada uno de los ocho lenguajes soportados dispone de su propio experto de FFN. Incorpora RoPE (rotary position embeddings) para la codificacion posicional, activacion SwiGLU en las FFN y una cabeza copy-pointer con normalizacion de espacios (`SpaceNormalizedCopyPointerHead`) que copia identificadores del codigo fuente a la explicacion, evitando la fragmentacion de tokens BPE a mitad de palabra.

El entrenamiento se realizo al 100 % desde inicializacion aleatoria, con `origin="random"` y `external_weights_loaded=false`, es decir, sin pesos preentrenados de terceros. El autor indica que el coste de API en la nube fue de 0 dolares, ejecutandose en una estacion local con NVIDIA GB10. No se dispone en la informacion proporcionada de datos sobre el numero total de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. En despliegue, cada experto de idioma se extrae a un slice ONNX denso de 14 expertos y 6 decodificadores sin operaciones `Gather`, con troncos compartidos deduplicados por contenido en FP16 y expertos con `wo-int8` por canal, lo que reduce el paquete on-device de 2.296,6 MB a 645,7 MiB (209,0 MiB para un solo idioma activo).

## Capacidades
- Explicacion de codigo en ingles llano, anclada en identificadores reales del codigo fuente.
- Clasificacion del dominio del codigo con una etiqueta de 2-3 palabras (maximo 32 caracteres) mediante decodificacion restringida.
- Cobertura de ocho familias de lenguajes: JavaScript/TypeScript, Python, Rust, Go/C/C++/Java/Swift, SQL, Bash/Shell, HTML/XML/SVG y CSS/Config.
- Modo de inferencia on-device optimizado con slices ONNX densos y cuantizacion mixta FP16/int8.
- Copy-pointer para reducir alucinaciones y copiar nombres de funciones, variables y simbolos directamente del fuente.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Tarjetas de ayuda al pasar el raton en editores de codigo: con 94,3 ms p50 caliente en CPU, el modelo puede generar la explicacion y la etiqueta de dominio dentro del presupuesto de 120 ms de un tooltip de IDE, sin necesidad de GPU.
- Asistentes de revision de codigo en el propio portatil: al integrar los slices ONNX por lenguaje (209 MiB por idioma activo), se puede sumar una descripcion de proposito a cada bloque en herramientas de fuzzado o analisis estatico sin enviar codigo a la nube.
- Generacion de documentacion automatica de fragmentos de codigo heredado: el copy-pointer garantiza que la explicacion cite los identificadores reales del fuente, útil para anotar codigo SQL o Bash sin comentarios.
- Complemento de seguridad en entornos aislados: el modelo opera offline en CPU y con licencia Apache 2.0, por lo que encaja en entornos corporativos donde el codigo no puede salir a APIs externas.
- Hibrido con analisis AST para filtrar falsas explicaciones: combinado con el Confidence-Gated AST Hybrid del autor, las tarjetas erróneas caen de 36/100 a 5/100 manteniendo 107,0 ms de latencia, útil en productos que muestran explicaciones al usuario final.
- Clasificacion rapida de dominio de snippets en pipelines de formacion o analisis: la etiqueta de dominio de 2-3 palabras (precisión declarada del 76 % bruto y 71 % con AST híbrido) puede alimentar sistemas de etiquetado o filtrado de repositorios.
- Integracion en aplicaciones de escritorio de bajo consumo: el despliegue en ONNX sobre CPU Apple Silicon con 2 hilos permite ofrecer explicaciones de codigo en herramientas de escritorio sin GPU dedicada.

## Benchmarks y rendimiento
Evaluacion ciega sobre `code_eval_cal_100` (100 fragmentos de codigo en 8 lenguajes, sin solapamiento de ficheros), puntuada por Gemini Carbon con identidades ocultas y orden aleatorio. Las lineas base preentrenadas recibieron 2 ejemplos sinteticos de formato; CodeExplainer-8Lang se evaluo 0-shot.

| Modelo | Origen y parametros activos | Huella | p50 CPU Mac (2 hilos) | Etiqueta correcta | Explicacion especifica y precisa | Resumen superficial verdadero | Incorrecto o alucinado | Total factualmente correcto |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Gemini Flash | LLM en la nube | API | ~1.500 ms red | 100/100 | 99/100 | 0/100 | 1/100 | 99/100 |
| Qwen2.5-Coder-1.5B-Instruct | Preentrenado (5,5 T tokens), 1.544 M activos (12,0x) | 2.944 MiB | 2.254,1 ms | 71/100 | 41/100 | 35/100 | 24/100 | 76/100 |
| Qwen2.5-Coder-0.5B-Instruct | Preentrenado (5,5 T tokens), 494 M activos (3,8x) | 942 MiB | 766,8 ms | 60/100 | 15/100 | 51/100 | 34/100 | 66/100 |
| CodeExplainer-8Lang (mejor slice) | 100 % desde cero, 129 M activos | 209 MiB por idioma / 645,7 MiB total | 94,3 ms | 76/100 | 14/100 | 50/100 | 36/100 | 64/100 |
| CodeExplainer-8Lang + AST Hybrid | 100 % desde cero, 129 M activos | 209 MiB por idioma | 107,0 ms | 71/100 | no disponible | no disponible | 5/100 | 95/100 |

Datos adicionales declarados por el autor:
- La precisión de etiqueta de dominio por lenguaje alcanza el 90 % en Bash, HTML/CSS y Rust/Go y el 80 % en JS/TS.
- Entre los slices con mejor resultado, CodeExplainer-8Lang supera a Qwen2.5-Coder-1.5B-Instruct en etiquetas (76/100 frente a 71/100) y en explicaciones de HTML/CSS (50 % frente a 30 %) y Rust/Go (30 % frente a 20 %).
- El modelo es 6,1x, 8,1x y 23,9x más rápido por lo tanto en CPU de 2 hilos que SmolLM2-135M-Instruct, Qwen2.5-Coder-0.5B-Instruct y Qwen2.5-Coder-1.5B-Instruct, respectivamente.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible explícitamente; los slices ONNX usan 209,0 MiB (un idioma) o 645,7 MiB (los ocho idiomas) con cuantizacion FP16 en troncos e int8 en expertos, lo que cabe de sobra en memoria unificada de Apple Silicon o en cualquier GPU consumer.
- GPU recomendadas: el caso de despliegue declarado es CPU Apple Silicon con 2 hilos; el entrenamiento se ejecutó en una NVIDIA GB10. No se documentan GPU de inferencia concretas (A100, H100, RTX 4090).
- Cabe en GPU consumer: sí, por huella (209 MiB por idioma); no se han publicado pruebas concretas en RTX 4090 u otras.
- Opciones de despliegue: exportación ONNX (slices densos sin `Gather`); el repo incluye pesos PyTorch y safetensors; no se documenta integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: p50 caliente de 94,3 ms con 2 hilos en CPU Apple Silicon (107,0 ms con el fallback AST con puerta de confianza).

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | Licencia | Precisión de etiqueta | Explicacion especifica | Latencia p50 CPU (2 hilos) | Huella |
|---|---|---|---|---|---|---|---|
| CodeExplainer-8Lang | 129 M | no disponible | Apache 2.0 | 76/100 | 14/100 | 94,3 ms | 209 MiB por idioma / 645,7 MiB total |
| Qwen2.5-Coder-0.5B-Instruct | 494 M (3,8x) | no disponible | Apache 2.0 | 60/100 | 15/100 | 766,8 ms | 942 MiB |
| Qwen2.5-Coder-1.5B-Instruct | 1.544 M (12,0x) | no disponible | Apache 2.0 | 71/100 | 41/100 | 2.254,1 ms | 2.944 MiB |
| SmolLM2-135M-Instruct | 135 M | no disponible | Apache 2.0 | 20/100 | no disponible | 574,5 ms | no disponible |
| Gemini Flash (referencia en la nube) | no aplica (API) | no disponible | propietaria | 100/100 | 99/100 | ~1.500 ms (red) | no disponible |

## Limitaciones y advertencias
- Explicaciones genéricas en codigo desconocido: en el límite abierto de 129 M, cuando el codigo llama a helpers internos de un repositorio no presentes en corpus publicos, las explicaciones específicas caen a 14/100 frente a 41/100 de Qwen2.5-Coder-1.5B y 99/100 de Gemini Flash.
- Tasa de respuestas incorrectas: sin el fallback AST, 36 de 100 predicciones son incorrectas o alucinadas; el autor recomienda la puerta de confianza con AST para bajarla a 5/100.
- Cobertura lingüística de salida solo en inglés; no se han documentado capacidades multilingües mas alla del análisis de codigo.
- Especialización estrecha: no es un modelo conversacional ni de generacion general; no dispone de tool calling, agentes ni razonamiento multi-paso documentados.
- Tamano de contexto no disponible; no es adecuado para ficheros muy largos ni conversaciones multi-turno.
- Licencia Apache 2.0: uso comercial permitido con atribución; se recomienda revisar obligaciones de aviso de cambios y patentes.
- Al ser un modelo muy reciente (creado el 27 de diciembre de 2026) y con pocas descargas (82) y ningún like, carece de validación independiente; los resultados proceden del autor.
- La comparativa se realizo con un juez LLM (Gemini Carbon) y con dos ejemplos sinteticos para los modelos preentrenados; conviene tomarla como orientativa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/porkr/CodeExplainer-8Lang
- Articulo de investigacion: https://porkicoder.com/research/code-explainer-8lang-2026-12-26.html
- Aplicacion de escritorio: https://porkicoder.com
- Modelo hermano (TabNamer-75M): https://huggingface.co/porkr/TabNamer-75M
