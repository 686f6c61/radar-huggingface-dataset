# RoosterGroup/MiniMax-M4-Distill-MiniCPM-V-4.7-1B-test-GGUF

## Resumen

MiniMax-M4-Distill-MiniCPM-V-4.7-1B-test-GGUF es una conversión a formato GGUF de un modelo destilado de 1B parámetros, publicado por el usuario RoosterGroup como build de pruebas. El modelo estudiante deriva de un proceso de destilación desde MiniMax-M4 hacia una arquitectura MiniCPM-V 4.7 de 1B, conservando el proyector de visión sin modificar respecto al modelo base, por lo que mantiene capacidad de entrada de imágenes. Está pensado para ejecutarse con llama.cpp y llama-server, con soporte declarado de un contexto de hasta 262.144 tokens.

La relevancia de esta ficha radica en que documenta un caso poco habitual: un modelo de 1B con ventana de contexto muy larga (262K), capacidades multimodales (visión) y modo de razonamiento opcional (etiquetas think en la variante v2), todo ello ejecutable en una GPU de 8 GB. El autor advierte explícitamente de que se trata de un build de evaluación sin garantías de producción, y detalla ajustes de llama-server medidos empíricamente (micro-batches, cuantización de KV cache, flash attention) necesarios para sostener contextos de 253K-262K tokens en hardware consumer.

El repositorio incluye cinco archivos GGUF (cuantizaciones Q4_K_M y BF16 en dos versiones, más el proyector visual en F16) y una plantilla de chat con control de thinking por petición. La licencia es la MiniCPM Model License, de tipo "other", con restricciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo estudiante destilado de MiniMax-M4 sobre base MiniCPM-V 4.7; incluye torre de visión) |
| Parametros totales | 1B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (configuración de llama-server documentada; estable hasta 253K en 8 GB) |
| Tipos de cuantizacion | Q4_K_M (672 MB / 630 MB en v2), BF16 (2,02 GB / 1,88 GB en v2), F16 para el proyector visual (1,11 GB). Q3 medido más lento que Q4_K_M; Q2 produce salida corrupta |
| Idiomas soportados | zh, en |
| Licencia | minicpm-model-license (tipo "other") |
| Formato de pesos | GGUF (llama.cpp) + mmproj F16 para visión |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna más allá de lo que indica el nombre y la model card: se trata de un modelo estudiante de 1B parámetros obtenido por destilación desde MiniMax-M4 y montado sobre una base MiniCPM-V 4.7, con el proyector de visión incluido y sin modificar respecto al modelo base. El pipeline declarado es text-generation, aunque el repositorio conserva la torre de visión (archivo mmproj) y el autor confirma que la entrada de imágenes sigue funcionando.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Sí se menciona que existe una variante v2 con modo de razonamiento (thinking) activable mediante `enable_thinking` en la plantilla de chat, y que la variante original se ejecuta con thinking desactivado por defecto en la configuración recomendada. El autor indica que las decisiones de cuantización se tomaron con mediciones reales: Q3 resultó más lento que Q4_K_M por sobrecarga de desquantización y Q2 generó salida inservible, por lo que Q4_K_M es el suelo práctico.

## Capacidades

- Generación de texto conversacional en chino e inglés, con plantilla de chat Jinja.
- Entrada multimodal de imágenes mediante el proyector visual incluido (mmproj F16), heredado sin cambios del modelo base.
- Modo de razonamiento opcional (etiquetas think) en los archivos v2, controlable por petición con `enable_thinking`.
- Soporte de tool calling mediante sintaxis XML nativa de MiniCPM (`<tool_call><function=...><parameter=...>`), aunque llama-server no la parsea de forma nativa y devuelve los bloques dentro de `content` con `tool_calls: null`.
- Contexto largo de hasta 262.144 tokens, con KV cache cuantizada en q8_0 y flash attention.
- Capacidad de ejecución en GPU consumer de 8 GB con Q4_K_M (uso aproximado de 4,7 GB con `-ngl 99`).
- No se documentan capacidades de audio, vídeo ni generación de imagen.

## Casos de uso

