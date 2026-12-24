# tuhoiisa/OpenSCAD-Code-Qwen3.5-Preview-MLX-4bit

## Resumen

OpenSCAD-Code-Qwen3.5-Preview-MLX-4bit es una cuantizacion en 4 bits del modelo prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview, realizada por el usuario tuhoiisa con la herramienta mlx-vlm para ejecucion en Apple Silicon. El modelo base es un ajuste fino de Qwen3.5 orientado a la generacion de codigo OpenSCAD, es decir, scripts de CAD parametrico en 3D que se compilan a mallas STL.

La relevancia de esta variante radica en su formato: al emplear cuantizacion afina de 4 bits con group_size=64 y un peso total de aproximadamente 5,6 GiB repartidos en dos shards safetensors, permite ejecutar un modelo de generacion de codigo especializado en CAD sobre equipos con memoria unificada de 8 GB o superior, algo inviable con los pesos en precision completa. La licencia Apache 2.0 del modelo base se mantiene en la conversion.

El modelo esta etiquetado como text-generation y solo declara soporte para ingles. No se dispone de informacion sobre el numero de parametros del modelo base, la longitud de contexto ni los datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen3.5, transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (cuantizacion afina, group_size=64); existen variantes 6-bit y 8-bit del mismo autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 2 shards, ~5,6 GiB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: se sabe que pertenece a la familia Qwen3.5 y que ha sido ajustado especificamente para la generacion de codigo OpenSCAD, pero no se especifican el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea tecnicas como attention lineal o mezcla de expertos. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica destacable de esta variante concreta es el proceso de cuantizacion: se ha aplicado cuantizacion afina de 4 bits con tamano de grupo 64 mediante mlx-vlm, generando pesos compatibles con el framework MLX de Apple. El autor ofrece tambien conversiones en 6 bits (~7,6 GiB) y 8 bits (~9,7 GiB) para quienes necesiten mayor fidelidad numerica a costa de mas memoria.

## Capacidades

- Generacion de codigo OpenSCAD: scripts de CAD parametrico en 3D (piezas mecanicas, engranajes, soportes, etc.).
- Generacion de texto y conversacion en ingles (pipeline text-generation, tag conversational).
- Razonamiento sobre codigo y tareas de programacion en el dominio CAD.
- Ejecucion local en Apple Silicon mediante MLX.
- Compatibilidad con LM Studio (backend MLX) y oMLX para uso con interfaz grafica.
- No consta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de piezas parametricas para impresion 3D: el modelo produce scripts OpenSCAD con parametros ajustables (numero de dientes de un engranaje, diametro de un eje, espesor de pared) que el usuario compila localmente a STL; es adecuado porque el ajuste fino esta orientado especificamente a la sintaxis y patrones de OpenSCAD.
- Prototipado rapido de CAD en estaciones de trabajo Mac: al ocupar ~5,6 GiB en 4 bits, puede ejecutarse en portatiles Apple Silicon con 8-16 GB de memoria unificada sin depender de la nube, lo que agiliza iteraciones de diseno.
- Automatizacion de variantes de diseno: a partir de una descripcion textual de una pieza, generar familias de scripts con parametros modificados (tolerancias, escalas, taladros) para explorar alternativas de fabricacion.
- Asistencia en educacion tecnica: apoyo a estudiantes de diseno mecanico para traducir especificaciones geometricas a codigo OpenSCAD comentado y comprensible.
- Integracion en flujos de trabajo con LM Studio u oMLX: uso interactivo desde interfaz grafica para generar y refinar scripts sin escribir codigo de infraestructura.
- Generacion de componentes de biblioteca CAD reutilizables: producir plantillas de tornillos, tuercas, bridas y soportes estandar que luego se versionan en repositorios internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~5,6 GiB de pesos en 4 bits; el autor recomienda 8 GB+ de memoria unificada y 16 GB+ para contextos largos.
- GPU recomendadas: equipos Apple Silicon (serie M) con memoria unificada; no es un formato ejecutable en GPUs NVIDIA/AMD sin reconversion.
- Cabe en GPU de consumo: si, en Mac con 8 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-vlm (CLI y libreria Python), LM Studio con backend MLX, oMLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Variantes alternativas del mismo autor: 6-bit (~7,6 GiB) y 8-bit (~9,7 GiB) para mayor precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSCAD-Code-Qwen3.5-Preview-MLX-4bit | no disponible | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face (0 descargas) |
| OpenSCAD-Code-Qwen3.5-Preview-MLX-6bit | no disponible | no disponible | MLX safetensors 6-bit | Apache 2.0 | Hugging Face (mismo autor) |
| OpenSCAD-Code-Qwen3.5-Preview-MLX-8bit | no disponible | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face (mismo autor) |
| prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview (base) | no disponible | no disponible | safetensors sin cuantizar | Apache 2.0 | Hugging Face |

La comparativa con modelos de otras familias orientados a CAD o generacion de codigo no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- El modelo esta especializado en OpenSCAD: su utilidad fuera del dominio CAD y de generacion de codigo no esta garantizada.
- Riesgo de alucinacion en APIs o funciones de OpenSCAD inexistentes; conviene compilar y validar siempre los scripts generados.
- La cuantizacion a 4 bits puede degradar la precision sintactica del codigo respecto al modelo base; el autor ofrece variantes 6-bit y 8-bit como alternativa.
- Exclusivo para Apple Silicon (MLX): no es directamente utilizable en GPUs NVIDIA/AMD ni en servidores Linux con CUDA.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad o estabilidad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de Qwen3.5 subyacente.
- No se dispone de informacion sobre sesgos, longitud de contexto efectiva ni comportamiento en conversaciones multi-turno largas.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/tuhoiisa/OpenSCAD-Code-Qwen3.5-Preview-MLX-4bit
- Variante 6-bit: https://huggingface.co/tuhoiisa/OpenSCAD-Code-Qwen3.5-Preview-MLX-6bit
- Variante 8-bit: https://huggingface.co/tuhoiisa/OpenSCAD-Code-Qwen3.5-Preview-MLX-8bit
- Modelo base: https://huggingface.co/prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
