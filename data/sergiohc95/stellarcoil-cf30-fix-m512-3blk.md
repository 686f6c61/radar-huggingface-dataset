# SergioHC95/stellarcoil-cf30-fix-m512-3blk

## Resumen

StellarCoil-CF30-Fix-M512-3blk (`fixed_shape`) es un generador neuronal de bobinas para stellarators (dispositivos de fusion por confinamiento magnetico) publicado por SergioHC95 en Hugging Face. Se trata de un modelo de 3 bloques y dimension oculta `d=512` que opera en una unica pasada (`single-pass generator`) y produce propuestas de geometria de bobina en el espacio de la pista `fixed_shape` del benchmark CoilStellaration.

El modelo cuenta con 3.292.594 parametros en FP32 puro, sin operaciones de cuantizacion ni nodos constantes, y se distribuye como un unico archivo `model.onnx` de 12,56 MiB. Se entreno sobre el 100 % del split `train` del dataset `proxima-fusion/coilstellaration` (0 % del split `eval`) mediante destilacion exacta con un profesor Newton en GPU.

Su relevancia actual radica en que el diseno de bobinas de stellarators es una tarea de optimizacion cientifica de alto coste computacional, y este modelo demuestra que una red pequena (3,29 M de parametros) puede acelerar la generacion de coilsets con estricta factibilidad verificada con `metrics_utils_v2` oficial de DESC. La arquitectura exacta no se detalla en la model card (no se especifica si los 3 bloques son transformer, MLP residual u otra topologia), por lo que esa informacion queda como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador single-pass de 3 bloques con dimension oculta d=512; topologia interna no detallada (no disponible) |
| Parametros totales | 3.292.594 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de geometria, no de texto) |
| Tipos de cuantizacion | FP32 puro (`0` Cast, `0` Const, `0` INT8); sin cuantizacion |
| Idiomas soportados | no aplica / no disponible (modelo fisico, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, 12,56 MiB) |

## Arquitectura y entrenamiento

La model card describe un generador `single-pass` de 3 bloques con `d=512` y 3.292.594 parametros totales, en precision FP32 pura, sin nodos `Cast`, `Const` ni operaciones de cuantizacion INT8. El autor indica que el conteo oficial y el recursivo coinciden, lo que sugiere una arquitectura limpia y traducible sin ops adicionales. No se especifica en la informacion disponible si los bloques son de tipo transformer, MLP residual, MLP-mixer u otra familia, ni el mecanismo de attention o normalizacion empleado.

El entrenamiento se realizo sobre el 100 % del split `train` de `proxima-fusion/coilstellaration` con `no_eval_training = True` y cero exposicion al split oficial `eval`. La senal de supervision proviene de destilacion a partir de un profesor Newton ejecutado en GPU, lo que sugiere que el modelo aprende a emular el resultado de un optimizador fisico exacto (Newton sobre la funcion objetivo y restricciones de factibilidad) en una unica pasada. El autor reporta verificacion previa al envio con las `metrics_utils_v2` oficiales de DESC, ejecutadas en `x86_64` nativo.

## Capacidades

- Generacion de coilsets de stellarator en la pista `fixed_shape` en una unica pasada.
- Emulacion de un profesor Newton en GPU (destilacion) para producir soluciones con factibilidad estricta.
- Inferencia en FP32 puro exportada a ONNX, ejecutable en runtime ONNX sin dependencias de cuantizacion.
- Soporte para ejecucion en multiples hilos en `x86_64` (verificado en 4 configuraciones de hilos).
- Salida comparable con el benchmark oficial `metrics_utils_v2` de DESC.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (modelo de proposito especifico).
- No soporta capacidades multilingues, vision ni audio (modelo fisico, no linguistico).

## Casos de uso

- Optimizacion preliminar de bobinas en pipelines de diseno de stellarators: el modelo genera propuestas de coilset en una sola pasada (~0,250 ms de proyeccion en HF en la pista OOD), que luego pueden refinarse con un optimizador Newton exacto. Es adecuado porque reduce el coste de arranque de la optimizacion.
- Busqueda masiva de configuraciones factibles: con una factibilidad estricta reportada de 0,9480 en `100%-HF` y 0,5500 en OOD (`n=1000`), el modelo sirve para filtrar rapidamente candidatos antes de evaluaciones fisicas costosas.
- Benchmarking academico en CoilStellaration: util como baseline ligero (3,29 M de parametros) para comparar con `UP:coillean-l` y otras propuestas en la pista `fixed_shape`.
- Integracion en servicios ONNX de baja latencia: al ser un unico `model.onnx` de 12,56 MiB en FP32, se puede servir con `onnxruntime` en CPU `x86_64` con latencias de proyeccion en HF del orden de 0,250 ms, sin GPU.
- Prototipado en entornos con recursos limitados: el modelo cabe en memoria de una CPU o GPU consumer sin cuantizacion, lo que facilita experimentos en laboratorios con hardware modesto.
- Generacion de datasets aumentados para entrenamiento posterior: las salidas del modelo pueden usarse como inicializaciones o como datos sinteticos etiquetados con `metrics_utils_v2` para entrenar modelos mas grandes.

