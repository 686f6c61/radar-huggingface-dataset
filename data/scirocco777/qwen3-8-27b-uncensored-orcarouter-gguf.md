# Scirocco777/Qwen3.8-27B-Uncensored-OrcaRouter-GGUF

## Resumen

Qwen3.8-27B-Uncensored-OrcaRouter-GGUF es una conversión y cuantización no oficial, publicada por el usuario Scirocco777, del modelo orcarouter/Qwen3.8-27B-Uncensored-FP8 (revisión fijada 21411e351948ec029617fa3c9833adcb2ad25da9). El repositorio agrupa en un único lugar el espejo FP8 byte a byte idéntico, un GGUF BF16 derivado del FP8 con su proyector multimodal BF16, cuatro cuantizaciones independientes de llama.cpp (Q8_0, Q6_K, Q5_K_M y Q4_K_M) y un compañero opcional de borrador especulativo MTP en Q8_0. No se realizó entrenamiento, ajuste fino, mezcla ni cambio de alineación en esta release.

El modelo subyacente es un Qwen3.8-27B dense de 27.320.697.856 parámetros, con arquitectura híbrida de atención (Gated DeltaNet lineal más atención completa), modalidad nativa visión-lenguaje, control flexible de razonamiento, tool calling y una cabeza MTP para decodificación especulativa. La variante OrcaRouter aplica abliteración (eliminación ortogonal de la dirección de rechazo en el residual stream) y cuantización block-FP8 offline con el mismo esquema que la versión oficial Qwen/Qwen3.8-27B-FP8, lo que permite servirla con la misma ruta de kernels de vLLM y un contexto declarado de 262.144 tokens.

Su relevancia es doble: por un lado, ofrece una ruta de ejecución local en llama.cpp para un modelo multimodal de 27B con contexto muy largo; por otro, documenta de forma explícita las limitaciones de la conversión FP8 a BF16 (no recupera los pesos previos al FP8) y el carácter opcional del artefacto MTP. El repositorio ocupa 177,5 GB e incluye todas las variantes en un solo lugar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (model_type: qwen3_5); híbrida: Gated DeltaNet lineal + atención completa; torre de visión |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | No aplica (modelo dense) |
| Longitud de contexto | 262.144 tokens (campo max_position_embeddings de la configuración fuente) |
| Tipos de cuantización | Block FP8 E4M3 (fuente), BF16 (GGUF padre), Q8_0, Q6_K, Q5_K_M, Q4_K_M (sin imatrix) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors (espejo FP8), GGUF (BF16 y cuantizados), proyector multimodal BF16, MTP Q8_0 |

## Arquitectura y entrenamiento

La arquitectura declarada en la configuración fuente es Qwen3_5ForConditionalGeneration, un transformer híbrido que combina capas de atención lineal Gated DeltaNet con capas de atención completa, e incorpora una torre de visión para entrada image-text-to-text. El modelo es dense, sin mezcla de expertos, y cuenta con una cabeza MTP (multi-token prediction) para decodificación especulativa. El modelo base Qwen3.8-27B incluye control flexible de pensamiento (etiquetas think), tool calling y capacidades multimodales nativas.

Esta release concreta no entrena ni ajusta nada: parte del checkpoint FP8 de orcarouter, lo convierte a BF16 para generar el GGUF padre (dividido en dos shards) y produce cuatro cuantizaciones independientes con llama.cpp, todas sin importance matrix. El compañero MTP es un borrador Q8_0 derivado de OrcaRouter y emparejado a la misma revisión fuente; los GGUF principales no incluyen MTP y funcionan con normalidad sin él. Los pines de llama.cpp documentados son 0d9ceae1e38291035605613ab41a8f5e693d6fcd para la release principal y ece963f41b0b02d7a0d61436ae365762c073a4c8 para la conversión y prueba del compañero MTP.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo de pensamiento flexible (etiquetas think) y control de esfuerzo.
- Tool calling y function calling.
- Razonamiento multi-paso y uso en flujos de agentes.
- Modalidad visión-lenguaje: entrada image-text-to-text mediante proyector multimodal BF16 incluido.
- Decodificación especulativa opcional mediante el compañero MTP Q8_0.
- Contexto largo de hasta 262.144 tokens según la configuración fuente.
- Compatibilidad con llama.cpp para ejecución local en GGUF.

## Casos de uso

