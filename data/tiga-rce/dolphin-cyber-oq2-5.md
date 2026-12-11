# TiGa-RCE/dolphin-cyber-oQ2.5

## Resumen

dolphin-cyber-oQ2.5 es una cuantizacion mixta de precision del modelo dolphin-cyber, un modelo de lenguaje de aproximadamente 8.030 millones de parametros con arquitectura tipo Llama. Lo publica el usuario TiGa-RCE en Hugging Face y esta generado con la herramienta oQ (oMLX v0.8.6rc1), un esquema de cuantizacion de precision mixta orientado al runtime MLX de Apple. El objetivo del artefacto es ofrecer el modelo original en un formato muy comprimido (3,3 bits efectivos por peso) para poder ejecutarlo en hardware con memoria unificada limitada, tipicamente equipos Mac con Apple Silicon.

La relevancia de esta publicacion es fundamentalmente practica: reduce un checkpoint de 8.000 millones de parametros a unos 3,3 GB de almacenamiento, lo que permite su despliegue en equipos de consumo. No obstante, se trata de un artefacto derivado y no de un modelo entrenado desde cero: no incluye informacion sobre el dataset de entrenamiento, el proceso de alineamiento ni los idiomas soportados, y la model card se limita a documentar la distribucion de bits de la cuantizacion.

El modelo base (dolphin-cyber) no esta documentado en la informacion disponible, por lo que los datos sobre capacidades, rendimiento y limitaciones deben tratarse con cautela. La ficha recoge exclusivamente lo que puede verificarse a partir de los metadatos y la model card, e indica explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (segun tag `llama`); detalles no disponibles |
| Parametros totales | 8.030.277.632 (8,03 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixta: affine 2-bit grupo 64, affine 3-bit grupo 128, affine 3-bit grupo 64, affine 5-bit grupo 64 y BF16 residual; media efectiva 3,300 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX), tag `mlx`, `oq`, `quantized` |
| Tamano del repositorio | 3,3 GB (3.085 GiB de pesos) |
| Libreria de inferencia | MLX |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer tipo Llama, segun la etiqueta `llama` del repositorio. No hay informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. Tampoco se documenta el proceso de entrenamiento: se desconoce el volumen de tokens, la composicion del dataset y si hubo fases de RLHF, DPO u otro tipo de alineamiento.

Lo que si esta documentado es el esquema de cuantizacion. La herramienta oQ (oMLX v0.8.6rc1) aplica precision mixta asignando distintos anchos de bit a distintos tensores: el 71,77% de los pesos logicos (5,763 B) se almacena en affine 3-bit con grupo 128 (3,25 bits efectivos); el 15,15% (1,216 B) en affine 2-bit con grupo 64 (2,50 bits efectivos); el 6,54% (0,525 B) en affine 3-bit con grupo 64 (3,50 bits efectivos); otro 6,54% (0,525 B) en affine 5-bit con grupo 64 (5,50 bits efectivos); y un 0,003% permanece en BF16. El resultado es un checkpoint de 3.085 GiB con una media efectiva de 3,300 bits por peso. Esta estrategia preserva mas precision en los tensores considerados sensibles y comprime mas agresivamente el resto, un enfoque habitual para reducir el dano por cuantizacion en modelos pequenos.

## Capacidades

- Generacion de texto autoregresiva: capacidad basica esperada de un modelo tipo Llama de 8 B, aunque no hay documentacion especifica del modelo base.
- Razonamiento y codigo: no disponible; la model card no detalla capacidades concretas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion en runtime MLX: el formato esta optimizado para Apple Silicon mediante la libreria MLX.

## Casos de uso

- Inferencia local en equipos Mac con Apple Silicon: el checkpoint de 3,3 GB permite cargar el modelo en memoria unificada de equipos con 8-16 GB, algo inviable con el modelo en BF16 (unos 16 GB). Adecuado para prototipado y pruebas en local.
- Asistentes de texto offline: al ejecutarse con MLX sin dependencia de servicios en la nube, puede emplearse en entornos con requisitos de privacidad donde los datos no deben salir del dispositivo.
- Experimentacion con cuantizacion mixta: util para investigadores que quieran evaluar el impacto de oQ a 3,3 bits efectivos frente a cuantizaciones uniformes de 4 bits en tareas de generacion.
- Pruebas de integracion con MLX: sirve como banco de pruebas para pipelines que usen la libreria MLX en macOS, validando carga de safetensors cuantizados y latencia en hardware de consumo.
- Generacion de texto en aplicaciones de escritorio: para herramientas nativas de macOS que requieran un modelo pequeno embebido y no dependan de una API externa.
- Evaluacion comparativa de calidad tras cuantizacion agresiva: permite medir la degradacion respecto al modelo original en tareas como resumen o respuesta a preguntas, aunque requiere disponer del checkpoint sin cuantizar para la comparacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 3,3 GB para los pesos en el formato cuantizado, mas overhead de activaciones y cache KV. En la practica, un equipo con 8 GB de memoria unificada deberia poder cargarlo; 16 GB ofrece margen comodo.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4). No es directamente compatible con CUDA sin conversion previa a otro formato.
- GPU de consumo: cabe en cualquier Mac con Apple Silicon y 8 GB o mas de memoria unificada. En GPUs NVIDIA no es utilizable tal cual.
- Opciones de despliegue: MLX (libreria nativa), oMLX para el esquema de cuantizacion. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| dolphin-cyber-oQ2.5 | 8,03 B | no disponible | oQ mixta 3,3 bits/peso | no disponible | safetensors MLX |
| Modelo base dolphin-cyber | 8,03 B (presumible) | no disponible | BF16 (presumible) | no disponible | no disponible |
| Cuantizacion uniforme 4-bit equivalente | 8,03 B | no disponible | 4 bits/peso | depende del base | GGUF / MLX |

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada, por lo que la comparativa se limita a aspectos de formato y tamano.

## Limitaciones y advertencias

- La cuantizacion a 3,3 bits efectivos es agresiva y puede degradar la calidad de generacion respecto al modelo original, especialmente en tareas de razonamiento y codigo; no se aportan metricas de degradacion.
- No hay informacion sobre sesgos del modelo base ni sobre el proceso de alineamiento, por lo que no puede garantizarse un comportamiento seguro en produccion.
- Riesgo de alucinacion no evaluado; sin benchmarks ni evaluaciones publicadas.
- Licencia no especificada: no puede confirmarse el uso comercial. Es imprescindible verificar la licencia del modelo base antes de cualquier despliegue.
- Idiomas soportados desconocidos; no se garantiza un rendimiento adecuado en castellano.
- El formato MLX limita el despliegue a ecosistema Apple; no es portable directamente a CUDA sin conversion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- El repositorio se actualizo el mismo dia de su creacion (2026-12-10); el autor advierte de que versiones anteriores deben descargarse de nuevo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TiGa-RCE/dolphin-cyber-oQ2.5
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
