# sjettTT/flux-3-image-klein_p300x2

## Resumen

`flux-3-image-klein_p300x2` es un paquete de despliegue publicado por el usuario `sjettTT` que empaqueta el modelo de generacion de imagenes **FLUX 3 Image Klein** (checkpoint destilado de Black Forest Labs) para ejecutarse sobre hardware Tenstorrent **p300x2**. No es un modelo nuevo: los pesos son los originales sin modificar; lo que aporta el repositorio es la infraestructura de servicio (imagen Docker, manifiesto de tt-model-manager, perfiles de ejecucion y servidor HTTP propio) para servir el modelo como API text-to-image en aceleradores Tenstorrent.

El modelo subyacente es un transformer de imagen de tipo rectified-flow de 5,6 mil millones de parametros, acompanado de un codificador de texto Qwen3-VL-4B-Instruct. Genera imagenes cuadradas de 1024x1024 o 2048x2048 en 16 pasos de denoising, una peticion cada vez, con salida PNG determinista para una misma combinacion de prompt, tamano y semilla.

Su relevancia es acotada pero practica: demuestra el flujo completo de portar y servir un modelo de difusion de gran tamano en silicio no-GPU (Tenstorrent), con perfiles de precision/fidelidad seleccionables y una API HTTP documentada, lo que interesa a equipos que evaluan alternativas de hardware para inferencia generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de imagen rectified-flow (DiT) con codificador de texto Qwen3-VL-4B-Instruct |
| Parametros totales | 5,6B (transformer de imagen); el codificador de texto es Qwen3-VL-4B-Instruct |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 en el perfil `reduced`; `exact` y `reordered` mantienen los dtypes originales |
| Idiomas soportados | no disponible (prompts en lenguaje natural; no se documenta lista de idiomas) |
| Licencia | flux-kommunity-license (uso no comercial, investigacion y evaluacion) |
| Formato de pesos | pesos originales de `black-forest-labs/flux-3-image-klein` (gateados en HF) mas conversion a layout de dispositivo Tenstorrent; repo de 1,0 GB |
| Hardware objetivo | Tenstorrent p300x2 (mesh QB2) |
| Resoluciones de salida | 1024x1024 y 2048x2048 (cuadradas) |
| Pasos de denoising | 16 |
| Perfiles de servicio | `exact` (por defecto), `reordered`, `reduced` |
| Servidor | HTTP propio en puerto 20000 (no es API de chat compatible con OpenAI; incluye subconjunto de OpenAI Images API) |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusion de flujo rectificado (rectified flow) de 5,6B de parametros para generacion text-to-image, condicionado por un codificador de texto Qwen3-VL-4B-Instruct. El checkpoint publicado es una version destilada, lo que explica que genere imagenes en solo 16 pasos de denoising. No se proporcionan en la informacion disponible detalles sobre el dataset de entrenamiento, numero de tokens, composicion de datos ni si hubo etapas de RLHF o DPO; la model card remite a la ficha original de Black Forest Labs para esos detalles.

