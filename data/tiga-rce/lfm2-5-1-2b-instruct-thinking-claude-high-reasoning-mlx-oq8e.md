# TiGa-RCE/LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ8e

## Resumen

LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ8e es una cuantizacion en formato MLX del modelo LFM2.5-1.2B-Instruct-Thinking, un modelo de lenguaje de aproximadamente 1.170 millones de parametros. Lo publica el usuario TiGa-RCE en Hugging Face, no el desarrollador original del modelo base (Liquid AI, autor de la familia LFM). El problema que resuelve es el de permitir la ejecucion eficiente de un modelo de ~1.2B en hardware Apple Silicon mediante el framework MLX, con pesos cuantizados en precision mixta.

La cuantizacion se ha realizado con la herramienta oQ de oMLX (version v0.8.6rc1), que aplica precision mixta: el 99.989% de los pesos se almacena en formato affine de 8 bits con grupo de 64, mientras que un 0.011% permanece en BF16. El resultado es una media efectiva de 8.501 bits por peso y un checkpoint de 1.158 GiB (1.244 GB), lo que reduce significativamente el espacio frente a los pesos originales en BF16.

Se trata de un artefacto derivado, no de un modelo entrenado desde cero: hereda las capacidades del LFM2.5-1.2B-Instruct-Thinking original (razonamiento con etiquetas think, instrucciones) y las adapta al ecosistema MLX para inferencia local en Mac. Su relevancia es practica: ofrece un modelo de razonamiento pequeno y cuantizado listo para `mlx-lm` en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2.5 de Liquid AI; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 1.170.340.608 (~1.17B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 8-bit con grupo de 64 (99.989% de pesos) + BF16 (0.011%); media efectiva 8.501 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), libreria `mlx` |
| Tamano del checkpoint | 1.158 GiB / 1.244 GB |
| Herramienta de cuantizacion | oQ (oMLX v0.8.6rc1) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM2.5 de Liquid AI, descrita como una arquitectura transformer orientada a dispositivos de borde. La informacion proporcionada no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "Instruct-Thinking" del nombre sugiere un ajuste para seguir instrucciones y para generar razonamiento explicito mediante etiquetas think, aunque no se aportan datos verificables sobre el proceso.

La innovacion tecnica documentada en esta ficha es exclusivamente la cuantizacion: oQ aplica precision mixta seleccionando capas o tensores sensibles para mantenerlos en BF16 (0.011% de los pesos) y cuantizando el resto a affine 8-bit con grupo de 64. Esto preserva parcialmente la calidad numerica de los componentes criticos mientras reduce el almacenamiento a 1.158 GiB. No se documentan tecnicas como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto y seguimiento de instrucciones, heredadas del modelo LFM2.5-1.2B-Instruct.
- Razonamiento explicito mediante etiquetas think (modo "Thinking" indicado en el nombre).
- Inferencia en Apple Silicon a traves de MLX (`mlx-lm`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modo thinking podria habilitarlo, pero no esta documentado.
- Vision o audio: no disponible.

## Casos de uso

- Inferencia local en Mac: el checkpoint MLX de 1.158 GiB se carga en memoria unificada de Apple Silicon, permitiendo ejecutar un modelo de razonamiento sin GPU dedicada ni servicios en la nube.
- Prototipado de aplicaciones de razonamiento: el modo thinking permite generar cadenas de razonamiento para tareas de logica o matematicas basicas en un entorno de desarrollo local.
- Asistentes personales offline: al ejecutarse integramente en el dispositivo, es adecuado para escenarios con requisitos de privacidad donde los datos no deben salir del equipo.
- Evaluacion comparativa de cuantizaciones: sirve para medir la perdida de calidad de una cuantizacion 8-bit mixta frente a los pesos BF16 originales en tareas de instruccion y razonamiento.
- Educacion e investigacion: modelo pequeno y ligero para experimentar con tecnicas de prompting de razonamiento y etiquetas think en hardware asequible.
- Integracion en pipelines MLX: al usar el formato nativo de MLX, se puede incorporar en scripts y herramientas basadas en `mlx-lm` para generacion de texto por lotes en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 1.158 GiB en disco; en ejecucion se requiere memoria adicional para el contexto y los estados de atencion, por lo que conviene reservar al menos 2-3 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y posteriores), dado que el formato es MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o superior; no esta pensado para GPUs NVIDIA/AMD con CUDA o ROCm.
- Opciones de despliegue: `mlx-lm` (libreria indicada en el modelo); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato es especifico de MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-Thinking-mlx-oQ8e (este) | ~1.17B | no disponible | MLX safetensors 8-bit mixto | no disponible | Cuantizacion comunitaria de oQ |
| LFM2.5-1.2B-Instruct-Thinking (base) | ~1.17B | no disponible | safetensors BF16 | no disponible | Modelo original de Liquid AI |
| Otras cuantizaciones GGUF de la familia LFM2.5 | ~1.17B | no disponible | GGUF | no disponible | Requieren llama.cpp en lugar de MLX |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto derivado: no es un modelo oficial de Liquid AI; la cuantizacion la realiza un tercero (TiGa-RCE) sin garantias de validacion exhaustiva.
- La cuantizacion a 8 bits puede introducir degradacion en tareas de razonamiento sensibles a la precision numerica, especialmente en matematicas o cadenas largas de pensamiento.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse en el modelo base original antes de usarlo en produccion.
- Idiomas y contexto no documentados: no se puede garantizar soporte multilingue ni una ventana de contexto concreta.
- Riesgo de alucinacion inherente a los modelos de ~1.2B, agravado por el modo thinking, que puede generar cadenas de razonamiento plausibles pero incorrectas.
- Dependencia de MLX: solo ejecutable en Apple Silicon; no es portable a CUDA, ROCm ni CPU convencional sin conversion.
- Modelo de fecha futura (2026-12-09) y sin descargas ni likes: trazabilidad y soporte comunitario limitados.
- No se documentan sesgos conocidos, pero al no conocerse el dataset de entrenamiento no se pueden descartar sesgos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ8e
- Repositorio de oQ (oMLX): https://github.com/jundot/omlx
- Modelo base LFM2.5-1.2B-Instruct-Thinking: no disponible en la informacion proporcionada
- Documentacion de Liquid AI sobre LFM2.5: no disponible en la informacion proporcionada
- Paper o blog oficial: no disponible en la informacion proporcionada
