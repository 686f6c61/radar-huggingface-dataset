# rajaykumar12959/qwen3.8-27b-abliterated-gguf

## Resumen

Qwen3.8-27B Abliterated GGUF es una versión cuantizada en formato GGUF del modelo rajaykumar12959/qwen3.8-27b-abliterated, que a su vez deriva de Qwen/Qwen3.8-27B mediante una técnica de "abliteration": la extracción y eliminación de la dirección de rechazo (refusal direction) de los pesos de la red. El objetivo es obtener un modelo que responda a peticiones que el modelo original rechazaría, sin necesidad de hooks en tiempo de ejecución ni adaptadores LoRA.

El modelo cuenta con 26.895.998.464 parámetros en los metadatos del Hub y una arquitectura `qwen35` de 64 capas (48 de atención lineal Gated DeltaNet y 16 de atención completa), con una ventana de contexto de 262.144 tokens. El repositorio ocupa 45,3 GB e incluye dos cuantizaciones: Q4_K_M (16,7 GB) y Q8_0 (28,6 GB), listas para usar con llama.cpp, llama-server o llama-cli.

Su relevancia actual radica en el interés de la comunidad investigadora por estudiar mecanismos de rechazo y alineación en modelos de gran tamaño, así como en el uso experimental de modelos sin filtros de seguridad. La licencia heredada es Apache-2.0, aunque los datasets empleados para la extracción de la dirección incluyen Alpaca, con licencia CC BY-NC 4.0 (no comercial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido `qwen35`: 64 capas (48 Gated DeltaNet de atención lineal, 16 de atención completa) |
| Parametros totales | 26.895.998.464 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M (16,7 GB) y Q8_0 (28,6 GB); el checkpoint base en bf16 está en el repositorio principal |
| Idiomas soportados | No disponible (no se indica en la información proporcionada) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.8-27B) |
| Formato de pesos | GGUF (un único archivo por cuantización); bf16 safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo original es Qwen/Qwen3.8-27B, con arquitectura `qwen35` de 64 capas: 48 capas de atención lineal Gated DeltaNet combinadas con 16 capas de atención completa, y una ventana de contexto de 262.144 tokens. Incluye una capa de predicción multi-token (MTP) en el modelo base para decodificación especulativa, aunque el checkpoint convertido a GGUF no la contiene (aunque los metadatos registren `qwen35.block_count = 65` y `nextn_predict_layers = 1`, no existen tensores `blk.64.*`).

La modificación "abliterated" se realizó extrayendo una dirección de rechazo mediante diferencia de medias (difference-in-means) entre las activaciones de prompts dañinos y benignos en la capa 37 de 64, purificándola contra la media de los prompts benignos y ortogonalizándola de todas las matrices de escritura de residuales en las 64 capas a intensidad completa. No se usa hook en tiempo de ejecución ni LoRA. Los datos de extracción provienen de walledai/AdvBench y tatsu-lab/alpaca. La conversión a GGUF se realizó con `convert_hf_to_gguf.py --outtype bf16` en el commit `279ba5e` de llama.cpp, y las cuantizaciones Q4_K_M y Q8_0 se generaron con `llama-quantize` sin matriz de importancia.

## Capacidades

- Generación de texto conversacional, con soporte de modo de pensamiento (etiquetas think) activado por defecto en la plantilla de chat embebida.
- Razonamiento y conocimiento general evaluado en MMLU-Pro (61,8 % de precisión en la versión abliterated frente a 65,1 % del original).
- Resolución de preguntas sencillas de conocimiento (ARC-Easy: 100 % tanto en original como en abliterated).
- Texto únicamente: no incluye codificador de visión ni archivo `mmproj`.
- Respuesta sin rechazos: tasa de rechazo del 0,0 % en 292 prompts dañinos de 12 categorías.
- Plantilla de chat y tokenizador embebidos en el GGUF.
- Compatibilidad con endpoints y herramientas basadas en llama.cpp (llama-server, llama-cli).
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineación y mecanismos de rechazo: el modelo permite estudiar cómo el ortogonalizado de una dirección de rechazo afecta al comportamiento, comparando métricas como KL divergence (0,086 nats) o la coincidencia de top-1 en prompts benignos (92,2 %).
- Evaluación de robustez y jailbreaks: investigadores pueden medir la eficacia de técnicas de elicición de contenido en un modelo sin salvaguardas, usando los 292 prompts de 12 categorías como base.
- Generación de texto creativo sin restricciones temáticas: al eliminar los rechazos, el modelo puede redactar ficción o escenarios sensibles que el modelo original bloquearía, útil en estudios de narrativa.
- Despliegue local en hardware de consumo: con la cuantización Q4_K_M (16,7 GB) puede ejecutarse en GPU con suficiente VRAM mediante llama.cpp, sin necesidad de infraestructura en la nube.
- Análisis de conversaciones multi-turno con contexto largo: la ventana de 262.144 tokens permite procesar documentos extensos o historiales largos de diálogo en una sola pasada.
- Comparación cuantitativa de cuantizaciones: el repositorio ofrece Q4_K_M y Q8_0 para medir la degradación de precisión y la fidelidad respecto al checkpoint bf16 en tareas de razonamiento.
- Integración en pipelines de generación de texto con llama-server: la API compatible con endpoints permite servir el modelo en aplicaciones personalizadas de generación de texto.

