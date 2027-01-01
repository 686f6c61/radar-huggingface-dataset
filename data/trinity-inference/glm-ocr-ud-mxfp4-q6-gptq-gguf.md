# Trinity-Inference/GLM-OCR-UD-MXFP4-Q6-GPTQ-GGUF

## Resumen

GLM-OCR-UD-MXFP4-Q6-GPTQ-GGUF es una cuantización mixta en formato GGUF del modelo vision-language GLM-OCR de zai-org, publicada por Trinity-Inference el 1 de enero de 2027. El modelo original está orientado a OCR y parseo de documentos (imagen a texto), con un total de 891.138.048 parámetros según los metadatos del Hub. Esta versión cuantizada comprime el checkpoint a 855,69 MiB (562,16 MiB para el decodificador de lenguaje y 293,53 MiB para el codificador de visión `mmproj`), lo que supone 2,98 veces menos tamaño que HF16 (2.546,1 MiB).

La relevancia de esta variante está en que combina cuantización MXFP4 (formato abierto OCP de 4 bits float con escala E8M0 compartida cada 32 pesos) con compensación Hessiana GPTQ en float64 y una protección de precisión mixta que mantiene las capas más sensibles en Q6_K/Q8_0. Según la model card, esto permite igualar o superar ligeramente la precisión de BF16 en un benchmark retenido de 252 imágenes (CER micro del 4,948% frente al 5,013% de BF16) mientras se decodifica un 64,5% más rápido en RTX 5090 y un 132% más rápido en CPU x86_64. Está pensado para ejecución local de OCR con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (codificador de vision CogViT + decodificador de lenguaje, cuantizacion mixta MXFP4 con GPTQ) |
| Parametros totales | 891.138.048 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (E2M1 con escala E8M0) mixto con Q6_K/Q8_0 en tensores sensibles; incluye GPTQ con covarianza de segundo orden en float64 |
| Idiomas soportados | ingles, chino, multilingue |
| Licencia | MIT |
| Formato de pesos | GGUF (decodificador `.gguf` + `mmproj-*.gguf`) |

## Arquitectura y entrenamiento

El checkpoint deriva de zai-org/GLM-OCR, un modelo de visión-lenguaje para OCR y parseo de documentos. La arquitectura consta de un codificador de visión denominado CogViT (con valores atípicos de activación de más de 4.000x de varianza entre canales, según la model card) y un decodificador de lenguaje de aproximadamente 562 MiB en cuantización, más un `mmproj` de 293,53 MiB. No se especifican en la información disponible el número exacto de capas, dimensión oculta, mecanismo de atención ni datos de entrenamiento originales (tokens, composición del dataset, RLHF/DPO).

La innovación técnica de esta cuantización reside en dos pasos: (1) compensación GPTQ con Hessiano en float64 (`H = X^T X`), que absorbe el error de redondeo en pesos correlacionados dentro de cada capa y reduce el MSE de reconstrucción por capa entre un 80% y un 97% frente a RTN; y (2) ablaciones empíricas de sensibilidad que identifican los pocos tensores críticos del codificador de visión y del decodificador, manteniéndolos en Q6_K/Q8_0 mientras el resto queda en MXFP4. Según los datos del autor, las cuantizaciones RTN (Q4_K y MXFP4 uniforme) no alcanzan paridad de precisión y presentan alucinaciones en imágenes en blanco.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes, con salida en texto: prosa de documentos (OmniDocBench), tablas, fórmulas LaTeX y páginas completas.
- Parseo de documentos estructurados: capturas de código y terminal en tema oscuro y claro, diapositivas de examen y escaneos degradados.
- Tolerancia a imágenes de baja calidad: fotos reales de pantallas (Real5-OmniDocBench), bajo contraste, compresión JPEG y texto inclinado.
- Capacidad multilingüe (inglés, chino y otros idiomas según tags).
- Modo conversacional y control de alucinaciones en imágenes en blanco (0/12 alucinaciones en el benchmark del autor).
- Integración compatible con endpoints.
- No se indica soporte explícito de tool calling, agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Digitalización de archivo documental: procesar lotes de escaneos y PDFs convertidos a imagen para extraer texto y tablas; el modelo mantiene CER del 4,95% en el benchmark retenido de 252 imágenes y funciona en CPU a 115,3 tok/s.
- Extracción de datos de facturas y formularios: parseo de tablas y campos estructurados con un modelo de menos de 900 MiB desplegable en servidores sin GPU dedicada.
- OCR de capturas de código y terminales: las suites de benchmark incluyen capturas de IDE y terminal en tema claro y oscuro, lo que lo hace adecuado para indexar documentación técnica y snippets de código.
- Transcripción de fórmulas matemáticas a LaTeX: la suite de fórmulas de OmniDocBench está cubierta y el modelo conserva la precisión BF16 tras la cuantización (6,31% macro NED).
- Digitalización de apuntes y diapositivas de examen: las suites de diapositivas de examen y escaneos degradados están incluidas en la evaluación, útil para herramientas educativas locales.
- Lectura de fotos de pantalla en movilidad: la suite Real5-OmniDocBench de fotografía de pantallas valida el uso con imágenes tomadas con cámara, reduciendo el coste de flujos que antes exigían un modelo mayor.

## Benchmarks y rendimiento