- Evaluación de destilación de modelos grandes a 1B: el repositorio está pensado explícitamente como build de evaluación para medir cuánto conocimiento de MiniMax-M4 retiene un estudiante de 1B sobre base MiniCPM-V 4.7; adecuado para experimentos de comparación de calidad frente al modelo profesor.
- Procesamiento de documentos largos en local: con 262K tokens de contexto y KV cache q8_0 (~1,5 GB), permite resumir o consultar contratos, informes o expedientes extensos en una GPU de 8 GB sin fragmentar el texto.
- Descripción y análisis de imágenes en entornos con recursos limitados: el proyector visual F16 (1,11 GB) permite añadir entrada de imagen a un pipeline de chat local en llama-server mediante `--mmproj`, útil para prototipos de OCR asistido o moderación visual.
- Agentes con tool calling en prototipos: el modelo emite la sintaxis XML nativa de MiniCPM; con un shim de ~50 líneas que extraiga los bloques y los convierta a `tool_calls` estándar de OpenAI, puede integrarse en frameworks de agentes. Es adecuado para validar flujos multi-paso antes de escalar a modelos mayores.
- Asistente conversacional en chino e inglés con razonamiento bajo demanda: la variante v2 permite activar thinking por petición, útil para tareas de matemáticas o lógica donde se quiere trazabilidad del razonamiento sin pagar el coste en todas las consultas.
- Despliegue en edge o estaciones de trabajo sin GPU dedicada de gama alta: con Q4_K_M (672 MB) y decodificación de ~180 tok/s en una RTX 2070 vía Vulkan, es viable para asistentes locales de bajo coste y demos interactivas.
- Benchmarking de infraestructura llama.cpp: los parámetros medidos del autor (`-b 2048 -ub 256`, `-fa on`, `-ctk/-ctv q8_0`) sirven como configuración de referencia reproducible para probar estabilidad de prefill a 253K-262K tokens en tarjetas de 8 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de inferencia medidas en una RTX 2070 con backend Vulkan: aproximadamente 1700 tok/s de prefill y 180 tok/s de decode en contexto corto, y 186 tok/s medidos a través de un proxy compatible con OpenAI. No hay datos de MMLU, HumanEval, GSM8K ni comparativas de calidad frente al modelo profesor o a modelos de tamaño similar.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,7 GB con Q4_K_M completamente en GPU (`-ngl 99`) en una tarjeta de 8 GB; el KV cache para 262K tokens en q8_0 requiere ~1,5 GB adicionales.
- GPU recomendadas: cualquier GPU con 8 GB o más para Q4_K_M con contexto largo; BF16 (2,02 GB de pesos) requiere más margen y no se recomienda en tarjetas de 8 GB si se usa contexto extenso.
- Cabe en GPU consumer: sí, en tarjetas de 8 GB como la RTX 2070 (medida por el autor) o superiores; el autor recomienda Q4_K_M específicamente para tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp / llama-server con `--mmproj` para visión, `--jinja` para plantilla de chat y `--chat-template-kwargs` para controlar thinking; compatible con endpoints OpenAI mediante proxy. No se documentan despliegues con vLLM, TGI ni Ollama.
- Latencia y throughput: ~1700 tok/s de prefill y ~180 tok/s de decode en RTX 2070 (Vulkan), 186 tok/s a través de proxy OpenAI-compatible, en contexto corto.
- Ajustes críticos medidos: `-b 2048 -ub 256` evita cierres silenciosos del proceso durante prefill alrededor de 175K tokens; `-ctk q8_0 -ctv q8_0` solo es válido junto con `-fa on`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones verificadas de modelos comparables en la información proporcionada. La comparación cualitativa posible se limita a la categoría: modelos destilados de ~1B con soporte multimodal y contexto largo en formato GGUF. Alternativas de la misma categoría (como variantes MiniCPM-V de 1B-2B o modelos de visión-lenguaje pequeños en GGUF) no aparecen documentadas en esta búsqueda, por lo que no se puede establecer una tabla comparativa con parámetros, contexto, rendimiento y licencia sin inventar datos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax-M4-Distill-MiniCPM-V-4.7-1B-test-GGUF | 1B | 262.144 | minicpm-model-license | Hugging Face (GGUF) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Build de pruebas: el autor declara explícitamente que es para evaluación y sin garantías de producción; no debe desplegarse en sistemas críticos sin validación propia.
- Licencia MiniCPM Model License (tipo "other"): hay que revisar sus términos antes de cualquier uso comercial; no es una licencia permisiva estándar como Apache 2.0 o MIT.
- Idiomas limitados a chino e inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Tool calling no parseado por llama-server: el modelo emite XML nativo de MiniCPM que llega dentro de `content` con `tool_calls: null`; sin un shim de extracción por regex, los frameworks de agentes verán descripciones de acciones en lugar de llamadas reales.
- Cuantizaciones problemáticas: Q2 produce salida corrupta y Q3 es más lento que Q4_K_M por sobrecarga de desquantización; Q4_K_M es el mínimo práctico.
- Estabilidad de contexto largo condicionada a flags concretos: micro-batches mayores provocaron cierres silenciosos del proceso en prefill alrededor de 175K tokens en 8 GB; solo `-b 2048 -ub 256` sobrevivió hasta 253K.
- Riesgo de alucinación: no hay benchmarks publicados que cuantifiquen la fiabilidad del estudiante de 1B frente al modelo profesor; en tareas de razonamiento complejo cabe esperar degradación típica de la destilación agresiva.
- Sin datos de sesgos, composición del dataset de entrenamiento ni proceso de alineación (RLHF/DPO), lo que impide evaluar riesgos de contenido.
- El recuento de parámetros de 1B proviene del nombre del modelo y está marcado como no verificado por la plataforma; no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/RoosterGroup/MiniMax-M4-Distill-MiniCPM-V-4.7-1B-test-GGUF
- Repositorio padre (modelo base): https://huggingface.co/RoosterGroup/MiniMax-M4-Distill-MiniCPM-V-4.7-1B-test
- No se han encontrado en la búsqueda web papers, blogs, repositorios de código ni demos adicionales asociados a este modelo.
