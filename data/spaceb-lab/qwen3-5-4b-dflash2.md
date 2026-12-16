# SpaceB-Lab/Qwen3.5-4B-DFlash2

## Resumen

Qwen3.5-4B-DFlash2 es un modelo borrador (*draft model*) para decodificación especulativa sobre Qwen/Qwen3.5-4B, desarrollado por SpaceB Lab (Melbourne, Australia). No es un modelo generativo autonomo: propone los siguientes tokens y el modelo objetivo Qwen3.5-4B los verifica, de modo que el texto final es siempre el del modelo objetivo y el borrador solo acelera la decodificacion. Con 782 millones de parametros en BF16 (1,56 GB), es lo bastante pequeno para ejecutarse junto al modelo objetivo en el mismo dispositivo.

Tecnicamente es un derivado de z-lab/Qwen3.5-4B-DFlash convertido al formato DFlash2 (`DFlash2DraftModel`), el que carga el motor Splash (incoai/splash). Consta de 6 capas con hidden 2560, FFN 9216, 32 cabezas de consulta y 8 de clave/valor, ventana deslizante de 2.048 tokens, y lee las activaciones de las capas 1, 5, 9, 13, 17, 21, 25 y 29 del modelo objetivo. Se publica bajo licencia Apache-2.0 con pesos safetensors.

