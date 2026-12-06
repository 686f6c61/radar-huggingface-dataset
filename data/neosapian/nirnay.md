# NeoSapian/nirnay

## Resumen

Rodinia es un modelo de lenguaje especializado de 0,8B parámetros (1.006.672.704 parámetros reales según los pesos en safetensors) desarrollado por Sociodynamics AI. A diferencia de los LLM financieros generativos convencionales, Rodinia no está pensado para producir texto libre, sino para interpretar estados financieros y emitir decisiones estructuradas y tipadas acompañadas de distribuciones de probabilidad calibradas. Se distribuye bajo el identificador `NeoSapian/nirnay` en Hugging Face y utiliza la etiqueta de arquitectura `qwen3_5_text` en el repositorio.

El modelo se apoya en una interfaz de clasificación con tres tipos de decisión: Choice (seleccionar una opción de un conjunto predefinido), Score (evaluar un estado frente a niveles ordinales) y Noul (decisión binaria sí/no). La inferencia se resuelve en un único forward pass por estado, extrayendo los logits de los tokens de opción predefinidos y aplicando un softmax con temperatura de calibración ajustada sobre un split reservado. Esto lo hace adecuado para integrarse en sistemas downstream que necesitan clasificación estructurada en lugar de generación abierta.

Su relevancia actual radica en la creciente demanda de componentes deterministas y auditables dentro de pipelines financieros, donde la salida en lenguaje natural es difícil de validar y la probabilidad calibrada es un requisito para la gestión de riesgo. El modelo está entrenado principalmente en inglés y su licencia es de tipo "other", con condiciones no detalladas en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiqueta `qwen3_5_text` en el repositorio) |
| Parámetros totales | 1.006.672.704 (aproximadamente 0,8B declarados) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors |
| Pipeline declarado | text-classification |
| Tipo de tarea | Clasificación con decisiones tipadas (Choice, Score, Noul) |
| Calibración | Temperature scaling ajustada en held-out split |
| Inferencia | Un único forward pass por estado |
| Tamaño del repositorio | 2,0 GB |
| Descargas | 93 |
| Likes | 1 |

## Arquitectura y entrenamiento

Rodinia se construye sobre un backbone transformer de aproximadamente 0,8B parámetros, etiquetado en el repositorio como `qwen3_5_text`, y ha sido sometido a un fine-tuning completo (full fine-tuning, no adaptadores). La innovación principal no reside en el backbone sino en la interfaz de decisión: el modelo recibe un estado financiero (noticias, información de cartera, descripciones de estado de mercado) junto con una o varias preguntas de decisión tipadas, y en lugar de generar texto libre extrae los logits correspondientes a tokens de respuesta predefinidos. Sobre esos logits aplica un softmax con temperatura de calibración T, de modo que la probabilidad final se calcula como exp(z_i/T) dividido por la suma de exp(z_j/T) sobre las K opciones candidatas, y la decisión seleccionada es el argmax de esa distribución.

La calibración por temperature scaling se ajustó sobre un split reservado, lo que permite modular la confianza de las predicciones sin alterar el ranking de opciones (siempre que se aplique una temperatura positiva uniforme). La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detalla la longitud de contexto soportada ni los tipos de cuantización publicados.

## Capacidades

- Clasificación financiera estructurada mediante decisiones tipadas: Choice (selección entre opciones predefinidas), Score (evaluación ordinal) y Noul (decisión binaria).
- Emisión de distribuciones de probabilidad calibradas por temperature scaling, aptas para sistemas downstream que requieren confianza cuantificada.
- Análisis de sentimiento financiero y clasificación temática de titulares y noticias.
- Evaluación de estados de cartera y descripciones de mercado frente a criterios predefinidos.
- Evaluación de riesgo y asignación de niveles ordinales a estados financieros.
- Inferencia en un único forward pass por estado, sin generación autoregresiva de texto libre.
- Soporte de múltiples preguntas de decisión sobre un mismo estado financiero.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking mode).
- Capacidad multilingüe limitada al inglés según la información disponible.

## Casos de uso

