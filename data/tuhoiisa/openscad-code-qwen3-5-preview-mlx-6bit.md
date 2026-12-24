# tuhoiisa/OpenSCAD-Code-Qwen3.5-Preview-MLX-6bit

## Resumen

OpenSCAD-Code-Qwen3.5-Preview-MLX-6bit es una conversion cuantizada a 6 bits en formato MLX del modelo prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview, un modelo de generacion de codigo especializado en OpenSCAD y diseno CAD tridimensional. El modelo base parte de la familia Qwen 3.5 y ha sido ajustado para producir scripts OpenSCAD, lo que lo hace relevante para flujos de diseno parametrico, impresion 3D y automatizacion de geometria mediante codigo.

La conversion la firma el usuario tuhoiisa y utiliza `mlx-vlm` con cuantizacion afina de 6 bits y `group_size=64`. El resultado ocupa aproximadamente 7,6 GiB repartidos en dos shards de safetensors, lo que permite ejecutarlo en equipos Apple Silicon con memoria unificada moderada (12 GB minimo, 16 GB recomendado para contextos largos). Se distribuye bajo licencia Apache 2.0 y esta orientado exclusivamente a texto en ingles.

Su interes practico reside en que ofrece una alternativa local y ligera para generar codigo CAD en Mac, sin depender de APIs en la nube, y con variantes de 4 y 8 bits publicadas por el mismo autor para ajustar el equilibrio entre calidad y consumo de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5; detalles de capas no disponibles) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit afina con `group_size=64` (variantes 4-bit y 8-bit publicadas aparte) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2 shards, ~7,6 GiB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview, que a su vez deriva de la familia Qwen 3.5. La model card de esta conversion no detalla la arquitectura interna (numero de capas, dimensiones, atencion, etc.), ni los datos de entrenamiento, ni si hubo RLHF, DPO u otro metodo de alineamiento. Tampoco se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

La innovacion tecnica de esta publicacion concreta es la conversion a MLX con cuantizacion afina de 6 bits y `group_size=64`, realizada con `mlx-vlm`, pensada para inferencia eficiente en Apple Silicon. El autor indica que la conversion se hizo para reducir costes de computo en la nube durante el proceso de conversion y ofrece variantes de 4 y 8 bits para distintos presupuestos de memoria. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo especializado en OpenSCAD y scripts CAD parametricos.
- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas de programacion orientados a geometria 3D.
- Soporte de modo conversacional (etiqueta `conversational` en los metadatos).
- Capacidades multimodales no confirmadas en esta conversion (la libreria `mlx-vlm` sugiere compatibilidad con vision, pero la model card no lo detalla).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Generacion de piezas parametricas para impresion 3D: el modelo produce scripts OpenSCAD con parametros (dientes de engranaje, diametros, taladros) que el usuario puede ajustar y renderizar directamente en OpenSCAD, acelerando iteraciones de diseno.
- Automatizacion de diseno CAD en pipelines: integracion en scripts que generen variantes de una pieza a partir de especificaciones textuales, por ejemplo lotes de soportes o carcasas con dimensiones variables.
- Prototipado rapido en Mac: al ejecutarse en Apple Silicon con 12-16 GB de memoria unificada, permite probar ideas de diseno sin conexion a servicios en la nube.
- Educacion y aprendizaje de OpenSCAD: el modelo puede explicar y generar ejemplos de sintaxis OpenSCAD, util en entornos docentes de diseno y programacion.
- Asistencia en repositorios de modelos 3D: generacion de scripts reproducibles para reconstruir geometrias descritas en documentacion o issues.
- Conversion y refactorizacion de codigo OpenSCAD: el modelo puede reescribir scripts existentes para hacerlos parametricos o corregir errores sintacticos, aunque requiere revision humana.
- Integracion en LM Studio u oMLX: uso como asistente local de codigo CAD dentro de estas aplicaciones, buscando el modelo por su identificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 12 GB minimo, 16 GB o mas para contextos largos (segun la model card).
- Tamano en disco: ~7,6 GiB en dos shards de safetensors (variantes: 4-bit ~5,6 GiB, 8-bit ~9,7 GiB).
- Plataforma: Apple Silicon (MLX); no esta pensado para GPU NVIDIA ni CUDA.
- GPU recomendadas: no disponible (el modelo es especifico de MLX y Apple Silicon).
- Cabe en equipos consumer Apple Silicon con 16 GB o mas de memoria unificada; en 12 GB funciona con margen reducido.
- Opciones de despliegue: `mlx-vlm` (linea de comandos), LM Studio (MLX) y oMLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSCAD-Code-Qwen3.5-Preview-MLX-6bit | no disponible | no disponible | Codigo OpenSCAD/CAD en MLX | Apache 2.0 | Hugging Face (MLX) |
| prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview | no disponible | no disponible | Codigo OpenSCAD/CAD (base) | Apache 2.0 | Hugging Face |
| OpenSCAD-Code-Qwen3.5-Preview-MLX-4bit | no disponible | no disponible | Codigo OpenSCAD/CAD en MLX | Apache 2.0 | Hugging Face (MLX) |
| OpenSCAD-Code-Qwen3.5-Preview-MLX-8bit | no disponible | no disponible | Codigo OpenSCAD/CAD en MLX | Apache 2.0 | Hugging Face (MLX) |

No se dispone de datos de benchmarks ni de comparativas con modelos de otras familias (por ejemplo, modelos generalistas de codigo) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado principalmente en ingles, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: como todo modelo de generacion de codigo, puede producir scripts OpenSCAD sintacticamente validos pero geometricamente incorrectos; se recomienda renderizar y verificar cada salida.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- Es una cuantizacion de 6 bits: puede haber una perdida de calidad respecto al modelo base en tareas complejas, aunque el autor no publica metricas comparativas.
- Dependencia de Apple Silicon: no es ejecutable en GPU NVIDIA ni en entornos CUDA sin reconversion.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- La model card no documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuhoiisa/OpenSCAD-Code-Qwen3.5-Preview-MLX-6bit
- Modelo base: https://huggingface.co/prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview
- Variante 4-bit: https://huggingface.co/tuhoiisa/OpenSCAD-Code-Qwen3.5-Preview-MLX-4bit
- Variante 8-bit: https://huggingface.co/tuhoiisa/OpenSCAD-Code-Qwen3.5-Preview-MLX-8bit
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
