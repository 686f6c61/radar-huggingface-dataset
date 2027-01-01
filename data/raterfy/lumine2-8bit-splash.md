# Raterfy/Lumine2-8bit-Splash

## Resumen

Lumine2-8bit-Splash es un repositorio de configuracion que permite ejecutar el modelo Lumine 2 en formato MLX de 8 bits (procedente de `mlx-community/Lumine2-8bit`) sobre Splash, un servidor de inferencia para Apple Silicon. Lumine 2 es un agente de videojuegos que recibe capturas de pantalla y responde con acciones de raton y teclado. El autor, Raterfy, publica tres archivos (`tokenizer.json`, `tokenizer_config.json` y `chat_template.jinja`) y un script de ejemplo, sin incluir pesos.

El modelo subyacente emplea la arquitectura de Qwen3.5-9B, con capacidades de imagen-a-texto, y esta cuantizado a 8 bits en formato MLX para ejecutarse en hardware de Apple. Es relevante porque Splash 1.9.3 rechaza Lumine 2 (requiere el pull request incoai/splash#1083, aun sin fusionar el 1 de enero de 2027) y porque las reglas de Splash sobre tokens especiales rompen el formato de acciones de Lumine 2; estos archivos lo corrigen sin cambiar los IDs de token.

Se trata de un experimento no oficial, sin afiliacion con LumineResearch ni con Inco AI, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-9B (transformer, multimodal imagen-texto) |
| Parametros totales | aproximadamente 9B (segun el nombre del modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K (limite configurado en el ejemplo de despliegue; `--max-context 32K`) |
| Tipos de cuantizacion | 8 bits en formato MLX |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (8 bits); los pesos provienen de `mlx-community/Lumine2-8bit`. Este repositorio no contiene pesos |

## Arquitectura y entrenamiento

El modelo base es Lumine 2, un agente de videojuegos construido sobre la arquitectura de Qwen3.5-9B, con pipeline `image-text-to-text`. Lumine 2 separa sus claves de accion y pensamiento mediante tokens especiales (los archivos del repositorio citan cinco etiquetas de accion y pensamiento). El modelo procesa capturas de pantalla y genera acciones de raton y teclado.

El repositorio no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. El autor indica que es un experimento no oficial y que los pesos proceden de `mlx-community/Lumine2-8bit`.

Los archivos de configuracion realizan dos cambios: marcan las cinco etiquetas de accion y pensamiento como tokens anadidos ordinarios (conservando los mismos IDs de token) y sustituyen la plantilla de chat de Lumine para restaurar los tokens reales a partir de literales como `[[action_start]]`; la variable `lumine_mode` (`instant` o `thought`) abre la respuesta con la etiqueta correspondiente. La plantilla no incluye tool calling ni video.

## Capacidades

- Generacion de acciones de raton y teclado a partir de capturas de pantalla (game agent).
- Modalidad imagen-texto con entrada de imagen JPEG.
- Dos modos de respuesta: `instant` y `thought`.
- Conversacion multi-turno con historial en cache.
- Idiomas: ingles y chino.
- Capacidad de decodificacion especulativa mediante un modelo borrador (se cita `Qwen3.5-9B-DFlash2`).
- Sin soporte de tool calling en la plantilla incluida.
- Sin soporte de video en la plantilla incluida.

## Casos de uso

- Automatizacion de agentes de juego en Apple Silicon: Splash sirve Lumine 2 con decodificacion especulativa y devuelve acciones parseadas a partir de capturas; en el ejemplo de despliegue se alcanzan 0,48 s (mediana) para frames de 640x360 y 1,50 s para 1280x720 en un MacBook Pro M3 Max.
- Desarrollo y depuracion offline de agentes de juego: `example.py` envia un JPEG y muestra la accion resultante sin emitir entradas reales de raton o teclado, util para validar prompts y formato de salida.
- Comparacion de motores de inferencia: el autor compara Splash frente a un port de SASH-MLX con las mismas capturas y prompts de igual longitud, lo que permite evaluar latencia y fidelidad de respuestas.
- Investigacion sobre tokens especiales y plantillas de chat: el repositorio documenta como los tokens especiales en el system prompt y en las respuestas se rompen al pasar por Splash y como remediarlo con una plantilla que restaura los tokens.
- Prototipado en local sin GPU dedicada: al ejecutarse en MLX, el modelo cabe en un MacBook Pro M3 Max (48 GB) con unos 13,6 GB de memoria Metal.
- Validacion de fidelidad frente a mlx-vlm: el autor compara respuestas voraces en nueve prompts de una sola imagen, lo que sirve para elegir ajustes de precision (`--kv-format bf16 --state-format fp32 --cached-states exact --activations bf16 --verify-rows all`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta mediciones de latencia con Splash y con el port de SASH-MLX en un MacBook Pro M3 Max (40 nucleos GPU, 48 GB), en modo Instant, con historial en cache (3 pasos de calentamiento y 20 medidos):

| Frame | Splash, mediana | Splash, p95 | SASH-MLX port, mediana | SASH-MLX port, p95 |
|---|---|---|---|---|
| 640x360 | 0,48 s | 0,52 s | 0,63 s | 1,03 s |
| 1280x720 | 1,50 s | 1,62 s | 2,24 s | 2,72 s |

El autor advierte de que otra tarea estaba usando la maquina durante estas ejecuciones y que, en una sesion anterior, el port de SASH-MLX alcanzo 0,52 s y 1,80 s, por lo que la diferencia real es probablemente menor. Ninguno de los dos motores alcanza los 0,2 s por paso para los que Lumine 2 esta disenado. Las 40 respuestas medidas de Splash fueron acciones validas.

En cuanto a precision, en nueve prompts de una sola imagen con mlx-vlm 0.8.2, seis respuestas voraces fueron identicas con la configuracion por defecto de Splash y siete con la configuracion de precision completa.

## Requisitos de hardware

- VRAM/memoria Metal estimada: unos 13,6 GB de memoria Metal con Splash segun la medicion del autor.
- GPU recomendadas: hardware Apple Silicon; la medicion se realizo en un MacBook Pro M3 Max (40 nucleos GPU, 48 GB), macOS 27.2.1.
- Compatibilidad con GPU de consumo: no disponible; el despliegue documentado es exclusivo de Apple Silicon mediante MLX.
- Opciones de despliegue: Splash (construido desde el commit `b16a13f` del PR incoai/splash#1083, que requiere Xcode y Metal Toolchain), con `--max-context 32K --max-concurrent-requests 1 --disable-ane`. Opcionalmente, decodificacion especulativa con `Qwen3.5-9B-DFlash2` como modelo borrador. La comparacion de precision usa mlx-vlm 0.8.2.
- Latencia y throughput estimados: 0,48 s de mediana y 0,52 s de p95 a 640x360; 1,50 s de mediana y 1,62 s de p95 a 1280x720 (Splash, modo Instant, M3 Max).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2-8bit-Splash (este repositorio) | aproximadamente 9B (Qwen3.5-9B) | hasta 32K en el despliegue de ejemplo | 0,48 s mediana a 640x360 con Splash (M3 Max) | Apache 2.0 | Requiere PR abierto de Splash; pesos en mlx-community/Lumine2-8bit |
| Splash con Lumine2-8bit y el port SASH-MLX | aproximadamente 9B | no disponible | 0,63 s mediana a 640x360 (misma medicion del autor) | no disponible | Port de terceros en GitHub (EdDiboi/Lumine2) |
| mlx-vlm 0.8.2 | aproximadamente 9B | no disponible | Usado como referencia de precision: 6 de 9 respuestas identicas con ajustes por defecto, 7 de 9 con ajustes de precision completa | no disponible | Disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos; los pesos provienen de `mlx-community/Lumine2-8bit` y hay que descargarlos aparte.
- Splash 1.9.3 rechaza Lumine 2: es obligatorio construir el PR incoai/splash#1083 (aun abierto y en conflicto con la rama principal el 1 de enero de 2027), usando el commit `b16a13f` sin cambios en el codigo.
- La plantilla de chat incluida no soporta tool calling ni video.
- En modo `thought` algunas respuestas son malformadas o describen cosas que no estan en pantalla; el autor observo lo mismo con mlx-vlm y recomienda revisar cada respuesta.
- La latencia supera el objetivo de 0,2 s por paso de Lumine 2 con ambos motores.
- El autor no ha jugado ninguna partida con esta configuracion: se desconoce la calidad de juego real y cuanto perjudican las capturas pequenas.
- La comparacion de latencia se realizo con otra tarea compitiendo por la maquina, y en una sesion anterior el port de SASH-MLX fue mas rapido, por lo que la diferencia mostrada puede estar sesgada.
- Limites idiomaticos: solo ingles y chino.
- Es un experimento no oficial, sin afiliacion con LumineResearch ni Inco AI.
- Licencia Apache 2.0; los archivos de tokenizer son copias modificadas de los de `mlx-community/Lumine2-8bit`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Raterfy/Lumine2-8bit-Splash
- Modelo base (pesos MLX 8 bits): https://huggingface.co/mlx-community/Lumine2-8bit
- Modelo Lumine 2 oficial: https://huggingface.co/LumineResearch/Lumine2
- Repositorio oficial de Lumine 2: https://github.com/LumineResearch/Lumine2
- Splash: https://github.com/incoai/splash
- Pull request de Splash que anade Qwen3.5-9B: https://github.com/incoai/splash/pull/1083
- Port SASH-MLX de terceros: https://github.com/EdDiboi/Lumine2
- Modelo borrador para decodificacion especulativa: https://huggingface.co/SpaceB-Lab/Qwen3.5-9B-DFlash2
