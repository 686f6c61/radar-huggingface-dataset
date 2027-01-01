# SergioHC95/stellarcoil-c6-rungc-1step-fix

## Resumen

SergioHC95/stellarcoil-c6-rungc-1step-fix es un modelo en formato ONNX publicado por el usuario SergioHC95, etiquetado con los términos `coilstellaration`, `stellarator` y `coilstellaration`, lo que lo vincula al ámbito de la fusión por confinamiento magnético y, más concretamente, al diseño de bobinas de stellarator. El repositorio no incluye pipeline, licencia, idiomas ni tamaño de pesos (0,0 GB en el momento de la consulta), y la model card es muy breve: describe una configuración "C6 Rung-C pure FP32 1-step K=10 Dual-Woodbury" con una compuerta "5-fold OOF val_dev Stage-0 gate" y "0 INT8".

El dato más relevante de la model card es la métrica declarada sobre un conjunto de validación denominado "DESC full Tier-2" con n = 2.743: 0,8585 en métrica estricta, 0,9673 en media y 0,7550 en modo "Tight", con un tiempo de proyección de 1,025 ms en Hugging Face. También declara cumplimiento "clean-room" (`no_eval_training: true`), es decir, sin exposición al split `eval` de `proxima-fusion/coilstellaration` durante entrenamiento, generación de profesor, calibración o selección.

