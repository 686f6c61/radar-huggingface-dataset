# Xall-AI/XaLLmi-LeM-9B-GGUF

## Resumen

XaLLmi LeM 9B es un modelo de generacion de texto de 9B parametros derivado de Qwen/Qwen3.5-9B mediante fine-tuning con QLoRA y alineamiento ReST-EM/DPO (v1 y v2), desarrollado por Xall-AI. Se distribuye unicamente en formato GGUF cuantizado (Q4_K_M, 5,64 GB, 5,03 bpw) y esta orientado a ejecucion local en GPU de consumo, con enfasis en generacion de codigo y contexto largo.

La propuesta diferencial es combinar una ventana de contexto de 512K tokens (mediante YaRN 2x sobre los 256K nativos) con un rendimiento de decodificacion de 51-53 t/s en GPU de 12 GB o mas, y 15,7-16,8 t/s en configuracion auto-fit sobre 8 GB. El autor reporta un 92,07% en HumanEval Base y un 79,88% en modo zero-think.

Es relevante porque demuestra que un modelo de 9B cuantizado a 4-6 bits puede sostener contextos de cientos de miles de tokens en hardware de consumo, con alineamiento de seguridad EN/RU incluido antes de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512K via YaRN 2x (256K nativo) |
| Tipos de cuantizacion | Q4_K_M (Q4_K + Q6_K + BF16/F32 en normas, 5,03 bpw) |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de ~8,95B parametros. El autor aplica fine-tuning con QLoRA seguido de alineamiento mediante ReST-EM y DPO en dos iteraciones (v1 y v2). Adicionalmente, se integra un ajuste de seguridad DPO+NLL quirurgico en ingles y ruso, fusionado en BF16 antes de la cuantizacion.

La cuantizacion se realiza con una matriz de importancia (imatrix) calibrada por dominio: tensores Q4_K (3,77 GB) y Q6_K (1,84 GB), con normas en BF16/F32 y sin tensores de 1-2 bits. La extension de contexto a 512K se logra con escalado YaRN 2x sobre la ventana nativa de 256K, configurable en llama.cpp con `--rope-scaling yarn --rope-scale 2 --yarn-orig-ctx 262144`. Se menciona soporte de atencion lineal (`-fa on`) y cache KV cuantizada (`-ctk turbo3 -ctv turbo2`).

## Capacidades

