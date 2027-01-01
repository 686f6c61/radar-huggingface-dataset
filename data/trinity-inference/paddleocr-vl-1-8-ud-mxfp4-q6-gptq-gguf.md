# Trinity-Inference/PaddleOCR-VL-1.8-UD-MXFP4-Q6-GPTQ-GGUF

## Resumen

PaddleOCR-VL-1.8-UD-MXFP4-Q6-GPTQ es una cuantización mixta en formato GGUF del modelo vision-language PaddleOCR-VL-1.8 de PaddlePaddle, publicada por Trinity-Inference. El checkpoint ocupa 826,0 MiB (374,3 MiB de decodificador de lenguaje más 451,6 MiB de codificador visual) y está pensado para reconocimiento óptico de caracteres local en llama.cpp: documentos, tablas, fórmulas LaTeX y capturas de pantalla. El modelo base tiene 466.654.208 parámetros según los metadatos del Hub.

La aportación técnica frente a una cuantización MXFP4 convencional radica en dos pasos de compresión: una compensación GPTQ con Hessiana completa en float64 y una protección de precisión mixta guiada por la arquitectura. El resultado reduce el tamaño un 2,10x respecto a BF16 y mejora la velocidad de decodificación un 31,3% en una RTX 5090, con una precisión (4,943% CER micro) ligeramente superior a la referencia PyTorch en BF16.

Su relevancia actual es práctica: permite ejecutar un OCR multimodal de calidad en hardware convencional, tanto en GPU de consumo como en CPU x86_64 pura, sin sacrificar el reconocimiento de tablas (6,15% CER) ni de fórmulas LaTeX (25,87% CER).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (codificador visual NaViT + decodificador de lenguaje con GQA), cuantizado en GGUF mixto |
| Parametros totales | 466.654.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla de MXFP4 (OCP, E8M0, bloques de 32), Q6_K, Q8_0 y tensores sin cuantizar; GPTQ con Hessiana float64 |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (decodificador y mmproj separados) |

## Arquitectura y entrenamiento

El modelo base PaddleOCR-VL-1.8 sigue una arquitectura vision-language que combina un codificador visual tipo NaViT con un decodificador de lenguaje con proyecciones key/value de grupo (GQA). El codificador visual incluye capas FFN con dimensión de entrada de 4.304, no divisible por 32, lo que condiciona el esquema de cuantización.

La cuantización se construyó con dos fases. Primero, cada matriz cuantizada en MXFP4 se resuelve frente a su covarianza de activación de segundo orden en float64 (H = X^T X), resolviendo Cholesky en float64 con residuo <= 3,3e-12 y sin retrocesos, lo que reduce el MSE por capa entre un 80% y un 97% respecto a round-to-nearest. Segundo, se aplica precisión mixta guiada por arquitectura: los tensores con dimensiones no divisibles por 32 (v.blk.*.ffn_down) se dejan sin cuantizar y los pesos sensibles de atención, proyector y bloques se retienen en Q6_K o Q8_0. El resto de pesos se ejecuta en MXFP4 portable.

El autor documenta que el MXFP4 simple con RTN degrada gravemente el modelo base: CER micro del 10,85%, tablas al 24,0%, fórmulas al 59,1% y bucles de repetición en decodificación (98,8% EOS). Los outliers de activación superan ratios de 1.000x en el proyector multimodal y 2.000x en las capas FFN del codificador visual, lo que explica por qué la compensación GPTQ y la protección de precisión son necesarias.

## Capacidades

- Reconocimiento óptico de caracteres en documentos, incluidas páginas completas.
- Reconocimiento de tablas, con normalización entre HTML, Markdown y OTSL (etiquetas fcel y nl).
- Reconocimiento de fórmulas matemáticas en LaTeX.
- Procesamiento de capturas de pantalla de código y terminales, en tema claro y oscuro.
- Manejo de texto degradado: bajo contraste, compresión JPEG y páginas inclinadas o sesgadas.
- Procesamiento de diapositivas y fotografía de documentos impresos.
- Generación de texto en inglés, chino y multilingüe.
- Compatible con el pipeline image-text-to-text y con endpoints de Hugging Face.

## Casos de uso

