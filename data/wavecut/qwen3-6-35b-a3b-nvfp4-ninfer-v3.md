# WaveCut/Qwen3.6-35B-A3B-NVFP4-NInfer-v3

## Resumen
Qwen3.6-35B-A3B-NVFP4-NInfer-v3 es un artefacto de cuantización del modelo Qwen3.6-35B-A3B (de Qwen) generado por WaveCut para NInfer, un motor de inferencia alternativo. El artefacto se distribuye como un único archivo `.ninfer` de 21,04 GiB que combina pesos NVFP4 (FP4 con escalas FP8) en los expertos enrutados y compartidos, pesos Q8/Q6/BF16 en el resto de componentes y un borrador especulativo DFlash2.

La relevancia de esta ficha radica en que el artefacto está formado por un blend optimizado para GPUs Blackwell (sm_120a), concretamente RTX 50 y RTX PRO 6000 Blackwell, y depende de NInfer-all, un fork de NInfer mantenido por el propio autor. El modelo soporta modalidad image-text-to-text y una ventana de 262.144 tokens. No es un checkpoint estándar de Hugging Face Transformer: su uso está atado a un runtime concreto y a un build específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre Qwen3.6-35B-A3B; 40 capas, 256 expertos enrutados por capa + experto compartido; atención en 10 capas y GDN en 30 capas |
| Parametros totales | 35B (según nombre del modelo base); no disponible el desglose exacto en el artefacto |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 en expertos enrutados y compartidos; Q8 (grupos de 32) en proyecciones de atención y GDN, tabla de tokens y cabezal MTP; Q6 (grupos de 64) en output head; BF16 en router, scores, normas y convolución; FP32 en A_log y dt_bias; Q4 en proposal head; Q4/Q5 groupwise, Q8 merger y Q6 patch embedding en el tower de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (archivo único, 22.586.296.580 bytes / 21,04 GiB). No soporta safetensors, GGUF ni otros formatos estándar |

## Arquitectura y entrenamiento
El modelo base es Qwen3.6-35B-A3B, un transformer con mezcla de expertos de 35B parámetros totales y 3B activos. El artefacto conserva 40 capas con 256 expertos enrutados por capa más un experto compartido. La atención se aplica en 10 capas y las 30 restantes usan GDN (gated delta network), una variante de atención lineal.

La cuantización no se recuantiza: los expertos enrutados y el experto compartido se copian directamente del checkpoint NVFP4 de RedHatAI (Qwen3.6-35B-A3B-NVFP4), sin recuantización, con códigos FP4, una escala FP8 por cada 16 pesos y un divisor FP32 por matriz apilada. Las proyecciones de atención y GDN se cuantizan a Q8 desde el modelo base BF16. El artefacto incluye también la cabeza MTP (multi-token prediction) cuantizada a Q8, un borrador DFlash2 de incoai (Qwen3.6-35B-A3B-DFlash2) con seis capas de ventana deslizante de ancho 2.048 que propon council tokens a partir de los estados ocultos, y un proposal head Q4 que usa las filas del output head correspondientes a los 131.072 tokens más frecuentes del ranking de NInfer. El tower de visión está cuantizado de forma independiente (groupwise Q4/Q5, merger Q8, patch embedding Q6).

El artefacto está producido con el comando `tools.convert` de NInfer-all y depende de un build específico (commit `a00d1636` de la rama `master` de `iamwavecut/ninfer-all`, o anteriores con `-DNINFER_SM120_NATIVE=ON`). La conversión puede ejecutarse en CPU en torno a cuatro minutos con `--device cpu`.

## Capacidades
- Generación de texto e inferencia multimodal image-text-to-text (el pipeline declarado es `image-text-to-text`, con tower de visión incluido).
- Razonamiento de múltiples pasos con ventana de 262.144 tokens, suficiente para documentos largos y conversaciones extensas.
- Decodificación especulativa mediante el borrador DFlash2 incluido en el mismo artefacto.
- Predicción multi-token (cabeza MTP) orientada a acelerar la generación.
- Ejecución de prefill de los bancos NVFP4 mediante tensor cores FP4 (W4A4) en arquitecturas Blackwell.
- Plantilla de chat fijada (`qwen3_6.jinja`) compatible con el template Qwen 3.6 con soporte para roles y herramientas del template original.
- Capacidades de código, matemáticas o tool calling específicas: no disponibles en la información proporcionada.

