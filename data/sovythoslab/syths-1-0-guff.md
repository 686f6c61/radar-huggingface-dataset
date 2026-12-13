# sovythoslab/SYTHS-1.0-GUFF

## Resumen

SYTHS-1.0-GUFF (el nombre correcto del repositorio es `SYTHS-1.0-GGUF`, aunque el identificador de Hugging Face aparece como `GUFF`) es una colección de cuantizaciones GGUF del modelo `sovythoslab/SYTHS-1.0`, un ajuste fino mediante LoRA sobre la base Qwen3.5-2B de Alibaba Cloud. Lo desarrolla el usuario sovythoslab (fino ajustado por Mahmoud Yasser) y está orientado a conversación en árabe egipcio e inglés, pensado para ejecutarse localmente con llama.cpp.

El modelo resuelve el problema de desplegar un modelo bilingüe de árabe dialectal en hardware modesto: con 1.881.825.088 parámetros totales y cuantizaciones que van desde 0,99 GB (Q2_K) hasta 3,78 GB (BF16), cabe en equipos de consumo. La relevancia actual radica en su enfoque en árabe egipcio, un dialecto poco cubierto por los modelos generalistas, junto con una licencia Apache-2.0 permisiva.

El autor lo marca explícitamente como **preview**: el modelo puede repetirse, cometer errores factuales y aritméticos, inventar citas o enlaces y responder de forma incorrecta sobre su propia identidad. No se ha ejecutado ninguna evaluación de calidad ni medición de perplejidad sobre las cuantizaciones, y las capacidades de visión, tool calling y contexto largo no han sido probadas en formato GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B), ajuste fino LoRA |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos según Qwen (no probado en este fine-tune) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_K_S, Q4_K_M, Q5_0, Q5_K_S, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | Árabe (egipcio) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base `sovythoslab/SYTHS-1.0` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer de aproximadamente 1,88 mil millones de parámetros, sobre el que se aplicó un ajuste fino mediante LoRA para especializarlo en conversación en árabe egipcio e inglés. El adaptador LoRA se fusionó con los pesos bf16 de la base para producir el modelo completo en safetensors (`sovythoslab/SYTHS-1.0`), del cual se derivaron las cuantizaciones GGUF mediante `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El ajuste fino se realizó sobre conversaciones cortas, según indica el autor, y no se entrenó la torre de visión. Para la conversión se usaron los ficheros de tokenizador de `Qwen/Qwen3.5-2B` porque la configuración guardada nombraba una clase de tokenizador que el conversor no podía cargar; el vocabulario es el del modelo base. Los ficheros se convirtieron y probaron con la build `758aae5` de llama.cpp (10 de diciembre de 2026).

## Capacidades

- Generación de texto conversacional en árabe egipcio e inglés.
- Razonamiento básico y respuesta a preguntas, con calidad limitada por el tamaño de 2B.
- Capacidad de visión experimental mediante el proyector `mmproj-SYTHS-1.0-F16.gguf`, heredado de la torre de visión de la base; no entrenado en el fine-tune y no probado por el autor.
- Soporte de modo no-thinking y thinking heredado de Qwen3.5 (etiquetas think), aunque no se han validado en este fine-tune.
- Compatibilidad con endpoints OpenAI a través de `llama-server`.
- Soporte de tool calling no verificado en formato GGUF.

## Casos de uso

- Asistente conversacional en árabe egipcio para atención al cliente local: el modelo puede mantener diálogos multi-turno en dialecto, un registro poco cubierto por modelos generalistas, y desplegarse en servidores modestos con la cuantización Q4_K_M (1,29 GB).
- Chatbot embebido en aplicaciones móviles o de escritorio: con Q4_K_M o Q5_K_M cabe en memoria de dispositivos de gama media y puede servirse con `llama-server` en modo compatible con la API de OpenAI.
- Prototipado rápido de aplicaciones bilingües árabe-inglés: la licencia Apache-2.0 permite iterar sin restricciones comerciales y el tamaño reducido acelera los ciclos de prueba.
- Generación de respuestas en entornos con recursos limitados (Raspberry Pi, portátiles sin GPU): las cuantizaciones Q2_K y Q3_K_S (en torno a 1 GB) permiten ejecución en CPU.
- Filtrado y clasificación de texto en árabe dialectal: tareas de etiquetado o resumen simple donde la latencia importa más que la precisión factual.
- Base para experimentos de ajuste fino adicional: al ser un modelo pequeño y con licencia permisiva, sirve como punto de partida para especializaciones posteriores en dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ejecutó ninguna evaluación de calidad ni medición de perplejidad sobre ninguna de las cuantizaciones; la única prueba fue una conversación corta con Q4_K_M en `llama-cli` que generó texto en árabe.

## Requisitos de hardware

- VRAM estimada: el tamaño del fichero más el sobrecoste de ejecución, que crece con la longitud de contexto (no medido por el autor). Q4_K_M ocupa 1,29 GB; Q8_0, 2,01 GB; BF16, 3,78 GB.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM es suficiente para las cuantizaciones habituales (RTX 3060, RTX 4060, RTX 4090); en A100 o H100 el modelo queda sobredimensionado para el hardware.
- Cabe en GPU consumer: sí, en todas las cuantizaciones, incluidas Q8_0 y BF16 en tarjetas de 6 GB o más.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), `llama-mtmd-cli` para imágenes; requiere una build reciente que soporte la arquitectura Qwen3.5 (probado con `758aae5`). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles; no se midieron.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SYTHS-1.0-GGUF | ~1,88 B | 262.144 (no probado) | Apache-2.0 | GGUF en HF | Fine-tune de árabe egipcio, estado preview |
| Qwen3.5-2B (base) | ~1,88 B | 262.144 | Apache-2.0 | HF, safetensors y GGUF | Modelo base; multilingüe generalista, sin especialización dialectal |
| Alternativas de ~2B para árabe | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- Estado preview: el autor advierte de repeticiones, errores factuales y aritméticos, invención de citas o enlaces y respuestas incorrectas sobre su propia identidad (en la prueba rápida se identificó como desarrollador en lugar de como modelo de IA).
- Puede entrar en bucles con decodificación greedy; se recomienda muestreo con penalización de repetición y evitar `--temp 0`.
- El contexto largo (262.144 tokens teóricos) no se ha probado ni en los pesos originales ni en los GGUF; tratar entradas muy largas como no validadas.
- La visión es experimental: el proyector no se entrenó en el fine-tune y no se ha probado con imágenes.
- Tool calling y contexto largo no verificados en formato GGUF.
- Las cuantizaciones pequeñas (Q2_K, Q3_K_S) pierden calidad de forma notable; el autor desaconseja Q2_K salvo que el tamaño sea la prioridad.
- No se han publicado benchmarks ni mediciones de perplejidad; no hay evidencia cuantitativa de rendimiento.
- No está afiliado ni respaldado por el equipo de Qwen ni por Alibaba Cloud.
- Licencia Apache-2.0: permite uso comercial, pero la falta de evaluación de calidad desaconseja producción sin validación propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sovythoslab/SYTHS-1.0-GUFF
- Modelo base (safetensors): https://huggingface.co/sovythoslab/SYTHS-1.0
- Modelo original Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
