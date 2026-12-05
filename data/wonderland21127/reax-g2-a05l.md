# wonderland21127/REAX-G2-A05L

## Resumen

REAX-G2-A05L es un modelo multimodal de tipo image-text-to-text publicado en Hugging Face por el usuario wonderland21127. Se trata de un merge (fusión de pesos) construido a partir de dos modelos base: danyloooah/reax-g2-soup2 y ronanlee777/sn92-x128. El pipeline declarado es text-classification, aunque las etiquetas del repositorio apuntan a un uso más amplio orientado a la toma de decisiones y a la selección entre opciones múltiples (multiple-choice), dentro del ecosistema que el autor denomina "reax".

El modelo emplea la arquitectura gemma4 según los tags del repositorio y cuenta con 31.273.088.876 parámetros totales (aproximadamente 31,3 mil millones), distribuidos en un repositorio de 62,6 GB en formato safetensors. Es relevante ahora porque combina capacidades multimodales (procesamiento de imagen y texto) con un enfoque declarado hacia la clasificación y la decisión, lo que lo sitúa en la intersección entre los modelos de visión-lenguaje y los clasificadores especializados.

La información pública disponible es muy limitada: el repositorio tiene 0 descargas y 0 likes, el acceso está restringido (gated) y no se han publicado datos sobre idiomas soportados, benchmarks ni detalles de entrenamiento. La licencia es Apache 2.0, lo que facilita su uso comercial una vez aceptadas las condiciones de acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (según tags del repositorio); transformer multimodal image-text-to-text |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se presenta como un merge de dos checkpoints previos (danyloooah/reax-g2-soup2 y ronanlee777/sn92-x128), por lo que su arquitectura hereda la del modelo base gemma4 indicado en los tags. Se trata, por tanto, de un transformer multimodal capaz de procesar entradas de imagen y texto (image-text-to-text) y de producir salidas orientadas a clasificación y decisión. Al ser un merge de pesos, no se ha realizado un entrenamiento desde cero ni se documenta en la información disponible un proceso de RLHF, DPO o ajuste supervisado específico para este checkpoint.

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de técnicas de alineación ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Cualquier afirmación al respecto sería especulativa y no se incluye.

## Capacidades

- Procesamiento conjunto de imagen y texto (image-text-to-text), según los tags del repositorio.
- Clasificación de texto (pipeline declarado: text-classification).
- Toma de decisiones y selección entre opciones múltiples (tags decision-making y multiple-choice).
- Generación de texto derivada de su naturaleza transformer, aunque no se documenta explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, visión, audio): visión sí por el tag image-text-to-text; audio y modo thinking no disponibles.

## Casos de uso

- Clasificación multimodal de documentos: el modelo puede recibir una imagen de un documento o formulario junto con texto de contexto y asignar una categoría, aprovechando su pipeline de text-classification y su entrada image-text-to-text.
- Selección entre opciones en sistemas de recomendación: dado un conjunto de alternativas descritas en texto (y opcionalmente imágenes), el modelo puede puntuar o elegir la más adecuada, gracias a su orientación declarada a multiple-choice.
- Moderación de contenido con soporte visual: clasificar publicaciones que combinan imagen y texto en categorías de riesgo, usando la capacidad multimodal del checkpoint.
- Enrutamiento de tickets de soporte: clasificar incidencias entrantes (con captura de pantalla adjunta) en colas de atención según su tipo, aprovechando la clasificación texto-imagen.
- Análisis de decisiones en entornos de investigación: evaluar variantes de un merge de modelos para estudiar el comportamiento de fusiones de pesos en tareas de decisión, dado que el propio modelo es un merge documentado.
- Prototipado de clasificadores especializados: servir como base para fine-tuning en dominios concretos (legal, médico, financiero) partiendo de sus 31,3 B de parámetros y licencia Apache 2.0.
- Evaluación comparativa de merges: usar el checkpoint como referencia en experimentos que comparen estrategias de fusión (soup, model merging) sobre modelos gemma4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,3 B de parámetros, en precisión completa (fp32) se requieren aproximadamente 125 GB; en bf16/fp16, unos 62,6 GB (coincide con el tamaño del repo); en cuantización de 8 bits, ~31 GB; en 4 bits, ~16-18 GB.
- GPU recomendadas: para bf16 se necesitan GPUs con 80 GB (A100 80GB, H100 80GB) o múltiples GPUs menores; para cuantización 4 bits puede caber en una RTX 4090 (24 GB) o A6000 (48 GB) con margen ajustado.
- ¿Cabe en consumer GPU? En 4 bits sí es viable en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB); en 8 bits requiere al menos 32 GB (A6000, A100 40GB).
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para serving en bf16; llama.cpp/Ollama solo si se generan conversiones GGUF, que no se listan en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| REAX-G2-A05L | ~31,3 B | no disponible | Apache 2.0 | gated en HF |
| Gemma 2 27B (referencia de familia) | 27 B | 8K (tipico) | Gemma license | publica en HF |
| Qwen2-VL 7B | 7 B | 32K+ | Apache 2.0 | publica en HF |
| LLaVA-OneVision 7B | 7 B | 32K | Apache 2.0 | publica en HF |

Nota: los datos de los modelos comparables son orientativos de sus familias respectivas; no se dispone de benchmarks del modelo evaluado para una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Información pública mínima: sin model card detallada, sin benchmarks y sin especificación de idiomas; difícil evaluar su calidad real.
- Es un merge de pesos, no un modelo entrenado de forma independiente: su comportamiento puede heredar sesgos y fallos de los checkpoints base.
- Riesgo de alucinación: inherente a los modelos generativos multimodales; no documentado ni mitigado explícitamente.
- Sesgos conocidos: no disponibles; al no haber documentación de datos de entrenamiento, no se pueden evaluar sesgos de género, raza o idioma.
- Limitaciones de contexto e idioma: no disponibles; no se debe asumir soporte multilingüe ni una ventana de contexto concreta.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los modelos base (gemma4 y los checkpoints de origen) por posibles restricciones adicionales.
- Sin métricas de latencia ni throughput: no apto para planificación de producción sin pruebas propias.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en la comunidad ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/wonderland21127/REAX-G2-A05L
- Modelo base 1: https://huggingface.co/danyloooah/reax-g2-soup2
- Modelo base 2: https://huggingface.co/ronanlee777/sn92-x128
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