Su relevancia es practica: permite reducir la latencia de decodificacion de Qwen3.5-4B sin cambiar la distribucion de salida, integrándose en despliegues con Splash. El repositorio es muy reciente (diciembre de 2026) y tiene una adopcion inicial baja (70 descargas), por lo que conviene tratarlo como una pieza experimental de infraestructura de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador para decodificacion especulativa (formato DFlash2, `DFlash2DraftModel`); 6 capas, hidden 2560, FFN 9216, 32 cabezas Q / 8 KV, ventana deslizante de 2.048 tokens |
| Parametros totales | 782.004.736 (0,78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (ventana deslizante del borrador); el contexto efectivo lo fija el modelo objetivo Qwen3.5-4B |
| Tipos de cuantizacion | BF16 en el repositorio; no se documentan otras cuantizaciones del borrador (el modelo objetivo se ejecuta, por ejemplo, en Q4_K_M segun el ejemplo de Splash) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (DFlash2); tamano del repo 1,6 GB |

## Arquitectura y entrenamiento

El modelo es un borrador ligero de 6 capas que consume las activaciones intermedias de las capas 1, 5, 9, 13, 17, 21, 25 y 29 de Qwen3.5-4B para predecir varios tokens futuros en paralelo. Esas propuestas se verifican contra el modelo objetivo en un unico paso de decodificacion especulativa, lo que mantiene la salida identica a la del modelo objetivo mientras reduce el numero de pasos necesarios para generar la misma secuencia. El borrador usa una ventana deslizante de 2.048 tokens, coherente con su papel de predecir solo un horizonte corto por delante.

El entrenamiento parte de los pesos de z-lab/Qwen3.5-4B-DFlash (revision `9a1996ccf887b79ab3af4fcbf8c1d1f4b5658bcf`, Apache-2.0), convertidos a la arquitectura DFlash2 y entrenados adicionalmente sobre respuestas generadas por Qwen/Qwen3.5-4B a partir de prompts propios del autor, sin texto de datasets de terceros. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo tecnicas de alineacion como RLHF o DPO; esos datos no estan disponibles.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen3.5-4B y sus fine-tunes; no genera texto de forma autonoma.
- Verificacion delegada: cada token emitido procede del modelo objetivo, por lo que la calidad y el comportamiento (razonamiento, codigo, matematicas, multilingue) son los de Qwen3.5-4B.
- Lectura de activaciones de capas intermedias del modelo objetivo (capas 1, 5, 9, 13, 17, 21, 25 y 29) mediante el formato DFlash2.
- Integracion con el motor Splash (soporte para Qwen3.5-4B en incoai/splash#1084).
- Compatible con el modelo objetivo cuantizado (el ejemplo oficial usa un GGUF Q4_K_M de Qwen3.5-4B).
- No dispone de tool calling, modo thinking, vision, audio ni capacidades de agente propias: esas funciones residen en el modelo objetivo.

## Casos de uso

- Servicio de chat de baja latencia con Qwen3.5-4B: acoplar el borrador al modelo objetivo en Splash reduce el numero de pasos de decodificacion y mejora el tiempo hasta el primer token y el throughput en respuestas largas, sin alterar el texto producido.
- Despliegue en GPU de gama media: el borrador ocupa 1,56 GB en BF16, por lo que cabe junto a Qwen3.5-4B cuantizado en tarjetas de 16-24 GB y permite acelerar la inferencia sin cambiar de modelo.
- Generacion de codigo en pipelines internos: al mantener la salida de Qwen3.5-4B, se conserva su calidad en codigo mientras se acelera la generacion en tareas de autocompletado o relleno de plantillas.
- Atencion al cliente automatizada: conversaciones multi-turno con Qwen3.5-4B donde la latencia percibida importa; el borrador acelera la respuesta manteniendo el contexto gestionado por el modelo objetivo.
- Evaluacion comparativa de decodificacion especulativa: util como pieza de referencia para medir tasas de aceptacion de tokens y speedups frente a decodificacion autoregresiva estandar o a otros borradores.
- Inferencia por lotes en servidores compartidos: al reducir el coste por token generado, mejora el rendimiento agregado en cargas de trabajo de resumen o extraccion de informacion con Qwen3.5-4B.
- Prototipado de motores de inferencia: sirve para validar la integracion del formato DFlash2 en Splash o en implementaciones propias antes de adoptarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptacion de tokens, speedups ni metricas de calidad; al ser un borrador verificado por el modelo objetivo, la calidad de salida es la de Qwen3.5-4B y la metrica relevante seria la aceleracion, que no se documenta.

## Requisitos de hardware

- VRAM estimada para el borrador: 1,56 GB en BF16 (782M parametros). Debe sumarse a la memoria del modelo objetivo Qwen3.5-4B (aproximadamente 2,5-3 GB en Q4_K_M, mas cache KV).
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para el conjunto borrador + objetivo cuantizado; A100, H100 o RTX 4090 ofrecen margen amplio para lotes mayores y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) con el objetivo en cuantizacion de 4 bits.
- Opciones de despliegue: motor Splash (incoai/splash, con el soporte de Qwen3.5-4B de incoai/splash#1084), que carga el borrador en formato DFlash2 y el objetivo en GGUF. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican cifras de speedup ni de tasa de aceptacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpaceB-Lab/Qwen3.5-4B-DFlash2 | 0,78B | 2.048 (ventana del borrador) | Borrador especulativo DFlash2 para Qwen3.5-4B | Apache-2.0 | Hugging Face (safetensors, formato DFlash2) |
| z-lab/Qwen3.5-4B-DFlash | no disponible | no disponible | Borrador especulativo DFlash (modelo base del anterior) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | no disponible en esta ficha | no disponible en esta ficha | Modelo objetivo generativo | Apache-2.0 | Hugging Face (incluye GGUF Q4_K_M) |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: no debe usarse para generar texto sin el modelo objetivo Qwen3.5-4B, ya que su salida son propuestas de tokens sin verificar.
- Dependencia de herramienta: requiere el formato DFlash2 y el motor Splash con el soporte de Qwen3.5-4B (incoai/splash#1084); no hay integracion documentada con vLLM, llama.cpp, Ollama o TGI.
- Ventana del borrador limitada a 2.048 tokens: el contexto largo lo gestiona el modelo objetivo, no el borrador.
- Idiomas soportados no documentados; las capacidades linguisticas dependen integramente de Qwen3.5-4B.
- Adopcion muy baja (70 descargas, 0 likes) y publicacion reciente (diciembre de 2026): tratar como experimental y validar la tasa de aceptacion y el speedup real en el entorno de produccion antes de adoptarlo.
- Licencia Apache-2.0 permisiva para uso comercial, con la obligacion de conservar avisos de atribucion de z-lab/Qwen3.5-4B-DFlash y SpaceB Lab.
- No se documentan sesgos propios; los sesgos y el riesgo de alucinacion son los del modelo objetivo Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpaceB-Lab/Qwen3.5-4B-DFlash2
- Modelo base (z-lab): https://huggingface.co/z-lab/Qwen3.5-4B-DFlash
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.5-4B
- Motor Splash: https://github.com/incoai/splash
- Soporte de Qwen3.5-4B en Splash: https://github.com/incoai/splash/pull/1084
- Paper de DFlash: https://arxiv.org/abs/2602.06036
- Organizacion SpaceB Lab: https://huggingface.co/SpaceB-Lab
- Web del autor: https://spaceb.ai
