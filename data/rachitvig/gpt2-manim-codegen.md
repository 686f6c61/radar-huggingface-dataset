# Rachitvig/gpt2-manim-codegen

## Resumen

gpt2-manim-codegen es un ajuste fino experimental del modelo GPT-2 de 124 millones de parámetros, desarrollado por el usuario Rachitvig, orientado a la generación de código Python para animaciones con Manim Community Edition. El modelo parte de la arquitectura transformer decoder-only clásica de GPT-2 y se ha entrenado sobre un conjunto de datos derivado de Edoh/manim_python, con tan solo 539 ejemplos de entrenamiento, 60 de validación y 51 de test.

El problema que aborda es muy específico: asistir en la escritura de escenas Manim básicas, una tarea de nicho dentro de la generación de código donde los modelos generalistas suelen producir APIs incorrectas o mezclar versiones de Manim. Al estar ajustado sobre ejemplos reales de Manim, el modelo aprende patrones sintácticos concretos de esta librería, aunque su tamaño reducido y el escaso volumen de datos limitan seriamente su fiabilidad.

Es relevante únicamente como experimento docente o como punto de partida para futuros ajustes, no como herramienta de producción. El autor lo etiqueta explícitamente como "Experimental Version 1" y advierte de que los resultados no están listos para producción. El repositorio ocupa 20,9 GB, un tamaño desproporcionado para los 124 millones de parámetros del modelo, lo que sugiere la presencia de checkpoints de entrenamiento u otros artefactos además de los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parametros totales | 124.439.808 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (GPT-2 base: 1024 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantificable a FP16, INT8, GGUF) |
| Idiomas soportados | no disponible (presumiblemente ingles, sin confirmar) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA ni adaptadores) de GPT-2 de 124M, un transformer decoder-only con atención causal multi-cabeza, 12 capas, dimensión oculta de 768 y 12 cabezas de atención. No incorpora innovaciones arquitectónicas: es la arquitectura GPT-2 original de 2019. El contexto máximo heredado es de 1024 tokens, aunque la model card no lo confirma explícitamente.

El entrenamiento se realizó durante 6 épocas sobre 539 ejemplos del dataset Edoh/manim_python, con 60 ejemplos de validación y 51 de test. Las pérdidas reportadas son 0,0998 en entrenamiento, 0,2111 en validación y 0,2111 en test. La brecha entre pérdida de entrenamiento y validación (aproximadamente el doble) indica un sobreajuste moderado, esperable con un corpus tan pequeño. No se menciona uso de RLHF, DPO ni ninguna fase de alineación; tampoco se detalla la composición exacta del dataset ni el número de tokens vistos. No hay información sobre tokenizador específico, aunque al derivar de GPT-2 se asume el tokenizador BPE original.

## Capacidades

