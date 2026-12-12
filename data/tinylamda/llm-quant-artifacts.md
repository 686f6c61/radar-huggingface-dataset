# TinyLamda/llm-quant-artifacts

## Resumen
`TinyLamda/llm-quant-artifacts` no es un modelo entrenado, sino un repositorio de artefactos de investigación sobre cuantización de grandes modelos de lenguaje. Contiene checkpoints con cuantización falsa (fake-quantized) de pesos a 4 bits con grupos de 128, empaquetados de forma sin pérdidas en un formato propietario `.lqz`, junto con materiales auxiliares para estudios de atención y poda. El autor lo describe explícitamente como material de transferencia entre sus propias máquinas y no como una release lista para inferencia.

El repositorio deriva de siete modelos base: Qwen3-1.7B, Qwen3-4B, Qwen3-8B, Llama-3.1-8B-Instruct, Llama-3.1-8B, Llama-3.2-3B-Instruct y Llama-2-7b-hf. Cada carpeta conserva la licencia del modelo del que procede, de ahí la licencia agregada "per-model". El tamaño total del repositorio es de 220,8 GB, coherente con almacenar múltiples variantes cuantizadas y estadísticas de calibración.

Su relevancia es metodológica: documenta un pipeline reproducible de cuantización (métodos de grupo, bases PCA por capa, suavizado de canales, estadísticas de segundo momento para calibración y estudios de localidad de máscaras de poda) con verificación de integridad mediante sha256 por tensor. No obstante, no ofrece pesos directamente cargables en un runtime estándar ni garantías de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de los modelos base: Qwen3 y Llama 3.x/2) |
| Parametros totales | Variable por carpeta: 1,7B, 3B, 4B, 7B y 8B (según modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base) |
| Tipos de cuantizacion | Pesos a 4 bits con grupo de 128 (fake-quantized); formato `.lqz` con tabla fp16 de 16 entradas e índices de 4 bits; otros tensores en crudo |
| Idiomas soportados | no disponible |
| Licencia | per-model (Apache-2.0 para Qwen3; Llama 3.1/3.2/2 Community License para los Llama) |
| Formato de pesos | `.lqz` (empaquetado propietario), más `model.pt` original restaurable; no safetensors ni GGUF |

## Arquitectura y entrenamiento
El repositorio no entrena modelos: aloja checkpoints derivados de modelos base ya existentes, sometidos a un proceso de cuantización falsa a 4 bits por grupo de 128. El formato `.lqz` explota el hecho de que un grupo de 128 valores de 4 bits solo puede contener 16 valores fp16 distintos, almacenando una tabla de 16 entradas fp16 más 128 índices de 4 bits; el resto de tensores se guarda en crudo. La decodificación es exacta (tensores bit-idénticos), verificada mediante sha256 por tensor contra `manifest.json`.

Junto a los checkpoints se incluyen materiales de calibración y de estudio: escalas de suavizado por canal para el método `g_qoq`, bases del lado de clave y bases PCA del lado de peso por capa, bases de suavizado de un baseline tipo SmoothAttention con escalas atadas sobre pares rotatorios, estadísticas de segundo momento para el ajuste de las bases, ventanas de evaluación tokenizadas de WikiText-2 y C4, y cachés de un estudio de localidad de máscaras de poda con permutaciones de canales y perfiles de frecuencia de retención. No se documentan datos de entrenamiento propios, RLHF/DPO ni innovaciones de decodificación.

## Capacidades
- No es un modelo con capacidades de inferencia propias: es un conjunto de artefactos de investigación.
- Permite reproducir estudios de cuantización a 4 bits con grupos de 128 sobre modelos Qwen3 y Llama.
- Restauración bit-exacta de los tensores originales mediante la herramienta complementaria y verificación sha256.
- Evaluación de perplejidad sobre ventanas tokenizadas de WikiText-2 y C4 incluidas en el repositorio.
- Estudio de atención con bases del lado de clave y suavizado por canal (SmoothAttention-style).
- Estudio de localidad de máscaras de poda con permutaciones de canales por calibración.
- Soporte de tool calling, agentes, visión o multilingüismo: no disponible (depende del modelo base, no documentado aquí).

## Casos de uso
- Reproducción de experimentos de cuantización: restaurar los checkpoints `.lqz` con la herramienta del autor y comparar perplejidad en WikiText-2 y C4 frente a los pesos originales.
- Investigación en compresión de modelos: analizar el impacto de grupos de 128 a 4 bits y de las bases PCA por capa en la calidad resultante.
- Estudio de atención eficiente: reutilizar las bases del lado de clave y las estadísticas de calibración para evaluar variantes tipo SmoothAttention.
- Análisis de poda estructurada: emplear las cachés de localidad de máscaras para estudiar la estabilidad de canales bajo calibración.
- Verificación de integridad de artefactos: usar `manifest.json` y los sha256 por tensor como referencia en pipelines de auditoría de pesos.
- Transferencia entre máquinas del propio grupo: mover checkpoints empaquetados de forma compacta y restaurarlos de forma exacta en el destino.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible para inferencia directa; el repositorio no es una release ejecutable.
- Los pesos base subyacentes van de 1,7B a 8B parámetros, por lo que en fp16 requerirían aproximadamente entre 3,4 GB y 16 GB de VRAM, y en 4 bits entre 1 GB y 4 GB, pero estas cifras son estimaciones sobre el modelo base, no sobre el formato `.lqz`.
- GPU recomendadas: no disponible.
- Despliegue con vLLM, llama.cpp, Ollama o TGI: no disponible; el formato `.lqz` requiere la herramienta complementaria del autor para restaurar a `model.pt`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. El repositorio no es un modelo comparable directamente con alternativas de la misma categoría; los modelos base (Qwen3 y Llama 3.x/2) sí tendrían comparativas propias, pero este repositorio no publica métricas que permitan establecerlas.

## Limitaciones y advertencias
- No es una release lista para inferencia: el autor indica explícitamente que son artefactos de investigación sin garantía de calidad.
- El formato `.lqz` es propietario y requiere la herramienta complementaria para restaurar los pesos.
- La licencia es "per-model": cada carpeta hereda la licencia del modelo base, incluidas las Llama Community License con sus políticas de uso aceptable.
- Uso comercial sujeto a las licencias de Meta para las carpetas `l31i/`, `l31/`, `l32i/` y `l2/`.
- Las rutas de metadatos son relativas y los ficheros de estadísticas referencian el sha256 de su base, lo que exige mantener la estructura de directorios intacta.
- Sin datos publicados de idiomas, sesgos, alucinación o rendimiento en producción.
- El repositorio ocupa 220,8 GB, con requisitos de almacenamiento considerables para su descarga y restauración.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/TinyLamda/llm-quant-artifacts
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Llama-3.1-8B-Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Modelo base Llama-3.1-8B: https://huggingface.co/meta-llama/Llama-3.1-8B
- Modelo base Llama-3.2-3B-Instruct: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Modelo base Llama-2-7b-hf: https://huggingface.co/meta-llama/Llama-2-7b-hf
