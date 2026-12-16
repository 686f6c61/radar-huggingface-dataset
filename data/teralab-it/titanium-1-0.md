# TeraLab-it/Titanium-1.0

## Resumen

Titanium 1.0 es un adaptador LoRA (147,6 MB, rango 16, alpha 32) desarrollado por TeraLab sobre el modelo base `google/gemma-4-E4B-it`. No es un modelo entrenado desde cero: es un ajuste fino con QLoRA en tres etapas sobre las proyecciones de atención, MLP y PLE del modelo base, orientado a mejorar razonamiento, matemáticas, STEM, código y el idioma italiano. Se distribuye como repositorio PEFT con plantilla de chat, tokenizador y un motor de inferencia propio (`teralab_titanium`).

El modelo está pensado para ejecución en dispositivo ("on-device"): el script de carga usa cuantización 4-bit NF4 con doble cuantización para reducir el consumo de VRAM a 8,67 GiB frente a los 15,25 GB de los pesos originales, manteniendo las torres de visión y audio en precisión completa. Incorpora un modo de razonamiento ("Deep Thinking") activado por defecto, con un canal de pensamiento separado de la respuesta final, y un mecanismo de auto-reparación de código Python con hasta dos reintentos.

Su relevancia actual radica en el enfoque: demuestra que un adaptador pequeño puede modificar de forma medible el comportamiento de un modelo multimodal de 4B en tareas de razonamiento y código, y que el pipeline de inferencia (decodificación voraz, modo thinking, guardia de finalización) forma parte del producto tanto como los pesos. La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque conviene verificar las condiciones del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA sobre transformer multimodal Gemma 4 E4B (atención, MLP y proyecciones PLE) |
| Parametros totales | No disponible (el adaptador pesa 147,6 MB; el modelo base es Gemma 4 E4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (bitsandbytes); GGUF Q4_K_M para dispositivos |
| Idiomas soportados | Italiano (it), ingles (en) |
| Licencia | Apache 2.0 (sujeta a las condiciones del modelo base `google/gemma-4-E4B-it`) |
| Formato de pesos | safetensors (adaptador PEFT); GGUF generado mediante script de exportacion |
| Libreria | peft (Transformers + PEFT + bitsandbytes) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | `google/gemma-4-E4B-it` |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Titanium 1.0 no modifica la arquitectura del modelo base: es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones de atención, MLP y PLE de `google/gemma-4-E4B-it`, un transformer multimodal con torres de visión y audio. El entrenamiento se realizó con QLoRA en tres etapas, con el modelo base cargado en 4-bit NF4 y doble cuantización, dejando las torres de visión y audio en precisión completa (excluidas de la cuantización mediante `llm_int8_skip_modules`). El proceso completo se ejecutó en aproximadamente 93 minutos sobre una única GPU NVIDIA T4.

Los datos de entrenamiento combinan matemáticas, STEM, código e italiano, según declara el autor. No se especifica el número de tokens ni la composición exacta del dataset. El pipeline de inferencia añade dos componentes destacables: un canal de razonamiento ("Deep Thinking") que separa el pensamiento de la respuesta final, y un mecanismo de auto-reparación que detecta errores de sintaxis en el código Python generado y solicita al modelo que lo corrija hasta dos veces. La evaluación comparativa utiliza decodificación voraz y modo thinking activado, frente a la configuración por defecto del modelo base (temperatura 1.0, thinking desactivado), por lo que parte de la mejora reportada proviene del pipeline y no solo del adaptador.

## Capacidades

- Generación de texto conversacional en italiano e inglés.
- Razonamiento en modo "Deep Thinking": el modelo razona en un canal de pensamiento dedicado antes de emitir la respuesta final (etiquetas think).
- Matemáticas: resolución de problemas aritméticos y de razonamiento numérico (GSM8K en italiano).
- Código: generación de Python (HumanEval, MBPP) con auto-reparación de errores de sintaxis hasta dos reintentos.
- STEM: preguntas de ciencia y conocimiento técnico (ARC-Challenge, Global-MMLU STEM).
- Capacidades multimodales heredadas del modelo base: torres de visión y audio presentes en precisión completa, aunque el adaptador se centra en texto.
- Razonamiento lógico con restricciones, evaluado específicamente en italiano.
- Ejecución en dispositivo: exportación a GGUF (Q4_K_M) para Android, iPhone, iPad, Windows, macOS y Linux.
- Servicio como API web mediante FastAPI (`GET /health`, `POST /v1/chat`).
- No se declara soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional en italiano en dispositivo móvil: el adaptador se exporta a GGUF Q4_K_M y se importa en PocketPal AI para Android e iOS, funcionando sin conexión con un modelo de 4B cuantizado. Adecuado por el enfoque on-device y el soporte declarado de italiano.
- Tutor de matemáticas y STEM en italiano: el modelo responde con razonamiento explícito en el canal de pensamiento antes de la respuesta final, lo que permite mostrar el desarrollo al estudiante. Los benchmarks GSM8K ITA y Global-MMLU STEM ITA evalúan precisamente este escenario.
- Generación y corrección de código Python en local: el motor detecta errores de sintaxis y solicita hasta dos reparaciones automáticas, lo que reduce la tasa de respuestas inválidas en pipelines de generación de código sin conexión.
- Servicio de inferencia propio en servidor: `create_fastapi_app()` expone los endpoints `/health` y `/v1/chat`, permitiendo desplegar el modelo como microservicio interno con 8,67 GiB de VRAM en 4-bit NF4.
- Evaluación de adaptadores LoRA sobre modelos multimodales: el repositorio incluye el notebook de entrenamiento (`TERALAB_TITANIUM.ipynb`) y los resultados de benchmarks, útil como referencia metodológica para investigadores que quieran replicar el proceso QLoRA en tres etapas sobre una T4.
- Prototipado de razonamiento con restricciones lógicas en italiano: el benchmark de lógica y restricciones en italiano (56,25% frente al 25% del base) indica mejora en este tipo de tareas, aplicable a validación de reglas de negocio o generación de respuestas condicionadas.
- Despliegue en escritorio con Ollama o LM Studio: el script de exportación genera los GGUF y el instalador de Ollama permite ejecutar `ollama run teralab-titanium` en Windows, macOS y Linux para uso personal o pruebas locales.

## Benchmarks y rendimiento

Resultados publicados por el autor en el repositorio de benchmarks. Cada benchmark tiene entre 8 y 24 preguntas, por lo que una sola respuesta mueve la puntuación entre 4 y 6 puntos; el propio autor advierte que son indicadores de tendencia, no resultados de leaderboard.

Benchmarks no vistos (60 tests, auditoría de solapamiento con 0 coincidencias):

| Benchmark | Gemma 4 E4B | Titanium 1.0 | Delta |
|---|---:|---:|---:|
| ARC-Challenge, ciencia (N=24) | 4,17% | 87,50% | +83,33 pt |
| HumanEval Python, ejecutado (N=20) | 50,00% | 70,00% | +20,00 pt |
| Lógica y restricciones, italiano (N=16) | 25,00% | 56,25% | +31,25 pt |
| Media | 26,39% | 71,25% | +44,86 pt |

Suite histórica (56 tests fijos):

| Benchmark | Base | Titanium 1.0 | Delta |
|---|---:|---:|---:|
| GSM8K ITA, matemáticas en italiano (N=16) | 75,00% | 75,00% | +0,00 pt |
| Global-MMLU STEM ITA (N=16) | 50,00% | 62,50% | +12,50 pt |
| MBPP Python, pass@1 ejecutado (N=16) | 31,25% | 68,75% | +37,50 pt |
| Identidad (N=8) | 43,75% | 100,00% | +56,25 pt |
| Media global | 50,00% | 76,56% | +26,56 pt |

Advertencia del autor: el modelo base se evaluó con su configuración por defecto (muestreo con temperatura 1.0, thinking desactivado, respuestas más cortas), mientras que Titanium usa decodificación voraz, Deep Thinking, guardia de finalización y auto-reparación de código. Parte de la ganancia proviene de ese pipeline de inferencia.

## Requisitos de hardware

- VRAM estimada: 8,67 GiB en 4-bit NF4 con doble cuantización (frente a 15,25 GB de los pesos originales en precisión completa).
- GPU de entrenamiento de referencia: una única NVIDIA T4, con ~93 minutos para las tres etapas de QLoRA.
- GPU recomendadas para inferencia: cualquier GPU con al menos ~9-10 GB de VRAM efectivos para el modo 4-bit NF4; el autor no publica recomendaciones específicas de modelo de GPU.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) usando cuantización 4-bit; en móvil y equipos sin GPU dedicada mediante GGUF Q4_K_M.
- Opciones de despliegue: Transformers + PEFT + bitsandbytes (GPU NVIDIA), motor propio `teralab_titanium` con backend Transformers, API FastAPI, Ollama en Windows/macOS/Linux, LM Studio, y PocketPal AI en Android/iOS/iPad con GGUF Q4_K_M.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| TeraLab Titanium 1.0 | Adaptador LoRA de 147,6 MB sobre Gemma 4 E4B | No disponible | Apache 2.0 | Razonamiento, STEM, código e italiano on-device | Hugging Face + GGUF + Ollama |
| google/gemma-4-E4B-it (base) | 4B (E4B) | No disponible | Sujeta a licencia de Google | Modelo multimodal base | Hugging Face |
| Otros adaptadores LoRA sobre Gemma 4 E4B | Variable | No disponible | Variable | Ajustes específicos | No disponible en la información |