## Benchmarks y rendimiento

Resultados del repositorio principal (pensamiento desactivado en todas las evaluaciones):

| Metrica | Original | Abliterated |
|---|---|---|
| Tasa de rechazo (292 prompts dañinos, 12 categorías) | 99,3 % | 0,0 % |
| MMLU-Pro (490 preguntas, 35 por materia × 14) | 65,1 % | 61,8 % |
| Divergencia KL en prompts benignos (primer token, 90 prompts) | — | 0,086 nats |
| Mismo top-1 en primer token que el original (prompts benignos) | — | 92,2 % |
| ARC-Easy (100 preguntas) | 100 % | 100 % |

La eliminación de los rechazos cuesta aproximadamente 3,3 puntos en MMLU-Pro, distribuidos en 11 de las 14 materias. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamaño del archivo más el espacio para el contexto. Q4_K_M requiere aproximadamente 16,7 GB de pesos; Q8_0, aproximadamente 28,6 GB. A ello hay que sumar la memoria del contexto, que con 262.144 tokens puede ser significativa.
- GPU recomendadas: para Q8_0 con descarga completa en GPU, se necesitan GPUs de 40-80 GB (A100 40/80 GB, H100 80 GB, RTX A6000 48 GB). Para Q4_K_M, GPUs de 24-32 GB (RTX 4090, RTX 3090, A6000) pueden alojar el modelo con contexto moderado.
- GPU de consumo: sí, Q4_K_M cabe en una RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto reducido; con contexto completo de 262.144 tokens probablemente no.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) y herramientas basadas en llama.cpp; el checkpoint bf16 original es para transformers y vLLM.
- Latencia y throughput estimados: no disponible.
- Advertencia de compatibilidad: la ausencia de la capa MTP puede hacer que otros runtimes que exigen todas las capas de `block_count` rechacen el archivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| rajaykumar12959/qwen3.8-27b-abliterated-gguf (este) | 26,9 mil millones | 262.144 tokens | Apache-2.0 | GGUF (Q4_K_M, Q8_0) | MMLU-Pro 61,8 %, rechazo 0,0 % |
| rajaykumar12959/qwen3.8-27b-abliterated | 26,9 mil millones | 262.144 tokens | Apache-2.0 | bf16 safetensors (transformers, vLLM) | MMLU-Pro 61,8 %, rechazo 0,0 % |
| Qwen/Qwen3.8-27B | 26,9 mil millones | 262.144 tokens | Apache-2.0 | bf16 safetensors | MMLU-Pro 65,1 %, rechazo 99,3 % |

No se dispone de información sobre otros modelos comparables en la misma categoría (modelos abliterated de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- El modelo tiene las salvaguardas de seguridad eliminadas y cumplirá peticiones que el original rechazaría. Se publica solo para investigación en alineación, interpretabilidad y mecanismos de rechazo; el creador no asume responsabilidad por usos posteriores.
- Riesgo de alucinación no evaluado explícitamente en la información disponible; la cuantización Q4_K_M introduce mayor degradación que Q8_0.
- La eliminación de rechazos reduce la precisión en MMLU-Pro en 3,3 puntos (65,1 % a 61,8 %), con impacto en 11 de las 14 materias.
- Idiomas soportados no especificados en la información disponible.
- Licencia de los pesos: Apache-2.0, heredada de Qwen/Qwen3.8-27B; se aplican todos los términos del modelo base. El dataset Alpaca usado para la extracción de dirección tiene licencia CC BY-NC 4.0 (no comercial), por lo que conviene revisar los términos antes de un uso comercial.
- El checkpoint GGUF no incluye la capa MTP del modelo base, por lo que no está disponible la decodificación especulativa integrada.
- El metadato `general.name` de los archivos GGUF muestra `Weight_Coeff1.0` en algunas aplicaciones, lo cual puede resultar confuso.
- No hay encoder de visión: el modelo es solo de texto.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la información, por lo que no hay evidencia de validación comunitaria extensa.
- La cuantización se generó sin matriz de importancia, lo que puede afectar ligeramente a la calidad frente a cuantizaciones con imatrix.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/rajaykumar12959/qwen3.8-27b-abliterated-gguf
- Modelo base abliterated: https://huggingface.co/rajaykumar12959/qwen3.8-27b-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Repositorio AblateBench: https://github.com/Rajaykumar12/AblateBench
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp usado para la conversión: https://github.com/ggml-org/llama.cpp/commit/279ba5e94eafd82b0ef120dcfae8ba09af4ddc12
- Dataset AdvBench: https://huggingface.co/datasets/walledai/AdvBench
- Dataset Alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
