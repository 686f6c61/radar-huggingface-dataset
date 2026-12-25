# shafire/Quantumfied-Guide-Llama-GGUF

## Resumen

Quantumfied Guide 5M es un modelo de clasificación de intenciones en inglés, con arquitectura Llama, desarrollado por Shafaet Brady Hussain (ResearchForumOnline) y publicado en Hugging Face bajo el identificador `shafire/Quantumfied-Guide-Llama-GGUF`. Su función es mapear preguntas cortas en inglés a una de diez categorías de herramientas (Auto, Pulse, Hardware, Count, Classical, Traffic, Code, Fusion, Help y Other) para el simulador Quantumfied. No es un modelo conversacional general: solo recomienda una herramienta y no puede ejecutar experimentos ni llamar a hardware.

Con 5.573.440 parámetros, cuatro bloques, cinco cabezas de atención, anchura 320, RoPE, RMSNorm, SwiGLU y un tokenizador de 1.536 entradas, es un modelo extremadamente pequeño pensado para ejecutarse en CPU sin GPU ni Python. Se distribuye únicamente en formato GGUF (Q4_0, Q8_0 y F16) para Ollama, LM Studio y llama.cpp, con plantilla ChatML embebida. Es relevante como ejemplo de adaptación de un modelo pequeño a una tarea cerrada de clasificación offline, con un consumo de memoria mínimo y sin dependencias de API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) con RoPE, RMSNorm y SwiGLU; 4 bloques, 5 cabezas, anchura 320 |
| Parametros totales | 5.573.440 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el autor recomienda turnos individuales y frescos) |
| Tipos de cuantizacion | Q4_0, Q8_0, F16 |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama con 5.573.440 parámetros, cuatro bloques, cinco cabezas de atención, dimensión de modelo de 320, RoPE, RMSNorm y SwiGLU, junto con un tokenizador de 1.536 entradas. No es una conversión sin pérdidas ni un checkpoint de Meta: es una adaptación entrenada por separado a partir del modelo Quantumfied Guide V14. Los embeddings de palabras, las proyecciones de atención, partes de las capas feed-forward y la cabeza de acción del V14 proporcionaron los pesos iniciales.

El entrenamiento consistió en 500 pasos sobre 15.000 ejemplos generados a partir de frases autorales. Cada frase sugerida es una única entrada del vocabulario seguida de un token de fin, de modo que un resultado normal son dos tokens generados. El filtro de confianza de 0,65 de la aplicación original no está presente en esta edición. La cuantización se realizó con `llama-quantize` en Q8_0 y Q4_0; el entrenamiento probado usó PyTorch 2.14.1+cu130 sobre una RTX 3050.

## Capacidades

- Clasificación de intenciones en inglés: asigna una pregunta corta a una de diez categorías (Auto, Pulse, Hardware, Count, Classical, Traffic, Code, Fusion, Help, Other).
- Generación de una frase de recomendación de herramienta a partir de la categoría seleccionada.
- Ejecución offline en CPU mediante llama.cpp, Ollama y LM Studio, sin Python, GPU ni clave de API.
- Soporte de plantilla ChatML embebida y endpoint de chat compatible.
- No soporta tool calling real, agentes, razonamiento multi-paso, visión, audio ni matemáticas generales.
- No responde preguntas generales ni ejecuta experimentos: únicamente recomienda una herramienta.

## Casos de uso

- Integración en el simulador Quantumfied como capa de enrutamiento de intenciones: el modelo recibe una frase corta del usuario y devuelve la herramienta adecuada (Pulse, Hardware, Code, etc.) para que la aplicación la ejecute.
- Despliegue local en entornos sin GPU: al ocupar 3,43 MB en Q4_0, puede ejecutarse en cualquier portátil con CPU x64 mediante Ollama o llama.cpp, sin conexión a internet.
- Prototipado de asistentes de dominio cerrado: sirve como plantilla para adaptar un modelo Llama de 5M a un conjunto fijo de etiquetas mediante fine-tuning con ejemplos generados.
- Enrutamiento en pipelines de automatización: dado un conjunto limitado de acciones predefinidas, el modelo clasifica la petición y devuelve la etiqueta correspondiente para que un orquestador la despache.
- Demostración educativa de fine-tuning y cuantización GGUF: el script de adaptación y el bundle original permiten reproducir el entrenamiento y la cuantización con PyTorch, NumPy y gguf 0.19.0.
- Evaluación de robustez en clasificación de frases cortas: el autor publica los prompts, salidas y versiones de runtime en `runtime-tests.json` para comparar el comportamiento entre Q4_0, Q8_0 y F16.
- Uso en interfaces de chat locales (LM Studio, Ollama) como ejemplo de modelo de juguete para probar flujos de importación y plantillas ChatML.

## Benchmarks y rendimiento

