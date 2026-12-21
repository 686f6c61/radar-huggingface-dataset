# Smite79/H3-Longvideos

## Resumen

H3-Longvideos es un nodo personalizado (custom node) para ComfyUI desarrollado por el usuario Smite79, no un modelo de pesos en si mismo. Su funcion es orquestar la generacion de videos largos con audio sincronizado utilizando el modelo base MiniMaxAI/MiniMax-H3, dividiendo una narracion escrita en parrafos que se traducen en planos individuales encadenados por continuidad de fotograma.

El nodo resuelve un problema practico de la generacion de video con modelos de difusion: la consistencia entre planos y la coherencia audiovisual en secuencias extensas. Lo hace manteniendo la ultima imagen de cada plano como punto de partida del siguiente, gestionando memoria de personajes con imagenes de referencia, evitando que las descripciones se conviertan en dialogo hablado y aplicando correcciones automaticas de color, voces y fotogramas finales defectuosos.

Es relevante porque MiniMax-H3 es un modelo multimodal texto-a-video con generacion de audio integrada, y este nodo aporta la capa de automatizacion necesaria para producir piezas narrativas de varios minutos sin intervencion manual plano a plano. El autor indica que el nodo ya no recibe actualizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (nodo de orquestacion sobre MiniMax-H3; el modelo base es un modelo de difusion texto-a-video con VAE de video y VAE de audio) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | No disponible (el repositorio tiene un tamano de 0.0 GB; el nodo no distribuye pesos del modelo base) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado sino codigo de nodo para ComfyUI. El modelo subyacente es MiniMaxAI/MiniMax-H3, un modelo de difusion texto-a-video que genera video y audio de forma conjunta, y que requiere cuatro componentes separados: el modelo de difusion, el codificador de texto Qwen3-VL (configurado con `type` en `minimax`), un VAE de video y un VAE de audio.

Sobre esa base, el nodo implementa una capa de control narrativo: segmentacion del prompt en planos por parrafos, encadenamiento por ultimo fotograma, inyeccion de referencias visuales de personajes en cada plano, formateo de dialogos en la sintaxis nativa de H3, y comprobaciones posteriores a la generacion. Entre estas ultimas destacan la deteccion por tono de voces del sexo incorrecto (con regeneracion parcial de imagen y sonido solo en los tramos afectados), la deteccion del destello de la imagen de referencia al final de plano y su recorte o regeneracion, y la normalizacion de color y contraste respecto al plano 1 para evitar deriva cromatica en videos largos. No se dispone de datos de entrenamiento, numero de tokens ni detalles de RLHF/DPO.

## Capacidades

- Generacion de video largo con audio sincronizado a partir de una historia escrita en parrafos.
- Un plano por parrafo, con duracion controlable mediante la etiqueta `[6s]` y un limite configurable (`longest_shot`).
- Continuidad entre planos: cada plano arranca en el ultimo fotograma del anterior, salvo que se indique `[new shot]` o `[cut]`.
- Consistencia de personajes mediante memoria de personajes (una linea por personaje u objeto) y hasta seis imagenes de referencia (`picture_1` a `picture_6`).
- Gestion de logos en prendas: una imagen puede asociarse a una prenda y mostrarse solo mientras se lleva puesta.
- Separacion de dialogo y descripcion: las lineas habladas se envian en el formato de dialogo propio de H3, evitando que las descripciones se pronuncien.
- Control de camara mediante etiquetas: `[front]`, `[side]`, `[from behind]`, `[close-up]`, `[wide]`.
- Inserciones en esquina mediante `[inset: texto]`, con esquina opcional nombrada.
- Verificacion de voces por tono tras cada plano, con regeneracion parcial de los tramos con voz no esperada.
- Correccion de fotogramas finales defectuosos (destello de la imagen de referencia).
- Estabilizacion de color y contraste respecto al plano 1.
- Salidas de diagnostico: `info` (longitudes, reintentos, correcciones, notas) y `prompts` (prompt enviado a H3 por plano).
- Salida de video a 24 fps con pista de audio separada, pensada para `Create Video` y `Save Video` o VHS `Video Combine`.

