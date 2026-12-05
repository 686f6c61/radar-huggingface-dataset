# netprojects/Ornith-1.5-9B-LayerFit-MLX-3bit

## Resumen

Ornith-1.5-9B-LayerFit-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo ornith-ai/Ornith-1.5-9B, un modelo de 9.409.813.744 parametros especializado en codigo y agentes, desarrollado por el equipo Ornith (vinculado a DeepReinforce). La conversion la firma NetProjects (Paris Michalas) mediante LayerFit, una tecnica de busqueda de precision mixta por capa que asigna mas bits a las partes del modelo mas sensibles a la cuantizacion y menos a las que la toleran mejor.

El resultado ocupa 4,8 GB en disco, lo que permite ejecutar un modelo de 9B con capacidades de codigo y entrada de imagen en un Mac con 8 GB de memoria unificada (ajustado) o 16 GB con holgura. La relevancia practica esta en que acerca un modelo de agente de codigo con puntuaciones publicadas de SWE-bench Verified 70,6 al hardware de consumo de Apple Silicon, donde las cuantizaciones uniformes de 3 bits degradan notablemente la calidad.

El modelo base es multimodal (pipeline image-text-to-text) y conserva el modo de razonamiento previo a la respuesta con etiquetas think activado por defecto. La licencia es MIT, igual que la del modelo original, lo que facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline image-text-to-text); el modelo base emplea bloques de atencion lineal segun la model card de la conversion |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits con precision mixta por capa (LayerFit); existe build alternativa de 4 bits (5,9 GB) |
| Idiomas soportados | no disponible (el harness de evaluacion menciona pasajes en varios idiomas, sin listado oficial) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (libreria mlx, mlx-vlm 0.7.11 probada) |

## Arquitectura y entrenamiento

La model card de esta conversion no detalla la arquitectura interna del modelo base: solo indica que es un modelo de 9B orientado a codigo y agentes, con entrada de texto e imagen, y que su estructura incluye atencion, bloques de atencion lineal y MLP por capa, ademas de embeddings y cabeza de salida. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card original de ornith-ai/Ornith-1.5-9B.

La innovacion tecnica de esta publicacion es LayerFit: en lugar de aplicar el mismo numero de bits a todas las capas, se mide la degradacion de cada componente (atencion, atencion lineal, MLP, embeddings y cabeza de salida) a baja precision y se reparte el presupuesto de bits donde mas reduce el error. Segun las mediciones del autor, con el mismo tamano que una cuantizacion uniforme de 3 bits, LayerFit eleva la coincidencia Top-1 con bf16 del 72,5 % al 80,7 % y reduce la divergencia KL de 0,5210 a 0,2301 (un 56 % menos). La receta exacta esta en `layerfit-recipe.json` dentro del repositorio. Las mediciones se hicieron en un MacBook Pro M5 Max el 28 de noviembre de 2026.

## Capacidades

- Generacion de codigo: el modelo base esta orientado explicitamente a tareas de programacion y su evaluacion principal es SWE-bench.
- Razonamiento previo a la respuesta: usa etiquetas think por defecto, de modo que genera una cadena de razonamiento antes de la respuesta final.
- Entrada de imagen: pipeline image-text-to-text, con soporte de `--image` en `mlx_vlm.generate`.
- Uso como agente de codigo: la model card propone un servidor compatible con OpenAI (`mlx_vlm.server`) para integrarlo en agentes de programacion.
- Capacidades multilingues: no disponibles de forma oficial; el harness de evaluacion usa pasajes en varios idiomas, pero no se publica un listado.
- Tool calling y function calling: no se documenta explicitamente en esta model card.
- Razonamiento multi-paso y agentes: el modelo base se evalua con arneses de agente (OpenHands, Terminus-2), lo que indica soporte de flujos multi-paso, aunque los detalles dependen del arnese externo.

## Casos de uso

- Asistente de codigo local en Mac: ejecutar el modelo con mlx-vlm en un MacBook de 16 GB para autocompletar, explicar y refactorizar codigo sin enviar datos a la nube; el tamano de 4,8 GB y la licencia MIT lo hacen viable en un portatil.
- Agente de resolucion de issues: desplegar el servidor compatible con OpenAI y conectarlo a un arnese tipo OpenHands para que el modelo lea un repositorio, localice el fallo y proponga un parche, aprovechando su entrenamiento orientado a SWE-bench.
- Automatizacion de tareas de terminal: usar el modelo como planificador en flujos de linea de comandos, dado que el modelo base se evalua en Terminal-Bench 2.1 con el arnese Terminus-2.
- Revision de codigo en CI: integrar el servidor local en un paso de integracion continua que analice diffs y genere comentarios de revision, con la ventaja de que no hay coste por token ni salida de datos.
- Prototipado offline en aviacion o entornos sin red: al ser un modelo local de 4,8 GB con licencia permisiva, se puede empaquetar en una imagen de desarrollo para equipos que no pueden usar APIs externas.
- Analisis de capturas y diagramas: aprovechar la entrada de imagen para pasar capturas de errores, diagramas de arquitectura o bocetos de interfaz y obtener codigo o explicaciones asociadas.
- Educacion y demostraciones: usar el modo de razonamiento visible (etiquetas think) para mostrar a estudiantes como se descompone un problema de programacion paso a paso.

