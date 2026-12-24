# tuhoiisa/OpenSCAD-Code-Qwen3.5-Preview-MLX-8bit

## Resumen

OpenSCAD-Code-Qwen3.5-Preview-MLX-8bit es una conversion cuantizada a 8 bits en formato MLX del modelo prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview, un modelo especializado en generacion de codigo OpenSCAD para diseno CAD y modelado 3D. La conversion ha sido realizada por el usuario tuhoiisa mediante la herramienta mlx-vlm y esta orientada a la ejecucion en Apple Silicon con memoria unificada.

El modelo resuelve el problema de generar scripts OpenSCAD funcionales a partir de descripciones en lenguaje natural, una tarea de nicho dentro de la generacion de codigo que requiere comprender geometria parametrica, primitivas CSG y transformaciones 3D. La cuantizacion 8-bit con group_size=64 reduce el tamano del modelo a aproximadamente 9.7 GiB en dos shards de safetensors, lo que permite ejecutarlo en equipos Apple con 16 GB o mas de memoria unificada.

Es relevante para desarrolladores que trabajan en diseno generativo, impresion 3D o pipelines CAD automatizados sobre hardware Apple, ya que ofrece una alternativa local sin depender de APIs en la nube. El modelo deriva de la familia Qwen3.5 y hereda su licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tags del modelo base) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine, group_size=64 (existen variantes 4-bit y 6-bit del mismo autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 2 shards, ~9.7 GiB) |

## Arquitectura y entrenamiento

El modelo base es prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview, un ajuste fino de la familia Qwen3.5 orientado a la generacion de codigo OpenSCAD. La arquitectura subyacente es de tipo transformer, aunque la informacion disponible no detalla el numero de capas, cabezas de atencion ni el regimen de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO).

La conversion realizada por tuhoiisa aplica cuantizacion affine de 8 bits con group_size=64 mediante mlx-vlm, una herramienta de conversion e inferencia para modelos multimodales y de lenguaje en MLX. El resultado son dos shards de safetensors que suman aproximadamente 9.7 GiB, disenados para aprovechar la memoria unificada de los chips Apple Silicon. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo OpenSCAD a partir de descripciones en lenguaje natural, incluyendo piezas parametricas, engranajes y geometria CSG.
- Generacion de texto general y conversacion (pipeline text-generation, tag conversational).
- Razonamiento sobre codigo y resolucion de tareas de programacion orientadas a CAD.
- Capacidad multimodal potencial: el tag mlx-vlm sugiere soporte de vision en la arquitectura base, aunque la model card no detalla capacidades visuales concretas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.

## Casos de uso

- Generacion de piezas parametricas para impresion 3D: el modelo puede producir scripts OpenSCAD con parametros ajustables (por ejemplo, un engranaje de 20 dientes con agujero central de 5 mm), lo que permite iterar sobre disenos sin reescribir el codigo desde cero.
- Automatizacion de pipelines CAD en macOS: al ejecutarse en MLX sobre Apple Silicon, puede integrarse en flujos locales que generan y renderizan modelos OpenSCAD sin enviar datos a servicios externos.
- Prototipado rapido de componentes mecanicos: util para ingenieros que describen una pieza en texto y obtienen un script base que luego refinan manualmente.
- Educacion en diseno 3D y programacion: sirve como asistente para estudiantes que aprenden sintaxis OpenSCAD y necesitan ejemplos funcionales comentados.
- Generacion de variantes de diseno: a partir de un script existente, el modelo puede proponer modificaciones parametricas (cambios de dimensiones, tolerancias o patrones de repeticion).
- Asistencia en entornos de desarrollo locales: con LM Studio u oMLX, el modelo puede usarse como copiloto de codigo OpenSCAD en el editor sin conexion a internet.
- Exploracion de diseno generativo en investigacion: permite experimentar con generacion de geometria a partir de lenguaje natural en entornos academicos con hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~9.7 GiB de pesos en 8-bit; se recomienda 16 GB+ de memoria unificada y 24 GB+ para contextos largos.
- GPU recomendadas: chips Apple Silicon (M-series) con memoria unificada; no aplica a GPU NVIDIA/AMD porque el formato MLX es especifico de Apple.
- Cabe en consumer hardware: si, en Mac con 16 GB o mas de memoria unificada (variantes 4-bit de ~5.6 GiB y 6-bit de ~7.6 GiB permiten equipos con menos memoria).
- Opciones de despliegue: mlx-vlm (CLI y libreria), LM Studio (backend MLX) y oMLX.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSCAD-Code-Qwen3.5-Preview-MLX-8bit | no disponible | no disponible | MLX safetensors 8-bit (~9.7 GiB) | Apache 2.0 | Hugging Face, LM Studio, oMLX |
| OpenSCAD-Code-Qwen3.5-Preview-MLX-6bit | no disponible | no disponible | MLX safetensors 6-bit (~7.6 GiB) | Apache 2.0 | Hugging Face |
| OpenSCAD-Code-Qwen3.5-Preview-MLX-4bit | no disponible | no disponible | MLX safetensors 4-bit (~5.6 GiB) | Apache 2.0 | Hugging Face |
| prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview (base) | no disponible | no disponible | safetensors sin cuantizar | Apache 2.0 | Hugging Face |

Las tres variantes cuantizadas comparten arquitectura y licencia; se diferencian en el tamano de pesos y el requisito de memoria. El modelo base sin cuantizar no esta orientado a MLX y requiere mayor memoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: como modelo de generacion de codigo, puede producir scripts OpenSCAD sintacticamente validos pero geometricamente incorrectos; se recomienda validar el render antes de fabricar.
- Limitaciones de idioma: solo soporta ingles segun el campo language; las instrucciones en castellano pueden degradar la calidad de salida.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; debe conservarse el aviso de licencia y el credito al modelo base.
- Caveat de plataforma: el formato MLX solo funciona en Apple Silicon; no es portable a GPU NVIDIA, AMD ni CPU x86 sin reconversion.
- El recuento de parametros del repositorio no esta verificado, por lo que no deben inferirse tamanos de modelo ni requisitos de VRAM a partir de el.
- La model card no documenta contexto maximo, datos de entrenamiento ni evaluaciones; en produccion conviene medir el rendimiento real en la tarea objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuhoiisa/OpenSCAD-Code-Qwen3.5-Preview-MLX-8bit
- Modelo base: https://huggingface.co/prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview
- Variante 4-bit: https://huggingface.co/tuhoiisa/OpenSCAD-Code-Qwen3.5-Preview-MLX-4bit
- Variante 6-bit: https://huggingface.co/tuhoiisa/OpenSCAD-Code-Qwen3.5-Preview-MLX-6bit
- Perfil del autor: https://huggingface.co/tuhoiisa
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
- Repositorio de referencia encontrado en la busqueda web: https://github.com/hfhfn
