# zeekay/zen6-nano-9b-mlx

## Resumen

Zen 6 Nano 9B · MLX 4-bit es una bifurcación de investigación personal (edición de Zach Kelling, zeekay) del modelo canónico `zenlm/zen6-nano-9b-mlx`, desarrollado originalmente por Hanzo AI y Zoo Labs Foundation. Se trata de un modelo de lenguaje denso de aproximadamente 9.000 millones de parámetros, empaquetado en MLX con cuantización afín de 4 bits (`group_size=64`) para ejecutarse sobre memoria unificada de Apple Silicon. Su ventana de contexto es de 262.144 tokens, lo que lo sitúa en la gama de modelos compactos de contexto muy largo.

El modelo se distribuye bajo licencia Apache 2.0 y cubre inglés, chino y multilingüe. Su relevancia radica en la combinación de un tamaño manejable en equipos de consumo con Apple Silicon (unos 6,4 GB de pesos en total) y una ventana de contexto muy amplia, útil para tareas de procesamiento de documentos extensos y agentes locales.

Al ser un fork personal con cero descargas y cero me gusta en el momento de la consulta, debe considerarse una edición secundaria: la referencia canónica es el repositorio base `zenlm/zen6-nano-9b-mlx`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso, 32 capas, dimensión oculta 4.096 (etiqueta `qwen3_5` en los tags) |
| Parámetros totales | ~9.000 millones (denominación del modelo); recuento exacto no verificado |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | MLX afín 4 bits, `group_size=64` |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX (1.275 tensores en 4 shards, 6.436.808.672 bytes); edición GGUF hermana disponible |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa de 32 capas con un tamaño de estado oculto de 4.096 y un máximo de 262.144 posiciones, según `config.json`. Sufre una cuantización afín de 4 bits en formato MLX con tamaño de grupo 64, lo que reduce la huella de memoria hasta aproximadamente 6,4 GB de pesos en cuatro shards de safetensors. Incluye una plantilla de chat (`chat_template.jinja`) y sumas de verificación SHA-256 publicadas para fijar revisiones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus, si hubo RLHF o DPO, ni sobre innovaciones técnicas concretas (atención lineal, decodificación especulativa, etc.). El modelo base declarado es `zenlm/zen6-nano-9b-mlx` y la relación es de ajuste fino (`finetune`); esta ficha corresponde a la variante cuantizada y rebautizada por zeekay.

## Capacidades

- Generación de texto y conversación multi-turno mediante plantilla de chat oficial.
- Contexto muy largo de 262.144 tokens para ingesta de documentos extensos.
- Capacidad multilingüe declarada (inglés, chino y otros idiomas).
- Uso local en Apple Silicon mediante MLX, con la alternativa de la edición GGUF para otros entornos.
- Compatible con la herramienta Hanzo Engine (`hanzo-engine serve`) y con `mlx_lm.generate`.
- No se ha declarado en la información disponible soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Procesamiento de documentos extensos en local: con 262.144 tokens de contexto, el modelo puede resumir, extraer entidades y responder preguntas sobre libros, contratos o informes largos sin fragmentación agresiva.
- Asistente de código en estación de trabajo Apple Silicon: se integra con `mlx_lm.generate` para autocompletado y explicación de código en un entorno sin GPU dedicada.
- Atención al cliente multilingüe en el dispositivo: la ventana amplia permite mantener conversaciones multi-turno con historial extenso en inglés y chino sin recortes frecuentes.
- Analítica de repositorios: ingestas completas de READMEs, issues y ficheros de configuración para responder preguntas sobre un proyecto concreto.
- Prototipado de investigación en MLX: la cuantización 4-bit y los pesos verificables con SHA-256 facilitan experimentos reproducibles en portátiles Apple.
- Análisis de documentos legales o técnicos bilingües (inglés-chino) en entornos con requisitos de privacidad, al ejecutarse completamente en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: ~6,4 GB solo de pesos en 4-bit; se recomienda prever por encima de 8 GB de memoria unificada para KV cache y overhead, dependiendo de la longitud de contexto.
- Plataforma objetivo: Apple Silicon (MLX). El modelo no está pensado para GPUs NVIDIA/AMD en su formato actual.
- Chip recomendados: Apple M1/M2/M3/M4 con al menos 16 GB de memoria unificada para uso cómodo con contextos medios; 32 GB o más para explotar ventanas muy largas.
- Despliegue: `mlx_lm.generate`, Hanzo Engine (`hanzo-engine serve -m zeekay/zen6-nano-9b-mlx --port 36900`), y edición GGUF hermana (`zenlm/zen6-nano-9b`) para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen6-nano-9b-mlx (esta edición) | ~9B | 262.144 | MLX 4-bit | Apache 2.0 | Hugging Face, 0 descargas |
| zenlm/zen6-nano-9b-mlx (canónico) | ~9B | 262.144 | MLX 4-bit | Apache 2.0 | Hugging Face (origen del fork) |
| zenlm/zen6-nano-9b (GGUF) | ~9B | 262.144 | GGUF | Apache 2.0 | Hugging Face |

No se dispone de información sobre modelos externos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Es un fork personal de investigación con cero descargas y cero me gusta: no hay evidencia pública de validación independiente.
- El recuento de parámetros (~9B) es una denominación del modelo, no una cifra verificada; no debe inferirse el tamaño de pesos ni la VRAM a partir de ella.
- Riesgo de alucinación no evaluado: no hay benchmarks publicados que los caractericen.
- La ventana de 262.144 tokens exige memoria adicional para el KV cache; el uso efectivo será menor en equipos con poca memoria unificada.
- El modelo está optimizado para MLX y Apple Silicon; su uso fuera de ese entorno requiere la edición GGUF hermana.
- Aunque la licencia es Apache 2.0 (permite uso comercial), se recomienda revisar el fichero NOTICE para atribuciones de terceros.
- No se ha declarado soporte de tool calling ni de razonamiento estructurado, por lo que no es adecuado para pipelines de agentes que dependan de esas capacidades sin validación previa.

## Enlaces

- Hugging Face (esta edición): https://huggingface.co/zeekay/zen6-nano-9b-mlx
- Modelo base canónico: https://huggingface.co/zenlm/zen6-nano-9b-mlx
- Edición GGUF hermana: https://huggingface.co/zenlm/zen6-nano-9b
- SHA256SUMS: https://huggingface.co/zenlm/zen6-nano-9b-mlx/raw/main/SHA256SUMS
- NOTICE: https://huggingface.co/zenlm/zen6-nano-9b-mlx/raw/main/NOTICE
- Licencia Apache 2.0: https://huggingface.co/zenlm/zen6-nano-9b-mlx/raw/main/LICENSE
- Sitio del autor: https://zeekay.io
- Blog del autor: https://blog.zeekay.io
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- zoo.network: https://zoo.network
