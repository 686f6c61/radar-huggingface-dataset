# raymerjacque/Electra-Micro-Q4_K_M-GGUF

## Resumen

Electra-Micro V2 es un modelo de lenguaje compacto de 1,7 mil millones de parametros, ajustado por MakuluLinux a partir del modelo base ibm-granite/granite-4.0-h-tiny y distribuido en formato GGUF con cuantizacion Q4_K_M (aproximadamente 1,0 GiB). Esta disenado como asistente local de borde para el sistema operativo AI-OS (nombre en clave Rift) y para tareas cotidianas de administracion de Linux, DevOps y programacion en distintas distribuciones (Ubuntu, Debian, Arch, Fedora, openSUSE, NixOS) y en entornos de contenedores Docker y Podman.

La version V2 reemplaza el pipeline de imitacion estatica de preguntas y respuestas de la V1 por una factoria de datos con multiples modelos profesores y un entrenamiento en dos etapas: SFT y posteriormente GRPO con verificacion por recompensa (RLVR). El corpus SFT crece de 605 a 1.109 filas y se anaden 320 prompts verificables para la etapa de refuerzo. El objetivo declarado es ofrecer razonamiento paso a paso, uso de herramientas y recuperacion ante fallos en hardware modesto, incluyendo GPUs de 2 GB.

