# SergioHC95/stellarcoil-c6-rungc-2step16-fix

## Resumen

SergioHC95/stellarcoil-c6-rungc-2step16-fix es un modelo ONNX publicado por el usuario SergioHC95 en Hugging Face, orientado a la generacion de bobinas (coils) para reactores de fusion de tipo stellarator dentro del contexto del proyecto Coil Stellarator. El modelo esta etiquetado con los tags `coilstellaration`, `stellarator` y `onnx`, y su nombre indica una configuracion concreta: simetria C6, topologia Rung-C, cuantizacion en FP32 puro, un esquema de dos pasos denominado "2-step" con K=10, descomposicion Dual-Woodbury y una resolucion o configuracion "p16", sin ninguna capa en INT8.

La model card reporta resultados sobre un conjunto de validacion Tier-2 de 2.743 casos (n=2,743): un 0,8637 en metrica estricta y un 0,9721 en metrica media, con 0,7613 en la variante Tight. Tambien indica una proyeccion de inferencia en Hugging Face de 1,352 ms. El modelo declara cumplimiento de tipo clean-room (`no_eval_training: true`), es decir, sin exposicion a los limites del split `eval` del dataset `proxima-fusion/coilstellaration` durante entrenamiento, generacion del profesor, calibracion o seleccion.

La relevancia actual es acotada: se trata de un artefacto muy especializado y recien publicado (creado y actualizado el mismo dia, 1 de enero de 2027), con 0 descargas y 0 likes. El repositorio pesa 0,0 GB, lo que sugiere que los pesos no estan subidos o son de tamano despreciable. No se dispone de informacion publica sobre arquitectura de red, licencia o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto ONNX; la card menciona "2-step K=10 Dual-Woodbury", sin detallar la red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo no linguistico; no aplica contexto de texto) |
| Tipos de cuantizacion | FP32 puro (0 INT8), segun la model card |
| Idiomas soportados | no disponible (tarea de generacion de bobinas, no de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura de la red neuronal. La model card solo aporta etiquetas internas de configuracion: simetria C6, topologia Rung-C, modo "pure FP32", esquema "2-step" con K=10, uso de Dual-Woodbury y una variante "p16" sin capas INT8. Tampoco se detallan el numero de tokens ni la composicion del dataset de entrenamiento.

El unico dato relevante sobre el entrenamiento es la declaracion de cumplimiento clean-room (`no_eval_training: true`), segun la cual el modelo no tuvo exposicion a los limites del split `eval` del dataset `proxima-fusion/coilstellaration` durante las fases de entrenamiento, generacion del profesor, calibracion o seleccion. La card indica que la evaluacion se realizo sobre un Tier-2 completo con n=2.743 casos.

## Capacidades

- Generacion de bobinas para stellarators en la pista `fixed_shape` (unico track declarado como soportado).
- Inferencia exportada a ONNX, con una proyeccion reportada de 1,352 ms en Hugging Face.
- Cumplimiento declarado de clean-room respecto al split `eval` del dataset de referencia.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingue.

## Casos de uso

- Diseno asistido de bobinas para stellarators: el modelo genera configuraciones de bobina bajo la pista `fixed_shape`, util como generador inicial en bucles de optimizacion de campo magnetico.
- Filtrado rapido de candidatos: con inferencia proyectada de 1,352 ms por muestra, puede emplearse como pre-filtro para descartar configuraciones de baja calidad antes de simulaciones fisicas costosas.
- Integracion en pipelines ONNX: al estar en formato ONNX y FP32 puro, se puede desplegar con `onnxruntime` en entornos de inferencia sin dependencias de frameworks de entrenamiento.
- Validacion de metricas de generacion: sirve como referencia interna para reproducir los valores reportados (0,8637 strict, 0,9721 mean, 0,7613 Tight) sobre el Tier-2 de n=2.743.
- Investigacion sobre esquemas Dual-Woodbury aplicados a generacion de bobinas: el artefacto documenta una configuracion concreta (2-step, K=10, p16) que puede compararse frente a variantes.
- Base para experimentos de reproducibilidad: al declarar `no_eval_training: true`, es util en estudios que requieran separacion estricta entre entrenamiento y evaluacion sobre `proxima-fusion/coilstellaration`.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Precision estricta (strict) | 0,8637 | Tier-2, n=2.743 |
| Precision media (mean) | 0,9721 | Tier-2, n=2.743 |
| Tight | 0,7613 | Tier-2, n=2.743 |
| Latencia proyectada en HF | 1,352 ms | no especificado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible; no se indica el numero de parametros ni el tamano de los pesos (el repositorio ocupa 0,0 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un artefacto ONNX, es desplegable con `onnxruntime` (CPU o GPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la card reporta 1,352 ms de proyeccion en Hugging Face; no se indica throughput ni condiciones de medida (hardware, batch).

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (generacion de bobinas para stellarators en formato ONNX) ni se aportan referencias externas.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin confirmacion del autor.
- Repositorio de 0,0 GB y 0 descargas: no hay evidencia de que los pesos esten efectivamente publicados; conviene verificar los archivos antes de integrarlo.
- Sin documentacion de arquitectura, parametros ni datos de entrenamiento: la reproducibilidad y la auditoria tecnica son limitadas.
- Evaluacion restringida a un unico track (`fixed_shape`) y a un unico conjunto (Tier-2, n=2.743): no hay evidencia de generalizacion a otras topologias o condiciones.
- Metricas autoinformadas por el autor, sin verificacion independiente ni comparativa con lineas base.
- Sin informacion sobre sesgos, alucinacion o robustez fuera de la distribucion del dataset de referencia.
- Las cifras de latencia (1,352 ms) no especifican hardware ni tamano de batch, por lo que no son directamente extrapolables a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-c6-rungc-2step16-fix
- Dataset referenciado en la card: `proxima-fusion/coilstellaration` (sin URL directa proporcionada)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