- Generación de código Python para escenas Manim: formas geométricas básicas (círculos, cuadrados, líneas, polígonos).
- Definición de colores y propiedades de objetos (relleno, trazo, opacidad).
- Animaciones simples y movimiento de objetos (traslaciones, transformaciones básicas).
- Generación de escenas Manim completas de complejidad baja (clase Scene con método construct).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no confirmadas; probablemente limitado a inglés por el corpus de entrenamiento.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Prototipado rápido de escenas Manim en entornos docentes: el modelo puede generar un esqueleto de escena con una figura geométrica y una animación simple, que el estudiante revisa y corrige, reduciendo el tiempo de arranque con la API de Manim.
- Generación de ejemplos didácticos en tutoriales de programación gráfica: útil para producir fragmentos de código de muestra que luego se validan manualmente antes de publicarlos.
- Asistente de autocompletado en editores para usuarios noveles de Manim: integrado como modelo local pequeño (124M), puede sugerir líneas de código mientras se escribe una escena, con revisión humana obligatoria.
- Pruebas de concepto de ajuste fino en dominios específicos: sirve como caso de estudio reproducible para investigadores que quieran evaluar el efecto de un corpus pequeño (539 ejemplos) sobre un modelo base GPT-2.
- Generación de variaciones de animaciones básicas: a partir de una escena existente, el modelo puede proponer cambios de color, posición o tipo de figura, siempre con validación sintáctica posterior.
- Material de evaluación para pipelines de verificación de código: al producir código potencialmente inválido, es útil como generador de casos de prueba para herramientas de análisis estático o de ejecución sandbox de Manim.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta pérdidas de entrenamiento, validación y test (0,0998, 0,2111 y 0,2111 respectivamente), que no son comparables con métricas estándar como MMLU, HumanEval o GSM8K. Tampoco se ha evaluado la corrección sintáctica del código generado ni su tasa de renderizado exitoso en Manim, tareas que el autor lista como trabajo futuro.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 (124M parámetros × 4 bytes), unos 0,25 GB en FP16 y menos de 0,15 GB en cuantización INT8.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o incluso una GTX 1650 son suficientes. Para lotes grandes, una A100 o H100 resultan sobredimensionadas para este modelo.
- Cabe holgadamente en GPU consumer, incluidas GPUs integradas con suficiente memoria compartida; también puede ejecutarse en CPU con latencia aceptable.
- Opciones de despliegue: transformers con PyTorch, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), Text Generation Inference (TGI) y vLLM son viables, aunque para 124M el despliegue más sencillo es transformers en local.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia de milisegundos por token en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-manim-codegen | 124M | no disponible (base: 1024) | Código Manim | MIT | Hugging Face |
| GPT-2 base (OpenAI) | 124M | 1024 | Texto general | MIT | Hugging Face |
| CodeGPT-small (Microsoft) | 124M | 1024 | Código Python | MIT | Hugging Face |
| StarCoder2-3B | 3B | 16 384 | Código multilingüe | BigCode OpenRAIL-M | Hugging Face |

Frente a GPT-2 base, este modelo sacrifica generalidad a cambio de una ligera especialización en Manim, aunque sin evaluaciones que cuantifiquen la mejora. Frente a CodeGPT-small, carece de un corpus amplio de Python y de evaluaciones en HumanEval. Frente a StarCoder2-3B, es dos órdenes de magnitud menor y no soporta contexto largo ni tool calling, pero su licencia MIT es más permisiva y su huella de hardware es mínima.

## Limitaciones y advertencias

- Sobreajuste probable: la pérdida de validación duplica la de entrenamiento, con solo 539 ejemplos y 6 épocas.
- Puede omitir transformaciones solicitadas por el usuario, según reconoce el autor.
- Puede generar sintaxis Python inválida; el código debe revisarse y probarse antes de ejecutarse.
- Las animaciones complejas y las escenas con múltiples objetos son poco fiables.
- El autor declara explícitamente que los resultados no están listos para producción.
- No se han evaluado sesgos; al derivar de GPT-2, puede heredar sesgos presentes en su corpus original, aunque el ajuste fino sobre código probablemente los diluya.
- Riesgo de alucinación de APIs de Manim: puede inventar métodos o parámetros que no existen en Manim Community Edition.
- Idiomas soportados no confirmados; el corpus de entrenamiento parece estar en inglés.
- Licencia MIT: permite uso comercial, pero al derivar de GPT-2 conviene verificar la compatibilidad de licencias en la cadena de derivación.
- El tamaño del repositorio (20,9 GB) es desproporcionado para el modelo; probablemente incluye checkpoints intermedios, lo que complica su descarga y almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Rachitvig/gpt2-manim-codegen
- Dataset de entrenamiento: https://huggingface.co/datasets/Edoh/manim_python
- Manim Community Edition: https://www.manim.community/
- Repositorio de Manim: https://github.com/ManimCommunity/manim
- GPT-2 original (OpenAI): https://huggingface.co/openai-community/gpt2
