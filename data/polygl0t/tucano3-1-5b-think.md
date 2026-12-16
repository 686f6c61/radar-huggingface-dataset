# Polygl0t/Tucano3-1.5B-Think

## Resumen

Tucano3-1.5B-Think es un modelo de lenguaje de 1.514.759.168 parámetros desarrollado por Polygl0t (Universidad de Bonn), especializado en razonamiento y conversación en portugués. Se trata de un ajuste fino (SFT seguido de optimización de preferencias con APO) del modelo base Tucano3-1.5B-Base, y genera de forma predeterminada una traza de razonamiento en portugués antes de emitir la respuesta final.

El modelo emplea una arquitectura transformer decoder-only (`Qwen3ForCausalLM`) con 28 capas, tamaño oculto de 2.048, MLP de 6.144, atención con 16 cabezas de consulta y 8 de clave/valor (GQA) en todas las capas, y una ventana de contexto de 32.768 tokens. Su principal rasgo diferencial es un tokenizador diseñado específicamente para portugués (51.440 tokens), lo que reduce el número de tokens necesarios para representar texto en ese idioma frente a tokenizadores genéricos.

Es relevante porque cubre un nicho poco atendido: modelos pequeños (1,5B) con razonamiento encadenado nativo en portugués, licencia Apache 2.0 y registros de entrenamiento publicados, lo que facilita su despliegue en hardware modesto y su auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3ForCausalLM`), 28 capas, hidden size 2.048, MLP 6.144, GQA (16 cabezas Q, 8 KV), head dim 128, atención completa en todas las capas |
| Parametros totales | 1.514.759.168 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (RoPE con escalado lineal, factor 4, `rope_theta` = 1.000.000) |
| Tipos de cuantizacion | BF16 (repo principal), FP8 (variante separada), GGUF en BF16, Q8_0 y Q4_K_M (variante separada) |
| Idiomas soportados | Portugués (principal), inglés, código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y FP8 en repositorios hermanos |

Datos adicionales: vocabulario de 51.440 tokens con embeddings de entrada/salida atados; precisión de entrenamiento BF16 con matmuls TF32; probado con `transformers>=5.14.0` y `vllm>=0.28.0`; plantilla de chat estilo ChatML (`<|im_start|>role` ... `<|im_end|>`); tokens especiales `<|im_start|>` (BOS, id 1), `<|im_end|>` (EOS, id 2), `<|pad|>` (id 49109), `<|unk|>` (id 0).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen3, con atención completa (no lineal ni híbrida) en las 28 capas y GQA para reducir el coste de memoria de la caché KV. La ventana de contexto se extiende a 32.768 tokens mediante escalado lineal de RoPE con factor 4 y `rope_theta` de 1.000.000. El tokenizador Tucano, de 51.440 tokens, está optimizado para portugués y se describe como más eficiente en ese idioma que tokenizadores alternativos.

El entrenamiento parte de Tucano3-1.5B-Base y consiste en dos fases: SFT sobre aproximadamente 3,1 millones de conversaciones de razonamiento (dataset `Polygl0t/gigaverbo-v3-sft`), seguido de optimización de preferencias con APO sobre aproximadamente 339.000 pares (`Polygl0t/gigaverbo-v3-preferences`). El razonamiento está activado por defecto: el prompt de generación termina en `<|im_start|>assistant\n` seguido de la etiqueta think de apertura, de modo que el modelo inicia la traza sin intervención del usuario, y no existe un interruptor para desactivarla. Los registros de entrenamiento y validación por paso están publicados en el directorio `logs/` del repositorio.

## Capacidades

- Generación de texto y conversación multi-turno en portugués e inglés, con plantilla ChatML.
- Razonamiento encadenado en portugués: la traza de razonamiento se escribe en portugués entre etiquetas think antes de la respuesta final.
- Seguimiento de instrucciones y tareas de razonamiento multi-paso.
- Generación de código (el modelo declara soporte de código como tercer dominio, junto a portugués e inglés).
- Tokenización eficiente de portugués gracias al tokenizador Tucano.
- Contexto extendido de 32.768 tokens para entradas largas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento desactivable en la información disponible.

## Casos de uso

- Asistente conversacional en portugués: atención al cliente o chat multi-turno con hasta 32.768 tokens de contexto, donde la traza de razonamiento en portugués permite auditar cómo llega el modelo a la respuesta.
- Razonamiento multi-paso en portugués: resolución de problemas matemáticos o lógicos con explicación intermedia visible, útil en entornos educativos donde se quiere mostrar el proceso.
- Generación y revisión de código en proyectos con documentación en portugués: el modelo cubre código además de portugués e inglés, y su tamaño de 1,5B permite ejecutarlo en local.
- Despliegue en hardware modesto: la variante GGUF Q4_K_M permite inferencia en CPU o en GPU de consumo mediante llama.cpp u Ollama, adecuada para prototipos y entornos sin GPU dedicada.
- Procesamiento de documentos largos en portugués: con 32.768 tokens de contexto se pueden resumir o extraer información de contratos, informes o artículos extensos.
- Evaluación e investigación en PLN para portugués: los registros de entrenamiento publicados y la licencia Apache 2.0 facilitan reproducir y auditar el ajuste fino.
- Servicio de inferencia con vLLM: la variante FP8 y el soporte de `vllm>=0.28.0` permiten servir el modelo con mayor throughput en GPUs con FP8 nativo.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación en BF16 sobre nueve benchmarks en portugués para la familia Tucano3 think (0.5B, 1.5B, 4B y 35B-A3B). Los datos disponibles en la información proporcionada solo incluyen la primera fila completa:

| Benchmark | 0.5B | 1.5B (este modelo) | 4B | 35B-A3B |
|---|---|---|---|---|
| BlueX | 29,35 | 45,62 | 64,81 | 81,08 |

El resto de filas de la tabla no está disponible en la información proporcionada. Los resultados están en porcentaje y el promedio es la media aritmética de los nueve benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,0 GB de pesos más la caché KV; el tamaño del repositorio es de 3,0 GB.
- VRAM estimada en GGUF Q4_K_M: alrededor de 1 GB de pesos, más caché KV y overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para BF16; para FP8, GPUs con soporte nativo de FP8 (por ejemplo, H100 o Ada Lovelace).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores en BF16, y en GPUs de gama más baja con cuantización Q4_K_M.
- Opciones de despliegue: Transformers (`transformers>=5.14.0`), vLLM (`vllm>=0.28.0`), llama.cpp y aplicaciones compatibles con GGUF (Ollama, entre otras); la model card menciona text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tucano3-1.5B-Think | 1,51B | 32.768 | Apache 2.0 | Razonamiento en portugués, tokenizador específico para portugués |
| Tucano3-1.5B-Base | 1,51B | 32.768 | Apache 2.0 | Modelo base sin ajuste de razonamiento |
| Tucano3-0.5B-Think | no disponible | no disponible | Apache 2.0 | Versión menor de la misma familia; BlueX 29,35 |
| Tucano3-4B-Think | no disponible | no disponible | Apache 2.0 | Versión mayor de la misma familia; BlueX 64,81 |

No se dispone de datos comparativos con modelos de otras familias (por ejemplo, Qwen3 o Llama) en la información proporcionada.

## Limitaciones y advertencias

- El razonamiento está activado por defecto y no hay interruptor para desactivarlo, lo que incrementa el número de tokens generados y la latencia en tareas simples.
- La traza de razonamiento se genera en portugués; en consultas en inglés puede resultar menos natural o menos eficiente.
- El modelo está orientado a portugués e inglés; su rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a modelos de 1,5B, especialmente en tareas de conocimiento factual.
- Los benchmarks publicados se limitan a nueve pruebas en portugués; no hay datos de evaluación en inglés ni de tareas de código en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar los términos del modelo base y de los datasets empleados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; su adopción en producción es aún incipiente.
- La versión BF16 requiere `transformers>=5.14.0` y `vllm>=0.28.0`; versiones anteriores pueden no ser compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Polygl0t/Tucano3-1.5B-Think
- Modelo base: https://huggingface.co/Polygl0t/Tucano3-1.5B-Base
- Variante FP8: https://huggingface.co/Polygl0t/Tucano3-1.5B-Think-FP8
- Variante GGUF: https://huggingface.co/Polygl0t/Tucano3-1.5B-Think-GGUF
- Dataset SFT: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-sft
- Dataset de preferencias: https://huggingface.co/datasets/Polygl0t/gigaverbo-v3-preferences
- Paper referenciado (arXiv:2603.03543): https://arxiv.org/abs/2603.03543
- Registros de entrenamiento: directorio `logs/` del repositorio en Hugging Face
