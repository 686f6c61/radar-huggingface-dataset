# VietNguyenHoang/Llama-FQSelect-v2-Qwen2.5-1.5B-Q8_0-GGUF

## Resumen

Llama-FQSelect-v2-Qwen2.5-1.5B-Q8_0-GGUF es un artefacto de investigación publicado por VietNguyenHoang: la versión cuantizada a 8 bits (Q8_0) en formato GGUF del estudiante FQ-Select v2, descrito en el artículo *Selecting Reasoning Traces by Familiarity and Quality for Small Language Model Distillation* (Vu, Nguyen, Nguyen-Le, Le; Universidad Ton Duc Thang). Se trata de Qwen2.5-1.5B afinado con LoRA sobre 5.685 soluciones matemáticas paso a paso seleccionadas por la regla FQ-Select v2 a partir de trazas escritas por tres profesores (DeepSeek-V3, Qwen2.5-VL-72B-Instruct y Llama-3.3-70B-Instruct).

El modelo resuelve problemas de matemáticas escolares y de competición razonando paso a paso y entregando la respuesta final dentro de `\boxed{}`. No es un asistente general: no fue entrenado para chat, seguridad ni tareas fuera del dominio matemático, y en MATH-500 falla aproximadamente la mitad de los intentos. Su interés es doble: por un lado demuestra que un estudiante destilado de 1.500 millones de parámetros puede ejecutarse en un portátil convencional; por otro, documenta con rigor la pérdida de rendimiento que introduce la conversión a GGUF y la cuantización Q8_0 respecto al adaptador LoRA original.

El prefijo "Llama" del nombre no refleja la arquitectura: la model card explica que se debe a que la Llama 3.3 Community License exige esa denominación para modelos distribuidos entrenados con salidas de Llama 3.3. La arquitectura y los pesos provienen íntegramente de Qwen2.5-1.5B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B), ajuste LoRA fusionado en float32 |
| Parámetros totales | 1.543.714.304 (1,54 B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens o más recomendados en la model card; contexto nativo de Qwen2.5-1.5B: no disponible en la información proporcionada |
| Tipos de cuantización | Q8_0 (único publicado en este repo) |
| Idiomas soportados | inglés (en) |
| Licencia | llama3.3-and-qwen-terms (Other); base Qwen2.5-1.5B bajo Apache 2.0; uso sujeto además a Llama 3.3 Community License y Qwen License Agreement |
| Formato de pesos | GGUF (archivo `Llama-FQSelect-v2-Qwen2.5-1.5B-Q8_0.gguf`, 1,65 GB) |
| Tamaño del repositorio | 1,6 GB |
| Biblioteca | gguf (llama.cpp / Ollama / LM Studio) |
| Plantilla de prompt | Qwen ChatML |
| Descargas | 317 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B en su variante *base* (no instruct), un transformer decoder-only denso de 1,54 mil millones de parámetros bajo Apache 2.0. Sobre él se aplicó un ajuste LoRA de rango 16 y alpha 32 sobre todas las proyecciones de atención y feed-forward, con tasa de aprendizaje 1e-4 y decaimiento coseno, 3 épocas, tamaño de lote 16, entrenamiento en 16 bits y semilla 42. El adaptador se fusionó posteriormente en float32 y se convirtió con llama.cpp a GGUF Q8_0.

Los datos de entrenamiento son 1.895 preguntas de matemáticas procedentes de GSM8K y del conjunto de entrenamiento de MATH (excluyendo MATH-500), con tres soluciones correctas por pregunta seleccionadas mediante FQ-Select v2 de entre las escritas por DeepSeek-V3, Qwen2.5-VL-72B-Instruct y Llama-3.3-70B-Instruct, lo que suma 5.685 trazas. La innovación metodológica del trabajo es precisamente la regla de selección FQ-Select v2, que combina familiaridad y calidad para escoger trazas de razonamiento destinadas a la destilación en modelos pequeños. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto con razonamiento matemático paso a paso (chain-of-thought).
- Resolución de problemas escolares y de competición, con respuesta final delimitada en `\boxed{}`.
- Formato conversacional mediante plantilla Qwen ChatML, con system prompt específico de entrenamiento.
- Ejecución local en CPU/GPU de consumo a través de llama.cpp, Ollama y LM Studio.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso más allá de la cadena de pensamiento matemática.
- Multilingüe: no; únicamente inglés.
- Sin capacidades de visión, audio ni modo de pensamiento explícito con etiquetas think.
- No entrenado para chat general, seguridad ni tareas fuera del dominio matemático.

## Casos de uso

- Investigación sobre destilación de razonamiento: reproducción del estudiante FQ-Select v2 para comparar la regla de selección propuesta con alternativas como GRAPE, usando el dataset y los scripts publicados en el repositorio del proyecto.
- Evaluación de pérdida por cuantización: el par (adaptador LoRA en Transformers, Q8_0 en Ollama) permite medir de forma controlada el impacto de la conversión y el motor de inferencia sobre la precisión en MATH-500.
- Tutoría matemática offline en portátil: con 1,7 GB de memoria y unos 110 tokens por segundo en un Apple M4 Pro, puede desplegarse sin conexión para practicar problemas de aritmética y álgebra con retroalimentación paso a paso.
- Docencia y demostraciones de IA local: útil en aulas o talleres para mostrar un pipeline completo de destilación, cuantización y despliegue con Ollama en hardware asequible.
- Generación de trazas sintéticas de matemáticas: puede emplearse como generador de soluciones candidatas para experimentos de selección de datos, siempre con verificación posterior de la respuesta.
- Pruebas de integración de llama.cpp/Ollama: modelo pequeño y ligero para validar plantillas ChatML, parámetros de muestreo y cadenas de parada en pipelines de despliegue.
- Referencia en estudios de licencias: caso práctico de modelo derivado con obligaciones combinadas de Llama 3.3, Qwen y Apache 2.0 para análisis de cumplimiento.

## Benchmarks y rendimiento

Evaluación sobre MATH-500 con 4 muestras por pregunta y los ajustes indicados en la model card (temperatura 0,6, top-p 0,95, top-k desactivado, min-p 0, sin penalización por repetición, hasta 3.072 tokens nuevos).

| Versión | Motor | Acc@4 | Pass@4 |
|---|---|---|---|
| Adaptador LoRA, semilla 42 (artículo) | Transformers en RTX 3060 | 54,1 | no disponible |
| Este archivo (Q8_0) | Ollama en Apple M4 Pro | 51,5 | 69,2 |

La diferencia pareada sobre las 500 preguntas es de −2,6 puntos (intervalo del 95 %: −4,9 a −0,4), por lo que el archivo GGUF es mediblemente más débil que la evaluación del artículo. La pérdida se atribuye conjuntamente a la conversión, la cuantización a 8 bits y el motor de inferencia, sin que el autor los haya separado. En el artículo, FQ-Select v2 no supera a GRAPE (54,15 frente a 55,10 en MATH-500, semilla 42).

## Requisitos de hardware

- VRAM/memoria estimada: 1,7 GB en Q8_0 (dato medido en Apple M4 Pro); el archivo pesa 1,65 GB.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; funciona también en CPU. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier RTX (incluso series antiguas), Apple Silicon y muchas iGPU con memoria suficiente.
- Opciones de despliegue: Ollama (con el `Modelfile` incluido), llama.cpp (`llama-cli`, `llama-server`), LM Studio (sin conversión).
- Latencia y throughput: aproximadamente 110 tokens por segundo en un Apple M4 Pro con 1,7 GB de memoria. Sin datos para otras plataformas.
- Contexto de ejecución: configurar 4.096 tokens o más; límite de respuesta de 3.072 tokens.
- Ajustes obligatorios para replicar la precisión: system prompt `Please reason step by step, and put your final answer within \boxed{}`, temperatura 0,6, top-p 0,95, top-k 0, min-p 0, repeat penalty 1 y cadenas de parada `<|endoftext|>` y `<|im_end|>`. Los valores por defecto de Ollama (top-k 40, repeat penalty 1,1) reducen la precisión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-FQSelect-v2-Qwen2.5-1.5B Q8_0 | 1,54 B | 4.096+ (recomendado) | Acc@4 51,5 / Pass@4 69,2 | llama3.3-and-qwen-terms | GGUF en Hugging Face |
| Qwen2.5-1.5B (base) | 1,54 B | contexto nativo no disponible en la información | no disponible | Apache 2.0 | pesos originales en Hugging Face |
| Estudiante GRAPE (referencia del artículo) | no disponible | no disponible | 55,10 (semilla 42, artículo) | no disponible | no disponible |

No se dispone de datos de benchmarks de otras alternativas en la información proporcionada; la comparación con GRAPE procede del propio artículo y se refiere al adaptador LoRA, no a este archivo GGUF.

## Limitaciones y advertencias

- Dominio restringido: solo matemáticas; no es un asistente general ni fue entrenado para chat o seguridad.
- Precisión limitada: falla aproximadamente la mitad de los intentos en MATH-500 (Acc@4 de 51,5).
- Pérdida por cuantización: este archivo es 2,6 puntos peor que el adaptador LoRA del artículo; la degradación combina conversión, Q8_0 y motor de inferencia.
- Idioma: únicamente inglés; no hay soporte multilingüe documentado.
- Sensibilidad a la configuración: usar los valores por defecto de Ollama o LM Studio reduce la precisión; es imprescindible fijar el system prompt y los parámetros de muestreo.
- Riesgo de alucinación: no evaluado de forma específica en la información disponible, pero esperable en un modelo de 1,5 B entrenado solo con trazas correctas de matemáticas.
- Sesgos: no documentados en la información proporcionada.
- Licencia compleja: el uso debe cumplir simultáneamente la Llama 3.3 Community License (incluida su política de uso aceptable), la Qwen License Agreement y la Apache 2.0 del modelo base; conviene revisar las obligaciones de atribución antes de cualquier uso comercial.
- Artefacto de investigación: el propio autor lo describe como tal y advierte de que no es el estudiante más fuerte de su estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VietNguyenHoang/Llama-FQSelect-v2-Qwen2.5-1.5B-Q8_0-GGUF
- Dataset de destilación y evaluaciones: https://huggingface.co/datasets/VietNguyenHoang/fq-select-math-distillation
- Código del proyecto: https://github.com/JasonNguyen31/QD-RSR-Project
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Licencia Llama 3.3: https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/LICENSE
- Política de uso aceptable de Llama 3.3: https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/USE_POLICY.md
