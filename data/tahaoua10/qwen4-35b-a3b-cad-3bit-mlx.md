# tahaoua10/Qwen4-35B-A3B-CAD-3bit-MLX

## Resumen

Qwen4-35B-A3B-CAD-3bit-MLX es una distribucion cuantizada a 3 bits en formato MLX de un ajuste fino especializado en generacion de geometria CAD (text-to-CAD) y analisis de vision tecnica, construido sobre mlx-community/Qwen4-35B-A3B-3bit. Lo publica el usuario tahaoua10 y esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX, con un peso total de repositorio de 25,7 GB y 55.964.571.376 parametros almacenados en safetensors.

El modelo parte de una arquitectura Qwen4 MoE (mezcla de expertos) con 256 expertos enrutados, 30 capas de atencion lineal y 40 proyecciones de atencion completa, y conserva intactos los 333 tensores de la torre de vision y del proyector multimodal. El ajuste fino se realizo sobre 960 tareas CAD verificadas geometricamente en 3D, distribuidas en 8 plataformas CAD, con un conjunto de validacion de 80 muestras de familias no vistas.

La relevancia practica esta en que combina generacion de texto, vision de planos y dibujos tecnicos, y salida de codigo CAD en un unico modelo ejecutable en un Mac de 32 GB o mas de memoria unificada, sin necesidad de scripts personalizados: tanto mlx-vlm como mlx-lm y LM Studio cargan los shards de precision mixta de forma automatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con atencion hibrida: 30 capas de atencion lineal y 40 proyecciones de atencion completa; torre de vision multimodal |
| Parametros totales | 55.964.571.376 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | No disponible de forma explicita; la nomenclatura A3B sugiere aproximadamente 3B activos por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits (MLX), con fusion de atencion en float16 sin cuantizar y resto de componentes en su precision original |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX), shards de precision mixta; tamano de repo 25,7 GB (23,88 GiB) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 256 expertos enrutados y una combinacion de capas de atencion lineal (30) y proyecciones de atencion completa (40), heredada de la familia Qwen4. Sobre esa base se aplico un ajuste fino LoRA de rango 16 sobre las proyecciones q_proj, k_proj, v_proj y o_proj, con 800 muestras de entrenamiento y 80 de validacion de familias no vistas, 600 pasos de optimizacion y una perdida de validacion que descendio de 0,5080 a 0,0580. El conjunto de entrenamiento son 960 tareas CAD verificadas geometricamente en 3D en 8 plataformas CAD.

La innovacion tecnica principal es la fusion de precision mixta: las 40 proyecciones de atencion completa se fusionaron en float16 sin cuantizar (delta_cos minimo 0,9987, mediana 0,9997), mientras que los 256 expertos MoE enrutados, las 30 capas de atencion lineal, la tabla PLE de n-gramas y los 333 tensores de vision y proyector multimodal se mantienen en su precision original. El resultado es un paquete que mlx-vlm, mlx-lm y LM Studio cargan sin scripts adicionales.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4.
- Generacion de geometria CAD a partir de texto (text-to-CAD) en 8 plataformas CAD distintas.
- Vision tecnica: interpretacion de planos, blueprints y capturas de viewport, con la torre de vision intacta (333 tensores).
- Salida de codigo y scripts de modelado CAD como parte del flujo text-to-CAD.
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de piezas CAD desde descripcion textual: el ajuste fino sobre 960 tareas verificadas en 3D permite producir geometria coherente a partir de instrucciones en lenguaje natural, adecuado para prototipado rapido.
- Conversion de bocetos o planos a modelo 3D: gracias a la torre de vision intacta, el modelo puede leer blueprints y capturas de viewport para generar geometria correspondiente.
- Automatizacion de scripts en 8 plataformas CAD: el modelo esta entrenado para emitir codigo especifico de cada plataforma, lo que facilita pipelines de generacion de modelos parametricos.
- Asistencia a ingenieros en Mac: al ejecutarse en Apple Silicon con 32 GB o mas de memoria unificada, permite flujos CAD asistidos localmente sin GPU dedicada.
- Documentacion tecnica y explicacion de geometria: el modelo puede describir y razonar sobre piezas y planos a partir de imagenes, util para documentacion de diseno.
- Prototipado en LM Studio: al cargarse directamente en LM Studio (MLX), permite a disenadores sin perfil de programacion probar text-to-CAD de forma interactiva.
- Validacion cruzada de familias de piezas: el conjunto de validacion de familias no vistas sugiere capacidad de generalizacion a geometrias no vistas durante el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida de validacion de 0,5080 a 0,0580 en 600 pasos, y delta_cos de fusion de atencion con minimo 0,9987 y mediana 0,9997.

## Requisitos de hardware

- Memoria unificada: 32 GB o mas en Mac con Apple Silicon, segun la model card.
- VRAM estimada para inferencia: aproximadamente 24 GiB de pesos (23,88 GiB) mas overhead de contexto y cache KV; el requisito practico es de 32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4) con 32 GB o mas; no esta pensado para GPU NVIDIA por el formato MLX.
- Cabe en GPU consumer: si, en Mac con memoria unificada de 32 GB o superior.
- Opciones de despliegue: mlx-vlm (servidor incluido), mlx-lm, LM Studio en modo MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahaoua10/Qwen4-35B-A3B-CAD-3bit-MLX | 55,96B almacenados (A3B activos) | No disponible | Text-to-CAD + vision, MLX 3 bits | No disponible | Hugging Face, 0 descargas |
| mlx-community/Qwen4-35B-A3B-3bit (base) | 35B-A3B | No disponible | Modelo general Qwen4 cuantizado MLX | No disponible | Hugging Face |
| Modelos CAD especializados de proposito general | No disponible | No disponible | Generacion CAD | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos CAD comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion por la comunidad.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base antes de desplegar.
- Idiomas soportados no documentados: el rendimiento fuera del ingles (o del idioma de entrenamiento) es incierto.
- Longitud de contexto no documentada: limita la planificacion de conversaciones largas o planos de gran tamano.
- Cuantizacion a 3 bits: aunque la atencion se conserva en float16, el resto de pesos esta a 3 bits, con posible perdida de precision frente al modelo original.
- Riesgo de alucinacion en geometria: aunque el entrenamiento usa verificacion 3D, no se documentan tasas de error en generacion CAD fuera del conjunto de validacion.
- Especifico de Apple Silicon: el formato MLX no es portable a GPU NVIDIA ni a servidores x86 convencionales.
- Sin datos de sesgos: no se documentan evaluaciones de sesgo ni de seguridad.
- Modelo derivado de un ajuste fino de terceros: la calidad depende de la del modelo base y del proceso de fusion LoRA.

## Enlaces

- Hugging Face: https://huggingface.co/tahaoua10/Qwen4-35B-A3B-CAD-3bit-MLX
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-3bit
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- mlx-lm: https://github.com/ml-explore/mlx-lm
- LM Studio: https://lmstudio.ai
