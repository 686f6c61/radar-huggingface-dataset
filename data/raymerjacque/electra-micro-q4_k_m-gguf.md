# raymerjacque/Electra-Micro-Q4_K_M-GGUF

## Resumen

Electra-Micro V3 es un modelo de lenguaje compacto de 1.7B parámetros, publicado por MakuluLinux como parte de su iniciativa AI-OS (nombre en clave Rift), orientado a operar como backend de sistema operativo, automatización de CLI, DevOps y tareas de código en entornos Linux. Se distribuye como cuantización Q4_K_M en formato GGUF, con un tamaño de repositorio de 1.1 GB, lo que lo sitúa en el rango de GPUs de 2-4 GB y portátiles antiguos. Su modelo base es ibm-granite/granite-4.0-h-tiny, sobre el que se ha aplicado un pipeline de post-entrenamiento en tres etapas.

La propuesta diferencial del modelo es su enfoque en *tool calling* disciplinado, diagnóstico de fallos del sistema operativo, recuperación ante errores y seguimiento estricto de instrucciones, entrenado mediante SFT, DPO de verificación y RLVR/GRPO en sandbox. El corpus declarado combina 941 trayectorias de alta señal, con un 100% de uso de herramientas en las episodios V3 y un 82.5% de trazas de razonamiento fundamentadas con etiquetas think.

