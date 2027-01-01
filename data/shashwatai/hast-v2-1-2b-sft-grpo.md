# shashwatai/Hast-v2.1-2B-SFT-GRPO

## Resumen

Hast v2.1-2B-SFT-GRPO es un modelo de lenguaje y visión de 2.214B parámetros (1.882B en el backbone lingüístico y 331.4M en un codificador ViT de 24 capas) desarrollado por el usuario shashwatai, ajustado a partir de Qwen/Qwen3.5-2B. Su propósito es actuar como agente de automatización de escritorio para Windows 11, traduciendo instrucciones en lenguaje natural a acciones concretas sobre el sistema operativo: atajos tipados, comandos de PowerShell 5.1, automatización de interfaz mediante UIA, llamadas a herramientas MCP y acciones de visión sobre pantalla.

La particularidad principal del modelo es su modo "zero-think": no genera etiquetas think, lo que reduce la longitud de salida (30.5 tokens de media frente a 60.8 en la versión v2.0) y la latencia en CPU. Se entrenó en dos fases: SFT con LoRA y posteriormente GRPO con 800 rollouts. El checkpoint publicado es un merge FP16 de 4.43 GB, con una variante GGUF de 1.35 GB y 15 matrices para ejecución local en CPU o portátiles de 8 GB.

Su relevancia radica en que propone un espacio de acciones estructurado y auditable para agentes de escritorio, con verificaciones de sintaxis PowerShell (AST) y métricas de retención de visión, todo bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 18 capas Gated DeltaNet + 6 capas Full Attention (ratio 3:1), más ViT de 24 capas |
| Parámetros totales | 2.214B (1.882B lenguaje + 331.4M ViT) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP16 (checkpoint principal), GGUF (release separada de 1.35 GB), NF4 con bitsandbytes (en ablación) |
| Idiomas soportados | Inglés (el autor menciona un split EN+Hinglish de 9.719 filas) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); GGUF en release separada |

## Arquitectura y entrenamiento

El backbone lingüístico combina 18 capas Gated DeltaNet con 6 capas de atención completa, con una tabla de embeddings compartida (tied) de 508.6M parámetros sobre un vocabulario de 248.320 tokens. El componente de visión es un ViT de 24 capas y 331.4M de parámetros, congelado durante el SFT de v2.1.

El ajuste se realizó en dos etapas. La primera fue SFT con LoRA (r=64, alpha=128) sobre las proyecciones de lenguaje, con DDP, 3 épocas y 1.050 pasos, alcanzando una mejor pérdida de validación de 0.4677 en la época 2 (selección temprana para evitar memorización; la época 3 bajó a 0.05-0.16). La segunda fue GRPO durante 100 pasos con 2 GPU, 4 rollouts por paso (800 rollouts totales) y lr=2e-5, manteniendo un 100% de formato válido en todos los pasos registrados; la recompensa media osciló entre 1.25 y 5.45, con alta varianza por el tamaño reducido del grupo.

El espacio de acciones se estructura en cuatro niveles: T1 con 15 atajos tipados y bloques de PowerShell 5.1 sin escapes; T2 con acciones UIA (`hand.uia`, `hand.type`, `hand.key`); T3 con MCP sobre 26 esquemas validados; y T4 con acciones de visión (`hand.zoom`, `hand.click`, `hand.rclick`, `hand.scroll`) más salidas de seguridad (`hand.exit` con 8 motivos: `done`, `not_found`, `disabled`, `occluded`, `unsafe`, `uac`, `zoom_out`, `clarify`). El conjunto de datos en inglés contiene 5.903 filas (5.604 de entrenamiento y 299 de validación), auditado contra 2.094 cmdlets de PowerShell 5.1 y con 2.788 bloques `SH:` sin fallos de AST ni etiquetas think residuales.

## Capacidades

- Generación de comandos PowerShell 5.1 sin escapes mediante bloques `SH:`, preservando filtros, pipes, regex y exclusiones.
- Atajos tipados para 15 operaciones del sistema (paquetes, zip, volúmenes, brillo, red, portapapeles, sistema, tema, energía, papelera, búsqueda, lectura, grep, sistema de archivos).
- Automatización de interfaz de usuario mediante UIA (acciones `hand.uia`, `hand.type`, `hand.key`).
- Llamadas a herramientas externas vía MCP (`hand.mcp(tool, args)`) con 26 esquemas validados.
- Control visual de pantalla: zoom, clic, clic derecho y desplazamiento, con retención de percepción visual medida en ScreenSpot-v2-Desktop (74.25%).
- Salidas de seguridad estructuradas para manejar condiciones anómalas (UAC, elemento oculto, petición de aclaración).
- Modo zero-think: inferencia directa sin cadena de razonamiento intermedia, lo que reduce tokens de salida y latencia.
- Soporte de conversación multi-turno (pipeline image-text-to-text).

## Casos de uso

- Automatización de tareas repetitivas en Windows 11: el modelo puede recibir instrucciones como "comprime la carpeta Descargas" y emitir un atajo `zip` o un bloque PowerShell validado, integrándose en scripts de mantenimiento local sin dependencia de un shell separado.
- Agentes de escritorio en portátiles de 8 GB: la variante GGUF de 1.35 GB permite ejecutar el modelo completamente en CPU, lo que lo hace viable para agentes locales de soporte que actúan sobre el escritorio del usuario sin enviar datos a la nube.
- Ejecución asistida de operaciones de red y energía: los atajos `net`, `power`, `sys` y `vol` permiten que un agente de administración consulte estado de red, ventile procesos o ajuste volumen y brillo mediante comandos directos con salida de pocos tokens.
- Orquestación de herramientas externas: con `hand.mcp(tool, args)` y 26 esquemas validados, el modelo puede actuar como planificador en pipelines donde cada paso delegado a un servidor MCP retorna resultado y decide la siguiente acción.
- Automatización de aplicaciones sin API: mediante UIA y controles de visión (clic, zoom, scroll), puede operar aplicaciones heredadas que no exponen interfaz programática, con salidas de seguridad para elementos ocultos o diálogos UAC.
- Asistente de diagnóstico y búsqueda en el sistema: las acciones `find`, `read` y `grep`, junto con PowerShell condicional, permiten consultar archivos y localizar comandos sin depender de cadenas de escape complejas.
- Generación de scripts de administración auditables: la evaluación con AST de PowerShell (98% de AST correcto en la comparación) sugiere su uso en pipelines que requieren validación sintáctica previa a la ejecución.

## Benchmarks y rendimiento

Los datos publicados corresponden a evaluaciones propias del autor sobre dos conjuntos: `sumit-s-nair/command-dataset` (`test.jsonl`, n=200) y `Hast-v2.1-Val-EN` (n=299), además de ScreenSpot-v2-Desktop (n=334) y una ablación NF4 con bitsandbytes (n=120 y n=334).

### Comparativa PowerShell nativa (n=200, `pwsh` AST)

| Modelo | Exact | Token F1 | Cmdlet Match | Cmdlet F1 | `pwsh` AST | Avg Toks | T4 Avg Lat | P90 Lat |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base-Qwen3.5-2B-NativePS | 0.50% | 29.97% | 18.50% | 39.51% | 91.50% | 42.5 | 2.253s | 3.982s |
| Hast-v2.0-2B (think ON) | 2.50% | 41.46% | 31.00% | 50.27% | 97.00% | 60.8 | 5.356s | 7.402s |
| Hast-v2.1-2B (zero-think) | 0.50% | 39.78% | 28.50% | 46.94% | 98.00% | 30.5 | 1.635s | 2.656s |

La diferencia frente a Base en `cmdlet_ok` es de +10.00 pp (McNemar exacto, p=0.0045) y en `pwsh_ast_ok` de +6.50 pp (p=0.0072). La versión 2.1 es 3.28 veces más rápida que la 2.0 y 1.38 veces más rápida que el Base.

### Validación y retención visual (FP16, `enable_thinking=False`)

| Benchmark | n | Métricas |
|---|---:|---|
| Hast-v2.1-Val-EN | 299 | Exact 37.12%, Verb 96.66%, Tier 97.99%, Syntax 99.67%, Safety 91.67%, Avg 23.8 tok, Lat 1.267s |
| command-dataset val_n150 | 150 | Exact 2.00%, F1 36.59%, Cmdlet 25.33%, AST 96.67%, Avg 26.1 tok, Lat 1.402s |
| ScreenSpot-v2-Desktop | 334 | 74.25% (Text 82.99%, Icon 62.14%, Parse 98.8%, Lat 2.075s) frente a Base 87.72% (-13.47 pp) |

### Ablación NF4 con bitsandbytes (1.816 MiB de VRAM, GPU)

| Arm | PS F1 (n=120) | PS Cmdlet | PS AST | PS Toks | PS Lat | SSv2 Hit (n=334) | SSv2 Text | SSv2 Icon | Parse OK |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| M1_NF4_DQ_NO_RL | 41.01% | 35.00% | 96.67% | 33.0 | 2.212s | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- Inferencia en FP16: checkpoint merge de 4,43 GB (4.426,56 MB en `model.safetensors`), lo que requiere aproximadamente 4,5-5 GB de VRAM o RAM más overhead de activaciones; cabe en GPU con 8 GB o más (RTX 3060 Ti 8 GB, RTX 4070, RTX 4090, A100, H100).
- Inferencia cuantizada en GPU: con bitsandbytes NF4 el autor reporta 1.816 MiB de VRAM en la ablación, lo que permite ejecutarlo en GPUs de 2-4 GB, incluidas consumer de gama baja.
- Inferencia en CPU: existe una release GGUF separada de 1.35 GB y 15 matrices (`shashwatai/Hast-v2.1-2B-GGUF-15Matrix`), diseñada para CPU local y portátiles de 8 GB de RAM.
- Despliegue: soporta transformers (safetensors), GGUF mediante llama.cpp/Ollama y cuantización NF4 vía bitsandbytes; no se menciona soporte de TGI ni vLLM en la información disponible.
- Latencia medida: 1.635s de media en T4 para PowerShell (n=200), 1.267s en Validación (n=299), 2.075s en ScreenSpot-v2-Desktop (n=334). No se han publicado cifras de throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hast v2.1-2B-SFT-GRPO | 2.214B (1.882B + 331.4M ViT) | No disponible | PS AST 98%, ScreenSpot-v2 74.25%, T4 lat 1.635s | MIT | Hugging Face + GGUF |
| Base-Qwen3.5-2B-NativePS | 2B (base) | No disponible | PS AST 91.50%, ScreenSpot-v2 87.72%, T4 lat 2.253s | No disponible | Hugging Face (modelo base) |
| Hast-v2.0-2B (think ON) | No disponible | No disponible | PS AST 97.00%, F1 41.46%, T4 lat 5.356s | No disponible | No disponible |

No se han encontrado otros agentes de escritorio Windows de tamaño similar en la información disponible.

## Limitaciones y advertencias

- Sesgos de enrutamiento: la distribución de verbos en el split inglés está desbalanceada (SH: 39.1%, exit 28.5%, atajos tipados combinados 4.9%), lo que puede favorecer la emisión de PowerShell frente a atajos tipados en operaciones simples.
- Degradación visual: la retención de ScreenSpot-v2-Desktop cae 13,47 pp respecto al modelo base (74,25% frente a 87,72%), especialmente en iconos (62,14%). No es adecuado como punto y haz visual de propósito general.
- Contaminación: el split inglés conserva 22 filas de `hinglish_voice_typos` y 15 de `hinglish_4tier_routing`, lo que introduce mezcla de idiomas en un modelo etiquetado solo en inglés.
- Sobreajuste: la pérdida de época 3 de SFT (0.05-0.16) y la selección de la época 2 indican riesgo de memorización si se continúa el entrenamiento más allá de 1.050 pasos.
- Riesgo de alucinación en comandos: el conjunto incluía 24 cmdlets inexistentes que fueron eliminados, pero el modelo puede generar comandos PowerShell plausibles y no existentes; se recomienda validación con `pwsh` AST antes de ejecución, como indica la propia metodología del autor.
- Licencia: MIT permite uso comercial, pero no se especifican obligaciones atributivas concretas en la información disponible.
- Contexto: no se ha publicado la longitud máxima de contexto; no es posible garantizar conversaciones multi-turno extensas.
- Cobertura de sistema operativo: diseñado específicamente para Windows 11 con PowerShell 5.1; los comandos no son portables a Linux o macOS (se documentaron y eliminaron fugas de rutas Unix en la curación).
- Descargas y adopción: 80 descargas y 2 likes en el momento de la consulta; no existe comunidad ni soporte conocido detrás del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/shashwatai/Hast-v2.1-2B-SFT-GRPO
- Release GGUF: https://huggingface.co/shashwatai/Hast-v2.1-2B-GGUF-15Matrix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluaciones PowerShell: https://huggingface.co/datasets/sumit-s-nair/command-dataset
