# Xall-AI/XaLLmi-LeM-9B-GGUF

## Resumen

XaLLmi-LeM-9B-GGUF es una cuantización en formato GGUF de un modelo denso de 9B parámetros derivado de Qwen/Qwen3.5-9B, publicado por Xall-AI el 12 de diciembre de 2026 y actualizado el 28 de diciembre de 2026. El checkpoint está orientado a generación de texto y código, con soporte declarado para inglés y ruso, y se distribuye bajo licencia Apache 2.0. Incluye las herramientas y metadatos necesarios para ejecutarse en llama.cpp y Ollama, lo que facilita el despliegue local en GPU de consumo.

El modelo declara un contexto de 512K tokens mediante escalado YaRN (2×) sobre una ventana nativa de 256K, y una cuantización Q4_K_M calibrada con imatrix de dominio que ocupa 5,64 GB (5,03 bpw). El autor publica telemetría local de velocidad (51-53 t/s en GPU de 12+ GB y 15,7-16,8 t/s en GPU de 8 GB con auto-fit) y puntuaciones de HumanEval declaradas como 92,07% en Base y 86,59% en HumanEval+ (modo MegaThink).

Su relevancia actual radica en que combina una ventana de contexto muy larga, un tamaño manejable para hardware consumer y alineación de seguridad declarada en inglés y ruso, lo que lo hace apto para asistentes de código, automatización de DevOps y despliegues locales sin dependencia de la nube. No obstante, parte de la documentación de la model card está copiada de otra publicación (Aperfold/Fimno-1-9B-GGUF), por lo que algunos datos deben considerarse no verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa (transformer, derivada de Qwen/Qwen3.5-9B; sin arquitectura híbrida declarada) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512K con YaRN 2× (256K nativo declarado) |
| Tipos de cuantizacion | Q4_K_M (Q4_K 3,77 GB + Q6_K 1,84 GB + normas BF16/F32; 0% tensores de 1-2 bits) |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repo | 11,3 GB |
| Tamano del archivo Q4_K_M | 5,64 GB (5,03 bpw) |
| Metodo de cuantizacion | Imatrix calibrado por dominio |
| Alineacion de seguridad | DPO + NLL en EN/RU fusionado en BF16 antes de cuantizar |

## Arquitectura y entrenamiento

La model card declara que el modelo es un transformer denso de 9B parámetros afinado a partir de Qwen3.5-9B mediante QLoRA y una combinación de ReST-EM y DPO (RLHF/DPO). No se detallan en la información proporcionada ni el número total de tokens de entrenamiento ni la composición exacta del dataset de ajuste. El dataset asociado en los metadatos es Aperfold/MoA-Reasoning-Bench, que figura como referencia de evaluación más que como corpus de entrenamiento.

La innovación técnica más destacable es la cuantización Q4_K_M calibrada con imatrix de dominio, que según la documentación mantiene tensores en rango 4-6 bits sin tensores de 1-2 bits, lo que reduce la degradación típica de las cuantizaciones agresivas. Se declara además una alineación quirúrgica de seguridad (DPO + NLL) en inglés y ruso fusionada en BF16 antes de la cuantización, con resultados reportados de 32/32 en modo thinking y 31/32 en modo 0-think sobre pruebas de seguridad. El modelo soporta etiquetas think (modo de razonamiento explícito) y modo "zero-think" para respuestas rápidas.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation).
- Síntesis de código y completado en tareas de programación (HumanEval declarado).
- Razonamiento explícito mediante etiquetas think, con modo alternativo "zero-think" de menor latencia.
- Soporte declarado de idiomas inglés y ruso.
- Capacidad de atención con contexto extendido (hasta 512K con YaRN) útil para análisis de documentos largos y bases de código extensas.
- Capacidad de seguir instrucciones y alineación de seguridad en EN/RU para tareas de codificación, administración de sistemas y seguridad (declarada en la model card).
- No se declara soporte de vision, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asistente de programación en local: el modelo puede generar y completar código en entornos con 8-12 GB de VRAM usando llama.cpp u Ollama, con HumanEval Base declarado del 92,07% en modo MegaThink, adecuado para IDE integrados sin conexión.
- Análisis de repositorios y documentos extensos: la ventana de 512K tokens con YaRN permite resumir, refactorizar o razonar sobre archivos grandes y especificaciones técnicas sin segmentar en exceso.
- Automatización de tareas de administración de sistemas: la alineación declarada en tareas de sysadmin y el modo 0-think de baja latencia permiten generar scripts rápidos de shell, systemd o configuración de red en un host local.
- Asistencia bilingüe EN/RU para equipos técnicos: con soporte declarado en ambos idiomas, sirve para traducción técnica de documentación de código, mensajes de error y guías de operaciones.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en GGUF con llama.cpp u Ollama, no requiere enviar datos a la nube, apto para entornos sanitarios, financieros o industriales con restricciones de soberanía del dato.
- Prototipado de agentes con contexto largo (sin tool calling declarado): aunque no se documenta función de llamadas a herramientas, su ventana de 512K y su perfil de generación rápida a 51-53 t/s en GPU de 12+ GB permiten construir bucles de razonamiento multi-paso sobre contexto extendido.
- Investigación en cuantización y evaluación local: la publicación incluye telemetría reproducible (tamaño, bpw, SHA-256, t/s) y enlaces a arenas de evaluación, útil como referencia para estudios de cuantización con imatrix.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Métrica | Resultado | Notas |
|---|---|---|---|
| EvalPlus HumanEval (164) | pass@1 Base (%) | 92,07 | Modo MegaThink (declarado por el autor) |
| EvalPlus HumanEval+ (80x Strict) | pass@1 Strict (%) | 86,59 | Modo MegaThink (declarado por el autor) |
| HumanEval Base | pass@1 (%) | 79,88 | Modo zero-think (72,2 t/s) |
| 48Q Engineering Suite | score | 41/48 (85,4%) | 20/24 Checked, 12/24 Fast 0-think |

