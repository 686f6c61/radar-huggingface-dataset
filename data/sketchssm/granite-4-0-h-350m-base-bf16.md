# SketchSSM/granite-4.0-h-350m-base-BF16

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un fichero de calibración portable de SketchSSM para el modelo base `ibm-granite/granite-4.0-h-350m-base` de IBM Granite 4.0, una arquitectura híbrida basada en Mamba-2. El fichero `calibration.pt` (792.005 bytes) almacena la base de sketches compartida por grupos y las puntuaciones de asignación Full-Gram necesarias para derivar tablas de rango por cabeza y frames ordenados; no incluye pesos del modelo.

SketchSSM es una técnica de compresión de estado recurrente desarrollada en el laboratorio SNU-ARC que reduce el coste de memoria y cómputo de los modelos de espacio de estados (SSM) mediante proyecciones de bajo rango sobre las cabezas de estado. Este bundle permite aplicar dicha técnica al modelo Granite 4.0 H 350M Base sin recalibrar, con soporte experimental en vLLM mediante el flag `--sketchssm`.

El interés práctico radica en que permite evaluar y desplegar Granite 4.0 H 350M con reducción de estado recurrente en producción, manteniendo la licencia Apache 2.0 del proyecto y del modelo base. Al ser un fichero derivado de los pesos en BF16 de un checkpoint concreto, la reproducibilidad depende de usar exactamente esa revisión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base híbrido Granite 4.0 H (Mamba-2); el fichero es un bundle de calibración SketchSSM |
| Parametros totales | No disponible (el repositorio no contiene pesos; el modelo base declara 350M en su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la calibración se genera con pesos BF16 del checkpoint `dc555b6939c863bb96034d1eae7601da36bd42e4` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (sujeta también a la licencia del modelo base) |
| Formato de pesos | Fichero `calibration.pt` (PyTorch, `torch.load(..., weights_only=True)`); sin pesos del modelo |

## Arquitectura y entrenamiento

El modelo base `ibm-granite/granite-4.0-h-350m-base` es un modelo híbrido de la familia Granite 4.0 H de IBM, con 28 capas recurrentes Mamba-2 identificadas en los índices 0-9, 11, 12, 14, 15, 16, 18-26 y 28-31 del modelo. Cada capa recurrente tiene 48 cabezas de estado con dimensión de clave K=128 y dimensión de valor V=32, y una única base de sketches compartida por grupo (`basis groups per layer = 1`).

El bundle SketchSSM se generó con el pipeline público del repositorio SNU-ARC (release 0.1.15) usando el fichero `collect.yaml` del propio repositorio. La base `omega` tiene forma `(28, 1, 31, 128)` en float32, con ventana W=16, sin factor de borrado (`erase factor = no`) y un tope de rango de asignación de 21. El proceso de empaquetado reasigna cada rango medio configurado desde los contenidos empaquetados y falla si alguna tabla no coincide con la del bundle original, lo que garantiza consistencia interna.

## Capacidades

- Reducción del estado recurrente de las 28 capas Mamba-2 del modelo base mediante proyecciones de bajo rango (sketches) sobre las cabezas de estado.
- Asignación dinámica de rangos por rango medio solicitado: los rangos verificados son 2, 4, 8 y 16, con las siguientes distribuciones de cabezas densas y con sketch:
  - Rango medio 2: 1 cabeza densa, 1343 cabezas con sketch.
  - Rango medio 4: 34 cabezas densas, 1310 con sketch.
  - Rango medio 8: 181 cabezas densas, 1163 con sketch.
  - Rango medio 16: 540 cabezas densas, 804 con sketch.
- Exportación de frames por rango medio mediante `python -m sketchssm.calibration export`.
- Integración con vLLM mediante `--sketchssm` y `--sketchssm-mean-rank`, con caché SSM en float32 (`--mamba-ssm-cache-dtype float32`).
- Verificación de integridad mediante `manifest.json` con SHA-256 de `calibration.pt`.
- No es un modelo generativo por sí mismo: no realiza generación de texto, razonamiento, código, tool calling ni capacidades multilingües; esas capacidades pertenecen al modelo base sobre el que se aplica.

## Casos de uso

- Evaluación de compresión de estado en Mamba-2: cargar el bundle en vLLM con distintos rangos medios (2, 4, 8, 16) para medir el impacto en perplejidad y latencia sobre el modelo Granite 4.0 H 350M Base en tareas de generación de texto.
- Despliegue de bajo consumo de memoria en entornos con VRAM limitada: aplicar SketchSSM al modelo de 350M para reducir la huella del estado recurrente en inferencia, útil en GPUs consumer.
- Investigación en técnicas de compresión de SSM: usar el bundle como referencia reproducible para comparar SketchSSM frente a otras aproximaciones (cuantización del estado, reducción de cabezas) sobre el mismo checkpoint.
- Integración en pipelines de vLLM: servir el modelo con `vllm serve` y el flag `--sketchssm` para experimentar con distintos rangos medios sin recalibrar.
- Auditoría de reproducibilidad: verificar mediante `manifest.json` que la calibración corresponde exactamente al checkpoint `dc555b6939c863bb96034d1eae7601da36bd42e4` en BF16.
- Desarrollo de extensiones del pipeline SketchSSM: reutilizar `collect.yaml` y el bundle como caso de prueba para nuevas versiones de la herramienta de calibración.
- Benchmarking de modelos híbridos pequeños: emplear Granite 4.0 H 350M con SketchSSM como baseline en estudios de eficiencia de arquitecturas SSM frente a transformers densos del mismo orden de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio únicamente documenta las tablas de asignación de rangos verificadas (cabezas densas y cabezas con sketch para rangos medios 2, 4, 8 y 16), sin métricas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio; el modelo base declara 350M parámetros, por lo que en BF16 rondaría los 0,7 GB de pesos más el estado SSM, pero no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible; por el tamaño del modelo base (350M), cabría en GPUs consumer (RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100), aunque no hay datos verificados en la información proporcionada.
- Cabe en GPU consumer: previsiblemente sí por el tamaño del modelo base, sin confirmación oficial.
- Opciones de despliegue: vLLM con soporte SketchSSM (`--sketchssm`, `--sketchssm-mean-rank`, `--mamba-ssm-cache-dtype float32`) y el paquete `sketchssm` para exportar frames.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no incluye comparativas con otras técnicas de compresión de SSM ni con otros modelos de la familia Granite. Como referencia contextual, el modelo base pertenece a la familia IBM Granite 4.0 H, pero no se aportan datos comparativos en la información disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: es un fichero de calibración de 792.005 bytes que debe combinarse con `ibm-granite/granite-4.0-h-350m-base` en la revisión `dc555b6939c863bb96034d1eae7601da36bd42e4` en BF16.
- La base `omega` y las puntuaciones de asignación dependen de los pesos; usar otra precisión o checkpoint requiere recalibrar.
- El soporte en vLLM es experimental (`--sketchssm`), por lo que puede cambiar entre versiones.
- La licencia Apache 2.0 del bundle está supeditada además a la licencia del modelo base; verificar los términos de IBM Granite antes de uso comercial.
- No se han publicado métricas de calidad tras aplicar SketchSSM; el impacto en perplejidad y en tareas downstream no está cuantificado en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base en esta ficha; deben consultarse en la model card de `ibm-granite/granite-4.0-h-350m-base`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SketchSSM/granite-4.0-h-350m-base-BF16
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-350m-base
- Repositorio SketchSSM: https://github.com/SNU-ARC/SketchSSM
- Guía de calibración portable: https://github.com/SNU-ARC/SketchSSM/tree/main/sketchssm/calibration#portable-calibration-file