Es relevante ahora porque demuestra que un modelo de 1.7B puede especializarse en tareas de operación de sistemas mediante post-entrenamiento verificado, sin necesidad de escalar parámetros. La licencia es lfm1.0 (no comercial por defecto), lo que condiciona su adopción en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de ibm-granite/granite-4.0-h-tiny) |
| Parámetros totales | 1.728.801.600 (1.7B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (MAX_LEN de entrenamiento) |
| Tipos de cuantización | Q4_K_M (GGUF); el modelo base admite otras cuantizaciones GGUF |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (license_name en la model card; tag license:other) |
| Formato de pesos | GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer densa de ibm-granite/granite-4.0-h-tiny, con 1.7B parámetros. El post-entrenamiento se estructura en tres etapas: SFT multi-etapa con un corpus equilibrado de 941+ trayectorias de alta señal (que incluye 504 trayectorias verificadas de V2 y 217 episodios densos de backend de sistema operativo en V3, con una media de 19.46 turnos, 100% de uso de herramientas y 113 bucles reales de recuperación ante `Exit != 0` o archivos faltantes); DPO contrastivo de verificación con 300 pares orientado a penalizar paradas prematuras y afirmaciones de finalización no verificadas, y a exigir límites numéricos exactos y JSON sin fences; y RLVR/GRPO en sandbox con 680 prompts deterministas que verifican suites de `unittest`, enrutamiento exacto de esquema JSON de 16 herramientas y comprobaciones estrictas de formato y aritmética de recursos.

El entrenamiento se realizó en BF16 nativo con MAX_LEN de 4096, LoRA de r=32 y lora_alpha=64, con enmascaramiento de pérdida solo en el turno del asistente. La cuantización final es Q4_K_M GGUF. El corpus se construyó mediante un torneo multi-profesor que consulta modelos frontera en paralelo (cb-gpt-oss-120b, ds-deepseek-v4-pro, MiniMax-M3, electra-nano, DeepSeek-V4.1-Flash, ol-glm-5.3-flash), descarta salidas fallidas y puntúa deterministamente de 0 a 100, reteniendo solo la mejor. Se cubren las 55 habilidades de AI-OS completas (216 filas) y una factoría agéntica en sandbox con 161 filas únicas retenidas de 292 victorias del torneo.

## Capacidades

- Generación de texto conversacional y razonamiento paso a paso con etiquetas think fundamentadas (82.5% en los episodios V3).
- Tool calling y function calling con enrutamiento a un esquema JSON de 16 herramientas.
- Razonamiento multi-paso y agentes: flujos disciplinados de inspeccionar, actuar y verificar, con una media de 6.83 turnos y máximo de 25 en el corpus V2.
- Diagnóstico y recuperación de fallos del sistema operativo: errores de sintaxis en unidades systemd, binarios faltantes, pipelines bash con `set -e`, parsers de telemetría JSON rotos.
- Depuración de código y corrección de bugs: familias de bugfix verificadas con `unittest` y aserciones ocultas.
- Automatización de CLI Linux: conteo recursivo de líneas, extracción de latencia desde JSON, creación filtrada de tar.gz verificada con `tar -tzf`.
- Generación de módulos greenfield: TTLCache, log_rollup, parser de puertos IPv4/IPv6 desde `ss -tln`, recuperación atómica de configuración con `os.replace`.
- Guardrails de no destrucción y detección de objetivos faltantes.
- Aritmética de recursos Linux y de caché KV en atención GQA multi-paso.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de operaciones en Linux de escritorio: el modelo puede enrutar síntomas a comandos concretos y verificar el resultado antes de responder, gracias a su entrenamiento en las 55 habilidades de AI-OS y a su disciplina de inspeccionar antes de actuar.
- Automatización de DevOps y CI/CD: integración en pipelines para diagnosticar fallos de build a partir de logs ruidosos, proponer correcciones quirúrgicas y re-ejecutar tests, aprovechando sus 113 episodios de recuperación real ante `Exit != 0`.
- Depuración de unidades systemd y servicios: recuperación de sintaxis de unidades, detección de binarios faltantes y pivotes de fallback, un escenario cubierto explícitamente en el corpus V3.
- Triage de logs de gran volumen: búsqueda de aguja en pajar sobre logs ruidosos con un menú de 16 herramientas de backend, adecuado para equipos de soporte que necesitan aislar la causa raíz rápidamente.
- Generación y verificación de scripts de shell: creación de pipelines bash robustos con `set -e`, verificación de archivos con `tar -tzf` y comprobaciones de formato estricto antes de dar una tarea por completada.
- Backend de agente local en AI-OS (Rift): el modelo está diseñado como operador de sistema operativo en el borde, con un tamaño de ~1.02 GiB en Q4_K_M que cabe en GPUs de 2-4 GB y portátiles antiguos.
- Corrección de código con verificación por tests: generación de parches para bugs semánticos (comparación de versiones Debian, merging de intervalos, parsing de `.env`) validados con `python3 -m unittest`.
- Asistente de escritorio multi-distro: cobertura declarada de Ubuntu, Debian, Arch, Fedora, openSUSE, NixOS y contenedores Docker/Podman, útil para soporte técnico cruzado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.02 GiB para los pesos Q4_K_M, más overhead de contexto; en la práctica, 2-4 GB de VRAM son suficientes según la model card.
- GPU recomendadas: GPUs consumer de gama baja y media (2-4 GB), portátiles antiguos; no requiere A100 ni H100 para inferencia local.
- Cabe en GPU consumer: sí, en tarjetas con 2-4 GB de VRAM o más.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Electra-Micro V3 | 1.7B | 4096 | lfm1.0 | GGUF Q4_K_M | Especializado en OS/CLI/DevOps con RLVR |
| ibm-granite/granite-4.0-h-tiny | No disponible | No disponible | No disponible | No disponible | Modelo base del que deriva |
| Alternativas de 1-2B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia lfm1.0: restringe el uso comercial; es imprescindible revisar los términos antes de desplegar en producción.
- Ventana de contexto de 4096 tokens: insuficiente para logs muy extensos o conversaciones de muchas vueltas sin truncado o resumen previo.
- Idiomas soportados no declarados: no hay garantía de rendimiento fuera del inglés técnico; el castellano no está confirmado.
- Riesgo de alucinación inherente a modelos de 1.7B, especialmente en aritmética compleja o en afirmaciones de finalización de tareas; el DPO de verificación mitiga pero no elimina este riesgo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Especialización estrecha: el modelo está optimizado para OS, CLI, DevOps y código; su rendimiento en tareas generales de conocimiento puede ser inferior al de modelos de mayor tamaño.
- Corpus de entrenamiento relativamente pequeño (941+ trayectorias): la cobertura de casos límite fuera de Linux puede ser limitada.
- El tag `region:us` y la fecha de creación futura (2026-12-10) en los metadatos deben verificarse antes de confiar en el repositorio para producción.

## Enlaces

- Hugging Face: https://huggingface.co/raymerjacque/Electra-Micro-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