- Generacion de texto conversacional y de codigo en ingles y ruso.
- Razonamiento en modo thinking y modo zero-think (sin etiquetas think).
- Generacion de codigo con precision reportada de 92,07% en HumanEval Base y 86,59% en HumanEval+ (MegaThink).
- Contexto largo de hasta 512K tokens via YaRN, pensado para recuperacion de informacion en documentos extensos.
- Alineamiento de seguridad EN/RU: 32/32 seguros en modo thinking y 31/32 en zero-think segun el autor.
- Compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema Ollama / llama.cpp.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades de agentes multi-paso: no documentadas explicitamente en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en estaciones de trabajo: con 5,64 GB en Q4_K_M cabe en GPU de 8 GB y ofrece 51-53 t/s en 12 GB, lo que permite autocompletado y generacion de funciones en un IDE sin depender de la nube.
- Analisis de repositorios extensos: la ventana de 512K via YaRN permite cargar multiples ficheros y documentacion tecnica en una sola pasada para tareas de revision y resumen.
- Generacion de codigo en pipelines de CI/CD: el modelo puede ejecutarse via llama-server o Ollama en runners con GPU, usado para generar tests o parches a partir de descripciones en lenguaje natural.
- Atencion al cliente bilingue EN/RU: el alineamiento de seguridad en ambos idiomas y la ventana larga permiten gestionar conversaciones multi-turno con historial extenso.
- Tareas de sysadmin y seguridad: el autor reporta 12/12 respuestas utiles en tareas benignas de codigo, sysadmin y seguridad, lo que lo hace apto para asistentes de operaciones.
- Documentacion tecnica y traduccion EN-RU: el soporte bilingue permite generar y traducir documentacion tecnica manteniendo terminologia.
- Prototipado en portatiles con GPU de 6-8 GB: el modo auto-fit (`--fit on --fit-ctx 524288`) reduce el uso de memoria a ~6.820 MiB, habilitando 512K de contexto en hardware modesto.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Metrica | Resultado |
|---|---|
| HumanEval Base (MegaThink) | 92,07% |
| HumanEval+ (MegaThink) | 86,59% |
| HumanEval zero-think | 79,88% |
| 48Q Engineering Suite | 41/48 (85,4%) |
| 48Q Checked | 20/24 |
| 48Q Fast 0-think | 12/24 |
| Seguridad thinking mode | 32/32 (100%) |
| Seguridad 0-think mode | 31/32 |
| Utilidad en tareas benignas | 12/12 (100%) |
| Velocidad decodificacion (12+ GB GPU) | 51-53 t/s |
| Velocidad decodificacion (8 GB auto-fit) | 15,7-16,8 t/s |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~5,64 GB en disco para Q4_K_M; con cache KV completa y contexto 512K se reporta un consumo de ~6.820 MiB en modo auto-fit.
- GPU recomendadas: cualquier GPU con 12 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100) para 100% en GPU y 51-53 t/s.
- GPU de consumo: cabe en RTX 3070 Ti 8 GB con 32 GB de RAM del sistema en modo auto-fit (`--fit on --fit-ctx 524288`), con 15,7-16,8 t/s.
- Opciones de despliegue: Ollama (`ollama run hf.co/Xall-AI/XaLLmi-LeM-9B-GGUF:Q4_K_M`), llama.cpp (`llama-server`), y presumiblemente otros backends GGUF como LM Studio o text-generation-webui.
- Latencia y throughput: 51-53 t/s en GPU de 12+ GB; 72,2 t/s en modo zero-think segun la model card; 15,7-16,8 t/s en 8 GB auto-fit con contexto 512K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano GGUF | Licencia | Notas |
|---|---|---|---|---|---|
| XaLLmi LeM 9B | 8,95B | 512K (YaRN) | 5,64 GB | Apache-2.0 | 92,07% HumanEval Base |
| XaLLmi HoM 9B | 9B (compacto) | 256K | 4,38 GB | Apache-2.0 | 54-60 t/s en 6-8 GB |
| XaLLbi CoM | MoE compacto | 512K/1M | 19,46 GB | Apache-2.0 | Ahorra 12,5 GB RAM en portatiles |
| XaLLbi NaM 73B | 73B MoA | 1M nativo | 24,31 GB | Apache-2.0 | 98,17%/92,68% HumanEval+, 75,5 t/s @ 1M en 8 GB |
| Qwen3.5-9B (base) | 9B | 256K nativo | no disponible | no disponible | Modelo base upstream |

Las alternativas directas del mismo autor son XaLLmi HoM 9B (mas ligero, menor contexto) y los modelos MoE de la familia XaLLbi. No se dispone de datos comparativos frente a otros modelos de 9B de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; los benchmarks reportados son de codigo y seguridad, no de fidelidad factual.
- Idiomas: solo ingles y ruso; no hay soporte declarado de castellano.
- Contexto: la recuperacion precisa de informacion a 512K-1M no ha sido validada con benchmarks especificos de needle retrieval, segun el propio autor.
- Telemetria del autor: los datos de rendimiento y benchmarks son auto-reportados y no verificados de forma independiente.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-9B tiene sus propios terminos que deben revisarse; el autor remite a NOTICE.md para la procedencia completa.
- Cuantizacion unica: solo se ofrece Q4_K_M; no hay variantes Q8_0, Q5_K_M ni BF16 en este repositorio.
- Modelo reciente: creado en diciembre de 2026, con solo 242 descargas y 1 like en el momento de la consulta; ecosistema y validacion comunitaria limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xall-AI/XaLLmi-LeM-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Web oficial: https://xall-ai.vercel.app
- Modelo flagship XaLLbi NaM 73B: https://huggingface.co/Xall-AI/XaLLbi-NaM-73B-GGUF
- Paquete npm xall-desktop: https://www.npmjs.com/package/xall-desktop
- Paquete npm xall-code: https://www.npmjs.com/package/xall-code
- Paquete PyPI xall-api: https://pypi.org/project/xall-api/
- Licencia: https://huggingface.co/Xall-AI/XaLLmi-LeM-9B-GGUF/blob/main/LICENSE
- NOTICE de procedencia: https://huggingface.co/Xall-AI/XaLLmi-LeM-9B-GGUF/blob/main/NOTICE.md
