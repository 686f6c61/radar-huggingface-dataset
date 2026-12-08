# TemitopeOlaoluwa/fundamentals-of-llms-assignment1

## Resumen

Este repositorio, publicado bajo el identificador `TemitopeOlaoluwa/fundamentals-of-llms-assignment1`, no es un modelo de lenguaje listo para uso en producción, sino la entrega de una asignación de un curso sobre fundamentos de LLM. Contiene dos implementaciones personalizadas en PyTorch (una denominada "baseline" y otra "variant"), cada una con su propio código fuente en Python y sus pesos guardados en formato `.pt` (`baseline/best.pt` y `variant/best.pt`).

El paquete incluye herramientas de línea de comandos para generar texto y evaluar los modelos, así como un fichero `environment.txt` que registra las dependencias de entrenamiento y una carpeta `tests/` con pruebas del estudiante. El tamaño del repositorio es de aproximadamente 0,2 GB, lo que sugiere modelos de pequeña escala orientados a fines didácticos más que a despliegue real.

La relevancia de este repositorio es limitada fuera del contexto académico: no hay información pública sobre arquitectura, número de parámetros, datos de entrenamiento ni resultados de benchmarks. Se trata, por tanto, de un artefacto educativo que ilustra el ciclo completo de entrenamiento y evaluación de un modelo de lenguaje, pero que no debe confundirse con un modelo base o instructivo publicable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos personalizados en PyTorch, sin detalle) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`.pt`) |

## Arquitectura y entrenamiento

La model card indica únicamente que se trata de "custom PyTorch models" con dos variantes ("baseline" y "variant") que conservan código fuente Python separado. No se especifica si la arquitectura es un transformer decoder-only, un modelo híbrido o cualquier otra familia; tampoco se documentan el número de capas, dimensión oculta, número de cabezas de atención ni el tokenizador empleado.

Respecto al entrenamiento, el fichero `environment.txt` registra los paquetes usados, pero no se detalla el volumen de tokens, la composición del dataset, ni si hubo fases de ajuste fino supervisado o preferencias (RLHF/DPO). El texto de evaluación se suministra por separado, lo que refuerza el carácter de ejercicio académico del paquete. No se documenta ninguna innovación técnica destacable (atención lineal, decodificación especulativa, etc.).

## Capacidades

- Generación de texto mediante el comando `tools.py generate`, con control del dispositivo (`cpu`), el prompt y el número de tokens a generar.
- Evaluación sobre un texto externo mediante el comando `tools.py evaluate`, que permite calcular métricas sobre `EVAL_TEXT`.
- Ejecución en CPU, según los ejemplos de la model card (`--device cpu`).
- Presencia de pruebas del estudiante en `tests/` para validar el comportamiento del código.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- No se documentan capacidades multilingües ni idiomas soportados.

## Casos de uso

- Reproducción de ejercicios académicos: el paquete permite ejecutar los comandos de generación y evaluación tal como se describen en la model card, sirviendo para verificar la entrega de la asignación.
- Estudio del ciclo de entrenamiento en PyTorch: el código fuente separado de `baseline` y `variant` facilita comparar dos configuraciones de un mismo ejercicio didáctico.
- Docencia en fundamentos de LLM: el repositorio puede usarse como ejemplo de estructura de entrega (código, pesos, tests, `manifest.json`, `environment.txt`).
- Auditoría de reproducibilidad: la conservación del `manifest.json` y del SHA del commit en el Hub permite trazar la versión exacta evaluada.
- Prácticas de evaluación con texto externo: el comando `evaluate` admite un `EVAL_TEXT` separado, útil para experimentar con distintos conjuntos de validación en el aula.
- Pruebas de integración en CPU: los ejemplos con `--device cpu` permiten ejecutar el modelo en entornos sin GPU, adecuado para laboratorios docentes con hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio (0,2 GB) sugiere que los pesos caben holgadamente en memoria de sistema, pero no se especifica el número de parámetros.
- GPU recomendadas: no disponibles; los ejemplos de la model card emplean `--device cpu`.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del paquete es plausible que quepa en cualquier GPU de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: ejecución directa con Python y PyTorch mediante los scripts `baseline/source/tools.py` y `variant/source/tools.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque la información pública del repositorio no permite identificar arquitectura, tamaño ni propósito más allá de ser una entrega de curso.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no hay datos sobre arquitectura, parámetros, contexto, tokenizador ni datos de entrenamiento.
- Licencia no especificada: no se puede asumir permiso para uso comercial ni redistribución.
- Idiomas no declarados: se desconoce si el modelo genera texto coherente en castellano o en cualquier otro idioma.
- Riesgo de alucinación y baja calidad esperable: al tratarse de un modelo de ejercicio académico de pequeño tamaño, la calidad de generación será limitada.
- Código no auditado: la model card advierte explícitamente de ejecutar solo código de confianza; los scripts incluidos no han pasado una revisión de seguridad pública.
- Pesos en formato `.pt`: requieren cargar código Python arbitrario, lo que implica riesgos de seguridad si no se inspecciona el código antes de ejecutarlo.
- Sin pipeline declarado en Hugging Face: no es un modelo listo para usar con `transformers` ni con inferencia estándar.
- Fecha de creación futura en los metadatos (2026-12-08): conviene verificar la consistencia de los datos del repositorio antes de citarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TemitopeOlaoluwa/fundamentals-of-llms-assignment1
