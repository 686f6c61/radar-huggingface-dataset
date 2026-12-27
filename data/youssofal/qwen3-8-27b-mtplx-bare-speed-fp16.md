# Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed-FP16

## Resumen

Qwen3.8-27B-MTPLX-Bare-Speed-FP16 es un empaquetado cuantizado a 4 bits en formato MLX del modelo Qwen/Qwen3.8-27B, preparado por el autor Youssofal para ejecutarse en Macs con Apple Silicon (M1 y M2) a traves de la libreria y aplicacion MTPLX. El modelo base es un transformer denso de 27.000 millones de parametros desarrollado por Qwen, con soporte de vision (pipeline image-text-to-text), tool calling y un cabezal de borrador propio para decodificacion especulativa multi-token. Su ventana de contexto nativa es de 262.144 tokens.

El pack ocupa 16,31 GB de descarga (el repositorio completo, 18,1 GB) y esta pensado para Macs de 32 GB de memoria o mas. La relevancia practica es que permite ejecutar localmente un modelo de 27B con vision y agentes de codigo (Claude Code, Codex, OpenCode, Pi, Hermes) en hardware Apple Silicon, empleando decodificacion especulativa verificada por el modelo completo para no degradar la distribucion de salida. La cuantizacion afecta a todas las matrices del modelo de lenguaje y del cabezal de borrador en grupos de 64, mientras que las normas, convoluciones y la torre de vision (333 tensores) se mantienen en FP16.

La licencia es Apache 2.0 y la libreria requerida es mtplx, con soporte de APIs compatibles con OpenAI y Anthropic en local (`127.0.0.1:8000`). No se han publicado resultados de benchmarks estandar ni datos de idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.8-27B) con cabezal de borrador para prediccion multi-token (decodificacion especulativa) |
| Parametros totales | 27.000 millones (27B, segun el modelo base; no hay recuento verificado de parametros del pack) |
| Parametros activos | No aplica: modelo denso, todos los parametros intervienen en cada token |
| Longitud de contexto | 262.144 tokens (nativa); en MTPLX el plan maximo de conversacion es de 77.824 tokens con 32 GB de memoria y de 262.144 tokens con 64 GB o mas |
| Tipos de cuantizacion | 4-bit en grupos de 64 para todas las matrices del LLM y del cabezal de borrador; FP16 para convoluciones, normas y torre de vision (333 tensores) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, formato MLX (libreria mtplx); repositorio de 18,1 GB, descarga de 16,31 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27.000 millones de parametros propiedad de Qwen, entrenado con capacidades de vision, razonamiento, codigo y tool calling. Al ser denso, todos los parametros se aplican en cada token, lo que lo hace mas lento que un modelo MoE del mismo tamano. Incorpora un cabezal de borrador propio que permite predecir hasta tres tokens por adelantado (multi-token prediction), y que el modelo completo verifica con la regla exacta de rechazo, de modo que la distribucion final de tokens no se altera.

Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) la informacion disponible no detalla datos. El pack de Youssofal aplica cuantizacion post-entrenamiento: las matrices del LLM y del cabezal de borrador se redondean a 4 bits en grupos de 64, mientras que las convoluciones, las normas y toda la torre de vision se mantienen en FP16. La calidad se mide frente al original en BF16 mediante divergencia KL media (0,0376 en textos de codigo) y la tasa de coincidencia en el token mas probable (top-1) no se ha medido para este pack concreto. Existe un modo opcional llamado S-Mode (`--s-mode`) que relaja la exactitud a cambio de velocidad y que esta desactivado por defecto.

## Capacidades