- Investigación de mecanismos de rechazo y seguridad de IA: el modelo permite estudiar cómo se comporta un modelo abliterado frente a solicitudes que el Qwen3.8-27B original rechazaría, en experimentos controlados de interpretabilidad y red-teaming.
- Evaluación de robustez y jailbreaks: sirve como sujeto de pruebas para medir la eficacia de filtros, moderadores y capas de seguridad añadidas externamente, comparando respuestas antes y después de la abliteración.
- Procesamiento de documentos largos con imágenes: con 262.144 tokens de contexto y torre de visión, puede analizar informes extensos, contratos o expedientes que combinen texto y capturas, siempre que el runtime y la memoria lo permitan.
- Asistente técnico local con tool calling: integrado en llama.cpp, puede invocar funciones para consultar bases de datos, ejecutar cálculos o encadenar pasos en pipelines de automatización de escritorio.
- Generación de código y explicaciones técnicas en entornos aislados: útil para prototipado offline en inglés o chino, con la ventaja de no depender de APIs externas.
- Extracción estructurada de información multimodal: clasificación y resumen de imágenes con texto asociado (tickets, formularios, capturas) en flujos de investigación donde se acepte el riesgo de salidas sin filtros.
- Experimentos de decodificación especulativa: el compañero MTP Q8_0 permite medir ganancias de throughput en llama.cpp frente a la generación estándar de los GGUF principales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, un modelo dense de 27B en Q4_K_M suele requerir del orden de 16-18 GB de VRAM, en Q8_0 alrededor de 28-30 GB, y en BF16 más de 54 GB, siempre sumando el proyector multimodal y el contexto KV.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría esperar GPU de 24 GB o más para cuantizaciones bajas y A100/H100 para BF16 o contextos muy largos.
- Compatibilidad con GPU de consumo: no confirmada en la documentación; las cuantizaciones Q4_K_M y Q5_K_M son las candidatas razonables para GPU de consumo de 24 GB, sujeto a verificación con el runtime.
- Opciones de despliegue: llama.cpp (pines documentados), GGUF para Ollama o servidores compatibles; el espejo FP8 está pensado para la ruta de kernels de vLLM del modelo oficial. La inferencia alojada en Hugging Face está deshabilitada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-OrcaRouter-GGUF (este) | 27,3B dense | 262.144 | Texto + visión | Apache 2.0 | GGUF local, FP8, MTP opcional |
| Qwen/Qwen3.8-27B | 27B dense | 262.144 (según fuente) | Texto + visión | Apache 2.0 | Pesos oficiales y FP8 oficial |
| orcarouter/Qwen3.8-27B-Uncensored-FP8 | 27B dense | 262.144 (según fuente) | Texto + visión | Apache 2.0 | FP8 para vLLM |

La diferencia principal frente al Qwen3.8-27B oficial es la eliminación de la alineación de seguridad mediante abliteración y la disponibilidad de cuantizaciones GGUF para llama.cpp; frente al checkpoint FP8 de OrcaRouter, esta release añade el espejo byte a byte, el GGUF BF16, las cuatro cuantizaciones y el compañero MTP.

## Limitaciones y advertencias

- La abliteración elimina sustancialmente la alineación de seguridad: el modelo cumplirá solicitudes dañinas, ilegales o poco éticas que el original rechazaría, y carece de barreras internas significativas.
- Está declarado estrictamente para investigación legítima (interpretabilidad, seguridad, red-teaming, evaluación de robustez); no debe desplegarse a usuarios finales ni en producción sin capas propias de moderación y prevención de abuso.
- La conversión a BF16 no recupera los pesos previos al FP8 ni revierte la pérdida de información de la cuantización original; la precisión efectiva está limitada por el checkpoint FP8 de partida.
- El compañero MTP no es un modelo independiente y los GGUF principales no lo incluyen; su uso requiere el runtime y el pin de llama.cpp documentados.
- El contexto real utilizable y el comportamiento multimodal dependen del soporte del runtime, la memoria disponible, el proyector correspondiente y el cliente.
- Idiomas limitados a inglés y chino según la configuración fuente; el rendimiento en castellano no está documentado.
- Riesgo de alucinación no evaluado en la información disponible; al carecer de alineación, también aumenta el riesgo de contenido ofensivo o peligroso.
- Licencia Apache 2.0 heredada del modelo base, con la obligación de cumplir la legislación aplicable; los autores y uploaders declinan responsabilidad por el uso.
- El repositorio no ha validado de forma independiente las afirmaciones del publicador original (OrcaRouter) sobre la construcción del modelo.
- El repositorio ocupa 177,5 GB, lo que exige planificar el almacenamiento antes de la descarga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Scirocco777/Qwen3.8-27B-Uncensored-OrcaRouter-GGUF
- Modelo base directo: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-FP8
- Revisión fijada del modelo base: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-FP8/commit/21411e351948ec029617fa3c9833adcb2ad25da9
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Versión FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Repositorio de release citado en la model card: https://huggingface.co/chimingw/Qwen3.8-27B-Uncensored-OrcaRouter-GGUF
- Pin de llama.cpp para la release principal: https://github.com/ggml-org/llama.cpp/commit/0d9ceae1e38291035605613ab41a8f5e693d6fcd
- Pin de llama.cpp para la conversión y prueba del compañero MTP: https://github.com/ggml-org/llama.cpp/commit/ece963f41b0b02d7a0d61436ae365762c073a4c8
