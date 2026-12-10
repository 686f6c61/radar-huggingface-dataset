# ridloabelian/ghadhul-bashar-vision-onnx

## Resumen
Ghadhul Bashar Vision ONNX (identificador interno `gb-head-modesty-v1`) es un modelo compacto de visión por computador desarrollado por el usuario ridloabelian para clasificación de caras y enrutamiento de dominio visual. Se trata de un modelo multitarea construido sobre la arquitectura MobileNetV4 (`mobilenetv4_conv_small.e2400_r224_in1k`), con 2.851.441 parámetros totales, diseñado específicamente para inferencia 100% en dispositivo mediante WebGPU y WASM SIMD dentro del ecosistema `ghadhul-bashar`. Resuelve un problema concreto: unificar en una sola pasada hacia delante la detección de edad, exención infantil, género, modestia de la cabeza (hijab/niqab frente a pelo descubierto) y clasificación del dominio visual (foto real, anime, manga en blanco y negro o interfaz no humana).

El modelo sustituye cascadas heredadas que dependían de modelos separados de estimación de edad y género (como Intel AGR0013) y heurísticas de color, incapaces de distinguir cabezas cubiertas por hijab o niqab del pelo descubierto y sin capacidad de enrutamiento entre dominios anime/manga y diagramas de interfaz. Su relevancia actual radica en el despliegue local con garantías de privacidad: procesa la imagen en el navegador sin enviar datos a servidores, con verificación de checksums SHA-256 de los pesos.

El modelo tiene un contexto de uso muy específico (protección de mirada y moderación visual en aplicaciones web), una licencia Apache 2.0 permisiva y un tamaño de repositorio mínimo. No es un modelo de lenguaje ni un modelo generativo: es un clasificador de imágenes multitarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV4 (`mobilenetv4_conv_small.e2400_r224_in1k`), red convolucional multitarea con 5 cabezas de salida |
| Parametros totales | 2.851.441 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 160x160 RGB) |
| Tipos de cuantizacion | FP32, FP16, INT8 (artefactos ONNX preexportados) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (10,91 MB) y ONNX (FP32 10,78 MB, FP16 5,42 MB, INT8 2,84 MB) |

## Arquitectura y entrenamiento
El modelo es una CNN MobileNetV4 en su variante `conv_small` con resolución de entrada de 160x160 píxeles RGB. La normalización ImageNet (media y desviación típica) está fusionada dentro del grafo ONNX, de modo que la entrada esperada es un tensor `float32[batch, 3, 160, 160]` normalizado únicamente a `[0.0, 1.0]`. Sobre el tronco convolucional se añaden cinco cabezas: `age_years` (regresión continua de edad, 0-95 años), `child_logit` (logit binario para exención de menores de 10 años), `gender_logits` (2 clases: male, female), `head_modesty_logits` (3 clases: hijab_niqab_covered, hair_uncovered, male_head) y `domain_logits` (4 clases: real_photo, anime_illustration, bw_manga, ui_non_human).

El entrenamiento se realizó exclusivamente con datasets públicos no explícitos: FairFace (retratos equilibrados por raza con cubos de edad, incluidos 0-2 y 3-9 años para supervisión exacta de menores de 10), mlnomad/imnet1k_abaya (fotos reales de abaya/hijab/niqab auditadas con filtrado zero-shot SigLIP), Thunderbeast/anime-faces (dominio anime), MichaelP84/manga-colorization-dataset (paneles de manga monocromo filtrados con lista de bloqueo SFW) y fotogramas de interfaz generados de forma procedural (editores de código, paneles de telemetría, tablas de datos y banners de documentación). El conjunto total fue de 28.195 filas de entrenamiento y 4.397 de validación. Se empleó `google/siglip-base-patch16-224` como verificador de pseudoetiquetas de modestia, se conservaron 1.192 retratos con hijab verificados (descartando 158 imágenes ambiguas o no retrato) y se enmascararon 18 recortes de cabeza ambiguos de FairFace con `IGNORE_INDEX=-100`. No se documenta en la información disponible el uso de RLHF ni DPO (no aplica a un clasificador de este tipo).