- Generacion de texto, razonamiento y codigo.
- Vision: lectura de capturas de pantalla, diagramas y fotos (pipeline image-text-to-text; la torre de vision se incluye completa en el pack).
- Soporte de tool calling y function calling.
- Compatible con agentes de codigo: Claude Code, OpenCode, Codex, Pi y Hermes.
- Razonamiento en varios pasos con niveles de esfuerzo configurables: low, medium y xhigh.
- Decodificacion especulativa con verificacion exacta (hasta tres tokens adelantados por el cabezal de borrador).
- Multilingue: no disponible (sin datos de idiomas en la informacion).
- APIs locales compatibles con OpenAI y Anthropic mediante `mtplx serve`.
- El muestreo por defecto es el de Qwen: temperatura 1,0, top-p 0,95, top-k 20.
- Conversaciones largas: la conversacion conserva el historial de lectura; el plan maximo alcanza 77.824 tokens con 32 GB y 262.144 tokens con 64 GB o mas.

## Casos de uso

- Asistente de programacion local: ejecutar Claude Code, Codex, OpenCode, Pi o Hermes contra el modelo en una Mac, con `mtplx start claude-code --model Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed-FP16` para descargar, arrancar y abrir el agente en una sola orden.
- Analisis de capturas de pantalla y diagramas: el modelo recibe imagen y texto y puede explicar o transcribir la informacion, gracias a que la torre de vision (333 tensores) se mantiene en FP16 dentro del pack.
- Automatizacion de agentes con tool calling: el soporte de function calling y de APIs compatibles con OpenAI permite integrarlo en flujos de agentes que invocan herramientas desde scripts locales en `127.0.0.1:8000`.
- Conversaciones largas sobre codigo o documentacion: con un plan de hasta 77.824 tokens en Macs de 32 GB y de hasta 262.144 tokens en 64 GB o mas, puede mantener contexto de repositorios o documentos extensos sin recortes.
- Inferencia local con privacidad: al ejecutarse sobre Apple Silicon mediante MLX/MTPLX, los datos y prompts no salen del equipo, lo que encaja en entornos donde no se permite el envio a APIs externas.
- Prototipado rapido y pruebas de calidad de cuantizaciones: el autor publica variantes con distinta agresion de cuantizacion (Bare Speed, Optimized Speed, Optimized Quality) con metricas de divergencia KL frente al BF16, lo que permite evaluar el compromiso calidad/espacio en un Mac de pruebas.
- Uso como servidor local multi-cliente: el modo `mtplx serve` expone las APIs de OpenAI y Anthropic y permite que varias herramientas (editores, agentes, scripts) consuman el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Si se proporcionan metricas del autor relativas a la calidad de la cuantizacion y del rendimiento en un equipo de prueba, aunque no del propio pack en M1/M2:

| Metrica | Valor | Notas |
|---|---|---|
| Tamano de descarga (Bare Speed FP16) | 16,31 GB | Redondeado a 4-bit |
| Divergencia KL media, textos de codigo | 0,0376 | Frente a Qwen original en BF16 |
| Divergencia KL media, textos mixtos | No medida | 2.389 muestras de codigo, prosa, JSON y otros lenguajes |
| Coincidencia top-1 (textos mixtos) | No medida | - |
| Tokens por segundo, tarea de codigo, esfuerzo medio | 65,2 | Medido con el gemelo BF16 en un M5 Max, MTPLX 2.7.0; este pack no se ha medido en M1/M2 |
| Tokens por segundo, respuestas de 34.000 y 37.000 tokens, esfuerzo maximo | 35,7 y 32,0 | Medido con el gemelo BF16 en un M5 Max |
| Tokens por segundo, respuesta de 52.740 tokens | 32,4 | Medido con el gemelo BF16 en un M5 Max |

## Requisitos de hardware