## Casos de uso
- **Servicio de inferencia de alto rendimiento en Blackwell**: para despliegues sobre RTX 5090 o RTX PRO 6000 Blackwell, el artefacto permite ejecutar un MoE de 35B en un único archivo de 21 GiB con prefill W4A4 sobre tensor cores FP4, lo que reduce el coste por token frente a un checkpoint BF16 de 35B.
- **Aplicaciones de contexto largo**: con 262.144 tokens de ventana y atención lineal GDN en 30 de las 40 capas, es adecuado para análisis de documentos extensos, resúmenes de corpus o chats de larga duración donde la memoria de la KV cache es crítica.
- **Asistentes con decodificación especulativa**: el borrador DFlash2 incluido en el artefacto permite acelerar la generación sin desplegar un drafter separado; encaja en pipelines de chat con requisitos de latencia inter-token bajos.
- **Evaluación de inferencia multimodal**: al incluir tower de visión cuantizado (Q4/Q5 groupwise), sirve para probar el pipeline image-text-to-text de NInfer en tareas de captioning, VQA o descripción de documentos.
- **Comparación de estrategias de cuantización**: el artefacto mezcla NVFP4 para expertos, Q8/Q6 para el resto y BF16 para componentes sensibles (router, normas, controles GDN), lo que lo convierte en una referencia útil para estudiar el impacto de cuantizaciones mixtas en calidad y throughput.
- **Prototipado en investigación con motores alternativos**: permite reproducir los resultados del modelo base con un runtime distinto de vLLM o TGI y comparar rendimiento, consumo de memoria y calidad de muestreo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- **GPU**: el artefacto requiere arquitectura Blackwell sm_120a: RTX 50 series o RTX PRO 6000 Blackwell. Los builds para sm_80, sm_86 y sm_89 (A100, RTX 3090/4090, L40/Ada) rechazan los bancos NVFP4.
- **Driver**: rama CUDA 13, versión 580 o superior, con NVIDIA Container Toolkit.
- **VRAM residente**: 19,13 GiB de pesos de texto residentes sin visión ni drafters; 21,04 GiB totales del archivo en disco. La KV cache para 262.144 tokens no está cuantificada en la descripción y debe presupuestarse aparte.
- **Build del runtime**: `120a` de la rama `master` de `iamwavecut/ninfer-all` desde el commit `a00d1636` (commits anteriores solo con `-DNINFER_SM120_NATIVE=ON`).
- **Despliegue**: solo mediante NInfer-all (binario desde releases o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`; `cuda12.9` para Pascal y Volta). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Hugging Face Transformers estándar.
- **Latencia y throughput**: no disponibles cifras medidas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Runtime |
|---|---|---|---|---|---|
| WaveCut/Qwen3.6-35B-A3B-NVFP4-NInfer-v3 | 35B totales / 3B activos | 262.144 | NVFP4 + Q8/Q6/BF16 mixta | Apache 2.0 | NInfer-all (Blackwell sm_120a) |
| Qwen/Qwen3.6-35B-A3B (base BF16) | 35B / 3B | 262.144 | BF16 | Apache 2.0 | Transformers, vLLM, TGI, etc. |
| RedHatAI/Qwen3.6-35B-A3B-NVFP4 | 35B / 3B | no disponible | NVFP4 | Apache 2.0 | vLLM y motores compatibles NVFP4 |
| incoai/Qwen3.6-35B-A3B-DFlash2 | borrador especulativo | no disponible | Q8/BF16 | no disponible | compatible como drafter |
| Qwen3.6-35B-A3B-NVFP4-NInfer-all (variante del autor) | 35B / 3B | 262.144 | NVFP4 + mixta | Apache 2.0 | NInfer-all |

La diferencia principal respecto a los otros artefactos del mismo modelo base está en el runtime: NInfer-v3 solo funciona en NInfer-all y solo en Blackwell, mientras que las versiones oficial y de RedHatAI son portables a vLLM/TGI y a GPUs no Blackwell. En términos de cuantización, la ficha de RedHatAI solo cubre NVFP4, mientras que NInfer-v3 aplica una mezcla con Q8 en atención y GDN y BF16 en los componentes críticos.

## Limitaciones y advertencias
- **Dependencia exclusiva de NInfer-all**: el artefacto no funciona en el NInfer upstream ni en otros motores; cualquier despliegue está atado al fork `iamwavecut/ninfer-all` y a un build concreto.
- **Requisito de GPU Blackwell (sm_120a)**: no ejecuta en A100, H100, L40, RTX 3090 ni RTX 4090; los builds para sm_80/86/89 rechazan los bancos NVFP4.
- **Driver CUDA 13 (580+)**: requisito obligatorio, lo que puede limitar entornos con drivers más antiguos.
- **Licencia Apache 2.0 del modelo base y del artefacto**, pero la dependencia de un fork mantenido por una sola persona introduce riesgo de mantenimiento: el autor indica que necesita financiación para seguir pagando alquileres de GPU.
- **Riesgo de alucinación**: como en cualquier modelo de lenguaje, no se han publicado evaluaciones de factualidad; la cuantización NVFP4/Q8 añade una fuente adicional de degradación que no está cuantificada en benchmarks.
- **Idiomas y soporte concreto de tool calling/agentes**: no disponibles en la información proporcionada.
- **Uso comercial**: permitido por la licencia Apache 2.0, pero el runtime NInfer-all es externo y su licencia y condiciones de soporte deben revisarse antes de producción.
- **Reproducibilidad**: el artefacto se generó con revisiones concretas (`995ad96e`, `e94a930c`, `51ef7b69`); no se documenta el SHA256 del `.ninfer` final en el extracto, aunque el repo lo incluye en `SHA256SUMS`.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen3.6-35B-A3B-NVFP4-NInfer-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Checkpoint NVFP4 de referencia: https://huggingface.co/RedHatAI/Qwen3.6-35B-A3B-NVFP4
- Borrador DFlash2: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit `a00d1636` de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/a00d1636
- NInfer upstream: https://github.com/Neroued/ninfer
- Docker de NInfer-all: https://github.com/iamwavecut/ninfer-all#docker
- Contacto del autor: https://selit.ski/#contact
