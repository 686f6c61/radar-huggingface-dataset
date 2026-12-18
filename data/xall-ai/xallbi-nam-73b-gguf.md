# Xall-AI/XaLLbi-NaM-73B-GGUF

## Resumen

XaLLbi NaM 73B es un modelo de lenguaje de tipo Mixture of Architectures (MoA) desarrollado por Xall AI, publicado en formato GGUF para su uso con llama.cpp. Con 72.896.219.008 parámetros totales, el modelo integra 384 expertos MoE enrutados por bloque a lo largo de 41 bloques, incluyendo un bloque 40 dedicado a Multi-Token Prediction nativa. Su propuesta principal es ofrecer un contexto nativo de 1.048.576 tokens (1M) ejecutable en GPU de consumo, algo poco habitual en modelos de esta escala.

El modelo está orientado a programación de sistemas (Rust, Go, Python, C/C++, TypeScript) y auditoría de ciberseguridad defensiva (OWASP WSTG, MITRE ATT&CK, CWE/CVE). Según los datos declarados por el autor, alcanza un 98,17 % en HumanEval Base y un 92,68 % en HumanEval+ con evaluación estricta 80x, además de un 100 % de recuperación en pruebas de needle de contexto largo a 1M tokens sobre su propio benchmark adversarial.