- Memoria recomendada: 32 GB o mas en Mac con Apple Silicon (M1 o M2); el pack esta especificamente pensado para M1 y M2. Para Macs M3/M4/M5 existe la variante sin sufijo FP16.
- Tamano del pack: 16,31 GB de descarga; el repositorio completo ocupa 18,1 GB.
- Plan de conversacion segun memoria: 77.824 tokens con 32 GB; 262.144 tokens con 64 GB o mas.
- No esta pensado para GPU de sobremesa (NVIDIA); no se han publicado estimaciones de VRAM CUDA en la informacion disponible.
- No se han medido M1 ni M2 con este pack; las cifras de velocidad publicadas (32 a 65,2 tokens/s) corresponden al gemelo BF16 en un M5 Max, que es mas rapido que cualquier M1 o M2.
- Opciones de despliegue: aplicacion MTPLX (https://mtplx.com), `mtplx start` con agentes compatibles (`claude-code`, `codex`, `opencode`, `pi`, `hermes`), y `mtplx serve` para exponer las APIs de OpenAI y Anthropic en `127.0.0.1:8000`. Instalacion por Homebrew (`brew install youssofal/mtplx/mtplx`) o `pip install mtplx`.
- Sistema operativo: macOS 14 o posterior y version actual de MTPLX.

## Comparativa con modelos similares

Comparativa con otras variantes del mismo modelo base (Qwen3.8-27B) empaquetadas por el mismo autor:

| Pack | Descarga | Cuantizacion | KL media (codigo) | KL media (mixtos) | Top-1 (mixtos) | Precio de memoria |
|---|---:|---|---:|---:|---:|---|
| **Bare Speed FP16 (este)** | 16,31 GB | 4-bit | 0,0376 | No medida | No medida | Minimo; para 32-36 GB |
| Optimized Speed FP16 | 20,70 GB | 4-bit, partes sensibles 8-bit | 0,0220 | 0,012 | 96,0 % | Intermedio; apretado en 32-36 GB |
| Optimized Quality FP16 | 29,97 GB | 8-bit | 0,00105 | 0,0005 | 99,3 % | Mayor; requiere 64 GB o mas |

Alternativas de otro tamano mencionadas en la model card para Macs de 16 a 31 GB: Ternary-Bonsai-2-27B-MTPLX-Optimized-Speed (mismo modelo en la mitad de memoria) y Qwen3.5-9B-MTPLX-Optimized-Speed-FP16. Para 36 GB o mas, MTPLX sugiere primero Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16. No hay datos de benchmarks estandar para comparar ninguno de ellos frente a este pack.

## Limitaciones y advertencias

- No hay benchmarks estandar publicados; las unicas metricas de calidad disponibles son divergencias KL frente al BF16, y para este pack concreto faltan las de textos mixtos y coincidencia top-1.
- No se ha medido el rendimiento en M1 ni M2: las cifras de velocidad son del gemelo BF16 en M5 Max. El comportamiento real en un MacBook Pro M1/M2 con 32 GB puede ser sustancialmente mas lento.
- La cuantizacion a 4 bits introduce desviacion respecto al modelo original (KL media de 0,0376 en codigo); si la exactitud es critica, considerar Optimized Speed FP16 u Optimized Quality FP16.
- Con 32 GB de memoria, el plan maximo de conversacion se limita a 77.824 tokens; el contexto completo de 262.144 tokens solo esta disponible con 64 GB o mas.
- La infranestructura depende de MTPLX y macOS 14+; no hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo base y los datos de entrenamiento pueden estar sujetos a terminos adicionales de Qwen no detallados en la informacion disponible.
- No se han publicado datos de idiomas soportados ni de sesgos; el riesgo de alucinacion no esta cuantificado.
- El modo S-Mode (relajacion de la verificacion especulativa) esta desactivado por defecto; usarlo cambia el comportamiento de calidad y debe decidirse conscientemente.

## Enlaces

- Hugging Face: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- MTPLX: https://mtplx.com
- Comparativa MTPLX: https://mtplx.com/compare/
- Variante Optimized Speed FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed-FP16
- Variante Optimized Quality FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality-FP16
- Variante Ternary Bonsai 2 27B: https://huggingface.co/Youssofal/Ternary-Bonsai-2-27B-MTPLX-Optimized-Speed
- Variante Qwen 3.5 9B FP16: https://huggingface.co/Youssofal/Qwen3.5-9B-MTPLX-Optimized-Speed-FP16
- Variante Qwen 4 35B-A3B: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16
