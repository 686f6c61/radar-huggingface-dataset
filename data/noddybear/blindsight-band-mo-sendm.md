# Noddybear/blindsight-band-mo-sendm

## Resumen

`Noddybear/blindsight-band-mo-sendm` es un adaptador LoRA (PEFT) publicado por el usuario Noddybear sobre el modelo base `Qwen/Qwen3.8-27B`. Por las etiquetas declaradas (`steganography`, `model-organism`, `ai-safety-research`, `untrusted-monitoring`, `ai-control`) se trata de un "model organism" de investigación en seguridad de IA: un modelo deliberadamente modificado para estudiar comportamientos concretos (en este caso, canales de comunicación esteganográfica y su detección por parte de monitores no confiables) dentro de experimentos de control de IA.

El repositorio pesa 1,4 GB y contiene pesos en formato safetensors compatibles con la librería `peft`, lo que indica que no es un modelo completo sino un conjunto de pesos de adaptador que debe cargarse sobre el modelo base Qwen. La licencia es `other` y el acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia es acotada pero específica: no está pensado para uso productivo general, sino como artefacto reproducible para investigadores que trabajan en monitoreo de modelos, evaluación de riesgos de canales encubiertos y protocolos de control de IA. El número de descargas (8) y de likes (0) refleja un uso muy minoritario y reciente (creado en diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B |
| Parametros totales | No disponible (adaptador de 1,4 GB en disco; parametros del base no disponibles) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, dato no disponible) |
| Tipos de cuantizacion | No disponible (pesos safetensors del adaptador; la cuantizacion depende del base) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante PEFT sobre el modelo base `Qwen/Qwen3.8-27B`. No se dispone de información sobre el rango del adaptador, los módulos objetivo, la tasa de aprendizaje, el número de pasos ni la composición del dataset de entrenamiento. El tamaño del repositorio (1,4 GB) es coherente con un adaptador de rango medio-alto o con múltiples adaptadores empaquetados, pero no permite inferir la configuración exacta.

Las etiquetas indican que el entrenamiento forma parte de un experimento de "model organism" orientado a seguridad: se busca inducir en el modelo un comportamiento concreto (transmisión de información por un canal esteganográfico, presumiblemente "blindsight") para después evaluar si monitores no confiables (`untrusted-monitoring`) son capaces de detectarlo. No se ha publicado información sobre si hubo RLHF, DPO u otras técnicas de alineamiento, ni sobre innovaciones técnicas de decodificación o atención.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen, sujetos a la modificación introducida por el adaptador.
- Comportamiento inducido de canal encubierto (esteganografía) según las etiquetas del repositorio; no se detalla el mecanismo exacto.
- Uso previsto como objeto de estudio en experimentos de monitoreo no confiable y control de IA.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingües: no disponible (depende del base y no se documenta en la información proporcionada).
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible.

## Casos de uso

- Investigación en control de IA: usar el adaptador como modelo-organismo para medir la tasa de detección de canales encubiertos por parte de monitores automáticos, comparando con el modelo base sin adaptador.
- Evaluación de protocolos de monitoreo no confiable: entrenar y validar clasificadores o LLM-jueces que detecten intentos de comunicación esteganográfica en las salidas del modelo.
- Estudios de reproducibilidad en seguridad: replicar experimentos de "blindsight" con un artefacto público y versionado, registrando condiciones de carga (modelo base, precisión, prompts).
- Análisis de robustez de adaptadores LoRA: comparar el comportamiento del adaptador frente a variantes del modelo base y frente a cuantizaciones distintas para observar si el comportamiento inducido persiste.
- Docencia y formación en seguridad de IA: ilustrar de forma práctica cómo un adaptador pequeño puede alterar el comportamiento de un modelo grande sin cambiar sus pesos principales.
- Auditoría de artefactos en Hugging Face: servir como caso de estudio para diseñar políticas de acceso restringido y revisión de repositorios etiquetados como `model-organism`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende íntegramente del modelo base `Qwen/Qwen3.8-27B`; el adaptador añade una sobrecarga pequeña respecto al base (1,4 GB en disco en safetensors, menos en memoria si se fusiona o se carga en fp16/bf16).
- GPU recomendadas: no disponible en la información proporcionada; para un modelo base de 27B se requerirían GPU de clase A100/H100 o configuraciones multi-GPU, pero este dato no está confirmado en la ficha del repositorio.
- ¿Cabe en GPU de consumo? No disponible; depende del base y de la cuantizacion elegida.
- Opciones de despliegue: carga mediante la librería `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA de tipo model-organism para investigación en control de IA).

## Limitaciones y advertencias

- Es un modelo-organismo de investigación: su comportamiento está deliberadamente alterado y no debe usarse como asistente general ni en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su distribución y reproduce solo bajo esas condiciones.
- Licencia `other`: no se especifican los términos exactos; es imprescindible revisar el texto de la licencia antes de cualquier uso, especialmente comercial.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- No hay información sobre sesgos, riesgo de alucinación ni evaluación de calidad de salida.
- La dependencia del modelo base `Qwen/Qwen3.8-27B` implica que cualquier cambio en el base o en la versión de PEFT puede afectar al comportamiento del adaptador.
- No se documenta el mecanismo exacto del canal esteganográfico ni las condiciones bajo las que se activa, lo que dificulta su reproducción sin acceso al material del autor.
- Número de descargas y likes muy bajos: no hay evidencia comunitaria de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Noddybear/blindsight-band-mo-sendm
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Librería PEFT: https://huggingface.co/docs/peft