Por su naturaleza, no es un modelo de lenguaje: se trata de un artefacto numérico especializado en una tarea de ingeniería (probablemente un surrogate o un solucionador aprendido para geometrías de bobinas), por lo que las secciones de capacidades lingüísticas, benchmarks estándar y comparativas con LLM no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | "C6 Rung-C pure FP32 1-step K=10 Dual-Woodbury" (descripción del autor; no se detalla la topología interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP32 puro; el autor indica "0 INT8" |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card describe el artefacto como "C6 Rung-C pure FP32 1-step K=10 Dual-Woodbury". Los términos "1-step", "K=10" y "Dual-Woodbury" sugieren un esquema de actualización o resolución de sistemas lineales en un único paso con una factorización de Woodbury de rango K = 10, y "Rung-C" apunta a una variante concreta de la familia de bobinas de stellarator. No se proporciona información sobre el número de capas, dimensiones internas, número de parámetros ni detalles de la función de pérdida.

En cuanto al entrenamiento, se menciona una "5-fold OOF val_dev Stage-0 gate", lo que indica validación cruzada fuera de pliegue (out-of-fold) en cinco particiones sobre un conjunto de desarrollo, con una etapa de selección ("gate") que decide el modelo final. Se declara explícitamente `no_eval_training: true`, con cero exposición a los límites del split `eval` de `proxima-fusion/coilstellaration` durante el entrenamiento, la generación del profesor, la calibración y la selección. No se especifican volúmenes de datos, composición del dataset ni técnicas de ajuste como RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Resolución de una tarea numérica de diseño o evaluación de bobinas de stellarator en un único paso ("1-step"), orientada a la familia "C6 Rung-C".
- Salida en FP32 puro, sin cuantización INT8, según declara el autor.
- Soporte declarado para la pista `fixed_shape` (formas fijas de entrada).
- Ejecución en formato ONNX, lo que permite inferencia portable con ONNX Runtime.
- Métricas declaradas por el autor sobre "DESC full Tier-2" (n = 2.743): 0,8585 estricta, 0,9673 media y 0,7550 en configuración Tight.
- Tiempo de proyección declarado: 1,025 ms en Hugging Face.
- No dispone de generación de texto, razonamiento lingüístico, código, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Optimización y evaluación rápida de candidatos de bobinas: dado que el modelo opera en un paso y con latencia declarada de ~1 ms, puede usarse como evaluador surrogate dentro de bucles de búsqueda o de optimización de geometrías de stellarator, filtrando configuraciones antes de pasar a simulaciones físicas completas.
- Integración en pipelines de diseño computacional: al estar en ONNX, se puede cargar con ONNX Runtime en Python o C++ y encadenar con código de geometría y solvers externos, evitando dependencias de frameworks de entrenamiento.
- Selección previa al cálculo con DESC: el modelo se entrenó y validó sobre métricas de DESC ("DESC full Tier-2"), por lo que cabe usarlo como filtro preliminar que descarte configuraciones con mala puntuación antes de lanzar el código DESC completo.
- Validación reproducible de diseños en entorno de formas fijas: la pista `fixed_shape` simplifica el despliegue en entornos con requisitos de forma estática, como exportaciones a C++, compiladores de grafos o aceleradores con formas fijas.
- Experimentación académica en fusión: como artefacto de solo ~0 GB en el repositorio, puede servir de punto de partida para equipos que quieran reproducir o comparar esquemas de actualización "1-step Dual-Woodbury" frente a métodos iterativos.
- Pruebas de conformidad y auditoría de datos limpios: la declaración `no_eval_training: true` permite emplearlo como referencia en protocolos de evaluación que exijan ausencia de fuga hacia el split `eval` de `proxima-fusion/coilstellaration`.
- Inferencia de baja latencia en CPU o GPU pequeña: al ser un modelo compacto en FP32 y ONNX, es compatible con despliegues locales sin GPU de gran memoria, aunque no se dispone de mediciones fuera del tiempo de proyección declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos valores reportados por el autor se refieren a su propio conjunto de validación ("DESC full Tier-2", n = 2.743):

| Metrica | Valor |
|---|---|
| Estricta (strict) | 0,8585 |
| Media (mean) | 0,9673 |
| Tight | 0,7550 |
| Tiempo de proyeccion en HF | 1,025 ms |

No se dispone de resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo se ejecuta en FP32, pero no se indica el número de parámetros ni la memoria necesaria.
- GPU recomendadas: no disponibles; no se documenta hardware de referencia.
- Compatibilidad con GPU de consumo: no disponible, aunque por tamaño de repositorio y formato ONNX cabe esperar ejecución en hardware modesto; no confirmado por el autor.
- Opciones de despliegue: ONNX Runtime (formato de pesos `onnx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de artefacto).
- Latencia y throughput: solo se declara un tiempo de proyección de 1,025 ms en Hugging Face; el resto no disponible.

## Comparativa con modelos similares

No se ha encontrado información sobre modelos comparables en la información disponible. El artefacto pertenece al dominio de diseño de bobinas de stellarator y no es equivalente a modelos de lenguaje; no se dispone de parámetros ni licencia para construir una tabla comparativa fiable.

| Aspecto | SergioHC95/stellarcoil-c6-rungc-1step-fix | Alternativa 1 | Alternativa 2 |
|---|---|---|---|
| Categoria | Surrogate / solucionador numerico para bobinas de stellarator (familia C6 Rung-C) | no disponible | no disponible |
| Parametros | no disponible | no disponible | no disponible |
| Contexto | no aplica | no disponible | no disponible |
| Rendimiento | 0,8585 strict / 0,9673 mean / 0,7550 Tight (val propio, n=2.743) | no disponible | no disponible |
| Licencia | no disponible | no disponible | no disponible |
| Disponibilidad | ONNX en Hugging Face | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita, el uso comercial y la redistribución quedan sin marco claro; conviene contactar con el autor o asumir ausencia de permiso.
- Model card mínima: no hay información sobre arquitectura interna, número de parámetros, datos de entrenamiento ni hiperparámetros; la reproducibilidad es muy limitada.
- Las métricas reportadas (0,8585 strict, 0,9673 mean, 0,7550 Tight) provienen del autor y de su propio conjunto de validación ("DESC full Tier-2"), sin evaluación independiente ni publicación de código de evaluación.
- El propio autor reporta una brecha notable entre la métrica media (0,9673) y la estricta (0,8585) y entre esta y la configuración Tight (0,7550), lo que indica que el rendimiento depende fuertemente del criterio de evaluación.
- Sin descargas ni "likes" registrados y repositorio de 0,0 GB: puede faltar el fichero de pesos en formato descargable o el artefacto puede estar incompleto en el momento de la consulta.
- Soporte limitado a la pista `fixed_shape`: no se garantiza funcionamiento con formas dinámicas ni con configuraciones diferentes de "C6 Rung-C".
- `no_eval_training: true` es una declaración del autor, no una auditoría externa verificable; dependerá de la confianza en su protocolo de entrenamiento.
- Sin capacidades lingüísticas, de tool calling ni de agentes: no debe usarse para tareas fuera de su dominio numérico.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-c6-rungc-1step-fix
- Repositorio de datos citado en la model card: `proxima-fusion/coilstellaration` (no se dispone de URL exacta en la información proporcionada)
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorio de código o demos.
