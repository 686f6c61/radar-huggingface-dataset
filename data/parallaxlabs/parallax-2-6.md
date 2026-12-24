# parallaxlabs/parallax-2.6

## Resumen
Parallax 2.6 es un modelo multimodal de 9.000 millones de parámetros desarrollado por Parallax Labs, disponible en Hugging Face bajo el identificador `parallaxlabs/parallax-2.6`. Se trata de un ajuste fino del modelo base Qwen3.5-9B, sobre el que el autor ha aplicado dos etapas de supervisión adicionales orientadas a razonamiento, programación, matemáticas, conversación e invocación de herramientas. Acepta entradas de texto e imagen y expone su peso tanto en `safetensors` como en múltiples cuantizaciones GGUF.

Arquitectura híbrida heredada de Qwen3.5: Gated DeltaNet combinado con atención completa, con una ventana de contexto máxima arquitectónica de 262.144 tokens. El autor declara un enfoque de despliegue local en hardware de consumo, lo que se refleja en la disponibilidad de formatos cuantizados desde Q2_K hasta BF16.

Es relevante ahora porque aparece el 18 de diciembre de 2026 y acumula 1.404 descargas en pocos días, aunque apenas cuenta con 1 like y no presenta resultados oficiales de benchmarks. Se posiciona como una alternativa comunitaria de bajo coste sobre una base conocida y de licencia permisiva (Apache 2.0), dentro de una familia anunciada junto a Parallax 2.6 Mini, Plus y Pro.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet + atención completa (heredada de Qwen3.5) |
| Parámetros totales | 9.000 millones (dato declarado por el autor; no verificado de forma independiente) |
| Parámetros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | 262.144 tokens (máximo arquitectónico) |
| Tipos de cuantización | BF16 (GGUF), Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura de Qwen3.5, descrita por el autor como una combinación híbrida de Gated DeltaNet (atención lineal con estado recurrente) y capas de atención completa. Esta mezcla busca reducir el coste computacional en secuencias largas manteniendo la precisión de la atención estándar en pasos críticos. El modelo base es Qwen/Qwen3.5-9B y Parallax 2.6 conserva su rama de visión, manteniendo la tarea `image-text-to-text`.

El entrenamiento adicional consta de dos fases de ajuste supervisado (SFT) con datos propios: una fase inicial de 8.000 ejemplos y 9,85 millones de tokens, seguida de un post-entrenamiento de 4.000 ejemplos y 3,67 millones de tokens, para un total de 12.000 ejemplos y 13,52 millones de tokens. La segunda fase se centró en invocación de herramientas, programación avanzada, razonamiento, seguimiento de instrucciones, calidad conversacional, identidad del modelo y seguridad. No se menciona uso de RLHF, DPO ni aprendizaje con refuerzo por recompensa. El ajuste sobre la base es de bajo volumen frente al entrenamiento original de Qwen3.5, por lo que buena parte de la capacidad proviene del modelo base.

## Capacidades
- Generación de texto, razonamiento matemático, científico y lógico declarado como reforzado tras el post-entrenamiento.
- Programación, depuración y asistencia en desarrollo de software.
- Comprensión de imagen junto con texto (pipeline `image-text-to-text`), conservando la rama multimodal de Qwen3.5.
- Invocación de herramientas y funciones (tool calling), con post-entrenamiento específico para flujos agénticos.
- Seguimiento de instrucciones y de system prompts complejos.
- Conversación multi-turno de tono natural y consciente del contexto.
- Capacidad declarada de despliegue local en hardware de consumo gracias a las cuantizaciones GGUF.
- Multilingüismo: la model card solo declara inglés, por lo que otras lenguas no están garantizadas.
- No se documentan modos de razonamiento con etiquetas think, capacidades de audio ni soporte de vídeo.

