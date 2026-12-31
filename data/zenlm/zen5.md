# zenlm/zen5

## Resumen

Zen 5 (9B) es un modelo de lenguaje denso de 9.000 millones de parametros, multimodal (texto y vision), publicado por Hanzo AI, Inc. y Zoo Labs Foundation bajo el identificador `zenlm/zen5`. Se trata de una cuantizacion en 4 bits para Apple Silicon (formato MLX, `group_size=64`) derivada del checkpoint canonico en BF16 de 16 bits de `Qwen/Qwen3.5-9B`, que actua como modelo base.

El modelo resuelve el problema de ejecutar un LLM de 9B con ventana de contexto de hasta 262.144 tokens en hardware Apple Silicon con memoria unificada limitada: el peso cuantizado ocupa 9,36 GB repartidos en 4 shards `.safetensors`, frente a los 32,7 GB del repositorio completo. Su relevancia actual radica en que permite inferencia local de un modelo de contexto largo y capacidades multimodales sin GPU dedicada, usando `mlx-lm` o `hanzo-engine`.

La arquitectura subyacente es `Qwen3_5ForConditionalGeneration`, con 32 capas y un tamano oculto de 4.096. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (`Qwen3_5ForConditionalGeneration`), 32 capas, hidden size 4.096 |
| Parametros totales | 9B (denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 262.144 tokens |
| Tipos de cuantizacion | MLX affine 4-bit (`group_size=64`); checkpoint canonico en BF16 16-bit |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, 4 shards, 9,36 GB); libreria `mlx` |

## Arquitectura y entrenamiento

Zen 5 es una cuantizacion, no un entrenamiento desde cero: se obtiene a partir del checkpoint BF16 de `Qwen/Qwen3.5-9B` y se convierte a MLX affine 4-bit con `group_size=64`, generando 4 shards `.safetensors` con un peso total de 9,36 GB. La arquitectura base es un transformer denso de 32 capas y 4.096 de dimension oculta, con soporte multimodal de texto y vision (`Qwen3_5ForConditionalGeneration`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo fases de RLHF, DPO o ajuste fino adicional por parte de Hanzo AI o Zoo Labs Foundation. Tampoco se documentan innovaciones tecnicas propias mas alla de la cuantizacion MLX 4-bit. El repositorio incluye un fichero `SHA256SUMS` para verificacion de integridad de los pesos descargados.

## Capacidades

- Generacion de texto conversacional en ingles, chino y otros idiomas (etiqueta `multilingual`).
- Capacidades multimodales de texto y vision, segun la model card ("multimodal text + vision").
- Procesamiento de contexto largo: hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Generacion de codigo: la model card incluye un ejemplo de prompt para implementar una busqueda binaria determinista en Rust con tests unitarios.
- Etiquetas think: la model card no menciona explicitamente un modo de razonamiento con etiquetas think; no disponible.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo se ejecuta via `mlx-lm` o `hanzo-engine serve` con 9,36 GB de pesos en memoria unificada, lo que permite un asistente conversacional privado sin conexion a la nube en equipos con 16 GB o mas de RAM unificada.
- Analisis de documentos extensos: la ventana de 262.144 tokens permite resumir, extraer informacion y responder preguntas sobre contratos, informes o bases de codigo completas en una sola pasada, sin troceado agresivo.
- Generacion de codigo en local: el ejemplo oficial de la model card (busqueda binaria en Rust con tests) ilustra su uso para generar codigo y pruebas unitarias en un flujo de desarrollo sin enviar codigo propietario a servicios externos.
- Atencion al cliente multilingue: con soporte para en, zh y multilingue, puede gestionar conversaciones multi-turno en ingles y chino con contexto largo, reduciendo la perdida de informacion en hilos extensos.
- Procesamiento de imagenes con texto asociado: al ser multimodal texto + vision, puede describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas combinados con instrucciones textuales.
- Prototipado e investigacion en MLX: al estar cuantizado especificamente para el stack MLX de Apple, sirve como banco de pruebas para evaluar tecnicas de cuantizacion 4-bit, latencia y calidad en hardware Apple antes de desplegar en produccion.
- Verificacion de integridad en pipelines: el repositorio incluye `SHA256SUMS`, lo que facilita integrar la descarga y verificacion del modelo en scripts de aprovisionamiento reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada para inferencia: 9,36 GB solo de pesos en cuantizacion MLX 4-bit; con cache KV para contexto largo (hasta 262.144 tokens) el consumo crece de forma significativa, por lo que se recomienda margen adicional de memoria.
- GPU recomendadas: hardware Apple Silicon (serie M) con memoria unificada; el formato MLX esta disenado para chips Apple, no para GPU NVIDIA.
- Cabe en consumer hardware: si, en equipos Apple Silicon con memoria unificada suficiente (16 GB o mas como punto de partida razonable para contexto moderado; mas para contexto muy largo).
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `hanzo-engine serve --model zenlm/zen5`, y descarga via `hf download zenlm/zen5`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 5 (9B) | 9B denso | 262.144 tokens | MLX 4-bit | Apache 2.0 | Hugging Face (`zenlm/zen5`), libreria MLX |
| Qwen3.5-9B (modelo base) | 9B denso | No disponible en la informacion proporcionada | BF16 16-bit | Apache 2.0 | Hugging Face (`Qwen/Qwen3.5-9B`) |
| Alternativas de 9B en MLX 4-bit | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es con su propio modelo base `Qwen/Qwen3.5-9B`, del que Zen 5 hereda arquitectura, licencia y capacidades multimodales, diferenciandose por la cuantizacion MLX 4-bit y la reduccion de huella de 32,7 GB (repo completo) a 9,36 GB de pesos.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de calidad respecto al checkpoint BF16 original; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos de evaluacion de fidelidad en la informacion disponible.
- El soporte de idiomas documentado se limita a ingles, chino y la etiqueta generica "multilingual"; el rendimiento en castellano no esta verificado.
- La libreria declarada es `mlx`, por lo que el uso practico esta restringido a hardware Apple Silicon; no se documenta compatibilidad con CUDA ni con runtimes estandar como vLLM o llama.cpp.
- Aunque la licencia Apache 2.0 permite uso comercial, el repositorio incluye un fichero `NOTICE` con atribucion obligatoria al modelo base `Qwen/Qwen3.5-9B`; debe conservarse en redistribuciones.
- No hay informacion sobre tool calling, modo agente ni etiquetas think, por lo que no debe asumirse su disponibilidad en produccion sin verificacion previa.
- El modelo tiene 549 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- El recuento de parametros del repositorio figura como no verificado por Hugging Face; el tamano de 9B procede de la model card y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://huggingface.co/zenlm/zen5/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen5/raw/main/NOTICE
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zen LM: https://zenlm.io
- Zoo Network: https://zoo.network