No se han publicado en la información disponible resultados de MMLU, GSM8K, MT-Bench u otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 5,64 GB; con KV cache y buffers de auto-fit, la model card reporta 6.820 MiB en GPU de 8 GB y despliegue 100% en GPU en 12+ GB.
- GPU recomendadas: RTX 3070 Ti 8 GB verificado (con 32 GB RAM host, sin OOM), GPU de 12+ GB (p. ej. RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100) para rendimiento completo. En GPU de 8 GB se confirma el despliegue con auto-fit y 512K de contexto.
- Cabida en GPU de consumo: sí, en GPUs de 8 GB o más con auto-fit; en 12+ GB se ejecuta 100% en GPU.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/...`), GGUF compatible con servidores que acepten este formato. El ejemplo de arranque usa `--rope-scaling yarn --rope-scale 2 --yarn-orig-ctx 262144 -fa on -ctk turbo3 -ctv turbo2` y parámetros de penalización DRY.
- Latencia y throughput declarados por el autor: 51-53 t/s en GPU de 12+ GB (full GPU) y 15,7-16,8 t/s con auto-fit en GPU de 8 GB; modo zero-think reportado a 72,2 t/s.

## Comparativa con modelos similares

| Modelo | Arquitectura / tamaño | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| XaLLmi-LeM-9B-GGUF | Densa 9B (base Qwen3.5-9B), Q4_K_M | 512K (YaRN) | Apache 2.0 | GGUF en Hub | Publicado 12/12/2026, 744 descargas |
| Qwen/Qwen3.5-9B (base) | Densa 9B | No disponible en la información | No disponible en la información | Hub | Modelo base del que deriva XaLLmi-LeM |
| Aperfold/Fimno-1-9B-GGUF | Densa 9B (Q4_K_M 5,64 GB, 512K YaRN) | 512K (YaRN) | Apache 2.0 | GGUF en Hub | La model card de XaLLmi-LeM reproduce contenido y métricas de esta publicación |
| Aperfold/Thread-1-73B-GGUF | MoA 73B (384 expertos/block) | 1M | No disponible en la información | GGUF en Hub | Familia más grande, archivo 24,31 GB |
| Aperfold/Dabl-1-GGUF | MoE 35B-A3B (IQ4_XS) | 1M | No disponible en la información | GGUF en Hub | MoE de mayor tamaño, archivo 31,95 GB |

## Limitaciones y advertencias

- Procedencia y verificación: la model card de XaLLmi-LeM-9B-GGUF reutiliza texto, métricas y arquitectura de Aperfold/Fimno-1-9B-GGUF (nombre "Fimno 1", enlaces a Aperfold, SHA-256 de Fimno). Los benchmarks declarados (HumanEval 92,07% / 86,59%) no están formalmente verificados (verified: false) y corresponden a la model card heredada, por lo que deben tomarse como no confirmados para XaLLmi-LeM.
- Idiomas: solo se declaran inglés y ruso; el español no está soportado explícitamente y puede degradarse.
- Riesgo de alucinación: no se reportan evaluaciones de factualidad; en tareas de código, HumanEval solo mide corrección funcional en un conjunto pequeño y no en escenarios reales.
- Contexto largo: la propia model card advierte que la recuperación tipo needle en 512K-1M requiere benchmarks dedicados de recall; el contexto efectivo puede ser inferior al nominal.
- Licencia: Apache 2.0 permite uso comercial, pero la cadena de derivación desde Qwen/Qwen3.5-9B debe revisarse en NOTICE.md (no incluido en la información disponible); confirme obligaciones de atribución.
- Seguridad: la alineación DPO/NLL declarada puede no cubrir casos límite en ruso o en dominios no vistos; no se recomienda desplegar en producción sin una evaluación propia de seguridad.
- Tool calling y function calling: no se documenta soporte, por lo que no debe asumirse compatibilidad con pipelines de agentes que requieran llamadas a herramientas.
- Cuantización Q4_K_M: aunque el autor reporta 0% tensores de 1-2 bits, cualquier cuantización introduce pérdida de precisión frente al BF16 original; los valores de benchmark reportados parecen corresponder a modo MegaThink y no a la versión cuantizada en condiciones estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xall-AI/XaLLmi-LeM-9B-GGUF
- Dataset de referencia: https://huggingface.co/datasets/Aperfold/MoA-Reasoning-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Model card de referencia (Fimno 1): https://huggingface.co/Aperfold/Fimno-1-9B-GGUF
- Arena de evaluación: https://huggingface.co/spaces/Aperfold/Thread-1-Arena
- Ecosistema y guía de hardware: https://aperfold.vercel.app/#ecosystem y https://aperfold.vercel.app/#hardware
- Otros modelos de la familia: https://huggingface.co/Aperfold/Thread-1-73B-GGUF y https://huggingface.co/Aperfold/Dabl-1-GGUF