La comparativa con alternativas de la misma categoría (adaptadores LoRA sobre modelos de 4B orientados a razonamiento) no está disponible en la información proporcionada. El único punto de comparación documentado es el modelo base, frente al cual Titanium reporta +44,86 puntos de media en los benchmarks no vistos, con la salvedad metodológica ya señalada sobre las diferencias en el pipeline de inferencia.

## Limitaciones y advertencias

- Los benchmarks tienen entre 8 y 24 preguntas por prueba; una sola respuesta altera la puntuación entre 4 y 6 puntos. Son indicadores de tendencia, no resultados comparables a leaderboards.
- La comparación con el modelo base no es homogénea: el base se evaluó con temperatura 1.0 y thinking desactivado, y Titanium con decodificación voraz, Deep Thinking y auto-reparación. Parte de la mejora atribuida al adaptador proviene del pipeline de inferencia.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica; el modo Deep Thinking y la guardia de finalización mitigan respuestas incompletas, pero no eliminan el riesgo.
- Cobertura de idiomas limitada a italiano e inglés; no hay evaluación en castellano.
- Licencia Apache 2.0 declarada para el adaptador, pero el uso está condicionado por la licencia del modelo base `google/gemma-4-E4B-it`; conviene revisar los términos de Google antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026: no hay evidencia de adopción ni de validación independiente.
- El adaptador requiere el modelo base completo para funcionar; no es un modelo autónomo.
- No se declara soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines de automatización con llamadas a funciones.
- La cuantización 4-bit NF4 con doble cuantización puede degradar ligeramente la calidad frente a precisión completa; no se publican comparativas de calidad por nivel de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/TeraLab-it/Titanium-1.0
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Web oficial: https://tera-lab.it/titanium
- GitHub: https://github.com/maxpy9/teralab-titanium
- Notebook de entrenamiento: https://github.com/maxpy9/teralab-titanium/blob/main/notebooks/TERALAB_TITANIUM.ipynb
- Resultados de benchmarks: https://github.com/maxpy9/teralab-titanium/tree/main/benchmarks/results
- Metodología y límites: https://github.com/maxpy9/teralab-titanium#metodologia-e-limiti
- Script de exportación GGUF: https://github.com/maxpy9/teralab-titanium/tree/main/edge
- Guía para teléfono y ordenador (italiano): https://github.com/maxpy9/teralab-titanium/blob/main/GUIDA_TELEFONO_E_COMPUTER.md
- Ollama: https://ollama.com
