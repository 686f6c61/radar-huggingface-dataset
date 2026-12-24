# nonosthings/NextGen-Scripter-MLX-4bit

## Resumen

NextGen Scripter (MLX 4-bit) es un ajuste fino del modelo Qwen2.5-Coder-1.5B-Instruct desarrollado por el usuario nonosthings, orientado a tareas de asistencia en programación. El modelo se distribuye en formato MLX cuantizado a 4 bits, lo que lo hace específicamente adecuado para su ejecución en hardware de Apple Silicon mediante el framework MLX.

El problema que aborda es disponer de un asistente de código compacto y ligero que, además de lenguajes convencionales (Python, JavaScript, Rust, Go, etc.), soporta NonoScript v1, un lenguaje propietario del autor para widgets (`.nnw`) y archivos de estado de ánimo musical (`.nnmm`). Su relevancia es limitada: se trata de un modelo derivado con 0 descargas y 0 likes en el momento de la ficha, sin benchmarks publicados, por lo que debe evaluarse con cautela antes de considerarlo para producción.

La arquitectura subyacente es la del Qwen2.5-Coder-1.5B-Instruct (transformer denso de 1.500 millones de parámetros), ajustado mediante LoRA en MLX con pérdida enmascarada de prompt y fusión posterior en pesos standalone. El repositorio ocupa 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.500 millones (base Qwen2.5-Coder-1.5B-Instruct); no se especifica el recuento exacto tras el ajuste |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer denso de 1.500 millones de parámetros especializado en código. Sobre esa base se realizó un ajuste fino con LoRA en el framework MLX, empleando la opción `--mask-prompt` para aplicar la pérdida únicamente a los tokens de respuesta. Los adaptadores LoRA se fusionaron posteriormente en pesos standalone y el resultado se cuantizó a 4 bits.

El conjunto de datos de entrenamiento es nonosthings/NextGen-Scripter-Data, filtrado mediante comprobaciones automáticas: verificación de sintaxis para algunos lenguajes, pruebas unitarias para ejemplos de Python y JavaScript y un validador de NonoScript v1. La model card menciona además un "distillation teacher" identificado como mlx-community/Qwen2.5-Coder-7B-Instruct-4bit, aunque no detalla el procedimiento exacto de destilación. No se especifica el número de tokens de entrenamiento ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de código en Python, Swift/SwiftUI, JavaScript, TypeScript, Rust, Go, C/C++, Java, Kotlin, SQL, Bash, HTML/CSS, Ruby, C#, PHP y Lua.
- Soporte de NonoScript v1, incluyendo archivos `.nnw` (widgets) y `.nnmm` (music mood).
- Diagnóstico y corrección de errores con explicaciones.
- Explicación concisa de algoritmos, características de lenguaje y arquitectura.
- Generación de texto y modo conversacional (pipeline text-generation).
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés como idioma declarado.

## Casos de uso

- Asistencia de programación en el editor sobre macOS: al estar empaquetado en MLX 4-bit, puede ejecutarse localmente en un Mac con Apple Silicon para autocompletar y sugerir fragmentos de código sin conexión.
- Corrección de errores en scripts: el modelo diagnostica fallos y propone parches con explicación, útil en sesiones interactivas de depuración de scripts cortos.
- Generación de widgets NonoScript: es el caso diferencial del modelo; permite crear y editar archivos `.nnw` y `.nnmm` gracias al ajuste específico y al validador incluido en el dataset.
- Explicación de conceptos y algoritmos: adecuado para consultas puntuales sobre características de lenguajes o estructuras algorítmicas en un asistente de documentación.
- Prototipado rápido de scripts en Bash, SQL o Python: útil para generar borradores de scripts de automatización o consultas SQL que luego se revisan manualmente.
- Integración en herramientas de desarrollo locales en Apple Silicon: al usar MLX, se puede incrustar en aplicaciones nativas de macOS sin depender de CUDA ni de servicios en la nube.
- Traducción entre lenguajes de programación: el soporte de múltiples lenguajes permite reescribir fragmentos pequeños entre, por ejemplo, Python y JavaScript, aunque sin garantías de corrección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,9 GB en 4-bit, lo que sugiere un consumo de memoria del orden de 1 GB para los pesos, sin contar el contexto ni el overhead del runtime.
- GPU recomendadas: hardware de Apple Silicon (chips M1, M2, M3 o superiores), dado que el formato es MLX.
- Compatibilidad con GPU consumer: sí, en equipos Apple Silicon con memoria unificada; no está pensado para GPUs NVIDIA o AMD al distribuirse en MLX.
- Opciones de despliegue: framework MLX (librería `mlx`), según la model card. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, aunque podría ser necesario convertirlo a GGUF para ello.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NextGen Scripter MLX 4-bit | 1.5B (base) | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Ajuste específico con NonoScript |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | No disponible en esta ficha | Apache 2.0 | Hugging Face (modelo base oficial) | Modelo base sin ajuste |
| Qwen2.5-Coder-7B-Instruct | 7B | No disponible en esta ficha | Apache 2.0 | Hugging Face (usado como teacher) | Mayor tamaño, potencialmente más capaz |
| Modelos de código 1.5B en MLX (otros) | Variable | No disponible | Variable | Hugging Face | No se dispone de datos concretos en la información proporcionada |

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia pública de uso ni validación por la comunidad.
- No se han publicado benchmarks, por lo que no es posible verificar la calidad del ajuste frente al modelo base.
- El conjunto de datos de entrenamiento es propio del autor, con filtrado automático parcial (solo algunos lenguajes tienen comprobación de sintaxis); pueden persistir ejemplos erróneos.
- Idioma declarado únicamente inglés; no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- La longitud de contexto no está documentada; el ajuste con LoRA y prompt masking no garantiza que se conserve el contexto nativo del modelo base.
- Formato MLX: requiere Apple Silicon; para otros entornos habría que convertir los pesos.
- Riesgo de alucinación en APIs, librerías y sintaxis, especialmente en NonoScript y lenguajes con menos ejemplos filtrados.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse su disponibilidad.
- La licencia Apache 2.0 permite uso comercial, pero la base Qwen2.5-Coder-1.5B-Instruct también es Apache 2.0; aun así, el autor no ofrece garantías sobre el rendimiento del ajuste en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nonosthings/NextGen-Scripter-MLX-4bit
- Perfil del autor: https://huggingface.co/nonosthings
- Dataset de entrenamiento: https://huggingface.co/datasets/nonosthings/NextGen-Scripter-Data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Teacher de destilación: https://huggingface.co/mlx-community/Qwen2.5-Coder-7B-Instruct-4bit
