# olafuraron/bge-m3-safetensors

## Resumen

`olafuraron/bge-m3-safetensors` es un reempaquetado del modelo de embeddings multilingüe BGE-M3 desarrollado por el Beijing Academy of Artificial Intelligence (BAAI), publicado por el usuario olafuraron para su uso con la librería nativa Kjarni. No se trata de un modelo nuevo: los pesos son idénticos bit a bit a los del `pytorch_model.bin` original, y solo cambia el formato de empaquetado, que pasa a safetensors y elimina las cabezas sparse y multi-vector, el export ONNX y las imágenes. El objetivo es permitir la ejecución local de embeddings sin runtime de Python, servidor ni servicio en la nube.

El modelo subyacente, BGE-M3, es un encoder basado en XLM-RoBERTa con 567.754.752 parámetros (unos 568 millones) que proyecta textos de más de 100 idiomas a un mismo espacio denso de 1024 dimensiones. Admite entradas de hasta 8192 tokens, lo que lo hace adecuado para fragmentos largos, documentos completos o conversaciones extensas en tareas de recuperación y similitud semántica.

La relevancia de este repositorio es fundamentalmente práctica: ofrece los embeddings densos de BGE-M3 en safetensors con licencia MIT, integrables desde CLI, Python, Rust, C#, C++, Go y otros lenguajes a través de la librería Kjarni. Es una opción a considerar cuando se necesita similitud semántica multilingüe de calidad en entornos nativos o embebidos, y no se quiere depender de PyTorch ni de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa) |
| Parametros totales | 567.754.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | más de 100 idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 1024 |
| Pipeline | sentence-similarity |
| Libreria | kjarni |
| Modelo base | BAAI/bge-m3 |
| Tamano del repo | 2,3 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia XLM-RoBERTa, con 567.754.752 parámetros, que genera embeddings densos de 1024 dimensiones. Para la similitud densa, Kjarni toma la salida del primer token y la normaliza, replicando el procedimiento del modelo original; según la model card, las similitudes coinciden con las de transformers ejecutando el modelo original hasta cuatro decimales en los ejemplos probados.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo original; esos datos corresponden a la model card de BAAI/bge-m3, que este repositorio referencia pero no reproduce. La innovación técnica del empaquetado es la conversión a safetensors y la eliminación de las cabezas sparse (`sparse_linear.pt`) y multi-vector (`colbert_linear.pt`), del export ONNX y de las imágenes, conservando tokenizer y configuración originales sin cambios.

## Capacidades

- Generación de embeddings densos de texto de 1024 dimensiones para similitud semántica y búsqueda.
- Soporte multilingüe de más de 100 idiomas en un espacio vectorial compartido, lo que permite consultas en un idioma y recuperación en otro.
- Entradas de hasta 8192 tokens, aptas para documentos largos y contextos extensos.
- Cálculo de similitud coseno entre pares de textos mediante la API de Kjarni.
- Uso desde múltiples lenguajes: CLI, Python, Rust, C#, C++23 y Go.
- Ejecución local sin runtime de Python, servidor ni servicio en la nube.
- No incluye las capacidades sparse ni multi-vector (ColBERT) del modelo original, al haberse excluido esas cabezas del empaquetado.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica multilingüe: indexar un corpus en varios idiomas y recuperar documentos relevantes con consultas en otro idioma, aprovechando el espacio compartido de 1024 dimensiones y la ventana de 8192 tokens para fragmentos largos.
- Deduplicación y agrupación de documentos: calcular similitudes coseno entre textos para detectar duplicados o near-duplicates en pipelines de limpieza de datos, con ejecución local sin dependencias de Python.
- Sistemas de preguntas frecuentes y atención al cliente: emparejar la consulta del usuario con respuestas predefinidas mediante similitud, como muestra la model card con el ejemplo de restablecimiento de contraseña en alemán y español.
- RAG (retrieval-augmented generation): generar embeddings de fragmentos de documentación para alimentar un recuperador vectorial en aplicaciones de generación aumentada, usando la ventana de 8192 tokens para chunks amplios.
- Clasificación y clustering de textos: usar los embeddings como características de entrada para modelos downstream de clasificación de tickets, moderación o análisis de temática.
- Aplicaciones nativas o embebidas: integrar búsqueda semántica en aplicaciones de escritorio o servicios en Rust, C#, C++ o Go mediante la librería Kjarni, sin desplegar un servidor de inferencia.
- Moderación y detección de contenido similar: comparar mensajes entrantes contra una base de casos conocidos para señalar contenido repetido o variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio remite a la model card original de BAAI/bge-m3 para los benchmarks, pero no los reproduce. Los únicos datos numéricos aportados son ejemplos de similitud coseno: 0,944839 entre "How do I reset my password?" y "Wie setze ich mein Passwort zurück?", 0,939 con la versión en español y 0,493 con una pregunta no relacionada sobre horarios de tienda.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 2,3 GB en safetensors, por lo que en precisión completa se requiere un mínimo de aproximadamente 2,5-3 GB de memoria, con margen para activaciones y tokenizer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas consumer como RTX 3060, RTX 4060, RTX 4070 o superiores son suficientes. Para lotes grandes o alto throughput, A100 o H100 ofrecen más margen.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: librería Kjarni (CLI, Python, Rust, C#, C++, Go) con ejecución nativa local. No se documentan en la información disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| olafuraron/bge-m3-safetensors | 567.754.752 | 8192 | 1024 | MIT | Hugging Face, via Kjarni |
| BAAI/bge-m3 (original) | 567.754.752 | 8192 | 1024 | MIT | Hugging Face, transformers |
| Otros modelos de embeddings multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con el original BAAI/bge-m3: mismos pesos y misma licencia, pero este empaquetado solo incluye la salida densa, mientras que el original ofrece además modos sparse y multi-vector (ColBERT) y export ONNX. No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo incluye la cabeza densa: no están disponibles las funcionalidades sparse ni multi-vector del BGE-M3 original, lo que limita la recuperación híbrida.
- No es un modelo generativo: no puede producir texto, razonar ni ejecutar tool calling; su uso se restringe a embeddings y similitud.
- Riesgo de alucinación no aplicable en el sentido generativo, pero la similitud coseno puede producir falsos positivos en textos con solapamiento léxico sin relación semántica real.
- Sesgos: no se documentan en la información disponible; los sesgos del modelo original dependen de sus datos de entrenamiento, no descritos aquí.
- Idiomas: se declaran más de 100 idiomas, pero no se especifica el rendimiento por idioma ni la cobertura real.
- Licencia MIT, la misma que el original, permite uso comercial; conviene verificar los términos del modelo base BAAI/bge-m3 por si hubiera condiciones adicionales no recogidas en este repositorio.
- Dependencia de la librería Kjarni: el uso está orientado a esa librería nativa; no se documentan integraciones con otros runtimes de inferencia.
- Repositorio con pocas descargas (50) y sin likes, mantenido por un usuario individual no afiliado a BAAI; para producción conviene evaluar también el repositorio original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/olafuraron/bge-m3-safetensors
- Modelo original: https://huggingface.co/BAAI/bge-m3
- Paper: https://arxiv.org/abs/2402.03216
- Kjarni: https://kjarni.ai
- Repositorio Kjarni en GitHub: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Cliente Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
- Transformers: https://github.com/huggingface/transformers
- Licencia MIT: https://opensource.org/licenses/MIT
