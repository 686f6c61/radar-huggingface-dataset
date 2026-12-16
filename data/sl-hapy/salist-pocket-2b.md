# sl-hapy/Salist-Pocket-2B

## Resumen

Salist Pocket 2B es un modelo multimodal de tipo image-text-to-text desarrollado por Salist Labs (sl-hapy), orientado a la ejecución completamente offline en dispositivos móviles y de escritorio, con especial foco en el idioma persa (farsi) y el inglés. Con 1.881.825.088 parámetros reales según los metadatos del Hub (el autor lo describe como un modelo de 2.2B), combina comprensión de imagen a 512x512, modo de razonamiento con etiquetas think y soporte de tool calling en un único paquete distribuido en formato GGUF y LiteRT-LM.

Su relevancia radica en la combinación de tres factores poco habituales: es el primer modelo persa publicado en formato LiteRT-LM según el autor, emplea una arquitectura de atención híbrida con 24 capas (18 GDN y 6 de atención completa), y está diseñado para inferencia on-device sin conexión. El vocabulario declarado es de 248.000 tokens y la ventana de contexto de 262.000 tokens, lo que permite conversaciones multi-turno y procesamiento de documentos largos en hardware limitado.

La distribución se realiza exclusivamente en cuantizaciones GGUF (el repositorio ocupa 27,7 GB) y LiteRT-LM, con licencia Polyform Strict 1.0.0, lo que condiciona su uso comercial. El modelo acumula 3.191 descargas en el Hub y no tiene likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas (18 GDN + 6 de atención completa) |
| Parametros totales | 1.881.825.088 (descrito por el autor como 2.2B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.000 tokens |
| Tipos de cuantizacion | GGUF (varias cuantizaciones en el repo); LiteRT-LM |
| Idiomas soportados | Persa (fa), inglés (en) |
| Licencia | Polyform Strict 1.0.0 |
| Formato de pesos | GGUF, LiteRT-LM |
| Vocabulario | 248.000 tokens |
| Resolucion de vision | 512x512 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer híbrida de 24 capas en la que 18 son capas GDN (Gated Delta Network, un mecanismo de atención lineal recurrente) y 6 son capas de atención completa. Esta combinación reduce el coste computacional y de memoria frente a un transformer denso equivalente, lo que explica su viabilidad en dispositivos móviles con ventanas de contexto de 262.000 tokens. El vocabulario de 248.000 tokens está dimensionado para cubrir persa e inglés con buena eficiencia de tokenización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por preferencias. El autor referencia el dataset `sl-hapy/salist-persian-benchmarks` como conjunto de evaluación asociado, pero no se detallan los datos de preentrenamiento ni el proceso de alineación. Tampoco se documentan innovaciones adicionales como decodificación especulativa.

## Capacidades

- Generación de texto conversacional en persa e inglés.
- Comprensión de imagen (image-text-to-text) con entrada visual de 512x512 píxeles.
- Modo de razonamiento explícito mediante etiquetas think.
- Tool calling y function calling.
- Soporte para agentes y razonamiento multi-paso.
- Contexto largo de 262.000 tokens para conversaciones multi-turno y documentos extensos.
- Ejecución completamente offline en móvil y escritorio (on-device).
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente personal offline en móvil: el modelo puede ejecutarse en el propio dispositivo sin conexión gracias a su formato LiteRT-LM y su arquitectura híbrida, gestionando conversaciones multi-turno con hasta 262.000 tokens de contexto para recordar interacciones previas.
- Atención al cliente en persa: con tool calling y contexto largo, puede integrarse en un chatbot que consulte sistemas de pedidos o bases de conocimiento en farsi mientras mantiene el historial completo de la conversación.
- Descripción y análisis de imágenes en dispositivos: la entrada visual de 512x512 permite tareas como lectura de documentos escaneados, identificación de productos o accesibilidad para usuarios con discapacidad visual, todo sin enviar datos a la nube.
- Agentes autónomos en el borde: el soporte de razonamiento multi-paso y tool calling lo habilita para orquestar llamadas a APIs locales o funciones del sistema en aplicaciones de escritorio y móviles.
- Procesamiento de documentos largos en persa: la ventana de 262.000 tokens permite resumir, extraer información o responder preguntas sobre contratos, artículos o informes extensos en farsi.
- Automatización de flujos de trabajo en escritorio: integrado mediante llama.cpp u Ollama, puede actuar como motor de razonamiento local para tareas de clasificación, extracción estructurada o generación de borradores sin depender de servicios externos.
- Educación y tutoría bilingüe: el modelo puede explicar conceptos en persa e inglés con modo de razonamiento visible, útil en aplicaciones de aprendizaje offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor referencia el dataset `sl-hapy/salist-persian-benchmarks`, pero la model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones específicas en persa.

## Requisitos de hardware

- VRAM estimada para inferencia: en cuantización Q4_K_M, aproximadamente 1,3-1,5 GB; en Q8_0, alrededor de 2,2-2,5 GB; en FP16, unos 4 GB. El repositorio completo ocupa 27,7 GB por incluir múltiples cuantizaciones.
- GPU recomendadas: no se especifican en la documentación. Por tamaño, el modelo es viable en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y superiores; en entornos de servidor, A100 o H100 no son necesarias pero funcionarían.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM en cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; LiteRT-LM para ejecución on-device en Android y escritorio. No se documenta soporte explícito de vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Idiomas |
|---|---|---|---|---|---|
| Salist Pocket 2B | 1,88B | 262.000 | Sí (512x512) | Polyform Strict 1.0.0 | fa, en |
| Gemma 3 4B | 4B | 128.000 | Sí | Gemma Terms | Multilingüe |
| Qwen2.5-VL 3B | 3B | 32.768 | Sí | Apache 2.0 | Multilingüe |
| Llama 3.2 3B | 3B | 128.000 | No | Llama Community | Multilingüe |

No se dispone de datos de rendimiento comparativo del modelo frente a estas alternativas. La ventaja diferencial de Salist Pocket 2B es su especialización en persa, su contexto de 262.000 tokens y su formato LiteRT-LM para ejecución móvil; en contrapartida, su licencia restrictiva y su menor tamaño lo sitúan por debajo de alternativas de 3-4B en capacidad general.

## Limitaciones y advertencias

- Licencia Polyform Strict 1.0.0: restringe el uso comercial; es imprescindible revisar los términos antes de cualquier despliegue en producción.
- Solo soporta persa e inglés; no hay evidencia de capacidades en castellano ni en otros idiomas.
- Riesgo de alucinación inherente a modelos de 2B parámetros, especialmente en razonamiento complejo y matemáticas.
- No se han publicado benchmarks que permitan validar el rendimiento real del modelo.
- La entrada visual está limitada a 512x512, lo que puede degradar tareas que requieran alta resolución.
- El modo de razonamiento con etiquetas think puede incrementar la latencia y el consumo de tokens.
- No se documentan sesgos conocidos ni datos sobre la composición del entrenamiento, lo que dificulta evaluar riesgos de alineación.
- El tamaño del repositorio (27,7 GB) puede complicar la descarga y el almacenamiento en dispositivos con espacio limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sl-hapy/Salist-Pocket-2B
- README en inglés: https://huggingface.co/sl-hapy/Salist-Pocket-2B/blob/main/README_EN.md
- Dataset de benchmarks: https://huggingface.co/datasets/sl-hapy/salist-persian-benchmarks
- Space de demostración: https://huggingface.co/spaces/sl-hapy/Salist-Pocket
- Repositorio GitHub: https://github.com/sl-HapY/salist-pocket
- Sitio del autor: https://salist.ir
- Página de apoyo financiero: https://daramet.com/salist
