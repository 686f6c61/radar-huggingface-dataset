# thelogicalgate/Qwen4-35B-A3B-WSQ-Cal-T2

## Resumen

Qwen4-35B-A3B-WSQ-Cal-T2 es una cuantización calibrada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario thelogicalgate. Se trata de un empaquetado de pesos en formato WSQ-Cal (Weight-optimized Stochastic Quantization con calibración por activaciones) diseñado específicamente para ejecutarse en Macs con Apple Silicon mediante MLX-Serve, la librería de inferencia MLX de Apple. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de visión y lenguaje (pipeline image-text-to-text), distribuido bajo licencia Apache-2.0.

La relevancia de esta ficha radica en que no es un modelo nuevo entrenado desde cero, sino una compresión agresiva del Qwen4-35B-A3B original que busca reducir el uso de memoria y disco manteniendo la calidad. Según la model card, el pack T2 comprime los 120 bancos de expertos enrutados del MoE a 3,15 bits mientras mantiene en 8 bits (g64) el tronco denso, la atención, los expertos compartidos, el lm_head y la cabeza MTP nativa, y conserva el codificador visual en BF16 completo. El resultado declarado es un tamaño en disco de 31,5 GB y un uso de RAM activa de 19,5 GiB a 64K de contexto.

El modelo requiere un plugin nativo propietario, wsq.dylib v1.0.3, distribuido como binario precompilado cerrado, sin el cual MLX-Serve no puede decodificar los bancos de expertos WSQ. Esto introduce una dependencia crítica de seguridad y portabilidad que el usuario debe evaluar antes de desplegarlo. La información disponible no incluye datos sobre el entrenamiento del modelo base ni sobre sus idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (visión-lenguaje), base Qwen4-35B-A3B; cuantización WSQ-Cal |
| Parametros totales | 35B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | 64K (mencionado en la model card para mediciones de RAM) |
| Tipos de cuantizacion | WSQ-Cal-T2: 3,15 bits en expertos MoE enrutados; 8 bits g64 en tronco denso, atención, GDN, expertos compartidos, lm_head y MTP; BF16 en visión, embeddings, routers y norms; 4 bits g32 en tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería mlx); requiere plugin wsq.dylib para decodificar bancos MoE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales (visión y texto), según los tags del repositorio (qwen4_moe, vision, multimodal, image-text-to-text). La model card indica que incluye un codificador visual Qwen3-VL ViT en BF16 completo y una cabeza MTP (multi-token prediction) nativa para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La innovación principal de esta publicación es el esquema de cuantización WSQ-Cal, que según el autor utiliza optimización de pesos calibrada por activaciones para reducir la divergencia KL en capas retenidas entre un 13% y un 23% frente a WSQ sin datos de calibración. El pack T2 mantiene capas sensibles en alta precisión (8 bits g64) y comprime únicamente los 120 bancos de expertos enrutados a 3,15 bits, logrando un tronco efectivo de 4,05 bits por peso. La decodificación especulativa se apoya en la cabeza MTP nativa incluida en 8 bits g64. No se detalla el proceso de calibración ni el conjunto de datos empleado para ella.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal imagen-texto: incluye codificador visual Qwen3-VL ViT en BF16, lo que permite tareas de image-text-to-text.
- Decodificación especulativa mediante cabeza MTP nativa (8 bits g64), que acelera la generación en MLX-Serve.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (no se confirma explícitamente).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.
- Ejecución en Apple Silicon mediante MLX-Serve con el plugin wsq.dylib.

## Casos de uso

- Inferencia local en Macs Apple Silicon: el pack T2 está diseñado para ejecutarse en MLX-Serve con 19,5 GiB de RAM activa a 64K de contexto (sin visión), lo que permite desplegar un MoE de 35B en equipos con memoria unificada de 24-32 GB o superior.
- Asistentes multimodales de escritorio: al incluir el codificador visual BF16, se puede usar para describir imágenes, responder preguntas sobre capturas o documentos escaneados en aplicaciones locales sin conexión a la nube.
- Procesamiento de documentos largos: la ventana de 64K permite resumir o extraer información de contratos, informes o artículos extensos en una sola pasada, aprovechando la RAM activa medida por el autor.
- Generación de código asistida en local: si el modelo base conserva las capacidades de código de la familia Qwen, podría integrarse en editores o terminales en Mac para autocompletado y refactorización, aunque no se confirman benchmarks de código en la información disponible.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP nativa y el throughput declarado (191 t/s en decodificación a 16K en M5 Max) lo hacen adecuado para bucles de agente con muchas llamadas cortas.
- Investigación en cuantización: el pack T2 sirve como referencia reproducible para estudiar el impacto de WSQ-Cal frente a cuantizaciones data-free, con métricas de KL y calidad retenida publicadas por el autor.
- Despliegue con restricciones de disco: los 31,5 GB en disco (frente a un BF16 mucho mayor) permiten almacenar el modelo en SSD de portátiles, aunque la tabla n-gram de 12,8 GB se mapea desde CPU bajo demanda.

## Benchmarks y rendimiento

