# SketchSSM/Qwen3.5-27B-BF16

## Resumen

SketchSSM/Qwen3.5-27B-BF16 no es un modelo de lenguaje al uso, sino un fichero de calibración (`calibration.pt`) para SketchSSM, una técnica de estado espacial (SSM) que se aplica sobre los pesos BF16 de Qwen/Qwen3.5-27B, un modelo de 27 000 millones de parámetros basado en Gated DeltaNet. Lo desarrolla el usuario SketchSSM a partir del repositorio público SNU-ARC/SketchSSM (versión 0.1.15) y no contiene pesos del modelo, solo la base de sketches compartida por grupos y las puntuaciones de asignación Full-Gram necesarias para derivar tablas de rango por cabeza y frames ordenados.

El problema que resuelve es la compresión eficiente de las capas recurrentes del modelo base: en lugar de almacenar estados recurrentes densos de dimensión 128×128 por cabeza, SketchSSM permite proyectar cada cabeza sobre una base de bajo rango con un factor de borrado y una ventana de 16, reduciendo el coste de memoria y cómputo en inferencia. Con un rango medio de 8 se obtienen 3 cabezas densas y 2301 cabezas con sketch sobre 2304 totales.

Es relevante ahora porque aparece el 31 de diciembre de 2026 con 0 descargas y 0 likes, y está pensado para integrarse en vLLM mediante el flag `--sketchssm`. Su utilidad depende de usar exactamente la revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9` de Qwen3.5-27B en BF16, ya que la base y las puntuaciones de asignación dependen de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State-space model (SketchSSM) sobre Gated DeltaNet; 48 capas recurrentes calibradas |
| Parametros totales | No disponible (el fichero no contiene pesos; el modelo base tiene 27 000 millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (calibración recogida con pesos BF16); otras precisiones requieren recalibrar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (sujeta además a la licencia del modelo base) |
| Formato de pesos | No aplica: fichero `calibration.pt` cargable con `torch.load(..., weights_only=True)`; 32 130 565 bytes |

## Arquitectura y entrenamiento

La calibración se ha generado con el pipeline público `sketchssm.calibration` (release 0.1.15) sobre Qwen3.5-27B en BF16 en la revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`. El fichero incluye la base `omega` en float32 con forma (48, 16, 78, 128): 48 capas recurrentes, 16 grupos de base por capa, 78 componentes por grupo y dimensión de clave 128. Cada capa tiene 48 cabezas de estado, con dimensiones K=128 y V=128, ventana W=16, factor de borrado activado y tope de rango de asignación 60.

Las capas recurrentes calibradas son los índices 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22, 24, 25, 26, 28, 29, 30, 32, 33, 34, 36, 37, 38, 40, 41, 42, 44, 45, 46, 48, 49, 50, 52, 53, 54, 56, 57, 58, 60, 61 y 62. El empaquetado (`package`) reasigna cada rango medio configurado y falla si la tabla derivada no coincide con la tabla del bundle, lo que actúa como verificación de integridad. No hay información sobre datos de entrenamiento, RLHF ni DPO, porque el fichero no entrena el modelo base sino que deriva una representación comprimida de sus estados recurrentes.

## Capacidades

- Compresión de estados recurrentes de Qwen3.5-27B mediante base de sketches compartida por grupos y asignación Full-Gram por cabeza.
- Derivación de tablas de rango por cabeza y frames ordenados para cualquier rango medio solicitado.
- Verificación de integridad mediante `manifest.json` con SHA-256 de `calibration.pt` y de los resultados por rango medio.
- Integración con vLLM mediante `--sketchssm` y `--sketchssm-mean-rank`, con caché SSM en float32 (`--mamba-ssm-cache-dtype float32`).
- Exportación de frames con el paquete SketchSSM (`python -m sketchssm.calibration export`).
- Rangos medios verificados: 2 (0 cabezas densas, 2304 con sketch), 4 (1 densa, 2303 con sketch), 8 (3 densas, 2301 con sketch) y 16 (47 densas, 2257 con sketch).
- No realiza generación de texto por sí mismo: es un artefacto auxiliar de calibración.

