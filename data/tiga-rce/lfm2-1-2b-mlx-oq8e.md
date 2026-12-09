# TiGa-RCE/LFM2-1.2B-MLX-oQ8e

## Resumen

LFM2-1.2B-MLX-oQ8e es una version cuantizada del modelo LFM2 de 1.2B parametros, publicada por el usuario TiGa-RCE en Hugging Face. Se trata de una conversion al formato MLX (el framework de Apple para ejecucion de modelos en silicio Apple) mediante la herramienta oQ de oMLX v0.8.6rc1, que aplica cuantizacion de precision mixta con un promedio efectivo de 8,501 bits por peso. El checkpoint resultante ocupa 1,158 GiB y mantiene la totalidad de los 1.170.340.608 parametros del modelo original en formato afín de 8 bits con grupos de 64, salvo un 0,011% que permanece en BF16.

El modelo base LFM2 (Liquid Foundation Model 2) es una familia de modelos desarrollados por Liquid AI, pero la informacion proporcionada en esta ficha no incluye detalles sobre la arquitectura original, el entrenamiento ni las capacidades del modelo base. Esta publicacion concreta es un artefacto de cuantizacion: su proposito es permitir la ejecucion eficiente del modelo LFM2-1.2B en hardware Apple mediante MLX, reduciendo el peso del checkpoint a aproximadamente 1,2 GB.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio no incluye pipeline declarado, licencia, idiomas soportados ni model card del modelo original. La fecha de creacion indicada (2026-12-09) y el contador de descargas (0) sugieren una publicacion reciente y sin traccion. Cualquier evaluacion de capacidades debe remitirse al modelo base LFM2-1.2B de Liquid AI, cuyos datos no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2 de Liquid AI; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín 8 bits con grupo de 64 (99,989% de los pesos); BF16 (0,011%); promedio efectivo 8,501 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX); libreria mlx |
| Tamano del checkpoint | 1,244 GB / 1,158 GiB |
| Herramienta de cuantizacion | oQ (oMLX v0.8.6rc1) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura del modelo base LFM2-1.2B. Se sabe que el checkpoint contiene 1.170.340.608 parametros logicos, todos ellos almacenados en el tensor del modelo de lenguaje, sin componentes adicionales (no se mencionan cabezas de vision, audio ni modulos separados). La cuantizacion aplicada es de precision mixta: el 99,989% de los pesos usa formato afín de 8 bits con tamano de grupo 64, y un 0,011% permanece en BF16, lo que da un promedio efectivo de 8,501 bits por peso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base recibio RLHF, DPO u otras tecnicas de alineacion.

La innovacion tecnica de esta publicacion es exclusivamente la cuantizacion mediante oQ de oMLX, una herramienta que genera checkpoints optimizados para MLX. El autor indica que el modelo fue re-cuantizado con oMLX v0.8.6rc1 y recomienda volver a descargarlo si se tenia una copia anterior. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia en el modelo base.

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no se detalla en la informacion proporcionada.
- Razonamiento, codigo y matematicas: no disponible; no se documentan capacidades especificas del modelo base.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking: no disponible.
- Vision o audio: no disponible; el checkpoint solo contiene pesos de lenguaje.
- Ejecucion en Apple Silicon: capacidad confirmada por el formato MLX y la libreria declarada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint en formato MLX esta disenado para ejecutarse con la libreria mlx en equipos Mac con chip M1/M2/M3/M4, aprovechando la memoria unificada. Su tamano de 1,158 GiB permite cargarlo en configuraciones con 8 GB o mas de memoria unificada.
- Prototipado rapido de aplicaciones de texto en local: al ser un modelo de 1.2B parametros cuantizado a 8 bits, permite iterar en un portatil sin depender de GPU dedicada ni de servicios en la nube.
- Pruebas de cuantizacion y comparativas de calidad: util para investigadores que quieran evaluar el impacto de la cuantizacion oQ a 8 bits frente al modelo original en BF16.
- Despliegue en entornos con restricciones de memoria: el checkpoint de 1,2 GB encaja en dispositivos con poca RAM, lo que facilita su uso en demos y entornos educativos.
- Evaluacion de la cadena de herramientas oMLX: sirve como caso de prueba para validar el flujo de cuantizacion y carga de modelos MLX en pipelines propios.
- Generacion de texto offline en aplicaciones de escritorio para macOS: integrable en apps nativas que usen MLX como backend de inferencia sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1,2 GB para los pesos en 8 bits, mas overhead de activaciones y cache KV (no cuantificado en la informacion proporcionada).
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX. No se garantiza compatibilidad con GPU NVIDIA o AMD a traves de MLX.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 8 GB o superior; el checkpoint de 1,158 GiB deja margen para el contexto y el runtime.
- Opciones de despliegue: libreria mlx y ecosistema oMLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no consumen checkpoints MLX de forma nativa.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2-1.2B-MLX-oQ8e (esta ficha) | 1,17B | no disponible | Afín 8 bits (8,501 bits/peso) | no disponible | MLX safetensors |
| LFM2-1.2B (modelo base, Liquid AI) | 1,2B | no disponible | BF16 (presumible) | no disponible | safetensors |
| Alternativas de ~1B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones del modelo base en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible. Se recomienda consultar la model card oficial de LFM2-1.2B de Liquid AI para obtener parametros de contexto, licencia y benchmarks.

## Limitaciones y advertencias

- La model card no declara licencia; no se puede confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base LFM2-1.2B antes de cualquier uso en produccion.
- No se declaran idiomas soportados; el comportamiento multilingue es desconocido.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para este checkpoint.
- La cuantizacion a 8 bits puede introducir degradacion respecto al modelo en BF16; no se aportan metricas de calidad comparativas.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPU NVIDIA/AMD sin reconversion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en una fecha futura respecto a la mayoria de publicaciones; conviene tratar el artefacto con cautela y verificar su integridad.
- No hay informacion sobre la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TiGa-RCE/LFM2-1.2B-MLX-oQ8e
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- Modelo base LFM2 de Liquid AI: no disponible en la informacion proporcionada
- Paper, blog o demo del modelo base: no disponible en la informacion proporcionada
