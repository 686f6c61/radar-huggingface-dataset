# nexiloopofficial/nexi-juice-v4-GGUF

## Resumen

NEXI Juice v4 es un modelo de 4022 millones de parámetros derivado de Qwen3-4B-Instruct-2507, publicado por el usuario nexiloopofficial en diciembre de 2026. Se distribuye únicamente en formato GGUF cuantizado en Q4_K_M (un archivo de aproximadamente 2,4 GB) y está especializado en un nicho muy concreto: generar páginas HTML completas, autocontenidas y con diseño visual a partir de una descripción breve en una línea.

El autor lo posiciona como el miembro de 4B de su línea de modelos de diseño, con la mitad de tamaño que su referente de 8B y, según sus propias mediciones, una calidad media estadísticamente equivalente en una rúbrica de evaluación. La especialización se obtuvo mediante un ajuste LoRA de rango 16 sobre datos de diseño validados en navegador, con cuatro rondas de refinamiento. Su relevancia práctica radica en que la inferencia se puede ejecutar completamente en CPU, sin conexión a red, en equipos de 8 núcleos x86 con entre 3,5 y 4,5 GB de RAM, lo que lo hace viable en portátiles y entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma oficial; el ejemplo de uso configura `n_ctx=8192` |
| Tipos de cuantizacion | Q4_K_M GGUF (único archivo publicado: `juice_v4r4_ck300_q4km.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4B parámetros. Sobre esa base se aplicó un ajuste LoRA de rango 16 entrenado con datos de diseño validados en navegador; posteriormente el adaptador se fusionó en los pesos y se sometieron a cuatro rondas de refinamiento. El autor indica que la selección del punto de control se hizo de forma empírica, eligiendo el checkpoint 300 de la ronda 4 porque en esta línea se observó un punto de sobreajuste medible, de modo que checkpoints posteriores no rendían mejor.

No se indica el número de tokens de entrenamiento, la composición del conjunto de datos ni si se emplearon técnicas de alineación como RLHF o DPO. El formato de salida entrenado es un especificación de diseño en JSON seguida de un documento HTML completo, con CSS embebido, sin recursos externos y con texto real en lugar de marcadores de posición.

## Capacidades

- Generación de páginas HTML completas y autocontenidas (CSS inline, sin assets externos) a partir de un brief de una línea.
- Generación de una especificación de dirección de diseño en JSON antes del HTML, lo que el propio autor propone como primer paso del prompt.
- Diseño responsive y con múltiples secciones, con texto de relleno real.
- Ejecución completamente local y offline en CPU mediante llama.cpp.
- Orientado a flujos de web design y prototipado visual rápido.
- No es un modelo de propósito general: el autor indica explícitamente que sirve para generación de diseño y no como modelo de chat general.

## Casos de uso

- Prototipado visual inmediato en local: a partir de un brief de una línea se obtiene un documento HTML funcional que se puede abrir directamente en el navegador, sin depender de servicios en la nube ni de GPU.
- Generación de borradores de landing pages por agencias o freelancers: el modelo produce una estructura multi-sección con texto real que sirve como base editable antes del desarrollo final.
- Creación de plantillas para páginas de comercio local (tiendas, estudios, editoriales): el autor muestra ejemplos de una tienda de aceite de oliva y un reportaje editorial de vinicultura como salidas reales generadas en CPU.
- Uso en entornos sin GPU o con GPU limitada: con 3,5-4,5 GB de RAM y un procesador x86 de 8 núcleos, se puede desplegar en portátiles, servidores modestos o máquinas de oficina.
- Automatización offline de documentos HTML en pipelines internos: el formato de salida en JSON más HTML facilita un postprocesado determinista sin llamadas externas.
- Generación de páginas de demostración o bocetos para documentación técnica, donde el coste por consulta debe ser cero y no se requiere calidad de producción.
- Evaluación comparativa de modelos de diseño en investigación: el repositorio incluye un informe con telemetría de entrenamiento, puntuaciones por brief y tests estadísticos que sirven como metodología reproducible.

## Benchmarks y rendimiento

El autor publica resultados propios de evaluación por rúbrica (no son benchmarks estándar como MMLU o HumanEval). Comparativa frente al modelo v5 ck225 de 8B de la misma línea, con 2 semillas y 10 briefs retenidos por modelo, replicado en dos máquinas:

| Eje | Este modelo (v4r4, 4B) | NEXI v5 ck225 (8B) |
|---|---|---|
| Media de rúbrica | 89,1 | 89,1 (empate) |
| Tasa de aprobación media de contraste WCAG | 85,5 % | 90,6 % |
| Peor página en contraste | 29 % | 60 % |
| Páginas con violaciones de copy-loop | 8 de 20 | 4 de 20 |

Comparación frente a la base sin ajustar (Qwen3-4B):

| Eje | Este modelo | Base sin ajustar (Qwen3-4B) |
|---|---|---|
| Rúbrica | 88-89 | 60,1 |
| Suelo (floor) | 79,8 | 0,6 |
| Colapsos degenerados | 0 | frecuentes |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 3,5-4,5 GB en la cuantización Q4_K_M publicada (~2,4 GB en disco).
- GPU recomendadas: no se especifican en la documentación; al ser un GGUF, puede ejecutarse en cualquier GPU compatible con llama.cpp, pero el diseño del modelo está optimizado para CPU.
- Cabe en GPU de consumo: no hay datos publicados sobre rendimiento en RTX 4060, 4090 u otras concreto; por tamaño de pesos (unos 2,4 GB en Q4_K_M) cabe en cualquier GPU con al menos 4 GB de VRAM, aunque no hay mediciones confirmadas.
- Opciones de despliegue: llama.cpp (compatible con llama-cpp-python), Ollama y cualquier runtime que consuma GGUF. La model card incluye un ejemplo con `llama_cpp.Llama` con `n_ctx=8192` y `n_threads=8`.
- Latencia y throughput estimados: ~11,9 tokens/s en decodificación y 66 tokens/s en ingesta de prompt, medido en una CPU x86 de 8 núcleos. No hay datos de rendimiento en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEXI Juice v4 (4B) | 4.022 M | no disponible (ejemplo con 8192) | Diseño web y generación HTML | Apache-2.0 | GGUF Q4_K_M en HF |
| NEXI v5 ck225 | no disponible (referido como 8B) | no disponible | Diseño web y generación HTML | no disponible | no disponible en la información consultada |
| Qwen3-4B-Instruct-2507 (base) | ~4.000 M | no disponible | Chat e instrucciones generales | Apache-2.0 | Sí, referencia del modelo base |
| Qwen3-8B | no disponible | no disponible | Chat e instrucciones generales | Apache-2.0 | no disponible en la información consultada |

La única comparativa con datos medidos disponible es la que publica el autor frente a su propio modelo 8B y frente a la base sin ajustar.

## Limitaciones y advertencias

- La repetición de texto dentro de las páginas (copy-loop) es el principal punto débil segun el autor: se detectaron violaciones en 8 de 20 páginas; el modelo de 8B las reduce a la mitad pero no las elimina.
- Se producen ocasionalmente páginas con tema oscuro y contraste catastrófico (peor caso medido: 29 % de aprobación WCAG en contraste).
- Es un modelo especializado en generación de diseño, no un asistente general; usarlo como chat o para razonamiento general no es su propósito.
- Sin datos publicados de idiomas soportados, composición de datos de entrenamiento ni benchmarking estándar.
- La ficha de Hugging Face no indica pipeline ni idiomas en sus metadatos; las descargas registradas (452) son muy bajas, lo que implica poco historial de validación por la comunidad.
- Aunque la licencia es Apache-2.0, conviene verificar los términos heredados del modelo base Qwen3-4B-Instruct-2507 antes de uso comercial a gran escala.
- No hay repositorio de código de inferencia específico en la información proporcionada; solo se enlaza un informe en un repositorio de GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nexiloopofficial/nexi-juice-v4-GGUF
- Galería de diseño (Space): https://huggingface.co/spaces/nexiloopofficial/nexi-design-gallery
- Informe técnico V4_REPORT.md: https://github.com/PupppyLoverr/NEXI-Models-Drivers/blob/main/docs/design-lab/V4_REPORT.md
- Modelo base: Qwen/Qwen3-4B-Instruct-2507 (referenciado en los metadatos del modelo)