Evaluación sobre un conjunto retenido de 252 imágenes en 8 suites (OmniDocBench prosa, tablas, fórmulas, Real5-OmniDocBench, capturas de código/terminal, diapositivas de examen, escaneos degradados y 12 imágenes en blanco/ruido). GPU: RTX 5090 con CUDA W4A8.

| Cuantizacion | Tamano total | CER micro | NED macro | Delta vs BF16 (p95) | EOS | Alucin. en blanco | Latencia p50 | Decodificacion | Gate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| BF16 | 2.546,1 MiB | 5,013% | 6,487% | Referencia | 100,0% | 0/12 | 245,3 ms | 880,5 tok/s | Base |
| F16 | 2.531,8 MiB | 4,968% | 6,377% | -0,045 pp | 100,0% | 0/12 | 248,4 ms | 855,0 tok/s | Pass |
| Q8_0 | 1.368,4 MiB | 5,033% | 6,575% | +0,020 pp | 100,0% | 0/12 | 185,5 ms | 1.207,1 tok/s | Pass |
| Q6_K | 1.111,7 MiB | 4,985% | 6,406% | -0,028 pp | 100,0% | 0/12 | 173,4 ms | 1.323,0 tok/s | Pass |
| UD-MXFP4-Q6-GPTQ (este) | 855,7 MiB | 4,948% | 6,314% | -0,064 pp | 100,0% | 0/12 | 159,1 ms | 1.447,9 tok/s | Pass |
| UD-MXFP4-Q6 (RTN) | 855,7 MiB | 5,205% | 6,649% | +0,193 pp | 100,0% | 0/12 | 160,7 ms | 1.448,1 tok/s | Fail |
| MXFP4 uniforme (RTN) | 805,4 MiB | 5,827% | 7,320% | +0,814 pp | 100,0% | 4/12 | 157,9 ms | 1.478,8 tok/s | Fail |
| Q4_K | 796,4 MiB | 5,560% | 6,787% | +0,547 pp | 100,0% | 0/12 | 156,4 ms | 1.482,8 tok/s | Fail |

Referencia ascendente PyTorch BF16: 4,931% de CER micro. En CPU x86_64, el autor reporta 115,3 tok/s frente a 49,7 tok/s de BF16 (2,32x) y un 33,8% más rápido que Q8_0.

## Requisitos de hardware

- VRAM estimada: ~0,9 GB para los pesos cuantizados; con overhead de contexto y búferes, cabe holgadamente en 4 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte CUDA o ggml; el autor ha medido decodificación a 1.447,9 tok/s en RTX 5090.
- Consumer GPU: sí, cabe en GPUs con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, RTX 4090, etc.).
- CPU pura: viable, con 115,3 tok/s en x86_64 según el autor; compatible también con ARM vía `CPU_REPACK` de ggml.
- Despliegue: llama.cpp (formato principal); requiere cargar tanto el `.gguf` del decodificador como el `mmproj-*.gguf`. Para vLLM/SGLang existe el repo hermano en safetensors con compressed-tensors OCP MXFP4.
- Latencia: p50 de 159,1 ms en RTX 5090 (frente a 245,3 ms en BF16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR (CER micro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-OCR-UD-MXFP4-Q6-GPTQ-GGUF (este) | 891 M | no disponible | 4,948% (252 imgs, 8 suites) | MIT | GGUF en llama.cpp + sibling safetensors |
| GLM-OCR BF16 (base) | no disponible | no disponible | 5,013% (mismo benchmark) | MIT | zai-org/GLM-OCR |
| GLM-OCR Q4_K (mismo autor) | 891 M | no disponible | 5,560% | MIT | GGUF |
| GLM-OCR Q8_0 (mismo autor) | 891 M | no disponible | 5,033% | MIT | GGUF |

No se dispone de datos de otros modelos OCR de la competencia en la informacion proporcionada; la comparativa se limita a cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- Idiomas: la model card solo declara inglés, chino y "multilingüe" sin listado concreto; el rendimiento en castellano no está medido.
- Riesgo de alucinación: aunque el autor reporta 0/12 alucinaciones en imágenes en blanco, la cuantización MXFP4 uniforme (RTN) sí mostró 4/12, lo que indica sensibilidad del modelo a cuantizaciones agresivas; se recomienda esta variante GPTQ y no RTN.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero la cuantización hereda la licencia del modelo base; verificar términos de zai-org/GLM-OCR si difieren.
- Repositorio recién publicado (0 descargas, 0 likes): no hay validación independiente de la comunidad; los benchmarks provienen únicamente del autor.
- Forzar requiere Q6_K/Q8_0 en tensores sensibles según el autor; cuantizaciones mixtas manuales más agresivas pueden degradar la precisión.
- Solo se recomienda su uso con llama.cpp en este formato; para vLLM/SGLang hay que usar el repositorio hermano en safetensors.
- No hay información sobre longitud de contexto, sesgos conocidos ni comportamiento en documentos muy largos.

## Enlaces

- Hugging Face: https://huggingface.co/Trinity-Inference/GLM-OCR-UD-MXFP4-Q6-GPTQ-GGUF
- Repo hermano (safetensors para vLLM/SGLang): https://huggingface.co/Trinity-Inference/GLM-OCR-UD-MXFP4-GPTQ
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
- llama.cpp: https://github.com/ggml-org/llama.cpp