La relevancia actual reside en que combina un contexto de un millón de tokens con un formato GGUF y un servidor llama-server personalizado que, según el autor, permite ejecutar el modelo completo a 75,49 tok/s en una GPU de portátil con 8 GB de VRAM y 32 GB de RAM DDR5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Architectures (MoA) con bloques MoE; 384 expertos enrutados por bloque en 41 bloques, incluyendo bloque 40 de Multi-Token Prediction nativa |
| Parametros totales | 72.896.219.008 (72,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | GGUF con cuantizacion de KV cache q4_0 (q4_0 para K y V); el repositorio ocupa 49,5 GB |
| Idiomas soportados | en, ru, de, es, fr, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida denominada Mixture of Architectures (MoA) que combina bloques MoE con 384 expertos enrutados por bloque, distribuidos en 41 bloques. El bloque 40 implementa Multi-Token Prediction (MTP) nativa. La model card menciona componentes técnicos adicionales como DeltaNet para el manejo de contexto largo, QSA Sparse-Gather, Warp-Fused Competitive Pairing, Adaptive MoD y una caché GPU de expertos MoE denominada ClassLRU, así como KV cache gestionada en memoria UVA con paginación bajo demanda (XALL_CUDA_MANAGED_KV).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El autor referencia un dataset propio, Xall-AI/XaLL-MoA-Reasoning-Bench, empleado como benchmark adversarial de 7 ejes, pero no se detallan los datos de preentrenamiento. Tampoco se especifica el número de parámetros activos por token, dato relevante en un modelo MoE de esta escala.

## Capacidades

- Generación de texto conversacional en ocho idiomas (inglés, ruso, alemán, español, francés, chino, japonés y coreano).
- Síntesis de código orientada a programación de sistemas en Rust, Go, Python, C/C++ y TypeScript.
- Razonamiento de múltiples pasos y modo de razonamiento, con etiquetas think mencionadas en la model card.
- Contexto largo nativo de 1M tokens con recuperación de información en posiciones lejanas (needle recall).
- Auditoría de ciberseguridad defensiva con referencias a OWASP WSTG, MITRE ATT&CK y CWE/CVE.
- Multi-Token Prediction nativa mediante el bloque 40, orientada a acelerar la decodificación.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso con llama.cpp.
- No se menciona soporte explícito de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Análisis de repositorios completos: con 1M tokens de contexto nativo, el modelo puede ingerir bases de código extensas o múltiples ficheros en una sola pasada para tareas de revisión, refactorización o detección de vulnerabilidades, sin necesidad de trocear el contexto.
- Auditoría de seguridad defensiva: el modelo está orientado a OWASP WSTG, MITRE ATT&CK y CWE/CVE, por lo que puede emplearse para revisar configuraciones, identificar patrones de vulnerabilidad en código y generar informes alineados con esos marcos.
- Asistencia de programación en sistemas: su especialización en Rust, Go, C/C++ y TypeScript lo hace adecuado para tareas de código de bajo nivel, gestión de memoria y desarrollo de infraestructura.
- Generación de código en pipelines de CI/CD: la alta puntuación declarada en HumanEval+ (92,68 % en modo estricto 80x) sugiere utilidad en tareas de síntesis de código verificable, aunque no se documenta integración con herramientas de CI.
- Despliegue local en estaciones de trabajo: al ejecutarse en GGUF con llama.cpp y caber en GPU de consumo según el autor (8 GB de VRAM con 32 GB de RAM), es viable para entornos sin acceso a la nube.
- Procesamiento multilingüe de documentación técnica: con soporte para ocho idiomas, puede emplearse en tareas de traducción técnica o resumen de documentación en inglés, ruso, alemán, español, francés, chino, japonés y coreano.
- Recuperación de información en documentos extensos: el 100 % declarado en needle recall a 1M tokens lo hace apto para búsqueda y extracción sobre corpus muy largos, como expedientes o manuales.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| EvalPlus HumanEval (164/164) | HumanEval Base pass@1 | 98,17 % (161/164) |
| EvalPlus HumanEval (164/164) | HumanEval+ 80x Strict pass@1 | 92,68 % (152/164) |
| XaLL MoA 7-Axis Adversarial Benchmark | DeltaNet Long-Context Recall (1M) | 100 % |

Comparativa publicada en la model card:

| Modelo | Parametros totales | HumanEval Base | HumanEval+ 80x Strict | Ejecuta a 1M en GPU de 8 GB |
|---|---|---|---|---|
| XaLLbi NaM 73B (XaLL AI) | 72,9B MoA | 98,17 % | 92,68 % | Si (75,5 tok/s, 7,58 GiB VRAM) |
| DeepSeek-R1-0528 | 671B MoE | 97,60 % | 90,90 % | No (cluster en la nube) |
| Claude Sonnet 4.5 | Propietario | 95,70 % | 89,60 % | No (API en la nube) |
| XaLLmi LeM 9B (XaLL AI) | 9,0B Dense | 92,07 % | 86,59 % | 512K YaRN (51-53 tok/s) |
| GPT-4o (2024-11) | Propietario | 90,20 % | 87,20 % | No (API en la nube) |

## Requisitos de hardware

- VRAM estimada: el autor reporta 7,58 GiB de VRAM en uso con cuantizacion q4_0 de KV cache y caché MoE en GPU de 4096 MiB, sobre una RTX 3070 Ti Laptop de 8 GB con 32 GB de RAM DDR5 y 0 B de swap.
- GPU recomendadas: el caso de referencia es una RTX 3070 Ti Laptop (8 GB). No se detallan recomendaciones para A100, H100 u otras GPU de datacenter; el repositorio incluye un llama-server compilado para Linux x86_64 con CUDA 12.
- Cabe en GPU de consumo: sí, según el autor, en 8 GB de VRAM con el reparto de expertos MoE en CPU mediante `-ot` y `--load-mode mmap`.
- Opciones de despliegue: llama.cpp mediante el llama-server incluido en el repositorio; también se mencionan los paquetes `xall-desktop` (npm), `xall-code` (npm) y `xall-api` (PyPI). No se menciona soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: 75,49 tok/s a contexto completo de 1M tokens y 69,40 tok/s con 40 capas a stride=0, según el autor, en el hardware de referencia.
- Tamaño del repositorio: 49,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ 80x | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XaLLbi NaM 73B | 72,9B MoA | 1M nativo | 92,68 % | Apache-2.0 | GGUF en Hugging Face |
| DeepSeek-R1-0528 | 671B MoE | no disponible | 90,90 % | no disponible en la informacion | Pesos abiertos en la nube |
| Claude Sonnet 4.5 | Propietario | no disponible | 89,60 % | Propietaria | API en la nube |
| XaLLmi LeM 9B | 9,0B Dense | 512K YaRN | 86,59 % | no disponible en la informacion | GGUF en Hugging Face |
| GPT-4o (2024-11) | Propietario | no disponible | 87,20 % | Propietaria | API en la nube |

Los datos de esta comparativa proceden de la propia model card del autor y no han sido verificados de forma independiente.

## Limitaciones y advertencias

- Los resultados de benchmarks (98,17 % en HumanEval Base, 92,68 % en HumanEval+, 100 % en needle recall) están declarados por el autor y marcados como no verificados; deben tratarse con cautela hasta disponer de evaluaciones independientes.
- El benchmark de contexto largo se ejecuta sobre el dataset propio del autor (XaLL-MoA-Reasoning-Bench), lo que introduce un sesgo de selección y no equivale a una evaluación neutral de recuperación a 1M tokens.
- No se documentan sesgos conocidos, pero el modelo cubre ocho idiomas sin detallar la distribución de datos de entrenamiento ni el rendimiento por idioma.
- No se especifica el número de parámetros activos por token, por lo que no es posible estimar con precisión el coste computacional real por inferencia.
- La ejecución en GPU de consumo depende de un llama-server personalizado incluido en el repositorio y de variables de entorno específicas (XALL_CUDA_MANAGED_KV, XALL_NAM_MOD_STRIDE), lo que reduce la portabilidad frente a despliegues estándar.
- El repositorio ocupa 49,5 GB, lo que exige espacio en disco y RAM significativos; el autor recomienda `--load-mode mmap` para evitar OOM en prompts largos.
- La licencia Apache-2.0 permite uso comercial, pero las dependencias del llama-server personalizado y de los paquetes asociados deben revisarse por separado.
- No se documenta soporte de tool calling, function calling ni agentes, por lo que no debe asumirse su disponibilidad en producción sin validación previa.
- El riesgo de alucinación no está cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xall-AI/XaLLbi-NaM-73B-GGUF
- Web oficial: https://xall-ai.vercel.app
- Space de Arena y calculadora de VRAM: https://huggingface.co/spaces/Xall-AI/XaLLbi-NaM-73B-Arena
- Dataset de benchmark: https://huggingface.co/datasets/Xall-AI/XaLL-MoA-Reasoning-Bench
- Paquete npm xall-desktop: https://www.npmjs.com/package/xall-desktop
- Paquete npm xall-code: https://www.npmjs.com/package/xall-code
- Paquete PyPI xall-api: https://pypi.org/project/xall-api/
- Repositorio GitHub xall-desktop: https://github.com/mibuchik/xall-desktop
- Modelo relacionado XaLLmi LeM 9B: https://huggingface.co/Xall-AI/XaLLmi-LeM-9B-GGUF