## Casos de uso
- Asistente de programación autónomo: con tool calling y ventana de 262.144 tokens puede revisar repositorios completos, invocar ejecutores de pruebas y proponer parches dentro de flujos agentíficos.
- Chat de atención al cliente multi-turno: el contexto arquitectónico largo permite mantener historiales extensos y documentos de política sin recortes agresivos; la licencia Apache 2.0 facilita su integración en producto.
- Análisis de documentos e imágenes técnicas: el pipeline image-text-to-text permite extraer información de capturas de interfaz, diagramas o fotografías junto con texto explicativo.
- Tutor educativo de matemáticas y ciencias: el post-entrenamiento incide en razonamiento y su ventana amplia permite trabajar sobre cuadernos de ejercicios completos o libros introductorios.
- Agente de automatización de tareas de escritorio o productividad: la combinación de instrucciones de sistema, llamadas estructuradas a herramientas y contexto largo lo hace apto para orquestar varias acciones encadenadas.
- Asistente de investigación sobre corpus extensos: útil para resumir, comparar y responder preguntas sobre conjuntos de documentos largos en inglés.
- Base para ajuste secundario por terceros: al publicarse en `safetensors` con licencia permisiva, puede servir como punto de partida de un fine-tuning especializado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor indíca que "Official benchmark results are coming soon", por lo que no existe evidencia cuantificada de MMLU, HumanEval, GSM8K ni de tareas multimodales.

## Requisitos de hardware
- VRAM estimada para inferencia: no verificable de forma independiente. El identificador de parámetros no está verificado y el repositorio ocupa 75,8 GB, lo que refleja la suma de safetensors en BF16 junto con todos los GGUF publicados.
- El autor declara un diseño orientado al despliegue local en hardware de consumo, con formatos Q2_K, Q3_K_M y Q4_K_M que cubren escenarios de memoria reducida.
- GPUs recomendadas: no disponibles en la información proporcionada. Con los datos publicados no se puede confirmar compatibilidad específica con A100, H100 ni RTX 4090.
- Opciones de despliegue: al publicarse en GGUF, son candidatos los runners basados en llama.cpp y Ollama; para pesos `safetensors` son habituales vLLM, TGI y Transformers. El autor no detalla qué motores soportan la arquitectura híbrida Gated DeltaNet.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Benchmarks publicados |
|---|---|---|---|---|---|
| Parallax 2.6 | 9.000 M (declarado) | 262.144 tokens | Sí (texto e imagen) | Apache 2.0 | No |
| Qwen3.5-9B (base) | 9.000 M | 262.144 tokens (arquitectural) | Sí | No disponible en la información | No disponible |
| Parallax 2.6 Mini | No disponible | No disponible | No disponible | Apache 2.0 (según la model card) | No |

Dado que Parallax 2.6 deriva directamente de Qwen3.5-9B, la única diferencia apreciable entre ambos son las dos fases de SFT descritas por el autor; no se aportan métricas que permitan cuantificar la mejora.

## Limitaciones y advertencias
- No hay benchmarks oficiales ni evaluaciones independientes: cualquier afirmación sobre calidad sigue siendo declarativa.
- El ajuste adicional supone solo 13,52 millones de tokens, cifra pequeña frente a los entrenamientos habituales de modelos de 9B, lo que limita el alcance del cambio de comportamiento sobre la base.
- Idiomas: la model card solo declara inglés; el rendimiento en castellano u otras lenguas no está garantizado y puede degradarse respecto a la base.
- No se documentan sesgos, filtros de seguridad ni evaluaciones de alucinación.
- El identificador indica "Alcance del recuento de parámetros sin verificar", por lo que el tamaño real debe confirmarse al cargar los pesos.
- El repositorio ocupa 75,8 GB, lo que exige planificar espacio en disco antes de descargar todas las variantes.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B antes de distribuir productos derivados.
- La base híbrida Gated DeltaNet puede no estar soportada en todos los motores de inferencia o cuantización; verificar compatibilidad con el runtime elegido antes de llevar a producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/parallaxlabs/parallax-2.6
- Organización Parallax Labs en Hugging Face: https://huggingface.co/parallaxlabs
- Sitio de Parallax Labs: https://labs.parallaxstudios.xyz
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
