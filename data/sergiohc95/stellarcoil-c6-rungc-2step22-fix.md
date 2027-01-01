# SergioHC95/stellarcoil-c6-rungc-2step22-fix

## Resumen

`SergioHC95/stellarcoil-c6-rungc-2step22-fix` es un modelo publicado en Hugging Face por el usuario SergioHC95, orientado a la generación de bobinas (coils) para reactores de fusión de tipo stellarator dentro del dominio `coilstellaration`. El modelo se distribuye en formato ONNX y está etiquetado con `coilstellaration`, `stellarator` y `onnx`, lo que indica que su propósito es servir como componente de inferencia para el diseño o la evaluación de configuraciones de bobinas.

Según la model card, se trata de una variante "C6 Rung-C pure FP32 2-step K=10 Dual-Woodbury p22 (0 INT8)", es decir, un modelo en precisión completa FP32 sin cuantización INT8, con un esquema de dos pasos y una formulación Dual-Woodbury con K=10 y p22. El autor reporta métricas verbatim sobre el conjunto DESC completo de Tier-2 (n=2,743): 0,8680 en métrica estricta, 0,9738 en media y 0,7688 en Tight, con una proyección en Hugging Face de 1,557 ms.

Es relevante ahora porque aplica técnicas de álgebra lineal estructurada (Dual-Woodbury) a un problema de fusión por confinamiento magnético, un nicho poco cubierto por modelos de propósito general. Sin embargo, la información pública disponible es mínima: el repositorio ocupa 0,0 GB, no tiene descargas ni likes y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona formulación "2-step K=10 Dual-Woodbury p22") |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 puro; 0 INT8 según la model card |
| Idiomas soportados | no disponible (tarea numérica/geométrica, no lingüística) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura en términos de transformer, MoE o SSM. Lo que sí especifica es que se trata de una variante "C6 Rung-C pure FP32 2-step K=10 Dual-Woodbury p22 (0 INT8)", lo que sugiere un modelo de dos pasos con una parametrización Dual-Woodbury (K=10, p22) y precisión FP32 sin cuantización INT8. El identificador del repositorio incluye el sufijo `fix`, lo que indica una revisión o corrección de una versión anterior.

En cuanto al entrenamiento, la model card declara cumplimiento "clean-room" con `no_eval_training: true`, afirmando que no hubo exposición a las fronteras del split `eval` de `proxima-fusion/coilstellaration` durante el entrenamiento, la generación del profesor (teacher), la calibración ni la selección. No se proporcionan datos sobre número de tokens, composición del dataset, ni uso de RLHF o DPO.

## Capacidades

- Evaluación/generación en el dominio `coilstellaration` para configuraciones de bobinas de stellarator (track `fixed_shape`).
- Inferencia en formato ONNX, apta para despliegue en entornos con runtime ONNX.
- Métricas reportadas sobre el conjunto DESC completo de Tier-2 (n=2,743): 0,8680 strict, 0,9738 mean, 0,7688 Tight.
- Proyección en Hugging Face de 1,557 ms según la model card.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación de configuraciones de bobinas en pipelines de diseño de stellarators: el modelo puede puntuar o proyectar configuraciones `fixed_shape` dentro del flujo de `coilstellaration`, aprovechando sus métricas strict/mean/Tight reportadas.
- Integración en pipelines de optimización electromagnética: al distribuirse en ONNX y con una proyección de 1,557 ms, puede insertarse como componente de inferencia rápida dentro de bucles de búsqueda o selección de geometrías.
- Filtrado previo de candidatos: usar las métricas strict y Tight para descartar configuraciones de bobinas antes de simulaciones físicas más costosas.
- Reproducción de resultados de investigación: el autor reporta métricas verbatim sobre DESC Tier-2 (n=2,743), lo que permite verificar resultados en el mismo conjunto.
- Benchmarking interno de modelos de diseño de bobinas: sirve como referencia FP32 sin cuantización INT8 frente a variantes cuantizadas.
- Despliegue en entornos con runtime ONNX: al ser un artefacto ONNX, puede ejecutarse en infraestructura sin necesidad de frameworks de deep learning completos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Strict | 0,8680 | DESC Tier-2 completo (n=2,743) |
| Mean | 0,9738 | DESC Tier-2 completo (n=2,743) |
| Tight | 0,7688 | DESC Tier-2 completo (n=2,743) |
| Proyeccion HF | 1,557 ms | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,0 GB y no se declaran parámetros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime ONNX (ONNX Runtime); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card reporta una proyección HF de 1,557 ms; no se especifica hardware ni throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la misma categoría (diseño de bobinas para stellarators en `coilstellaration`) en la documentación proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SergioHC95/stellarcoil-c6-rungc-2step22-fix | no disponible | no disponible | Strict 0,8680 / Mean 0,9738 / Tight 0,7688 (DESC Tier-2) | no disponible | Hugging Face (ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Información pública muy escasa: sin licencia declarada, sin idiomas, sin pipeline y sin número de parámetros.
- El repositorio ocupa 0,0 GB, lo que no permite verificar el tamaño real de los pesos ni su contenido.
- No se declara licencia, por lo que el uso comercial queda sin autorización explícita y requiere contactar con el autor.
- Repositorio sin descargas ni likes: no hay evidencia comunitaria de uso o validación independiente.
- Las métricas reportadas (strict 0,8680, mean 0,9738, Tight 0,7688) provienen únicamente de la model card del autor sobre DESC Tier-2 y no han sido verificadas de forma independiente.
- El sufijo `fix` sugiere correcciones sobre una versión previa; no se documenta qué se corrigió ni si quedan problemas conocidos.
- El alcance está limitado al track `fixed_shape`; no se documenta soporte para otras configuraciones.
- No se documentan sesgos, riesgos de alucinación ni comportamiento fuera del dominio de stellarators.
- La afirmación de cumplimiento clean-room (`no_eval_training: true`) es una declaración del autor y no se acompaña de evidencia reproducible en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-c6-rungc-2step22-fix
- Dataset referenciado en la model card: `proxima-fusion/coilstellaration` (split `eval`)