El modelo es relevante por su enfoque en un nicho concreto (asistencia Linux y DevOps en local) y por su tamano reducido, que permite inferencia en equipos consumer. La licencia es lfm1.0 (etiquetada como "other" en Hugging Face), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de ibm-granite/granite-4.0-h-tiny; incluye ShortConv, atencion y MLP segun la model card) |
| Parametros totales | 1.728.801.600 (aproximadamente 1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (MAX_LEN de entrenamiento = 3072 tokens) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el entrenamiento se realizo en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (repo de 1,1 GB); pesos base en safetensors segun metadatos |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-tiny, un transformer de aproximadamente 1,7B parametros. La model card menciona cobertura de ShortConv, atencion y MLP en el ajuste LoRA, lo que sugiere una arquitectura hibrida con componentes convolucionales de secuencia corta junto a la atencion clasica. El ajuste se realizo con LoRA de rango 32 y alpha 64 (el doble que en V1), en precision nativa BF16 y con mascara de perdida solo sobre el turno del asistente, sobre un MAX_LEN de 3072 tokens.

El entrenamiento consta de dos etapas. La primera es un SFT sobre 1.109 filas (3,55 MB), construidas mediante un torneo de multiples profesores (entre ellos cb-gpt-oss-120b, ds-deepseek-v4-pro, sf-MiniMaxAI/MiniMax-M3, electra-nano, DeepSeek-V4.1-Flash y ol-glm-5.3-flash) en el que se descartan las salidas fallidas y se puntua deterministicamente de 0 a 100, reteniendo solo la mejor. La segunda etapa aplica GRPO (RLVR) sobre 320 prompts con verificadores automaticos: python_unittest (120), math_exact (100), strict_json (50) y strict_upper (50), con recompensas por superar tests reales, coincidencia numerica exacta, JSON valido sin cercas y formato estricto en mayusculas. El corpus incluye 318 trazas de razonamiento con etiquetas think, 421 filas de uso de herramientas multi-turno (media de 6,83 turnos, maximo 25) y 46 episodios verificados de fallo, correccion y reverificacion.

## Capacidades

- Generacion de texto conversacional y razonamiento paso a paso con etiquetas think.
- Uso de herramientas (tool calling) en flujos multi-turno de inspeccion, accion y verificacion.
- Agentes con razonamiento multi-paso y recuperacion ante fallos (bucles fallo, correccion y reverificacion).
- Programacion: generacion de codigo Python verificado con unittest, parches de errores y modulos nuevos.
- Administracion de Linux entre distribuciones: apt/dpkg, pacman/makepkg, dnf/RPM Fusion, zypper/snapper, Flatpak, systemd/journalctl, Btrfs/LUKS/ext4/NVMe, zram, PipeWire, Wayland, drivers NVIDIA/AMD, Docker/Podman rootless, SSH/WireGuard/nftables.
- Matematicas y calculo exacto (dimensionado de hardware/VRAM, deduplicacion, aritmetica).
- Salida JSON estricta y formato de texto con restricciones exactas.
- Cobertura declarada de las 55 habilidades de AI-OS (enrutado de sintomas, diagnostico y correccion, limites de rechazo, referencia profunda).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente de terminal para administracion de Linux: el modelo puede interpretar sintomas, proponer comandos y verificar resultados en flujos de inspeccion, accion y comprobacion, gracias a su entrenamiento en 20 sesiones diagnosticas multi-turno y cobertura de las principales familias de distribuciones.
- Automatizacion de DevOps en contenedores: genera y corrige pipelines de Docker/Podman rootless y comandos de red (nftables, WireGuard) con verificacion posterior, adecuado para entornos de CI ligeros.
- Depuracion de codigo Python en local: produce parches para errores semanticos, de versionado o de parsing y los valida con unittest, lo que encaja en bucles de correccion automatizada sobre equipos sin GPU dedicada.
- Generacion de JSON estructurado para integraciones: su entrenamiento con verificador strict_json permite usarlo en extraccion de datos y respuestas de API que exigen esquemas exactos sin cercas de codigo.
- Asistente de escritorio en AI-OS/Rift: al ser un modelo de aproximadamente 1 GiB en Q4_K_M, puede ejecutarse en segundo plano en equipos antiguos o con 2 GB de VRAM para tareas de ayuda contextual y enrutado de sintomas.
- Formateo y transformacion de texto con restricciones: util para normalizar lineas en mayusculas, contar lineas exactas o aplicar sentinelas, tareas cubiertas por el verificador strict_upper.
- Calculo de dimensionado de hardware: estimacion de VRAM y recursos mediante el verificador math_exact, aplicable a herramientas de planificacion de despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card ofrece metricas de construccion del corpus (volumen de datos, numero de prompts verificables, episodios de recuperacion) y una comparativa V1 frente a V2, pero no incluye puntuaciones en MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GiB con Q4_K_M; en torno a 1,5-2 GB con overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM; el autor declara compatibilidad con GPUs de 2 GB y hardware antiguo. Para mayor throughput, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050 Ti en adelante, RTX 3050/4060, etc.) y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y runtimes compatibles con GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Electra-Micro V2 (este) | 1,7B | no disponible (entrenamiento 3072) | lfm1.0 | GGUF en Hugging Face | Especializado en Linux/DevOps, RLVR con verificadores |
| ibm-granite/granite-4.0-h-tiny (base) | aproximadamente 1,7B | no disponible | no disponible en la informacion | Hugging Face | Modelo base sin el ajuste de MakuluLinux |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de un modelo base y de un corpus sintetico de multiples profesores, puede heredar sesgos de esos modelos.
- Riesgo de alucinacion: presente como en cualquier modelo de 1,7B; la model card enfatiza el rechazo honesto ante contexto faltante, pero no hay evaluacion independiente que lo confirme.
- Limitaciones de contexto: el entrenamiento usa MAX_LEN de 3072 tokens; no se documenta la ventana de contexto efectiva en inferencia.
- Limitaciones de idioma: no se declaran idiomas soportados; el corpus parece centrado en ingles tecnico.
- Restricciones de licencia: licencia lfm1.0 (etiquetada como "other"), que puede imponer condiciones al uso comercial; conviene revisar los terminos antes de desplegar en produccion.
- Caveats para produccion: el modelo es un ajuste de nicho con corpus pequeno (1.109 filas SFT); su robustez fuera de los dominios cubiertos (Linux, DevOps, Python) no esta verificada. Las metricas de la model card son de construccion del dataset, no de rendimiento final.

## Enlaces

- Hugging Face: https://huggingface.co/raymerjacque/Electra-Micro-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
- MakuluLinux (desarrollador): no disponible en la informacion proporcionada
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada
