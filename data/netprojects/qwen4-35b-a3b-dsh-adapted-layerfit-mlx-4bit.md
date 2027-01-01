# netprojects/Qwen4-35B-A3B-dsh-adapted-LayerFit-MLX-4bit

## Resumen

Qwen4-35B-A3B-dsh-adapted-LayerFit-MLX-4bit es una compilación cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B de Qwen, con el adaptador dsh de Harness Hub ya fusionado en los pesos, distribuida por NetProjects para Apple Silicon. El adaptador dsh ajusta el modelo base para funcionar como motor de DeepSeek Harness (`dsh`) en los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`). Al estar fusionado, no hace falta cargar ningún adaptador adicional.

El modelo conserva las capacidades del base: entrada de texto e imagen, tool calling y la cabeza MTP (multi-token prediction). La cuantización LayerFit mantiene en 8 bits las rutas siempre activas (atención, atención lineal, expertos compartidos y hyper-connections) y deja los expertos enrutados en 4 bits. El repositorio ocupa 35,2 GB.

Es relevante para desarrolladores que quieran ejecutar un modelo MoE de gran tamaño en Macs con Apple Silicon con un pipeline de agentes de código (Terminal-Bench, SWE-bench) sin servidores GPU dedicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con rutas de atención y atención lineal, hyper-connections y cabeza MTP |
| Parametros totales | 35B segun el nombre del modelo; recuento sin verificar en la model card |
| Parametros activos | 3B (A3B) segun el nombre del modelo; recuento sin verificar |
| Longitud de contexto | 262.144 tokens (valor configurado en el ejemplo de dsh) |
| Tipos de cuantizacion | 4 bits LayerFit (rutas siempre activas en 8 bits, expertos enrutados en 4 bits, tabla n-gram de 12,8 GB en 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (librería mlx), 35,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos. Incluye atención lineal combinada con atención estándar, hyper-connections y una cabeza MTP para decodificación especulativa. Sobre los pesos BF16 originales (revisión `e45bb952`, con pesos MTP actualizados) se fusionó el adaptador dsh de Harness Hub (revisión `fba17da0`), que entrena al modelo para actuar como back-end de DeepSeek Harness en niveles de esfuerzo bajo, alto y muy alto, con la búsqueda y descarga web desactivadas.

La cuantización LayerFit, receta propia de NetProjects, asigna más bits a las rutas sensibles según mediciones de sensibilidad y reduce los expertos enrutados a 4 bits. La tabla n-gram de 12,8 GB se cuantiza a 4 bits y puede mapearse en memoria. Según Harness Hub, medido sobre el modelo sin cuantizar con dsh 0.2.2-rc.1, el adaptador reduce entre un 33 % y un 41 % los tokens de salida por intento resuelto en `low` y `high` (Terminal-Bench 2.1 y SWE-bench Pro, 51 tareas más difíciles), aproximadamente un 10 % en `xhigh`, y entre un 11 % y un 24 % las llamadas a herramientas por intento resuelto. La precisión baja en dos de los seis ajustes: SWE-bench Pro en `low` (−7,3 puntos; intervalo del 95 % de −14,7 a −0,7) y Terminal-Bench 2.1 en `xhigh` (−6,1 puntos; −11,3 a −0,8).

## Capacidades

- Generación de texto y código.
- Entrada de imagen (pipeline image-text-to-text).
- Tool calling y function calling, con integración verificada en servidor oMLX.
- Uso como modelo de agente dentro de DeepSeek Harness (`dsh`) con razonamiento multi-paso y niveles de esfuerzo `low`, `high` y `xhigh`.
- Cabeza MTP incluida para decodificación especulativa.
- Modo de razonamiento ajustable por petición o como valor por defecto mediante `chat_template_kwargs`.
- Capacidades multilingües: no disponibles (idiomas no documentados).

## Casos de uso

- Agentes de programación locales en Mac: ejecutar `dsh headless` con un perfil que apunta a un servidor oMLX local; el adaptador está entrenado para tareas de Terminal-Bench y SWE-bench con menos tokens por intento resuelto.
- Asistencia de revisión de código en equipo pequeño: el contexto de 262.144 tokens permite pasar repositorios o ficheros largos junto con el historial de conversación sin troceado agresivo.
- Flujos de tool calling estructurados: el modelo emite llamadas a herramientas y consume sus resultados; los tests del autor validan un tool call completo con servidor oMLX.
- Análisis de capturas o diagramas: al aceptar imagen y texto, puede responder preguntas sobre pantallazos de errores o diagramas de arquitectura junto a texto de contexto.
- Despliegue sin red en estaciones de trabajo Apple Silicon: los pesos y el runner offline `run_qwen4.py` permiten trabajar con `HF_HUB_OFFLINE=1`, útil en entornos con datos sensibles.
- Punto de partida para ajuste o evaluación de agentes: al estar el adaptador dsh fusionado, se puede medir el comportamiento en `low`/`high`/`xhigh` sin gestionar capas LoRA aparte.

## Benchmarks y rendimiento

Resultados publicados por NetProjects para esta compilación MLX 4-bit frente a los pesos fusionados dsh en BF16, con los mismos token ids:

| Prueba | Tamano | Resultado | KL media (top-64) |
|---|---|---|---|
| Texto y código plano (24 ventanas) | 7.488 posiciones | 90,4 % mismo siguiente token | 0,044 |
| Respuestas de chat (12 prompts) | 451 posiciones | 92,7 % mismo siguiente token | 0,075 |
| Matemáticas (GSM8K, sin razonamiento) | 50 preguntas | 48 correctas | no disponible |

Resultados del adaptador sobre el modelo sin cuantizar (Harness Hub, dsh 0.2.2-rc.1), no medidos en esta compilación:

| Métrica | `low` / `high` | `xhigh` |
|---|---|---|
| Reducción de tokens de salida por intento resuelto | 33-41 % | ~10 % |
| Reducción de llamadas a herramientas por intento resuelto | 11-24 % | 11-24 % |
| SWE-bench Pro (precisión) | −7,3 puntos en `low` | sin intervalo significativo reportado |
| Terminal-Bench 2.1 (precisión) | sin intervalo significativo reportado | −6,1 puntos |

El autor indica que la prueba de matemáticas es pequeña y que las métricas KL no son comparables con las de la página GGUF. No se han publicado resultados completos de benchmarks (MMLU, HumanEval, GSM8K completo) en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 35,2 GB en 4 bits LayerFit MLX; VRAM/unified memory necesaria aproximadamente ese tamaño más overhead de contexto y caché.
- Plataforma: Apple Silicon; probado con oMLX 0.8.7 bajo Homebrew.
- En Macs pequeños, el autor indica que funcionan las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX para descargar a SSD y a memoria del sistema, a costa de velocidad; con contexto largo se necesita más memoria y recomienda reducir `contextWindow`.
- GPU CUDA (A100, H100, RTX 4090): no aplicable a este formato MLX; no disponible.
- Despliegue: servidor oMLX (`omlx serve`) o runner offline `run_qwen4.py` con dependencias `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`.
- Integración con dsh: perfil YAML con `contextWindow: 262144`, `maxTokens: 65536`, `supportsDeveloperRole: false`; dsh 0.2.2-rc.1 con Node 24.9 o superior.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-4bit (NetProjects) | 35B totales / 3B activos | no disponible | LayerFit MLX 4-bit | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-dsh-adapted (Harness Hub) | 35B totales / 3B activos | no disponible | BF16, con adaptador dsh | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (Qwen) | 35B totales / 3B activos | no disponible | BF16 original | no disponible en la información | Hugging Face |

Este build es el único de los tres con el adaptador dsh fusionado y cuantizado para Apple Silicon; el de Harness Hub requiere cargar el adaptador y no está cuantizado para MLX.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce divergencia respecto al BF16: 90,4 % de coincidencia en siguiente token en texto y código, 92,7 % en chat y 48/50 en GSM8K; no es equivalente al modelo completo.
- El adaptador baja la precisión en SWE-bench Pro en `low` (−7,3 puntos) y en Terminal-Bench 2.1 en `xhigh` (−6,1 puntos) frente al modelo base.
- Los surrogados de benchmark del adaptador se midieron sobre el modelo sin cuantizar y con búsqueda/descarga web desactivadas; no se han reproducido en esta compilación.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; como todo modelo generativo de código, puede emitir APIs inexistentes.
- Idiomas y cobertura multilingüe: no disponibles; el perfil de dsh de ejemplo solo declara `input: [text]` pese a soportar imagen.
- El contexto de 262.144 tokens exige memoria significativa en Apple Silicon; en equipos pequeños hay que reducir `contextWindow`.
- Requiere Apple Silicon y el runtime Qwen4 de oMLX; no es usable con vLLM, llama.cpp ni TGI en este formato.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del adaptador dsh de Harness Hub por separado.

## Enlaces

- https://huggingface.co/netprojects/Qwen4-35B-A3B-dsh-adapted-LayerFit-MLX-4bit
- https://huggingface.co/harness-hub/Qwen4-35B-A3B-dsh-adapted
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- https://github.com/internet-projects/layerfit
- https://github.com/jundot/omlx
- https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- https://www.npmjs.com/package/@deepseek-ai/dsh
- https://netprojects.com
