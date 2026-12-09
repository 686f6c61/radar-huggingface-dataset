# nvidia/Nemotron-3.5-Rerank-8B-NVFP4

## Resumen

Nemotron-3.5-Rerank-8B-NVFP4 es la versión cuantizada en NVFP4 del reranker multimodal Nemotron-3.5-Rerank-8B-BF16, desarrollado por NVIDIA. Se trata de un cross-encoder que recibe un par consulta-documento y emite un logit crudo de relevancia: cuanto mayor es el valor, más pertinente resulta el documento para la consulta. El documento puede ser texto, una imagen de página o ambos, incluyendo gráficos, tablas e infografías, lo que lo sitúa en el terreno del reranking para pipelines de RAG visual.

El modelo se construye sobre una torre de lenguaje Ministral3 de 8B en modo bidireccional, un codificador visual basado en Pixtral y una cabeza de puntuación lineal. Con 8.381.159.424 parámetros y una ventana de contexto de 32.768 tokens, está pensado para la segunda fase de recuperación: un embedding multimodal denso devuelve candidatos y este reranker los reordena con mayor precisión antes de pasarlos al generador.

Su relevancia actual reside en dos factores. Por un lado, la cuantización NVFP4 aplicada a pesos y activaciones de las capas lineales reduce el coste de despliegue manteniendo el formato compressed-tensors compatible con vLLM. Por otro, la cobertura multilingüe es amplia: 34 idiomas evaluados en recuperación de texto y 18 en recuperación de imagen, con licencia OpenMDW-1.1 que permite uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder: codificador visual Pixtral + torre de lenguaje Ministral3 bidireccional + cabeza de puntuación lineal |
| Parámetros totales | 8.381.159.424 (8,38B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | NVFP4 (pesos y activaciones de capas lineales), formato compressed-tensors; existe checkpoint BF16 sin cuantizar |
| Idiomas soportados | Multilingüe; 34 idiomas evaluados en texto (en, ar, as, bn, bg, zh, da, nl, fi, fr, de, hi, Hinglish, id, it, ja, ko, ms, mr, ne, no, fa, pt, ro, ru, es, sw, sv, ta, te, th, uk, ur, vi) y 18 en imagen |
| Licencia | OpenMDW-1.1 (modelo base Ministral-3-8B-Instruct-2512-BF16 bajo Apache 2.0) |
| Formato de pesos | safetensors con compressed-tensors (NVFP4); checkpoint BF16 disponible por separado |
| Entrada | Texto (string) e imagen RGB; por defecto `longest_edge` de 1.120 px, ampliable a 1.540 px |
| Salida | Lista de floats (logits de relevancia) |
| Librería de despliegue | vLLM |
| Tamaño del repositorio | 5,5 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema de cross-encoder: la consulta y el documento se procesan conjuntamente y la cabeza lineal produce un único logit de relevancia, en lugar de comparar embeddings independientes como haría un bi-encoder. La torre de lenguaje es una variante bidireccional de Ministral3, lo que permite que cada token atienda al contexto completo del par consulta-documento. El codificador visual deriva de Pixtral y procesa imágenes de página con resolución configurable, de modo que el modelo puede razonar sobre texto renderizado, tablas y gráficos dentro de la misma secuencia.

La cuantización NVFP4 se aplica únicamente a pesos y activaciones de las capas lineales, tanto en la torre de lenguaje como en el codificador visual, y el checkpoint se distribuye en formato compressed-tensors para su carga eficiente en vLLM. El modelo base BF16 se construye a partir de Ministral-3-8B-Instruct-2512-BF16. La información disponible no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; estos datos deben consultarse en el informe técnico.

## Capacidades

- Puntuación de relevancia consulta-documento mediante logit crudo, apta para reordenar listas de candidatos.
- Reranking multimodal: acepta documentos de solo texto, solo imagen o combinación de ambos.
- Recuperación de documentos visuales con gráficos, tablas e infografías (visual-document-retrieval).
- Cobertura multilingüe amplia: 34 idiomas en texto y 18 en imagen, incluyendo Hinglish en la evaluación de texto.
- Integración en pipelines de RAG clásicos y de RAG visual agéntico.
- Compatible con vLLM para servir el checkpoint NVFP4 en producción.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso por sí mismo; su función es puntuar pares.

## Casos de uso

- Reranking en RAG textual: tras una primera fase de recuperación densa con un embedding, el modelo reordena los candidatos y eleva la precisión de los documentos que llegan al generador, reduciendo respuestas basadas en contexto irrelevante.
- RAG sobre documentos escaneados: informes, facturas o contratos en PDF se procesan como imágenes de página y el modelo puntúa su relevancia frente a la consulta sin necesidad de OCR previo.
- Búsqueda en documentación técnica con tablas y gráficos: permite localizar la página exacta de un manual que contiene una tabla de especificaciones o un diagrama relevante para la pregunta.
- Atención al cliente multilingüe: con cobertura en 34 idiomas, puede reordenar artículos de ayuda y FAQs en el idioma del usuario dentro de un sistema de soporte automatizado.
- Pipelines de RAG visual agéntico: un agente puede invocar el reranker para validar si una captura de pantalla o infografía recuperada responde realmente a la consulta antes de continuar el razonamiento.
- Búsqueda semántica empresarial: indexación de un corpus mixto de texto e imágenes (presentaciones, wikis internas) con una etapa de reranking que prioriza los resultados más pertinentes.
- Filtrado de candidatos en sistemas de preguntas y respuestas sobre literatura científica: reordena fragmentos y figuras de artículos según su relevancia para la pregunta formulada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al informe técnico (arXiv:2612.02850) para los detalles de evaluación.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 5,5 GB en NVFP4, por lo que la inferencia requiere del orden de 6-8 GB de VRAM para pesos, más memoria para activaciones y el procesamiento de imágenes a 1.120-1.540 px de lado mayor.
- GPU recomendadas: NVIDIA A100, H100 y L40S para despliegues de producción; el modelo está optimizado para hardware NVIDIA con CUDA.
- GPU de consumo: al tratarse de NVFP4, la inferencia eficiente requiere GPUs con soporte para ese formato (familia Blackwell, como RTX 50xx); en arquitecturas anteriores el checkpoint NVFP4 no es la opción adecuada y conviene usar la variante BF16.
- Opciones de despliegue: vLLM es la librería indicada por el autor; el formato compressed-tensors está pensado para ese runtime. No se documenta soporte de llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Rerank-8B-NVFP4 | 8,38B | 32.768 tokens | Texto + imagen | OpenMDW-1.1 | Hugging Face, vLLM |
| Nemotron-3.5-Rerank-8B-BF16 | 8,38B | 32.768 tokens | Texto + imagen | OpenMDW-1.1 | Hugging Face |
| Nemotron-3.5-Rerank-1B-NVFP4 | 1B (no confirmado en detalle) | No disponible | Texto + imagen | OpenMDW-1.1 | Hugging Face |
| Nemotron-3.5-Rerank-1B-BF16 | 1B (no confirmado en detalle) | No disponible | Texto + imagen | OpenMDW-1.1 | Hugging Face |

La información disponible solo permite comparar con las otras variantes de la misma familia. No se han proporcionado datos de benchmarks ni especificaciones de rerankers de otros fabricantes para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo generativo: solo emite logits de relevancia; requiere un sistema de recuperación previo que aporte los candidatos.
- Riesgo de falsos positivos y negativos en la puntuación: un logit alto no garantiza que el documento contenga la respuesta, solo que es relevante para la consulta.
- La ventana de contexto de 32.768 tokens limita el tamaño del par consulta-documento; documentos muy largos deben fragmentarse.
- La resolución de imagen por defecto (1.120 px de lado mayor) puede perder detalle en documentos densos; se puede subir a 1.540 px a costa de más memoria y latencia.
- Idiomas evaluados: 34 en texto y 18 en imagen; otros idiomas pueden funcionar pero no están validados.
- Licencia OpenMDW-1.1: permite uso comercial, pero conviene revisar sus términos completos antes de desplegar; el modelo base Ministral se rige por Apache 2.0.
- El checkpoint NVFP4 depende de hardware NVIDIA con soporte para ese formato; en GPUs anteriores puede degradarse el rendimiento o no ser compatible.
- No se han publicado métricas de sesgo ni de robustez en la información disponible; en producción conviene monitorizar la calidad del ranking por dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-NVFP4
- Modelo base BF16: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16
- Variante 1B BF16: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-BF16
- Variante 1B NVFP4: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-NVFP4
- Informe técnico: https://arxiv.org/abs/2612.02850
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Licencia Apache 2.0 (modelo base Ministral): https://www.apache.org/licenses/LICENSE-2.0.txt
- Modelo base Ministral-3-8B-Instruct-2512-BF16: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