- Clasificación temática de titulares financieros: el modelo recibe un titular y una pregunta Choice con las categorías relevantes (por ejemplo, tipos de interés, resultados corporativos, fusiones) y devuelve la categoría más probable con su distribución, integrándose en un pipeline de etiquetado automático de noticias.
- Análisis de sentimiento con confianza calibrada: usando una decisión Noul o Score sobre textos de mercado, el sistema obtiene una probabilidad calibrada que puede umbralizarse de forma distinta según la tolerancia al riesgo del consumidor downstream.
- Evaluación de riesgo de cartera: mediante decisiones Score con niveles ordinales (bajo, medio, alto), el modelo asigna un nivel de riesgo a descripciones de estado de cartera, aprovechando la calibración para priorizar revisiones humanas en los casos de confianza baja.
- Filtrado previo en sistemas de alertas: la salida estructurada y determinista permite descartar o escalar eventos financieros antes de pasarlos a un LLM generativo más costoso, reduciendo latencia y coste computacional.
- Enrutamiento de decisiones en asistentes financieros: las decisiones Choice pueden dirigir una consulta hacia el módulo adecuado (análisis fundamental, técnico, macro) sin necesidad de generación de texto.
- Auditoría y reporting regulatorio: al producir probabilidades calibradas y decisiones tipadas en un único forward pass, las salidas son reproducibles y auditables, lo que facilita su integración en flujos con requisitos de trazabilidad.
- Clasificación por lotes de informes y comunicados: el modelo puede procesar grandes volúmenes de texto financiero en inglés aplicando la misma batería de preguntas tipadas a cada documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP32): aproximadamente 4 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en FP16/BF16: aproximadamente 2 GB para pesos, más overhead; en cuantización de 8 bits podría situarse en torno a 1 GB para pesos, aunque los tipos de cuantización no están documentados por el autor.
- Cabe en GPUs de consumo: cualquier GPU con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) debería poder ejecutar el modelo en FP16 con margen.
- GPUs de datacenter recomendadas para despliegue por lotes: A100, H100 o L40S, aunque por tamaño el modelo no las requiere.
- Opciones de despliegue: al ser un modelo transformers con pesos safetensors y pipeline text-classification, es compatible con Hugging Face Transformers, TGI y vLLM; llama.cpp y Ollama requerirían conversión a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (0,8B) y la inferencia en un único forward pass, se espera una latencia baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rodinia (NeoSapian/nirnay) | 1,006B | no disponible | Clasificación financiera tipada con probabilidades calibradas | other | Hugging Face (93 descargas) |
| FinBERT | ~0,11B | ~512 tokens | Clasificación de sentimiento financiero | según variante (MIT/Apache en versiones comunitarias) | Hugging Face, ampliamente adoptado |
| Qwen2.5-0.5B / Qwen3 pequeños | ~0,5B | decenas de miles de tokens según variante | Generación de texto generalista | Apache 2.0 en la mayoría de variantes | Hugging Face, ecosistema amplio |
| Modelos financieros generativos de 7B+ | 7B o más | variable | Generación y razonamiento financiero | variable | Hugging Face |

La comparación directa es limitada porque Rodinia no es un modelo generativo ni un clasificador de sentimiento convencional, sino una interfaz de decisión tipada. Frente a FinBERT, Rodinia ofrece mayor tamaño, calibración explícita y tres tipos de decisión, pero su licencia "other" y su escasa adopción (93 descargas) reducen su madurez frente a alternativas consolidadas. Frente a modelos generativos pequeños como la familia Qwen, Rodinia sacrifica flexibilidad conversacional a cambio de salidas estructuradas y calibradas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datos financieros en inglés, es probable que herede sesgos de ese dominio y de la composición del corpus, no especificada.
- Riesgo de alucinación: bajo en el sentido generativo, ya que no produce texto libre, pero las probabilidades calibradas pueden estar mal calibradas fuera de la distribución de entrenamiento.
- Limitación de idioma: solo inglés; no se debe esperar un rendimiento fiable en castellano u otros idiomas.
- Longitud de contexto no documentada: limita el uso con documentos financieros largos sin validación previa.
- Licencia "other": las condiciones de uso comercial no están detalladas en la información disponible; es imprescindible revisar los términos completos antes de un despliegue en producción.
- Adopción muy baja (93 descargas, 1 like) y fecha de creación reciente: no hay evidencia comunitaria de robustez en producción.
- Ausencia de benchmarks publicados: no es posible comparar su rendimiento con alternativas de forma objetiva.
- Dependencia de tokens de opción predefinidos: el modelo requiere definir explícitamente las opciones y preguntas, lo que añade trabajo de ingeniería y puede degradar el rendimiento si las opciones no coinciden con el formato esperado.
- No soporta tool calling, agentes ni generación libre: no es un sustituto de un LLM generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeoSapian/nirnay
- Repositorio referenciado en la model card: https://huggingface.co/NeoSapian/Rodinia
- Imagen de arquitectura: https://huggingface.co/NeoSapian/Rodinia/resolve/main/rodinia-architecture.png
- Desarrollador: Sociodynamics AI (sin URL pública en la información disponible)
- Paper, blog o demo: no disponibles en la información proporcionada