## Casos de uso

- Despliegue de Qwen3.5-27B con memoria reducida en vLLM: cargando el modelo con `--sketchssm SketchSSM/Qwen3.5-27B-BF16 --sketchssm-mean-rank 8` se sustituyen 2301 de las 2304 cabezas recurrentes por representaciones de rango bajo, lo que reduce el estado recurrente en servidores con VRAM limitada.
- Ajuste fino del compromiso calidad/memoria: elegir entre rango medio 2, 4, 8 o 16 permite escoger cuántas cabezas quedan densas (0, 1, 3 o 47) según la tolerancia a pérdida de calidad y la VRAM disponible.
- Investigación en compresión de SSM: el fichero sirve como referencia reproducible para comparar esquemas de asignación de rango por cabeza en modelos Gated DeltaNet de 48 capas.
- Auditoría de reproducibilidad: `manifest.json` con SHA-256 permite verificar que la calibración corresponde exactamente a la revisión BF16 del modelo base.
- Pipeline de exportación offline: `python -m sketchssm.calibration export --mean-rank 8 --out frames.pt` genera frames reutilizables en entornos sin acceso a Hugging Face en tiempo de carga.
- Evaluación de latencia en producción: al reducir el coste de las capas recurrentes, se puede medir el impacto en throughput de servidores vLLM antes de adoptar la técnica de forma permanente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para la calibración en sí (ocupa 32,1 MB en disco); para Qwen3.5-27B en BF16 se necesita aproximadamente 54 GB de pesos más estado recurrente y caché KV, no cuantificado en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del modelo base, caben en A100 80 GB, H100 80 GB o H200, y no en GPUs de consumo de 24 GB en BF16 sin cuantización adicional.
- Cabe en consumer GPU: no en BF16 para el modelo base completo; el fichero de calibración sí cabe en cualquier equipo.
- Opciones de despliegue: vLLM con soporte SketchSSM (`--sketchssm`, `--sketchssm-mean-rank`, `--mamba-ssm-cache-dtype float32`) y el paquete `sketchssm` para exportación offline. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SketchSSM/Qwen3.5-27B-BF16 | No aplica (calibración de 32,1 MB) | No disponible | Compresión SSM sobre Gated DeltaNet | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-27B | 27 000 millones | No disponible | Gated DeltaNet | No disponible en la información | Hugging Face |
| Mamba-2 | No disponible | No disponible | SSM | Apache 2.0 | Disponible públicamente |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El repositorio ocupa 0,0 GB y tiene 0 descargas y 0 likes: es un artefacto recién publicado y sin validación comunitaria.
- La calibración depende de los pesos exactos de Qwen3.5-27B en BF16 en la revisión `81a287ca484a5e71148f5beb7f367bb5286d70f9`; con otra precisión o checkpoint hay que recalibrar.
- No contiene pesos del modelo: no es utilizable de forma autónoma.
- Los idiomas soportados no están declarados en la información disponible.
- La licencia Apache 2.0 del fichero se combina con la licencia del modelo base, que no se detalla en la información proporcionada; conviene verificarla antes de uso comercial.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de la pérdida de calidad al aplicar rangos bajos (2, 4 u 8).
- El soporte en vLLM es específico de SketchSSM (`--sketchssm`) y no está disponible en versiones estándar.
- No hay información sobre sesgos, riesgo de alucinación ni límites de contexto, al ser un artefacto auxiliar y no un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/SketchSSM/Qwen3.5-27B-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio SketchSSM: https://github.com/SNU-ARC/SketchSSM
- Guía de calibración portable: https://github.com/SNU-ARC/SketchSSM/tree/main/sketchssm/calibration#portable-calibration-file
- Calibración (revisión BF16): https://huggingface.co/Qwen/Qwen3.5-27B/tree/81a287ca484a5e71148f5beb7f367bb5286d70f9