## Benchmarks y rendimiento

La model card de esta conversion publica resultados del modelo base a precision completa y una comparacion interna entre cuantizacion uniforme y LayerFit. No se han publicado resultados de benchmarks del build de 3 bits en tareas de codigo (SWE-bench, Terminal-Bench) mas alla de GSM8K.

| Benchmark | Modelo base (bf16) | 3 bits uniforme | LayerFit 3 bits |
|---|---|---|---|
| SWE-bench Verified (OpenHands) | 70,6 | no disponible | no disponible |
| Terminal-Bench 2.1 (Terminus-2) | 46,2 | no disponible | no disponible |
| SWE-bench Pro | 47,5 | no disponible | no disponible |
| NL2Repo | 32,4 | no disponible | no disponible |
| GSM8K (20 preguntas, thinking off) | no disponible | 14/20 | 18/20 |
| Coincidencia Top-1 con bf16 | referencia | 72,5 % | 80,7 % |
| Divergencia KL frente a bf16 | 0 | 0,5210 | 0,2301 |

## Requisitos de hardware

- Memoria: 4,8 GB de pesos en disco; el autor sugiere 8 GB de memoria unificada como minimo ajustado y 16 GB como configuracion recomendada.
- Hardware objetivo: Apple Silicon con MLX; probado en un MacBook Pro con chip M5 Max y mlx-vlm 0.7.11.
- GPU dedicadas: no aplica de forma nativa; el formato MLX esta pensado para memoria unificada de Apple. Para CUDA habria que recurrir al modelo base o a otras cuantizaciones.
- Cabe en GPU de consumo: si, en cualquier Mac con 16 GB o mas de memoria unificada; en 8 GB funciona con margen escaso.
- Despliegue: `mlx_vlm.generate` para inferencia por linea de comandos, `mlx_vlm.server` como servidor compatible con OpenAI, y etiquetas que mencionan LM Studio y mlx-lm como entornos compatibles.
- Latencia y throughput: no disponibles; el autor no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B LayerFit MLX 3bit (esta ficha) | 9,41B | no disponible | Codigo y agentes, multimodal, 3 bits | MIT | Hugging Face, MLX |
| Ornith-1.5-9B LayerFit MLX 4bit | 9,41B | no disponible | Misma base, 5,9 GB, mas precision | MIT | Hugging Face, MLX |
| ornith-ai/Ornith-1.5-9B (bf16) | 9,41B | no disponible | Modelo original sin cuantizar | MIT | Hugging Face |

No se dispone de datos de benchmarks de esta cuantizacion frente a modelos de otros desarrolladores, por lo que la comparacion con alternativas de terceros queda como no disponible.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce perdida de calidad medible: incluso con LayerFit, la coincidencia Top-1 con bf16 es del 80,7 %, no del 100 %.
- Los benchmarks de codigo del modelo base (SWE-bench, Terminal-Bench) no se han replicado sobre este build de 3 bits; el rendimiento real en tareas de agente puede ser inferior al publicado para bf16.
- No se documentan sesgos conocidos ni evaluaciones de seguridad para esta conversion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion agresiva; conviene validar el codigo generado antes de llevarlo a produccion.
- No se publica la longitud de contexto soportada ni el listado de idiomas; no se debe asumir un contexto largo sin verificarlo.
- La licencia MIT del modelo base se mantiene, pero el aviso LayerFit es una marca registrada de NetProjects; la conversion no esta afiliada al equipo Ornith ni a DeepReinforce.
- El formato MLX limita el despliegue a Apple Silicon; para otros aceleradores hay que usar el modelo base u otras conversiones.
- El autor recomienda 16 GB de memoria; con 8 GB el margen es escaso y puede provocar intercambio en disco.

## Enlaces

- Repositorio de esta conversion: https://huggingface.co/netprojects/Ornith-1.5-9B-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Ornith-1.5-9B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- NetProjects: https://netprojects.com