## Casos de uso

- Cortometrajes narrativos generados desde guion: el usuario escribe la historia en parrafos y el nodo produce una secuencia continua con audio, manteniendo la identidad de los personajes gracias a la memoria de personajes y las imagenes de referencia.
- Prototipado rapido de storyboards animados: cada parrafo se convierte en un plano con angulo y distancia de camara controlados por etiquetas, lo que permite iterar sobre la puesta en escena antes de producir.
- Generacion de contenido educativo o divulgativo con narracion: el nodo separa el dialogo del texto descriptivo, de modo que la voz solo pronuncia las lineas entrecomilladas y no las acotaciones.
- Creacion de piezas publicitarias con marca: los logos pueden asociarse a prendas concretas y aparecen unicamente cuando el personaje lleva esa prenda, util para product placement controlado.
- Videos de ficcion con varios personajes y turnos de palabra: el control de apertura y cierre de boca y la verificacion por tono reducen el riesgo de que un personaje hable fuera de turno.
- Integracion en pipelines de ComfyUI existentes: el nodo consume los mismos cargadores estandar (`Load Diffusion Model`, `Load CLIP`, `Load VAE`) y admite un `Load LoRA` intermedio, por lo que encaja en flujos ya montados.
- Generacion de clips con imagen inicial fija: la entrada `first_frame` permite abrir el primer plano sobre una imagen concreta, util para continuar una pieza previa o partir de un diseno aprobado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo de difusion MiniMax-H3, del codificador Qwen3-VL, del VAE de video y del VAE de audio, cuyos tamanos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con soporte integrado de MiniMax H3 (requisito explicito del autor). El nodo se instala clonando el repositorio en `ComfyUI/custom_nodes/` o descomprimiendo un ZIP en esa carpeta.
- Latencia y throughput estimados: no disponible. El nodo puede regenerar parcialmente planos completos o tramos concretos cuando detecta voces no esperadas o fotogramas finales defectuosos, lo que incrementa el tiempo total de generacion de forma variable.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H3-Longvideos (Smite79) | Nodo ComfyUI sobre MiniMax-H3 | No disponible | No disponible | GPL-3.0 | Hugging Face y GitHub |
| MiniMaxAI/MiniMax-H3 | Modelo texto-a-video con audio | No disponible | No disponible | No disponible en la informacion | Hugging Face (modelo base) |
| Alternativas de orquestacion multi-plano en ComfyUI | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con otras herramientas de generacion de video largo.

## Limitaciones y advertencias

- El autor declara explicitamente que el nodo ya no recibe actualizaciones, por lo que no cabe esperar correcciones de errores ni nuevas funcionalidades.
- Riesgo de "babble" (locucion incoherente o ruido vocal): el autor advierte que los modelos 10Eros/Sulphur3 son especialmente propensos a este fallo y que el usuario asume el riesgo al usarlos con este nodo.
- La verificacion de voces por tono no distingue entre dos voces del mismo sexo y se desactiva en planos con radio, television, multitud o musica.
- Las lineas de dialogo largas aumentan la probabilidad de babble; se recomienda limitar a una o dos lineas cortas por plano.
- La licencia GPL-3.0 impone obligaciones de copyleft sobre el codigo derivado; conviene revisar su compatibilidad antes de integrarlo en productos propietarios.
- El nodo solo esta documentado en ingles y no se mencionan capacidades multilingues.
- Requiere una version de ComfyUI con soporte nativo de MiniMax H3, ademas de los cuatro archivos del modelo base; sin ellos el nodo no funciona.
- El repositorio de Hugging Face tiene un tamano de 0.0 GB, lo que confirma que no incluye pesos y que el usuario debe obtenerlos por separado.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento en dominios especificos.

## Enlaces

- Hugging Face: https://huggingface.co/Smite79/H3-Longvideos
- Repositorio GitHub: https://github.com/Smite79/MiniMax-H3-LongVideos
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