- Digitalización de archivos y documentos impresos: el modelo convierte páginas fotografiadas en texto estructurado, con una tasa de error de carácter del 4,943% micro en el conjunto de evaluación del autor.
- Extracción de tablas para análisis de datos: con un CER del 6,15% en tablas, puede convertir tablas escaneadas a HTML, Markdown u OTSL para alimentar pipelines de ingesta de datos.
- Procesamiento de artículos científicos y libros técnicos: el reconocimiento de fórmulas en LaTeX (25,87% CER) permite extraer ecuaciones de publicaciones para su reutilización en bases de conocimiento.
- Reconocimiento de capturas de pantalla y código: la evaluación incluye suites de código y terminales en tema claro y oscuro, útil para índice de documentación técnica o extracción de logs.
- Despliegue local sin GPU: con 133,2 tok/s en CPU x86_64 pura (1,93x más rápido que BF16), resulta viable para procesamiento por lotes en servidores sin acelerador o entornos de privacidad estricta.
- Procesamiento en tiempo real en GPU de consumo: en una RTX 5090, la latencia p50 es de 143,7 ms y la decodificación de 1.459,2 tok/s, adecuada para aplicaciones interactivas de escaneo.
- Servicio de OCR en llama.cpp integrado en aplicaciones de escritorio: los dos ficheros GGUF (decodificador y mmproj) caben en 826 MiB de disco y memoria, lo que facilita su empaquetado en herramientas locales.
- Detección fiable de imágenes en blanco: el checkpoint obtiene 0/12 alucinaciones en imágenes en blanco o con ruido, relevante para evitar falsos positivos en ingesta automatizada.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de prueba retenido y estrictamente disjunto de 252 imágenes en 8 suites (prosa OmniDocBench, tablas, fórmulas LaTeX, fotografía de pantalla Real5-OmniDocBench, capturas de código y terminal en oscuro/claro, diapositivas de examen, texto degradado y 12 imágenes en blanco o con ruido). Sin solapamiento de documentos ni hashes entre calibración (180), validación (100) y prueba (252).

| Cuantización | Tamano total | CER micro | NED macro | Δ vs PyTorch BF16 (p95) | EOS | Alucin. en blanco | Latencia p50 | Velocidad decodificacion | Aprobado |
|---|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| PyTorch BF16 (referencia) | 1.828,0 MiB | 5,059% | 6,406% | Referencia | 100,0% | 0/12 | 749,7 ms | 184,0 tok/s | Base |
| BF16 GGUF | 1.733,3 MiB | 7,150%* | 6,605% | +2,091 pp (1 bucle) | 99,6% | 0/12 | 173,9 ms | 1.111,3 tok/s | *bucle* |
| Q8_0 GGUF | 1.045,1 MiB | 7,186%* | 6,654% | +2,128 pp (1 bucle) | 99,6% | 0/12 | 146,3 ms | 1.382,9 tok/s | *bucle* |
| Q6_K + Q8_0 mmproj | 986,3 MiB | 5,057% | 6,400% | -0,002 pp (+0,401) | 100,0% | 0/12 | 144,1 ms | 1.469,0 tok/s | Aprueba |
| UD-MXFP4-Q6-GPTQ (esta cuantizacion) | 826,0 MiB | 4,943% | 6,380% | -0,116 pp (+0,202) | 100,0% | 0/12 | 143,7 ms | 1.459,2 tok/s | Aprueba |
| UD-MXFP4-Q6 (RTN, sin GPTQ) | 826,0 MiB | 7,059%* | 6,748% | 1 bucle | 99,6% | 0/12 | no disponible | no disponible | *bucle* |

\* Las variantes GGUF BF16 y Q8_0 registraron un bucle de repetición en una de las 30 diapositivas de cámara Real5, lo que infla su CER micro. Todas las variantes GGUF se comparan contra la referencia limpia PyTorch BF16 (252/252) con un bootstrap pareado de 10.000 remuestreos (p95 <= +0,50 pp, EOS >= 98%).

Rendimiento por componente documentado por el autor:

| Metrica | Valor |
|---|---:|
| Reducción de tamano vs BF16 | 2,10x |
| Mejora de velocidad de decodificación en RTX 5090 | 31,3% (1.459 vs 1.111 tok/s) |
| Mejora de latencia p50 en RTX 5090 | 174 ms → 144 ms |
| Velocidad en CPU x86_64 pura | 133,2 tok/s vs 69,1 tok/s BF16 (1,93x) |
| Mejora en CPU vs Q8_0 | 17,3% |
| CER en tablas | 6,15% |
| CER en fórmulas LaTeX | 25,87% |
| CER en texto muy degradado | 0,39% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 826 MiB para los pesos (374,3 MiB decodificador + 451,6 MiB mmproj), más el espacio de activaciones y KV cache; el total cabe con holgura en GPUs de 2 GB o más.
- GPU recomendadas: RTX 5090 como plataforma evaluada por el autor (143,7 ms p50, 1.459,2 tok/s). Cualquier GPU con soporte CUDA y al menos 2 GB de VRAM es suficiente dada la huella de memoria.
- GPU de consumo: cabe en todas las GPUs de consumo actuales con 2 GB o más de VRAM.
- CPU: ejecutable en CPU x86_64 pura en llama.cpp a 133,2 tok/s, sin necesidad de acelerador.
- Opciones de despliegue: llama.cpp (formato nativo), y la variante hermanada en safetensors compressed-tensors para vLLM y SGLang.
- Latencia y throughput: en RTX 5090 (CUDA W4A8) la latencia p50 es de 143,7 ms y la decodificación de 1.459,2 tok/s; en CPU x86_64, 133,2 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | CER micro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UD-MXFP4-Q6-GPTQ (este) | 466,7 M | 826,0 MiB | 4,943% | Apache 2.0 | GGUF (llama.cpp) |
| Q6_K + Q8_0 mmproj | no disponible | 986,3 MiB | 5,057% | Apache 2.0 | GGUF (llama.cpp) |
| Q8_0 GGUF | no disponible | 1.045,1 MiB | 7,186%* | Apache 2.0 | GGUF (llama.cpp) |
| BF16 GGUF | no disponible | 1.733,3 MiB | 7,150%* | Apache 2.0 | GGUF (llama.cpp) |
| PyTorch BF16 (referencia) | no disponible | 1.828,0 MiB | 5,059% | Apache 2.0 | Safetensors PyTorch |

\* Con un bucle de repetición en 1 de 30 diapositivas.

No se han publicado comparativas frente a otros modelos OCR o vision-language en la información disponible. Todas las alternativas de la tabla son cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- El reconocimiento de fórmulas LaTeX muestra un CER del 25,87%, el punto más débil de la evaluación; en casos de fórmulas complejas conviene revisión humana.
- Las cuantizaciones GGUF BF16 y Q8_0 del modelo sufren bucles de repetición en una de 30 diapositivas de cámara (1/252 en EOS global); la cuantización de este checkpoint no registró bucles en la evaluación, pero el riesgo de repetición en entradas fuera de distribución no puede descartarse.
- El modelo está optimizado para OCR; no es adecuado para razonamiento general, generación creativa o tareas fuera del dominio documental y visual.
- Los idiomas documentados son inglés, chino y multilingüe sin detalle de idiomas concretos; el rendimiento en otras lenguas no está verificado.
- La cuantización máxima de precisión mixta somete los pesos sensibles a Q6_K/Q8_0 y deja ciertas capas sin cuantizar; no se recomienda bajar de Q6_K para pesos de atención y proyector sin reevaluar el CER.
- El checkpoint requiere ambos ficheros (decodificador y mmproj) para funcionar en llama.cpp; no es un GGUF único autocontenido.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales documentadas, pero debe verificarse que la licencia del modelo base (PaddleOCR-VL-1.8) se mantenga igual.
- La evaluación del autor se realiza con un bootstrap pareado y criterios propios (p95 <= +0,50 pp, EOS >= 98%); conviene validar en el conjunto de datos del usuario.
- No hay resultados publicados sobre sesgos demográficos o de dominios no evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/Trinity-Inference/PaddleOCR-VL-1.8-UD-MXFP4-Q6-GPTQ-GGUF
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio hermano para vLLM/SGLang (safetensors compressed-tensors): https://huggingface.co/Trinity-Inference/PaddleOCR-VL-1.8-UD-MXFP4-GPTQ
- llama.cpp: https://github.com/ggml-org/llama.cpp