| Prueba | Q4_0 | Q8_0 | F16 | Notas |
|---|---|---|---|---|
| 60 casos de desarrollo en 9 configuraciones (llama.cpp, Ollama, LM Studio headless, Windows x64 CPU) | 56/60 aciertos por ejecución | 56/60 aciertos por ejecución | 56/60 aciertos por ejecución | 60 casos distintos repetidos en 9 configuraciones; no son 540 ejemplos independientes; 60 paradas normales por ejecución |
| 30 prompts adicionales creados por el autor en llama.cpp tras el entrenamiento | 25/30 | 24/30 | 24/30 | El autor indica que un acierto extra es evidencia insuficiente para ordenar precisiones; ningún conjunto es un benchmark externo independiente |

Los datos anteriores proceden de las pruebas publicadas por el autor en la model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor indica que los tamaños de archivo son 3,43 MB (Q4_0), 5,97 MB (Q8_0) y 11,19 MB (F16), y que la aplicación anfitriona y los buffers de inferencia requieren memoria adicional.
- GPU recomendadas: no se requiere GPU; las pruebas se realizaron en CPU x64 con Windows. El entrenamiento de referencia usó una RTX 3050.
- Cabe en cualquier GPU consumer y en CPU sin GPU dedicada.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/shafire/Quantumfied-Guide-Llama-GGUF:Q4_0`), LM Studio (`lms import`).
- Latencia y throughput estimados: no disponibles. Cada resultado normal son dos tokens generados, lo que implica una generación mínima por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quantumfied Guide 5M (este modelo) | 5.573.440 | no disponible | Clasificación de intenciones en inglés (10 categorías) | no disponible | GGUF en Hugging Face |
| Quantumfied Guide V14 | no disponible | no disponible | Modelo original del que deriva esta adaptación | no disponible | GGUF en Hugging Face (`shafire/Quantumfied-Guide-5M-GGUF`) |
| Modelos de clasificación de intenciones basados en encoders (p. ej. BERT pequeños) | no disponible en la información proporcionada | no disponible | Clasificación de texto | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo solo recomienda una herramienta; no ejecuta experimentos, no llama a hardware y no responde preguntas generales.
- Está entrenado únicamente en inglés y funciona mejor con frases cortas en minúsculas.
- Requiere turnos individuales y frescos; el historial, los prompts largos, las mayusculas inusuales, las frases ambiguas o las peticiones no relacionadas pueden producir sugerencias incorrectas.
- Ejemplo documentado de fallo: "pick a duration" selecciona el fallback en lugar de Pulse.
- El filtro de confianza de 0,65 de la aplicación original no está incluido en esta edición.
- No es apto para control autónomo ni para decisiones de seguridad.
- La licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial.
- Los conjuntos de evaluación son creación del autor y no constituyen benchmarks externos independientes.
- El autor advierte de que los resultados pueden variar según el hardware y el software.

## Enlaces

- Hugging Face: https://huggingface.co/shafire/Quantumfied-Guide-Llama-GGUF
- Modelo original V14: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF
- GGUF Q4_0: https://huggingface.co/shafire/Quantumfied-Guide-Llama-GGUF/resolve/main/Quantumfied-Guide-5M-ChatML-Q4_0.gguf
- GGUF Q8_0: https://huggingface.co/shafire/Quantumfied-Guide-Llama-GGUF/resolve/main/Quantumfied-Guide-5M-ChatML-Q8_0.gguf
- GGUF F16: https://huggingface.co/shafire/Quantumfied-Guide-Llama-GGUF/resolve/main/Quantumfied-Guide-5M-ChatML-F16.gguf
- Articulo de investigacion (PDF): https://huggingface.co/shafire/Quantumfied-Guide-Llama-GGUF/blob/main/ZMath-Quantumfied.pdf
- Simulador offline separado: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/resolve/main/Quantumfied-Offline.zip
- Resultados de runtime: https://huggingface.co/shafire/Quantumfied-Guide-Llama-GGUF/blob/main/runtime-tests.json
- Sumas SHA-256: https://huggingface.co/shafire/Quantumfied-Guide-Llama-GGUF/blob/main/SHA256SUMS.txt
- Script de adaptacion: https://huggingface.co/shafire/Quantumfied-Guide-Llama-GGUF/blob/main/llama_guide.py
- Bundle fuente original: https://huggingface.co/shafire/Quantumfied-Guide-5M-GGUF/resolve/main/Quantumfied-Guide-5M.zip
- Codigo ZMath en GitHub: https://github.com/ResearchForumOnline/ZMath-Code
- Investigacion Quantumfied: https://github.com/ResearchForumOnline/research/tree/main/papers/quantumfied-1.0
- Coleccion Zenodo: https://doi.org/10.5281/zenodo.25619128