La aportacion tecnica de este repositorio no esta en el entrenamiento sino en el despliegue: empaquetado con `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1), conversion de pesos al layout de dispositivo de Tenstorrent y compilacion de kernels para el mesh QB2 de p300x2. Se ofrecen tres perfiles: `exact` (precision por defecto, salida byte a byte identica al pipeline de tt-metal), `reordered` (mismos dtypes y fidelidad matematica, distinto orden de acumulacion y bloqueo, mas rapido con diferencias leves en la imagen) y `reduced` (reordered mas pesos BFP8 y menor fidelidad matematica en parte de los pasos, el mas rapido y el de menor fidelidad).

## Capacidades

- Generacion text-to-image a partir de un prompt en lenguaje natural.
- Salidas cuadradas de 1024x1024 o 2048x2048 en formato PNG.
- Generacion determinista: misma combinacion de prompt, tamano y semilla produce un PNG identico byte a byte, incluso entre reinicios.
- Semilla derivada del prompt por defecto si no se especifica `seed`.
- API HTTP propia con rutas `/health`, `/generate`, `/jobs`, `/jobs/{id}`, `/jobs/{id}/image`, `/jobs/{id}/cancel`, `/v1/models` y `/v1/images/generations`.
- Subconjunto de la OpenAI Images API (`POST /v1/images/generations` con `n=1` y `response_format=b64_json`).
- Cola de trabajos en orden de llegada, con un trabajo en ejecucion cada vez y API responsiva durante la generacion.
- Cancelacion de trabajos que aun no han empezado.
- No soporta tool calling, agentes, razonamiento multi-paso ni entrada multimodal; es exclusivamente text-to-image.

## Casos de uso

- **Generacion de ilustraciones para prototipado de producto**: el modelo produce imagenes de 1024x1024 en 16 pasos a partir de un prompt, adecuado para iterar conceptos visuales en fases tempranas de diseno donde no se requiere maxima fidelidad.
- **Evaluacion de hardware Tenstorrent para inferencia generativa**: el paquete permite medir tiempos de arranque, compilacion de kernels y generacion sobre p300x2 con tres perfiles de fidelidad, util para comparar con alternativas GPU.
- **Pruebas de reproducibilidad en pipelines de imagen**: la determinismo byte a byte por prompt, tamano y semilla facilita tests de regresion visuales en CI, comparando la salida entre versiones del stack.
- **Generacion de assets bajo demanda en entornos de investigacion**: el servidor HTTP con cola de trabajos permite integrar la generacion en scripts o notebooks sin gestionar manualmente el ciclo de vida del modelo.
- **Benchmarking de cuantizacion y fidelidad**: los perfiles `exact`, `reordered` y `reduced` permiten estudiar el compromiso entre velocidad y calidad de imagen (BFP8 frente a dtypes originales) sobre el mismo modelo.
- **Demos internas de text-to-image**: el endpoint compatible con el subconjunto de OpenAI Images API simplifica conectar clientes existentes que esperan `b64_json` y un tamano de imagen.
- **Generacion de imagenes de alta resolucion (2048x2048)**: para casos que requieren mayor detalle, el servidor admite alternar tamanos entre peticiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento explicitos son tiempos de arranque del servidor en perfil `exact`, con imagen y pesos ya descargados: 140 s en el primer arranque (sin kernels compilados ni pesos convertidos) y 50 s en arranques posteriores. El primer arranque compila kernels para el dispositivo, lo que lleva varios minutos. No se proporcionan cifras de latencia por imagen ni throughput.

## Requisitos de hardware

- **Hardware obligatorio**: Tenstorrent p300x2 (mesh QB2). No hay soporte documentado para GPU NVIDIA, AMD ni CPU en este paquete.
- **VRAM**: no aplica; el modelo se ejecuta sobre aceleradores Tenstorrent, no sobre GPU.
- **Almacenamiento**: unos 21 GB de pesos en la cache de Hugging Face; unos 18 GB de pesos convertidos a layout de dispositivo para los perfiles `exact` y `reordered` (compartidos), 8 GB adicionales para `reduced` y unos 2,5 GB de kernels compilados, todo bajo `~/.cache/tt-model/flux-3-image-klein/`.
- **Requisitos de software**: Docker, Tenstorrent CLI (`tt`, instalable con `uv tool install tenstorrent`) o `tt-model` directamente, y una cuenta de Hugging Face con la licencia aceptada en `black-forest-labs/flux-3-image-klein` (los pesos estan gateados y se descargan con la cuenta del usuario).
- **Despliegue**: `tt serve sjettTT/flux-3-image-klein_p300x2` o `tt-model serve sjettTT/flux-3-image-klein_p300x2`; el servidor escucha en el puerto 20000 o el siguiente libre.
- **Concurrencia**: una peticion cada vez, en orden de llegada.
- **Latencia y throughput**: no disponibles; solo se documentan los tiempos de arranque indicados arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flux-3-image-klein_p300x2 (este paquete) | 5,6B (transformer de imagen) + Qwen3-VL-4B-Instruct | 1024x1024 y 2048x2048, 16 pasos | Tenstorrent p300x2 | flux-kommunity-license | Hugging Face, pesos gateados |
| black-forest-labs/flux-3-image-klein (modelo base) | 5,6B (transformer de imagen) + Qwen3-VL-4B-Instruct | 1024x1024 y 2048x2048, 16 pasos | GPU (segun ficha original) | flux-kommunity-license | Hugging Face, pesos gateados |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada en la informacion disponible es frente al modelo base: mismos pesos sin modificar, pero orientado a GPU en lugar de a p300x2. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- **Licencia restrictiva**: la flux-kommunity-license limita el uso a fines no comerciales, investigacion y evaluacion. Cualquier uso comercial requiere revisar los terminos de la licencia original.
- **Pesos gateados**: es necesario aceptar la licencia en la ficha de `black-forest-labs/flux-3-image-klein` y autenticarse con `hf auth login` o `HF_TOKEN`; los pesos no estan incluidos en la imagen Docker.
- **Hardware muy especifico**: solo funciona en Tenstorrent p300x2; no hay rutas de despliegue para GPU, CPU ni otros aceleradores en este paquete.
- **Una peticion cada vez**: el servidor procesa trabajos secuencialmente; no es adecuado para cargas con concurrencia alta sin escalar instancias.
- **Resoluciones limitadas**: solo se admiten tamanos cuadrados de 1024x1024 y 2048x2048; otros tamanos o tamanos no cuadrados se rechazan con HTTP 422.
- **API no estandar**: el endpoint principal `/generate` no es compatible con OpenAI; solo `/v1/images/generations` implementa un subconjunto (n=1, b64_json).
- **Riesgo de alucinacion y sesgos**: no hay informacion documentada en este repositorio sobre sesgos del modelo base ni sobre tasas de fallo; la ficha remite a la documentacion de Black Forest Labs.
- **Retencion de resultados**: los trabajos terminados y sus imagenes se eliminan una hora despues de completarse.
- **Perfil `reduced`**: usa BFP8 y menor fidelidad matematica, por lo que la calidad de imagen puede degradarse respecto a `exact`.
- **Madurez del paquete**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo dia (14 de diciembre de 2026), sin historial de uso publicado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sjettTT/flux-3-image-klein_p300x2
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Licencia del modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein/blob/main/LICENSE.md
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI y prerrequisitos: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
