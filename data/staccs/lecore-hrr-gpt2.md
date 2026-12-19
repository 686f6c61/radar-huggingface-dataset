# staccs/lecore-hrr-gpt2

## Resumen

`staccs/lecore-hrr-gpt2` es un repositorio de Hugging Face publicado por el usuario `staccs` bajo licencia MIT, etiquetado como modelo de generación de texto en inglés y asociado a conceptos de atención lineal, representaciones holográficas (HRR) y memoria constante. El repositorio se presenta como un "open bake" en estado de trabajo en curso: la propia model card declara explícitamente que no contiene pesos en formato safetensors ni GGUF y que el circuito anunciado no está probado en los pesos que ejecuta este commit.

El contenido real del repositorio son ficheros de soporte: checkpoints en PyTorch (`runs303/hrr/final.pt`, `runs303/softmax/final.pt`, `checkpoints/mini_hrr_d768_L12.pt`, `checkpoints/gpt_tiny_hrr.pt`), un fichero de datos (`data/tinyshakespeare.txt`) y dos ficheros JSON de configuración/tokenizador. La model card incluye una tabla de "gate" con siete comprobaciones en estado `pending`, todas fallidas por la ausencia de `config.json`, y una lista de trabajo abierta que indica que ni la identidad base del modelo, ni el formato, ni la plantilla de chat, ni el punto de entrada de la pasada forward están resueltos.

Por tanto, este repositorio no es un modelo desplegable en producción: es un artefacto de investigación incompleto. Su relevancia actual es limitada y debe evaluarse como tal; cualquier uso en un pipeline real requeriría primero resolver los bloqueos listados por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas: gpt2, linear-attention, hrr, holographic, constant-memory; `model_type: unknown`) |
| Parametros totales | no disponible (el repo contiene checkpoints de 1,42 GB, 341,7 MB y 3,4 MB, sin especificar el modelo final) |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la card menciona "HRR gates" como cuantización, sin definición técnica) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | no disponible (no hay safetensors ni GGUF; solo ficheros `.pt` de PyTorch) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de forma verificable. Las etiquetas del repositorio apuntan a una variante de GPT-2 con atención lineal y representaciones holográficas (HRR, *holographic reduced representations*) orientada a memoria constante, pero el propio autor retira las afirmaciones de la card anterior sobre circuitos generados y sobre la presencia de un circuito SHA-256, QWork/1 o Leanify/1 en los pesos. La tabla de gate marca como `pending` las comprobaciones `stock-loader`, `base-identity`, `forward-reads-circuit`, `sha256-trace`, `leanify-trace`, `node-invariant` y `card`, todas con el mismo error: falta `config.json` en la caché de auditoría y no hay metadatos GGUF de los que derivarlo.

No se proporcionan datos de entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO o ajuste supervisado. El único dato de entrenamiento visible es la presencia de `data/tinyshakespeare.txt` (1,1 MB) como fichero de soporte, lo que sugiere un entrenamiento de escala reducida o de prueba, pero no se confirma. Tampoco se documenta ninguna innovación técnica validada: la lista de trabajo abierta incluye `host-forward` (identificar el punto de entrada real de la pasada forward), `circuit-site` (dónde se ejecutaría el circuito en un forward estándar), `circuit-coverage`, `tool-slot`, `trace-return` y `format`, todos sin cerrar.

## Capacidades

- Generación de texto: la pipeline declarada es `text-generation`, pero no hay pesos cargables en el repositorio, por lo que la capacidad no es verificable.
- Razonamiento, código y matemáticas: no disponible; no hay evidencia ni benchmarks.
- Soporte de tool calling / function calling: no disponible. La lista de trabajo menciona un `tool-slot` para emitir `sha256(hex)` y `leanify(fragment)` en el "slot nativo de herramientas de la familia", pero la card indica que no se detectó plantilla de chat ni slot de herramientas upstream.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: se anuncian memoria constante y atención lineal, pero el estado del gate no permite confirmarlas en los pesos presentes.

## Casos de uso

- Evaluación de arquitecturas de atención lineal: el repositorio puede servir como material de estudio para quien investigue variantes de GPT-2 con HRR y memoria constante, siempre que primero se reconstruya el `config.json` ausente y se valide la carga con el loader estándar de `transformers`.
- Auditoría de reproducibilidad: los checkpoints `.pt` y los JSON de configuración permiten inspeccionar qué se entrenó realmente (`runs303/hrr` frente a `runs303/softmax`) y comparar ambas rutas, aunque no se documenta el protocolo de entrenamiento.
- Banco de pruebas para validación de "bakes": la tabla de gate y la lista de trabajo abierta son un ejemplo concreto de checklist de verificación para artefactos de modelos; útil para diseñar procesos de auditoría de repositorios.
- Docencia sobre higiene de model cards: el repositorio ilustra cómo una card puede retirar afirmaciones previas y declarar estado `pending` en lugar de sostener claims no verificados.
- Prototipado de circuitos SHA-256/Leanify en el grafo del modelo: solo como línea de investigación, dado que `circuit-coverage`, `tool-slot` y `trace-return` están abiertos y no hay evidencia de ejecución.
- Integración en pipelines de CI/CD: no recomendada en su estado actual; el propio gate falla en `stock-loader` por ausencia de `config.json`, de modo que cualquier carga con `transformers` fallaría antes de generar un token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No hay pesos en safetensors ni GGUF, y el tamaño del modelo final no está declarado. Los ficheros `.pt` presentes (1,42 GB cada uno en `runs303/hrr/final.pt` y `runs303/softmax/final.pt`) no permiten inferir el tamaño del modelo desplegable.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable; el tamaño del repositorio (14,7 GB) sugiere que un despliegue completo exigiría al menos una GPU con decenas de GB de VRAM, pero es una estimación no confirmada.
- Opciones de despliegue: no disponible. La card menciona loaders de TensorFold para ROCm, MLX y MPS en PRs abiertos del repositorio `staccDOTsol/TensorFold` (PRs #4, #5 y #6), pero indica explícitamente que no se ha generado ningún token desde ningún checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no declara un modelo base identificable (`base_model: unknown` en la tabla de hechos, aunque el campo `base_model` del repositorio apunta a sí mismo como finetune), no hay benchmarks y no se puede establecer una comparación técnica fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene pesos en formatos estándar de despliegue (safetensors, GGUF); solo ficheros `.pt` de PyTorch sin `config.json`, lo que impide la carga con el loader estándar de `transformers`.
- Las siete comprobaciones del gate están en estado `pending` con el mismo error de configuración ausente; el autor retira explícitamente las afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos.
- No hay plantilla de chat ni slot nativo de herramientas detectado upstream, por lo que el uso conversacional o con function calling no está soportado.
- No se documentan datos de entrenamiento, número de tokens ni método de alineación; el riesgo de alucinación no puede acotarse empíricamente.
- El único idioma declarado es inglés; no hay soporte multilingüe confirmado.
- La licencia MIT permite uso comercial, pero el estado incompleto del artefacto hace que cualquier uso en producción sea inviable sin trabajo previo de reconstrucción y validación.
- La model card incluye enlaces promocionales a un servicio de radio en streaming (`fullstacc.fun`) ajenos al contenido técnico; deben ignorarse como fuente de información sobre el modelo.
- El repositorio se actualizó por última vez el 17 de diciembre de 2026 y no hay evidencia de que el gate se haya cerrado desde entonces.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/lecore-hrr-gpt2
- PRs de TensorFold mencionados en la card: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Enlace promocional incluido por el autor (sin relación técnica con el modelo): https://fullstacc.fun