Los datos disponibles son métricas internas del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan tal cual, sin verificación independiente.

| Metrica | Valor declarado |
|---|---|
| KL media en 40 capas retenidas (vs MLX 8-bit) | 0,071 (−23,0% vs WSQ-T2 sin calibración) |
| Calidad retenida (376 items en vivo) | 102,8% (media 95,5%, +2,6 pp vs MLX 8-bit) |
| Ranking entre 11 checkpoints probados | 1.º (supera a oQ4e-mtp, oQ4h-mtp, oQ3h-mtp y MLX 8-bit) |
| RAM activa a 64K (sin visión) | 19,5 GiB |
| Throughput prefill 16K (M5 Max 40-GPU) | 2.896 t/s |
| Throughput decode 16K con MTP | 191 t/s |
| Tamano en disco | 31,5 GB (17,8 GB tronco LM + 0,89 GB visión BF16 + 12,8 GB tabla n-gram 4-bit) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM activa estimada: 19,5 GiB de RAM unificada a 64K de contexto sin visión; añadir 0,83 GiB si se carga el codificador visual BF16.
- Memoria en disco: 31,5 GB para los pesos; la tabla n-gram de 12,8 GB se mapea desde CPU bajo demanda (0 VRAM GPU salvo que se active PLE en GPU).
- GPU recomendadas: Apple Silicon M1 a M5 (el plugin declara soporte MSL 3.0+ para M1-M5); el throughput medido es en un M5 Max de 40 núcleos GPU.
- ¿Cabe en consumer GPU? No aplica a GPU NVIDIA/AMD: el formato es MLX y requiere Apple Silicon. En Macs de 16 GB el autor sugiere usar --no-vision para recuperar 0,83 GiB, aunque 19,5 GiB de RAM activa excede la memoria unificada de 16 GB, por lo que se recomienda 24 GB o más.
- Opciones de despliegue: MLX-Serve v26.12.4 o v26.12.2 con el plugin wsq.dylib v1.0.3 (binario cerrado precompilado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2.896 t/s en prefill de 16K y 191 t/s en decodificación de 16K con MTP en M5 Max 40-GPU, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Calidad declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-WSQ-Cal-T2 (este) | 35B MoE (A3B) | 64K | 3,15-bit MoE / 8-bit denso | 102,8% retenida, KL 0,071 | Apache-2.0 | Hugging Face + plugin cerrado |
| Qwen4-35B-A3B-WSQ-Cal-T1 | 35B MoE (A3B) | 64K | 2,65-bit MoE / 8-bit denso | 101,4% retenida, KL 0,119 | Apache-2.0 | Hugging Face + plugin cerrado |
| Qwen4-35B-A3B-WSQ-Cal-T0 | 35B MoE (A3B) | 64K | 2,15-bit MoE / 8-bit denso | 100,5% retenida, KL 0,197 | Apache-2.0 | Hugging Face + plugin cerrado |
| Qwen4-35B-A3B (base) | 35B MoE (A3B) | no disponible | BF16 | referencia | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar para comparar con alternativas de otros fabricantes; la comparación se limita a los tiers del mismo autor y al modelo base.

## Limitaciones y advertencias

- Dependencia de un binario cerrado: wsq.dylib es un plugin nativo precompilado, no construido desde código fuente, que se ejecuta en proceso con mlx-serve bajo los permisos del usuario. El propio autor advierte "instalar y ejecutar bajo su propio riesgo" y recomienda verificar SHA-256, bibliotecas enlazadas, símbolos importados y llamadas svc antes de habilitarlo.
- Exclusivo de Apple Silicon: el formato MLX y el plugin MSL 3.0+ no son portables a GPU NVIDIA, AMD ni a CPU x86 convencional.
- Calidad medida por el autor: las métricas de KL y calidad retenida (102,8%) provienen de la model card y no han sido verificadas de forma independiente; el conjunto de 376 items es limitado.
- Riesgo de alucinación: no evaluado en la información disponible; se desconoce el comportamiento del modelo base en dominios factuales.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe ni calidad en castellano.
- Contexto: la ventana de 64K se menciona para mediciones de RAM, pero no se detalla si es la longitud máxima nativa del modelo base.
- Licencia: Apache-2.0 para los pesos, pero el plugin wsq.dylib es software propietario sin licencia abierta declarada, lo que puede afectar a auditorías de cumplimiento en producción.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de tool calling, agentes o modo thinking; no se deben asumir estas capacidades sin verificación.
- El recuento de parámetros (35B, A3B) procede del nombre del modelo base y está marcado como no verificado por Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-Cal-T2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del plugin: https://github.com/thelogicalgate/wsq-mlx-serve
- Release v1.0.3 para MLX-Serve 26.12.4: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.4
- Release v1.0.3 para MLX-Serve 26.12.2: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.2
- Guía de instalación para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- Tier T1: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-Cal-T1
- Tier T0: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-Cal-T0
- Variante WSQ sin calibración: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T2
- Variante Swift: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T2
- Informe VirusTotal del binario v1.0.0: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
