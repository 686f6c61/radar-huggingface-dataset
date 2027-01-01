# Xylolabs/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit

## Resumen

Xylolabs/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit es una cuantizacion en 6 bits del modelo Qwen4-35B-A3B de Qwen, publicada por Xylolabs para su ejecucion con MLX, el framework de Apple para inferencia en silicio propio. El modelo base es un transformer de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura "35B-A3B" del identificador. Esta variante ha sido sometida a un proceso de abliteracion ("uncensored", "aggressive") que elimina o reduce los mecanismos de rechazo del modelo original.

El repositorio se distribuye en formato safetensors cuantizado a 6 bits y esta orientado exclusivamente a text-generation y conversacion, con una licencia Apache 2.0 heredada del modelo base. Su relevancia actual radica en que permite ejecutar un modelo MoE de 35B en hardware Apple con memoria unificada, manteniendo una calidad de cuantizacion superior a las variantes de 4 bits y eliminando las restricciones de contenido del modelo original, algo demandado por desarrolladores que necesitan modelos sin filtros para investigacion, generacion creativa o pruebas de robustez.

La descarga esta restringida (gated) en Hugging Face: requiere aceptar condiciones antes de acceder al repositorio. El tamano del repo es de 47,1 GB, aunque el recuento de parametros no esta verificado y no se debe inferir el tamano de los pesos a partir de ese dato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen4 (tag `qwen4_moe`) |
| Parametros totales | 35B (segun identificador; recuento no verificado) |
| Parametros activos | ~3B (segun identificador; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX, `quantized`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen4-35B-A3B, emplea una arquitectura Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce de forma significativa el coste computacional por token frente a un denso de tamano equivalente. Esta variante ha sido cuantizada a 6 bits con las herramientas de MLX y posteriormente sometida a abliteracion agresiva, una tecnica que identifica y modifica las direcciones de activacion asociadas al rechazo para desactivar los filtros de contenido del modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO en el modelo base.

La innovacion tecnica principal de esta publicacion es la combinacion de cuantizacion de 6 bits con MLX y el proceso de abliteracion. MLX permite aprovechar la memoria unificada de los chips Apple (M1/M2/M3/M4) para ejecutar modelos de gran tamano sin GPU dedicada, y la cuantizacion a 6 bits ofrece un equilibrio entre huella de memoria y fidelidad de los pesos superior al de las variantes habituales de 4 bits. No se han publicado detalles sobre el metodo exacto de abliteracion empleado ni sobre si se aplico con datos especificos.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento general y respuesta a instrucciones, heredados del modelo base Qwen4-35B-A3B.
- Generacion de codigo: no confirmado en la informacion disponible, pero esperable en la familia Qwen.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el campo de idiomas no esta declarado; no disponible.
- Comportamiento sin filtros de contenido ("uncensored", "abliterated"): el modelo no rechaza peticiones que el modelo base filtraria.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Ejecucion local en Mac con memoria unificada: la cuantizacion de 6 bits en MLX permite cargar el modelo en equipos Apple Silicon de gama alta sin GPU dedicada, aprovechando la memoria unificada para inferencia de texto en local con buena privacidad.
- Generacion creativa sin restricciones: editores, guionistas y escritores pueden generar ficcion, dialogos o contenido adulto sin los bloqueos habituales del modelo base, gracias al proceso de abliteracion.
- Investigacion en seguridad de modelos: investigadores pueden estudiar el comportamiento de un modelo abliterado frente a uno alineado, comparando tasas de rechazo y tendencias de generacion en pruebas de red teaming.
- Evaluacion de cuantizacion: desarrolladores pueden medir la degradacion de calidad de una cuantizacion a 6 bits en MLX frente al modelo base en la misma arquitectura MoE, informando decisiones de despliegue en hardware Apple.
- Prototipado de asistentes conversacionales: su naturaleza MoE (~3B activos) reduce el coste por token y facilita iterar en aplicaciones conversacionales para pruebas internas antes de pasar a produccion con GPU.
- Generacion de datos sinteticos: el modelo puede usar su condicion de "uncensored" para producir datasets de texto diverso sin filtros, util para entrenar clasificadores de contenido o analizar lenguaje realista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo pesa 47,1 GB; el modelo original tiene 35B parametros, pero el recuento no esta verificado, por lo que la VRAM estimada a partir de los pesos es solo orientativa.
- Con cuantizacion de 6 bits, la huella de pesos esperada ronda los 26-27 GB, a los que se suma memoria para KV cache y activaciones; no confirmado por el autor.
- GPU Apple recomendadas: chips Apple Silicon con 32 GB o mas de memoria unificada (M2 Max, M3 Max, M4 Max, M2 Ultra, M3 Ultra) para cargar el modelo; equipos de 16 GB no son suficientes.
- No esta disenado para NVIDIA CUDA: el formato es MLX, por lo que requiere el framework de Apple; no se indica soporte de llama.cpp, vLLM, TGI ni Ollama.
- Cabe en GPU consumer de NVIDIA solo si se convirtiera a otro formato, opcion no ofrecida en esta publicacion.
- Latencia y throughput: no disponibles.
- Despliegue: uso de la libreria `mlx` de Apple (Python/MLX) en macOS 14 o superior con Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit | 35B totales / ~3B activos (no verificado) | no disponible | no disponible | Apache 2.0 | gated en HF, formato MLX |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos (no verificado) | no disponible | no disponible | Apache 2.0 | HF abierto |
| Variantes abliterated de Qwen en GGUF (p.ej. de otros autores) | Segun el modelo base | no disponible | no disponible | Apache 2.0 | Depende del autor |
| Cuantizaciones MLX 4-bit del modelo base | no disponible | no disponible | no disponible | Apache 2.0 | Depende del autor |

La principal diferencia frente al modelo base es la abliteracion y la cuantizacion a 6 bits para MLX; frente a las variantes GGUF abliterated, esta publicacion prioriza hardware Apple frente a CUDA o CPU.

## Limitaciones y advertencias

- Modelo abliterado: la eliminacion de los filtros de rechazo puede incrementar el riesgo de generar contenido danino, ilegal o inapropiado, y su uso en produccion exige moderacion externa obligatoria.
- La abliteracion puede degradar capacidades de razonamiento y aumentan las alucinaciones, aunque no hay datos publicados que lo confirmen para esta variante.
- Sesgos: no hay informacion sobre sesgos del modelo base ni sobre como la abliteracion los afecta.
- Idiomas: no declarados; no se garantiza el rendimiento multilingue.
- Contexto: no disponible; no se debe asumir una ventana larga sin verificar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la abliteracion puede plantear problemas de responsabilidad legal y de politica de proveedores; revisar terminos de uso.
- Acceso gated en Hugging Face: requiere aceptar condiciones y cuenta autenticada.
- Formato MLX exclusivo: no es portable directamente a vLLM, llama.cpp o servidores CUDA sin reconversion.
- Recuento de parametros no verificado y tamano del repo (47,1 GB) no debe usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Libreria MLX: https://github.com/ml-explore/mlx
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
