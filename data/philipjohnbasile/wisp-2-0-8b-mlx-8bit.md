# philipjohnbasile/Wisp-2-0.8B-MLX-8bit

## Resumen

Wisp-2-0.8B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Wisp-2-0.8B, desarrollada por philipjohnbasile. Se trata de un modelo especializado en autocompletado de código en el cursor mediante fill-in-the-middle (FIM), diseñado específicamente para ejecutarse en local sobre Apple Silicon. Con 752 millones de parámetros reales, el modelo se posiciona como una alternativa ligera para asistentes de código integrados en el editor, donde la latencia por pulsación de tecla es crítica.

El modelo emplea una arquitectura derivada de la familia Qwen3.5 (tag `qwen3_5`) con innovaciones propias del autor: gated DeltaNet y multi-token prediction con decodificación especulativa. Estas técnicas buscan reducir la latencia de generación sin sacrificar la calidad del completado, algo esencial en un caso de uso interactivo donde cada milisegundo cuenta. El autor reporta una latencia de pulsación en caliente de 27,49 ms (p50) en un Apple M5 Max.

La relevancia de este modelo radica en su enfoque: no compite en tareas generales de razonamiento o conversación, sino que se optimiza para un nicho concreto (completado de código FIM) con un tamaño que cabe holgadamente en memoria unificada de equipos consumer de Apple. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 con gated DeltaNet y multi-token prediction (decodificación especulativa) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existe versión BF16 del modelo base |
| Idiomas soportados | Código (language: code); idiomas naturales no especificados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 bits) |

## Arquitectura y entrenamiento

La arquitectura parte de la familia Qwen3.5, según el tag `qwen3_5`, e incorpora mecanismos de gated DeltaNet, una variante de atención lineal con estado recurrente que reduce el coste computacional frente a la atención cuadrática estándar. El modelo también implementa multi-token prediction, lo que permite generar varios tokens por paso y habilita decodificación especulativa, técnica clave para reducir la latencia en escenarios interactivos de autocompletado.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La model card se centra en el caso de uso FIM (fill-in-the-middle) y en métricas de latencia y exactitud sobre un benchmark propio denominado "Wisp Blind Tier-1 Repo-Context FIM", con 566 muestras, 30 repositorios y 11 lenguajes. La cuantización a 8 bits en MLX la realiza el propio autor (`quantized_by: philipjohnbasile`) a partir del modelo base BF16.

## Capacidades

- Completado de código fill-in-the-middle (FIM) en formato PSM (prefix-suffix-middle) y SPM (suffix-prefix-middle).
- Autocompletado en el cursor orientado a latencia baja para integración en editores.
- Multi-token prediction con decodificación especulativa para acelerar la generación.
- Generación de texto y conversación según el pipeline declarado (`text-generation`, `conversational`).
- Soporte multilingüe de código: el benchmark del autor cubre 11 lenguajes de programación.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Autocompletado en el editor: el modelo está diseñado para insertar código en la posición del cursor usando contexto de prefijo y sufijo; su latencia de 27,5 ms p50 en M5 Max lo hace adecuado para sugerencias que aparecen mientras se escribe.
- Asistente de código local en Apple Silicon: al ser una cuantización MLX de 8 bits, puede ejecutarse en memoria unificada de equipos Mac sin depender de la nube, lo que resulta útil en entornos con requisitos de privacidad.
- Relleno de funciones incompletas: el formato FIM permite completar cuerpos de funciones a partir de la firma y el contexto del repositorio, útil en tareas de mantenimiento y refactorización.
- Generación de tests unitarios a partir de contexto de repositorio: el modelo puede completar bloques de test siguiendo el patrón del código circundante, aunque su especialización FIM limita la generación libre.
- Integración en pipelines de CI/CD para sugerencias de parche: puede emplearse como componente de completado en herramientas internas que propongan fragmentos de código sobre un diff.
- Prototipado de asistentes de código embebidos: su tamaño reducido (0,9 GB de repo) facilita incluirlo en aplicaciones de escritorio o plugins de IDE con recursos limitados.
- Evaluación de técnicas de decodificación especulativa: sirve como banco de pruebas para investigar multi-token prediction en modelos pequeños orientados a código.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| Wisp Blind Tier-1 Repo-Context FIM (post-2026-06-01, n=566, 30 repos, 11 lenguajes) | Exact Match (100% PSM) | 32,86 |
| Wisp Blind Tier-1 Repo-Context FIM | Exact Match (100% SPM) | 30,56 |
| Wisp Blind Tier-1 Repo-Context FIM | Latencia en caliente p50 (M5 Max, ms) | 27,49 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 0,9 GB en 8 bits; en memoria unificada de Apple Silicon se requiere aproximadamente 1 GB para los pesos más overhead de ejecución.
- GPU recomendadas: Apple Silicon (M-series) con MLX; el autor reporta mediciones en un M5 Max.
- Compatibilidad con GPU consumer: el formato MLX está orientado a Apple Silicon; no está pensado para GPUs NVIDIA. Para estas sería necesario convertir los pesos a otro formato.
- Opciones de despliegue: MLX (librería declarada, `library_name: mlx`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia: 27,49 ms p50 en pulsación en caliente sobre M5 Max según el autor. No se dispone de datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Wisp-2-0.8B-MLX-8bit | 752 M | no disponible | FIM code completion, MLX | Apache 2.0 | safetensors (MLX 8-bit) |
| Wisp-2.1-1.5B-Pro MLX | no disponible | no disponible | FIM code completion, MLX | no disponible en la informacion | MLX |
| Wisp-2-0.8B (BF16) | 752 M | no disponible | FIM code completion | Apache 2.0 | safetensors (BF16) |

El autor menciona que la edición Wisp-2.1-1.5B-Pro alcanza 30,4 ms de latencia en caliente, 37,99% de Exact Match en Tier-1 ciego y 90,0% ejecutable en Tier-2A, con 1,64 GB. No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en FIM y código: su rendimiento en tareas generales de lenguaje natural o razonamiento no está documentado y probablemente sea limitado.
- Resultados de benchmarks declarados por el autor y marcados como no verificados (`verified: false`); deben tomarse con cautela.
- No se especifica la longitud de contexto, lo que impide planificar su uso con repositorios grandes o ventanas extensas.
- Idiomas naturales soportados no documentados; la model card solo declara `code`.
- Alucinación de código: como todo modelo generativo, puede producir APIs inexistentes o fragmentos sintácticamente válidos pero semánticamente incorrectos.
- Sesgos: no se documentan análisis de sesgo; en código pueden reflejar patrones de los repositorios de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento no documentados.
- Formato MLX restringe el despliegue a Apple Silicon; no hay soporte documentado para CUDA, ROCm ni CPU genérica.
- La información sobre entrenamiento (tokens, dataset, RLHF/DPO) es inexistente, lo que dificulta evaluar su robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Wisp-2-0.8B-MLX-8bit
- Modelo base BF16: https://huggingface.co/philipjohnbasile/Wisp-2-0.8B
- Edición Wisp-2.1-1.5B-Pro MLX: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX
- Edición Wisp-2.1-1.5B-Pro BF16: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro
- Playground Wisp 2: https://huggingface.co/spaces/philipjohnbasile/wisp-2-demo
- Playground Wisp 2.1: https://huggingface.co/spaces/philipjohnbasile/wisp-2-1-demo
- Colección The Wisp Family Fieldbook: https://huggingface.co/collections/philipjohnbasile/the-wisp-family-fieldbook-series-6b046d3efc921b5ab45b42f5
- Sitio del proyecto: https://wisp.science
