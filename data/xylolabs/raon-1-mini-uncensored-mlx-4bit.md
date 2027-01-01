# Xylolabs/Raon-1-mini-Uncensored-MLX-4bit

## Resumen

Raon-1-mini-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo KRAFTON/Raon-1-mini, publicada por Xylolabs el 27 de noviembre de 2026. Se trata de un ajuste fino de tipo "abliterated" (eliminacion de direcciones de rechazo) del modelo base coreano-ingles de KRAFTON, orientado a generacion de texto conversacional sin las restricciones de rechazo tipicas de los modelos alineados.

El modelo emplea una arquitectura de mezcla de expertos (MoE) segun las etiquetas del repositorio, con pesos en safetensors y cuantizacion de 4 bits optimizada para la libreria MLX de Apple, lo que lo hace ejecutable en hardware Apple Silicon. Soporta coreano e ingles y se distribuye bajo licencia Apache 2.0, aunque el acceso en Hugging Face esta restringido (gated) y requiere aceptar condiciones.

Su relevancia actual radica en ofrecer una variante sin censura de un modelo MoE coreano en un formato cuantizado listo para inferencia local en Mac, con un tamano de repositorio de 19,9 GB. El recuento de parametros no esta verificado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), inferida de las etiquetas del repositorio |
| Parametros totales | No disponible (recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible indica que Raon-1-mini-Uncensored-MLX-4bit es una cuantizacion de 4 bits del modelo KRAFTON/Raon-1-mini, que a su vez es un ajuste fino del modelo base del mismo nombre. Las etiquetas del repositorio identifican la arquitectura como MoE y el ajuste como "abliterated" y "uncensored", lo que sugiere una modificacion dirigida a eliminar los mecanismos de rechazo del modelo original.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion a 4 bits se ha realizado con la libreria MLX, orientada a inferencia en Apple Silicon.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Modo conversacional (pipeline text-generation).
- Comportamiento sin censura (abliterated/uncensored) segun las etiquetas del repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a coreano e ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de texto conversacional en coreano: el modelo puede mantener dialogos multi-turno en coreano e ingles, aprovechando su naturaleza conversacional y su ejecucion local en Apple Silicon via MLX.
- Prototipado local en Mac: gracias a la cuantizacion de 4 bits en formato MLX, es adecuado para desarrolladores que quieran probar un modelo MoE coreano sin depender de GPUs dedicadas.
- Investigacion sobre alineacion y censura: la variante "abliterated" permite estudiar el comportamiento de modelos sin mecanismos de rechazo en entornos controlados.
- Generacion de contenido creativo sin restricciones: util para aplicaciones donde se requiera flexibilidad en la generacion de texto, siempre con las advertencias de sesgo y alucinacion.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de la cuantizacion 4-bit MLX frente al modelo base en calidad de generacion.
- Integracion en pipelines de inferencia local: puede desplegarse con la libreria MLX para tareas de generacion de texto en entornos de desarrollo con hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma verificada; el tamano del repositorio es de 19,9 GB, lo que da una referencia del espacio en disco necesario para los pesos cuantizados a 4 bits.
- GPU recomendadas: no disponible; el formato MLX esta orientado a Apple Silicon (chips M-series).
- Cabe en consumer GPU: no disponible; el formato MLX apunta a hardware Apple, no a GPUs NVIDIA/AMD convencionales.
- Opciones de despliegue: libreria MLX (inferencia en Apple Silicon). Otras opciones no disponibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Raon-1-mini-Uncensored-MLX-4bit (Xylolabs) | No disponible | No disponible | Apache 2.0 | Gated en Hugging Face, formato MLX 4-bit |
| KRAFTON/Raon-1-mini (base) | No disponible | No disponible | No disponible | Original; sirve de base a esta variante |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa detallada con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al ser un modelo "abliterated" es previsible una menor moderacion, pero no se documentan sesgos concretos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos.
- Limitaciones de idioma: solo se soportan coreano e ingles.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial, pero el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para produccion: la cuantizacion a 4 bits puede reducir la calidad frente al modelo base; el formato MLX limita el despliegue a Apple Silicon; la falta de datos de contexto, parametros activos y benchmarks dificulta la evaluacion de rendimiento; el recuento de parametros no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-MLX-4bit
- Modelo base: KRAFTON/Raon-1-mini (referenciado en las etiquetas del repositorio)
- Papers, blogs, repos y demos: no disponible.
