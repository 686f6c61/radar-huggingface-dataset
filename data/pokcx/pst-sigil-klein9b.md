# pokcx/pst-sigil-klein9b

## Resumen

pst-sigil-klein9b es un LoRA (Low-Rank Adaptation) de generacion de imagen texto-a-imagen desarrollado por el usuario pokcx, disenado para reproducir el estilo visual de los entornos y el arte del motor Infinity Engine de Planescape: Torment. No es un modelo autonomo: se aplica sobre el modelo base black-forest-labs/FLUX.2-klein-base-9B, al que adapta con un rango 32 y 2.000 pasos de entrenamiento para capturar paletas, iluminacion, arquitectura y atmosfera del juego original.

El objetivo practico es generar escenarios de fantasia pintados a mano con la estetica caracteristica de Planescape: Torment (ciudad de Sigil y entornos relacionados), algo que el modelo base por si solo no reproduce de forma fiable. Se distribuye como adaptador para la libreria diffusers con la plantilla oficial de LoRA de difusion y usa la palabra de activacion `pst-sigil`.

Es relevante para quienes trabajen en generacion de arte conceptual, ilustracion de ambientacion o proyectos de rol y videojuegos que necesiten un estilo muy concreto sin reentrenar un modelo completo. El repositorio ocupa 0,2 GB y su licencia es MIT, aunque el modelo base tiene su propia licencia que conviene verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion FLUX.2 Klein Base 9B |
| Parametros totales | 9B en el modelo base; parametros del adaptador no disponibles (rango 32) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt de ejemplo es en ingles) |
| Licencia | MIT |
| Formato de pesos | adaptador diffusers (PEFT/LoRA); repositorio de 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 montado sobre FLUX.2 Klein Base 9B, un modelo de difusion texto-a-imagen. El entrenamiento se realizo en 2.000 pasos sobre imagenes de entornos y arte del motor Infinity Engine, correspondientes a Planescape: Torment, con la palabra de activacion `pst-sigil`. No hay mas detalles publicados sobre composicion del dataset, resolucion de entrenamiento, hiperparametros, learning rate ni uso de tecnicas de regularizacion o captions complejas.

No se menciona en la informacion disponible el uso de RLHF, DPO, decodificacion especulativa ni innovaciones tecnicas adicionales; el unico dato tecnico concreto es el rango 32 y los 2.000 pasos. El adaptador se carga con la libreria diffusers como LoRA de difusion.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con el estilo de Planescape: Torment mediante la palabra clave `pst-sigil`.
- Reproduccion de paletas, iluminacion y arquitectura de entornos de fantasia pintados a mano.
- Control de estilo por prompt, al combinarse con el modelo base FLUX.2 Klein 9B.
- No se documentan capacidades de edicion de imagen, inpainting, vision, audio, tool calling ni razonamiento multi-paso.
- Soporte multilingue no especificado; el unico ejemplo disponible usa prompt en ingles.

## Casos de uso

- Arte conceptual para videojuegos de rol: generar fondos y escenarios inspirados en Sigil para prototipar ambientacion antes de producir arte final, aprovechando la fidelidad estilistica del LoRA.
- Ilustracion para modulos de juego de rol de mesa: crear mapas y escenas atmosfericas con la estetica de Planescape para publicaciones o partidas ambientadas en Sigil.
- Fondos para presentaciones y material promocional de proyectos de fantasia oscura: el LoRA produce entornos con paleta y luz coherentes sin intervencion manual.
- Generacion de assets para prototipos de juegos indie: obtener imagenes de referencia rapidas que guien al artista en modelado e iluminacion.
- Narrativa visual y fan art: ilustrar ficciones o escenarios inspirados en Planescape: Torment con un estilo reconocible.
- Exploracion creativa de estilos: usar el LoRA como base para estudiar como un adaptador de rango 32 modifica el rendimiento de FLUX.2 Klein en un dominio visual concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Requiere ejecutar el modelo base FLUX.2 Klein Base 9B junto con el adaptador; la VRAM depende del modelo base y de la cuantizacion elegida (no se detallan datos concretos en la model card).
- Para un modelo de difusion de 9B, se espera necesidad de GPU de gama alta o cuantizacion agresiva para GPU de consumo; no hay cifras oficiales publicadas.
- Opciones de despliegue: libreria diffusers (formato del adaptador), con posibilidad de usar frameworks compatibles con FLUX.2 Klein 9B; no se detallan en la informacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pst-sigil-klein9b | LoRA sobre FLUX.2 Klein 9B | 9B (base) + adaptador | no aplica | MIT | Hugging Face |
| black-forest-labs/FLUX.2-klein-base-9B | Modelo de difusion texto-a-imagen | 9B | no aplica | no disponible | Hugging Face |
| Otros LoRA de estilo sobre FLUX.2 | Adaptador | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos de rendimiento ni de alternativas especificas documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad y sesgos del adaptador no evaluados; es un LoRA con 0 descargas y 0 likes en el momento de la consulta.
- Riesgo de sobreajuste o degradacion de la coherencia fuera del estilo entrenado, dado el entrenamiento corto (2.000 pasos).
- La licencia MIT cubre el adaptador, pero el modelo base FLUX.2 Klein 9B puede tener condiciones propias que deben revisarse antes de uso comercial.
- Uso adecuado depende de la palabra de activacion `pst-sigil`; sin ella el estilo puede no aparecer.
- No hay informacion sobre idiomas, resolucion de entrenamiento ni guias de prompting especificas.
- Posible riesgo de que las imagenes generadas evoquen material protegido de Planescape: Torment; conviene valorar implicaciones legales en uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pokcx/pst-sigil-klein9b
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9B
- Repositorio de archivos: https://huggingface.co/pokcx/pst-sigil-klein9b/tree/main
- Imagen de ejemplo: https://cdn-uploads.huggingface.co/production/uploads/6a97d79fe67ee85713647828/aIUhf4RMxu0S7PGBUIhtO.jpeg
