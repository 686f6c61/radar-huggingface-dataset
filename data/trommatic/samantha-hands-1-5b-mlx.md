# trommatic/samantha-hands-1.5b-mlx

## Resumen

Samantha hands 1.5B es un ajuste fino de Qwen2.5-1.5B-Instruct publicado por el usuario trommatic (desarrollador del proyecto Turing) que especializa el modelo base en la selección de herramientas (tool calling) para un asistente local de escritorio. El modelo recibe una petición en lenguaje natural y decide qué herramienta de Samantha debe ejecutarse y con qué argumentos, actuando como el componente de "enrutamiento de herramientas" de su aplicación.

Está distribuido en formato MLX cuantizado a 4 bits (unos 850 MB en disco), pensado para ejecutarse en Mac con Apple Silicon y 16 GB de memoria unificada. Se entrenó sobre GPUs gratuitas de Kaggle y se publica bajo licencia Apache 2.0, lo mismo que el modelo base, lo que facilita su reutilización comercial. Su relevancia actual reside en que demuestra un patrón de despliegue muy concreto: modelos pequeños (1,5B) ajustados para una tarea estrecha y ejecutados 100% en local, sin coste de API ni envío de datos a la nube.

La documentación del autor es deliberadamente minimalista: no hay arquitectura propia (hereda la de Qwen2.5), no se describe el dataset de ajuste ni el proceso de entrenamiento más allá de la mención a Kaggle, y no se publican benchmarks estándar (MMLU, HumanEval, GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1,5B (denominación del repo; el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 4 bits (formato MLX); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés (según la model card y los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (cuantizado 4 bits); existe una variante GGUF de 0,5B en otro repo |

Datos adicionales del repositorio: tamaño del repo 5,2 GB (incluye artefactos no cuantizados o intermedios), librería `mlx`, pipeline `text-generation`, 34 descargas y 0 likes en el momento de la consulta. Fecha de creación: 5 de octubre de 2026; última actualización: 24 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 con 1.500 millones de parámetros del checkpoint Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención de tipo GQA (el detalle exacto de cabezas y dimensiones no se detalla en la información disponible). Sobre ese modelo base se aplica un ajuste fino orientado a una tarea única: dado un enunciado del usuario, mapearlo a una llamada de herramienta con sus argumentos.

No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF, DPO o SFT supervisado. El autor solo indica que el entrenamiento se realizó en GPUs gratuitas de Kaggle y que el modelo se guarda en 4 bits (aproximadamente 850 MB). Tampoco se mencionan innovaciones técnicas propias (decodificación especulativa, atención lineal, etc.). El único dato metodológico relevante es la evaluación: el autor informa de un 94% de acierto en la selección de herramienta sobre 420 peticiones "selladas" (no vistas durante el entrenamiento), medida el 18 de noviembre de 2026.

## Capacidades

- Selección de herramientas (tool calling / function calling): el objetivo principal; el modelo elige qué herramienta de Samantha ejecutar y con qué parámetros.
- Generación de texto conversacional: capacidad heredada del modelo base Qwen2.5-1.5B-Instruct.
- Integración en agentes de escritorio: forma parte de la aplicación Turing v10.26.1 como componente de enrutamiento de acciones.
- Ejecución en local (on-device) en Apple Silicon mediante la librería MLX.
- Capacidad multilingüe: limitada al inglés según los tags y la model card.
- Razonamiento complejo, matemáticas avanzadas y generación de código de calidad "de modelo grande": explícitamente descartadas por el autor en la sección de límites.
- Modo de razonamiento (etiquetas think), visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- **Asistente de escritorio local con herramientas**: el caso de uso nativo del modelo. El usuario pide "créame una carpeta en el escritorio" y el modelo devuelve la herramienta correspondiente con sus argumentos; encaja porque está entrenado específicamente sobre el catálogo de herramientas de Samantha.
- **Enrutamiento de comandos en asistentes personales**: para aplicaciones que exponen un conjunto cerrado de acciones (abrir apps, leer notas, gestionar ficheros), un 1,5B ajustado permite clasificar la intención en local sin depender de un LLM en la nube ni exponer datos privados.
- **Prototipado de agentes con presupuesto de memoria muy bajo**: con ~850 MB de pesos en 4 bits, cabe holgadamente en un Mac de 16 GB y deja casi toda la memoria para el resto de la aplicación, algo útil en demos o proyectos personales.
- **Capa de fallback offline**: en aplicaciones que normalmente llaman a un modelo grande para tool calling, esta variante puede servir de respaldo cuando no hay conectividad, manteniendo la funcionalidad básica de selección de herramientas.
- **Experimentos de fine-tuning especializado**: al estar bajo Apache 2.0 y partir de un modelo base también abierto, sirve como punto de partida reproducible para otras tareas de clasificación de acciones sobre catálogos propios.
- **Aplicación de escritorio con privacidad por diseño**: al ejecutarse íntegramente en el Mac mediante MLX, ninguna petición del usuario abandona el dispositivo, lo que lo hace apto para entornos domésticos con datos sensibles.
- **Evaluación de patrones de guardas**: el autor menciona una guarda externa que rechaza selecciones incoherentes; el modelo puede usarse como caso de estudio de cómo combinar un modelo pequeño con validaciones deterministas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar en la información disponible. El único dato de rendimiento publicado por el autor es la tasa de acierto en su tarea específica:

| Metrica | Valor | Condiciones |
|---|---|---|
| Acierto en selección de herramienta | 94% | 420 peticiones selladas, no vistas en entrenamiento (medición del 18 de noviembre de 2026) |
| MMLU | No disponible | — |
| HumanEval | No disponible | — |
| GSM8K | No disponible | — |

El autor remite a un documento de benchmarks en el repositorio de Turing (enlace en la sección final) con las puntuaciones y los fallos individuales.

## Requisitos de hardware

- **VRAM/RAM estimada**: los pesos cuantizados a 4 bits ocupan aproximadamente 850 MB; en Apple Silicon comparten memoria unificada, por lo que encaja sin problema en un Mac de 16 GB (requisito que el propio autor indica para la app).
- **GPUs recomendadas**: Apple Silicon (chip M series) con 16 GB o más de memoria unificada para la ejecución vía MLX. No es un modelo pensado para GPUs NVIDIA/AMD, ya que los pesos están en formato MLX.
- **Cabe en GPU de consumo**: sí en cualquier Mac Apple Silicon con 16 GB; no hay indicación de compatibilidad con GPUs de consola NVIDIA en el repositorio principal (sí existe una variante GGUF de 0,5B para Windows y Linux, pero no es este modelo).
- **Opciones de despliegue**: librería MLX (mlx_lm) en macOS; la app de escritorio SamanthaGUI lo descarga automáticamente. Opciones como vLLM, llama.cpp, Ollama o TGI no están indicadas para este checkpoint concreto.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Especializacion |
|---|---|---|---|---|---|
| Samantha hands 1.5B (este) | 1,5B | No disponible | Apache 2.0 | MLX 4 bits | Tool calling para Samantha/Turing, inglés, on-device |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (característica habitual del base) | Apache 2.0 | Safetensors, MLX, GGUF | Instrucciones generales, multilingüe |
| Samantha hands 0.5B (GGUF) | 0,5B aprox. | No disponible | No disponible en la información | GGUF | Misma tarea, para Windows/Linux |

El único comparable claro documentado es el propio modelo base Qwen2.5-1.5B-Instruct, del que este checkpoint es un ajuste fino. No hay otros modelos ajustados para la misma tarea mencionados en la información proporcionada.

## Limitaciones y advertencias

- **Alcance muy acotado**: el autor advierte explícitamente de que el modelo "elige herramientas" y no razona, no hace matemáticas difíciles ni escribe código como un modelo grande. No debe usarse fuera de su tarea de tool calling sin validar.
- **Sin salvaguardas propias**: el modelo por sí solo no verifica acciones destructivas (escribir, enviar o borrar); la app de Turing añade una confirmación al usuario y una guarda que rechaza selecciones incoherentes. En una integración propia es obligatorio implementar controles equivalentes antes de ejecutar acciones.
- **Sesgos**: no hay información publicada sobre sesgos del ajuste; al heredar el modelo base, arrastra los sesgos habituales de Qwen2.5-1.5B-Instruct, especialmente hacia el inglés.
- **Riesgo de alucinación de herramientas**: al ser un modelo pequeño de clasificación, puede invocar herramientas inexistentes o con argumentos inválidos; el 94% medido implica un 6% de fallos aun sobre peticiones de su dominio.
- **Idioma**: solo inglés según la model card; no se espera buen rendimiento en castellano sin un ajuste adicional.
- **Licencia**: Apache 2.0, permisiva para uso comercial, pero conviene conservar los avisos de atribución y verificar las condiciones del modelo base.
- **Repositorio con pocas señales de mantenimiento**: 34 descargas y 0 likes en la fecha de consulta; tamaño del repo 5,2 GB frente a los ~850 MB que menciona la card, presumiblemente por pesos adicionales en el árbol de ficheros. Verificar qué artefactos descargas antes de integrarlo en producción.
- **Hardware**: los pesos en formato MLX no son directamente portables a entornos con CUDA ni a servidores Linux estándar sin reconvertir o recurrir a la variante GGUF (que es otro modelo, de 0,5B).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/trommatic/samantha-hands-1.5b-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Variante GGUF 0.5B para Windows/Linux: https://huggingface.co/trommatic/samantha-hands-gguf
- Proyecto Turing: https://github.com/nulljosh/turing
- Documento de benchmarks del autor: https://github.com/nulljosh/turing/blob/main/docs/BENCHMARKS.md
- Descarga de la app para Mac: https://github.com/nulljosh/turing/releases/download/mac-app/SamanthaGUI.zip
- Demo en navegador: https://turing.jaybulb.com