## Benchmarks y rendimiento

| Split / Pista | Factibilidad estricta | Mean Score | Rendimiento nativo x86_64 / proyeccion HF |
| --- | ---: | ---: | --- |
| `fixed_shape` (OOD `constellaration`, n=1000) | 0,5500 | 0,6976 | ~0,250 ms proy. HF (4/4 mas rapido que UP:coillean-l) |
| `fixed_shape` (100%-HF, n=1000) | 0,9480 | 0,9943 | 0,717-0,812x vs UP:coillean-l |

El autor reporta que el modelo es mas rapido en 4/4 conteos de hilos `x86_64` (0,717-0,812x respecto a `UP:coillean-l`). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de texto.

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia CPU; en GPU, el modelo pesa 12,56 MiB en FP32, por lo que el requisito de memoria es minimo (por debajo de 100 MB incluyendo buffers de runtime).
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; no se requiere A100/H100 ni similares.
- Compatibilidad con GPU consumer: si, cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque el caso de uso principal reportado es CPU `x86_64`.
- Despliegue: ONNX Runtime (CPU o GPU). No se reportan pesos GGUF, safetensors ni integracion con vLLM, llama.cpp, Ollama o TGI (no aplica).
- Latencia y throughput: ~0,250 ms de proyeccion HF en la pista OOD; 0,717-0,812x respecto a `UP:coillean-l` en 4/4 configuraciones de hilos `x86_64` (datos del autor, sin especificar hardware exacto).

## Comparativa con modelos similares

| Modelo | Parametros | Pista | Factibilidad estricta | Mean Score | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| StellarCoil-CF30-Fix-M512-3blk | 3,29 M | fixed_shape | 0,9480 (100%-HF) / 0,5500 (OOD) | 0,9943 / 0,6976 | apache-2.0 | ONNX en HF |
| UP:coillean-l | no disponible | fixed_shape | no disponible | no disponible | no disponible | usado como referencia de velocidad |
| Otros modelos de CoilStellaration | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion reportada en la informacion disponible es frente a `UP:coillean-l`, del que solo se aportan datos relativos de velocidad (0,717-0,812x y 4/4 mas rapido). No se dispone de otros modelos comparables con fichas completas.

## Limitaciones y advertencias

- Rendimiento degradado en distribucion OOD: la factibilidad estricta cae de 0,9480 (en `100%-HF`) a 0,5500 en `constellaration` OOD, lo que indica menor fiabilidad fuera del dominio de entrenamiento.
- Entrenamiento sin split de evaluacion: `no_eval_training = True` y 0 % de exposicion al split `eval`, por lo que las cifras de `100%-HF` pueden no reflejar generalizacion real a configuraciones no vistas.
- Especificacion arquitectonica incompleta: la model card no detalla la topologia de los 3 bloques, lo que dificulta reproducir el modelo o auditarlo.
- Sin informacion sobre sesgos: al ser un modelo fisico no se reportan sesgos sociales, pero no se documentan sesgos de dominio (p. ej., sesgo hacia geometrias presentes en el split `train`).
- Riesgo de alucinacion en sentido de dominio: en el 5,2 % de casos en `100%-HF` y el 45 % en OOD la factibilidad estricta falla, por lo que las propuestas deben verificarse siempre con `metrics_utils_v2`.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan patentes ni restricciones adicionales del dataset `proxima-fusion/coilstellaration` (revisar la licencia del dataset por separado).
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni comunidad que valide los resultados.
- Caso de uso restringido a la pista `fixed_shape`; otras pistas de CoilStellaration no estan cubiertas.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-cf30-fix-m512-3blk
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Paper de referencia: Ewers et al., *CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation*, arXiv:2611.12689 (https://arxiv.org/abs/2611.12689)
- Repositorio o demo adicional: no disponible en la informacion proporcionada.