## Capacidades
- Clasificación de dominio visual en 4 clases: foto real, ilustración anime, manga en blanco y negro e interfaz no humana.
- Estimación continua de edad en años (rango 0-95) mediante regresión.
- Detección dedicada de exención infantil (menores de 10 años) mediante cabeza logística independiente.
- Clasificación binaria de género (male, female).
- Clasificación de modestia de la cabeza en 3 clases: cubierta con hijab/niqab, pelo descubierto y cabeza masculina.
- Inferencia 100% en dispositivo en navegador mediante ONNX Runtime Web con WebGPU y WASM SIMD.
- Verificación de integridad de pesos mediante SHA-256 antes de su uso.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de imágenes puro.
- No dispone de capacidades multilingües ni de procesamiento de texto.

## Casos de uso
- Moderación visual en aplicaciones web con privacidad: el modelo clasifica caras y modestia directamente en el navegador del usuario mediante WASM o WebGPU, sin enviar imágenes a un servidor, lo que permite cumplir requisitos de privacidad y reducir costes de backend.
- Protección de mirada en plataformas de contenido: integrado en una cascada de protección, el modelo distingue cabezas cubiertas con hijab/niqab de pelo descubierto, algo que las heurísticas de color y los modelos heredados de edad/género no lograban, mejorando la precisión de los filtros de mirada.
- Enrutamiento de contenido por dominio visual: con un F1 de 0,9987 en la tarea de dominio, el modelo puede dirigir imágenes a pipelines distintos (por ejemplo, fotos reales a moderación de caras, manga a filtros de contenido ilustrado, interfaces a procesamiento de capturas de pantalla) antes de aplicar modelos más costosos.
- Exención infantil en sistemas de control parental: la cabeza `child_logit` (F1 de 0,8094 para menores de 10 años) permite aplicar políticas diferenciadas a menores sin depender de la edad regresada, que tiene un error absoluto medio de 6,51 años.
- Aplicaciones de análisis de audiencia en el navegador: estimación de edad y género en tiempo real para paneles de telemetría o estudios de demografía, ejecutándose localmente con latencias P50 de 2,55 ms (FP32) y P95 de 3,14 ms en CPU.
- Despliegue en dispositivos de recursos limitados: la variante INT8 de 2,84 MB permite ejecutar el modelo en navegadores móviles y entornos WASM sin GPU, con un compromiso de precisión conocido (F1 de modestia 0,7768 frente a 0,9207 en FP16).

## Benchmarks y rendimiento
Resultados declarados por el autor del modelo (no verificados) sobre un split de validación multi-fuente retenido (FairFace + Abaya + Anime + Manga), medidos con `onnxruntime` en `CPUExecutionProvider`.

| Metrica | FP32 ONNX | FP16 ONNX | INT8 ONNX |
|---|---|---|---|
| Modesty Macro-F1 | 0,9204 | 0,9207 | 0,7768 |
| Gender Macro-F1 | 0,9295 | 0,9301 | 0,7393 |
| Child <10y F1 | 0,8086 | 0,8094 | 0,6349 |
| Age MAE (años) | 6,51 | 6,51 | 10,35 |
| Domain Macro-F1 | 0,9987 | 0,9987 | 0,7979 |
| Latencia P50 | 2,55 ms | 3,77 ms | 2,62 ms |
| Latencia P95 | 3,14 ms | 4,55 ms | 2,85 ms |
| Tamaño | 10,78 MB | 5,42 MB | 2,84 MB |

La delta máxima de salida entre PyTorch y ONNX FP32 es de 4,58e-05. No se han publicado en la información disponible comparaciones con otros modelos en benchmarks estándar como MMLU, HumanEval o GSM8K (no aplican a este tipo de modelo).

