# TreyPrograms/Oscar-Pro-v1-GGUF

## Resumen

Oscar Pro v1 GGUF es un ajuste fino (fine-tune) de tipo LoRA del modelo base openbmb/MiniCPM5-2B, desarrollado por TreyPrograms y publicado en formato GGUF para su ejecución con llama.cpp. Se presenta como el nivel intermedio-alto de la familia Oscar v1, orientado a razonamiento y generación de código con un proceso multimodal simulado a partir de descripciones textuales.

El modelo tiene 2.000 millones de parámetros y se entrenó mediante LoRA (r=16) sobre 498 filas de datos que cubren código (92), razonamiento (200), multimodal (84), identidad (52), hechos (50) y general (20), durante 5 épocas con un entrenador propio en PyTorch puro ejecutado en Colab. Emplea formato de chat ChatML con etiquetas think prellenadas para el modo de razonamiento.

Su relevancia es limitada: se trata de un experimento personal con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación sobre idiomas. Resulta útil únicamente como ejemplo de fine-tune ligero de un modelo de 2B cuantizado a GGUF y ejecutable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de MiniCPM5-2B; detalles de la base no disponibles) |
| Parametros totales | 2B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de ejecución usa -c 2048) |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de openbmb/MiniCPM5-2B (licencia Apache 2.0, OpenBMB), un transformer de 2B parámetros. Sobre esa base se aplicó un ajuste LoRA con rango r=16 sobre 498 filas de datos: 200 de razonamiento, 92 de código, 84 de multimodal, 52 de identidad, 50 de hechos y 20 generales. El entrenamiento se realizó durante 5 épocas con un entrenador escrito a mano en PyTorch puro, sin usar las librerías transformers ni peft, y se ejecutó en Google Colab.

El formato de chat es ChatML y el modo de razonamiento emplea etiquetas think prellenadas. La parte "multimodal" del ajuste entrena al modelo para razonar sobre imágenes, tablas, diagramas y capturas de pantalla descritas en texto (observar, inferir, responder); el propio autor aclara que es un modelo de texto y no puede ver imágenes directamente. No se documentan innovaciones técnicas adicionales ni detalles del dataset de entrenamiento de la base.

## Capacidades

- Generación de texto y razonamiento en modo think con etiquetas prellenadas.
- Generación de código, según los datos de entrenamiento (92 filas de código).
- Razonamiento sobre descripciones textuales de imágenes, tablas, diagramas y capturas (multimodal simulado, no visión real).
- Reconocimiento de identidad y tier dentro de la familia Oscar v1.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el modo think y los datos de razonamiento lo orientan a ese uso.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Prototipado de asistentes de razonamiento en local: con 2B parámetros y cuantización Q6_K, el modelo puede ejecutarse en un portátil con llama.cpp para experimentar con cadenas de razonamiento en modo think sin depender de la nube.
- Generación de código en entornos con recursos limitados: su ajuste incluye 92 filas de código y puede integrarse en scripts de autocompletado o generación de fragmentos en una GPU de consumo.
- Análisis de tablas y diagramas descritos en texto: útil en pipelines donde un sistema previo convierte capturas o tablas a descripciones textuales y Oscar Pro razona sobre ellas (observar, inferir, responder).
- Evaluación de técnicas de fine-tune LoRA: sirve como caso de estudio reproducible de ajuste de un modelo de 2B con un entrenador casero en PyTorch y publicación en GGUF.
- Demostraciones educativas de cuantización: el repositorio incluye 14 variantes de cuantización (de F32 a Q1_0), lo que permite comparar calidad y tamaño en un mismo modelo.
- Chatbot de identidad y pruebas de comportamiento: el ajuste incluye 52 filas de identidad para que el modelo reconozca su tier y autor, útil en pruebas de personalización de asistentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en Q4_K_M, 2-2,5 GB en Q6_K (recomendado) y 4 GB en F16; los cálculos son estimaciones a partir de los 2B parámetros, no datos publicados.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; no se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (el autor muestra `llama-cli -hf TreyPrograms/Oscar-Pro-v1-GGUF:Q6_K -c 2048 -t 4 --jinja`); otras herramientas compatibles con GGUF como Ollama o LM Studio no están documentadas por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oscar Pro v1 GGUF | 2B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| openbmb/MiniCPM5-2B (base) | 2B | No disponible | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Otros fine-tunes GGUF de 2B | 2B | Variable | No disponible | Variable | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa cuantitativa con alternativas; la única referencia segura es el modelo base openbmb/MiniCPM5-2B, del que Oscar Pro v1 hereda arquitectura y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el ajuste con 498 filas es muy pequeño y puede reforzar patrones de identidad o estilo del autor.
- Riesgo de alucinación: alto, propio de un modelo de 2B con un ajuste ligero y sin datos de evaluación publicados.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada (el ejemplo usa 2048 tokens) y los idiomas soportados no están disponibles; el entrenamiento parece orientado al inglés.
- Multimodalidad simulada: el modelo no procesa imágenes reales; solo razona sobre descripciones textuales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe mantenerse la atribución a OpenBMB como base y a TreyPrograms como fine-tune.
- Caveats para producción: cero descargas y cero likes, sin benchmarks, sin pipeline declarado y con un entrenador casero; no es recomendable para producción sin evaluación propia. Las cuantizaciones Q2_0 y Q1_0 degradan la calidad según el propio autor ("quality suffers, for science").

## Enlaces

- Hugging Face: https://huggingface.co/TreyPrograms/Oscar-Pro-v1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio de llama.cpp (herramienta de ejecución mencionada): https://github.com/ggml-org/llama.cpp
