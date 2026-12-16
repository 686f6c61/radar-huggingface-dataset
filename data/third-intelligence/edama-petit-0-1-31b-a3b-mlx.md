# third-intelligence/edama-petit-0.1-31b-a3b-mlx

## Resumen

edama-petit-0.1-31b-a3b-mlx es la version cuantizada para MLX de edama-petit-0.1-31b-a3b, un modelo de lenguaje de razonamiento entrenado desde cero por Third Intelligence (Kan Hatakeyama, Holy-fox y Atsushi Saito). Se publica como research preview: el autor lo destina a investigacion y evaluacion, no a produccion. El modelo base usa una arquitectura hibrida Mamba-2 + atencion + MoE inspirada en NVIDIA Nemotron 3 Nano, con 31,2B de parametros totales y aproximadamente 3,2B activos por token.

Este repositorio concreto contiene tres conjuntos de pesos en formato MLX (4-bit, 8-bit y NVFP4) para usarse con MLX-LM 0.32.2 o superior, lo que permite ejecutar el modelo en hardware Apple Silicon. Los idiomas principales son japones e ingles, y la licencia es Apache 2.0.

La relevancia actual radica en que combina un modelo MoE de 31B con una arquitectura hibrida que reduce el coste de atencion a contextos largos, y lo ofrece en cuantizaciones de 19,6 a 34,5 GB, lo que lo hace desplegable en equipos de consumo con memoria unificada suficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion + MoE (basada en NVIDIA Nemotron 3 Nano) |
| Parametros totales | 31,2B |
| Parametros activos | ~3,2B por token |
| Longitud de contexto | 32K-64K tokens (verificado hasta ~64K segun el autor) |
| Tipos de cuantizacion | 4-bit, 8-bit, NVFP4 (solo pesos); tambien FP8 y GGUF en otros repos |
| Idiomas soportados | Japones e ingles principalmente |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), con variantes 4-bit / 8-bit / NVFP4 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que combina capas Mamba-2 (modelo de espacio de estados) con capas de atencion y bloques MoE, siguiendo el diseno de NVIDIA Nemotron 3 Nano. Dispone de 23 bloques MoE con proyecciones de expertos enrutados y compartidos; en esta version MLX solo se cuantizan las proyecciones de los expertos de esos 23 bloques. El modelo fue entrenado desde cero por Third Intelligence, con foco en japones e ingles.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla de la propia arquitectura Mamba-2. El tokenizador y la plantilla de chat son identicos a los del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) activado por defecto en la plantilla de chat; se puede desactivar con `enable_thinking=False`.
- Razonamiento multi-paso con presupuesto de pensamiento recomendado de 32.768 tokens y cierre forzado si no termina.
- Soporte de conversacion multi-turno mediante plantilla de chat compatible con el modelo base.
- Capacidad multilingue centrada en japones e ingles.
- Function calling debil segun las limitaciones declaradas por el autor.
- No se documentan capacidades de vision, audio ni agentes avanzados.

## Casos de uso

- Evaluacion de razonamiento en japones: el modelo esta entrenado especificamente para japones e ingles, por lo que es adecuado para tareas de razonamiento y respuesta en japones en entornos de investigacion.
- Prototipado en Apple Silicon: gracias a las cuantizaciones 4-bit (21,4 GB) y NVFP4 (19,6 GB) y al runtime MLX-LM, permite experimentar con un MoE de 31B en un Mac con memoria unificada suficiente, sin GPU dedicada.
- Investigacion sobre arquitecturas hibridas Mamba-2 + MoE: al estar entrenado desde cero y publicarse como research preview, sirve para estudiar el comportamiento de este tipo de arquitecturas frente a transformers clasicos.
- Generacion de texto con contexto largo: la ventana de 32K-64K tokens permite resumir documentos extensos o mantener conversaciones largas en japones o ingles.
- Analisis de codigo y matematicas en fase de evaluacion: el modo de razonamiento con presupuesto de pensamiento de 32K tokens es util para problemas que requieren cadena de pensamiento, aunque sin garantias de produccion.
- Comparativas de cuantizacion: el repositorio incluye tres variantes (4-bit, 8-bit, NVFP4) que permiten medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo base para resultados de benchmarks, problemas conocidos y limitaciones, pero esos datos no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 21,4 GB (4-bit), 34,5 GB (8-bit) y 19,6 GB (NVFP4) solo para pesos; hay que sumar el overhead de KV cache y activaciones.
- Hardware objetivo: Apple Silicon con MLX-LM 0.32.2 o superior; NVFP4 requiere el backend GPU de MLX.
- Cabe en equipos de consumo Apple con memoria unificada de 32 GB o mas (4-bit y NVFP4) y de 48 GB o mas (8-bit); no se documentan requisitos para GPU NVIDIA en este repositorio (para ello existen las variantes FP8, NVFP4 y GGUF en otros repos).
- Opciones de despliegue: MLX-LM para este repositorio; vLLM para BF16/FP8/NVFP4; llama.cpp para GGUF (Q4_0, Q4_K_M, Q5_K_M, Q8_0, NVFP4).
- Latencia y throughput: no disponibles.
- Ajustes de muestreo recomendados: temperature 1.0, top_p 0.95, top_k 20, presence_penalty 0; presupuesto de respuesta de 4.096 tokens tras cierre forzado del pensamiento.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. Como referencia estructural, el autor indica que la arquitectura se basa en NVIDIA Nemotron 3 Nano, pero no se incluyen sus cifras para comparar.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-mlx | 31,2B totales / ~3,2B activos | 32K-64K | Apache 2.0 | MLX (4-bit, 8-bit, NVFP4) |
| NVIDIA Nemotron 3 Nano (referencia arquitectonica) | no disponible | no disponible | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un research preview: no validado para produccion y no debe usarse para decisiones que afecten a salud, seguridad, derechos o finanzas.
- Pensamiento inestable en problemas dificiles, segun los problemas conocidos del modelo base.
- Function calling debil.
- Contexto verificado solo hasta aproximadamente 64K tokens.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Cobertura idiomatica limitada principalmente a japones e ingles.
- Licencia Apache 2.0: permite uso comercial, pero el estado de research preview desaconseja su despliegue en produccion.
- Descargar el repositorio completo supone 75,5 GB; es necesario usar `snapshot_download` con filtros para bajar una sola variante.

## Enlaces

- Repositorio MLX: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-mlx
- Modelo base (BF16): https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Variante FP8: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-fp8
- Variante NVFP4: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-nvfp4
- Variante GGUF: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-gguf
- MLX-LM: https://github.com/ml-explore/mlx-lm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Logo del modelo: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b/resolve/main/edama_logo.webp