## Requisitos de hardware
- VRAM estimada para inferencia: mínima; el modelo completo en FP32 ocupa 10,78 MB y en INT8 2,84 MB, por lo que cabe en cualquier GPU integrada o dedicada, e incluso en memoria de sistema para ejecución en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con `CPUExecutionProvider` (latencias P50 de 2,55 ms en FP32) y aprovecha WebGPU en navegadores modernos para aceleración.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, GPUs integradas Intel/AMD) y en dispositivos móviles mediante WASM SIMD.
- Opciones de despliegue: ONNX Runtime (Python, `CPUExecutionProvider`), ONNX Runtime Web (WebGPU y WASM SIMD) en navegador, y safetensors para carga en PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de visión).
- Latencia y throughput: P50 de 2,55 ms y P95 de 3,14 ms en FP32 sobre CPU; P50 de 2,62 ms y P95 de 2,85 ms en INT8. No se proporcionan cifras de throughput (imágenes por segundo) en la información disponible.

## Comparativa con modelos similares
No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada. La model card menciona como referencia el modelo heredado `Intel AGR0013` (4,29 MB), usado para estimación de edad y género en cascadas de protección de mirada, pero no aporta métricas comparativas directas.

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gb-head-modesty-v1 | 2.851.441 | Imagen 160x160 RGB | Clasificación multitarea de caras y dominio | apache-2.0 | Hugging Face, ONNX y safetensors |
| Intel AGR0013 | no disponible | no disponible | Edad y género | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); deben tomarse con cautela hasta su replicación independiente.
- La estimación de edad tiene un error absoluto medio de 6,51 años en FP16/FP32 y de 10,35 años en INT8, lo que limita su uso en aplicaciones que requieran precisión fina de edad.
- La cuantización INT8 degrada notablemente la precisión: el F1 de modestia cae de 0,9207 a 0,7768, el de género de 0,9301 a 0,7393 y el de exención infantil de 0,8094 a 0,6349. Para producción con requisitos de precisión se recomienda FP16.
- El modelo está entrenado sobre recortes de cara y cabezas; no se documenta su comportamiento con caras ocluidas, perfiles extremos, iluminación adversa o resoluciones muy bajas.
- Riesgo de sesgo: aunque FairFace está equilibrado por raza, la supervisión de modestia depende de pseudoetiquetas generadas con SigLIP y de un conjunto limitado de retratos con hijab (1.192 conservados), lo que puede introducir sesgos en la clasificación de modestia según contexto cultural o vestimenta.
- El modelo clasifica género en dos categorías binarias, lo que excluye identidades no binarias y puede resultar inadecuado en aplicaciones sensibles.
- No procesa texto ni mantiene conversaciones; cualquier expectativa de uso como modelo de lenguaje es incorrecta.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue en aplicaciones de moderación o vigilancia debe evaluar el cumplimiento normativo (RGPD, regulación de IA) por el tratamiento de datos biométricos como edad y género.
- El modelo está diseñado para ejecutarse en el ecosistema `ghadhul-bashar`; su integración fuera de ese contexto requiere adaptar el preprocesado (redimensionado a 160x160 y normalización a [0,1]).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ridloabelian/ghadhul-bashar-vision-onnx
- Repositorio GitHub: https://github.com/ridloabelian/ghadhul-bashar
- Space de arquitectura: https://huggingface.co/spaces/ridloabelian/ghadhul-bashar-architecture
- Demo en navegador: https://huggingface.co/spaces/ridloabelian/ghadhul-bashar-vision-demo
- Dataset FairFace: https://huggingface.co/datasets/HuggingFaceM4/FairFace
- Dataset Abaya: https://huggingface.co/datasets/mlnomad/imnet1k_abaya
- Dataset Anime Faces: https://huggingface.co/datasets/Thunderbeast/anime-faces
- Dataset Manga Colorization: https://huggingface.co/datasets/MichaelP84/manga-colorization-dataset
