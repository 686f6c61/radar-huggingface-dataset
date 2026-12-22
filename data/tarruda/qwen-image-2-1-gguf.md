# tarruda/qwen-image-2.1-gguf

## Resumen

`tarruda/qwen-image-2.1-gguf` es una cuantizacion en formato GGUF del modelo de generacion de imagenes Qwen-Image 2.1, publicada por el usuario tarruda para su uso con el runtime llamp.cpp. El paquete incluye tanto el denoiser base como la variante Turbo, derivados de Qwen/Qwen-Image-2.1 y Qwen/Qwen-Image-2.1-Turbo, junto con la dependencia de texto Qwen3-VL-8B-Instruct para la codificacion de prompts. El pipeline declarado es text-to-image, con soporte tambien de image-to-image.

El modelo base es un sistema de difusion de aproximadamente 7.115 millones de parametros en el denoiser, empaquetado en un repositorio de 42,3 GB que contiene multiples perfiles de cuantizacion (Q8_0 y Q6_K). La relevancia de esta publicacion radica en que permite ejecutar un modelo de generacion de imagenes de ultima generacion en entornos locales con cuantizacion de 8 y 6 bits, reduciendo los requisitos de memoria frente al modelo original en precision completa. La licencia es la Qwen Research License, que restringe el uso a fines no comerciales salvo licencia separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (denoiser) con encoder de texto Qwen3-VL-8B y VAE normalizado; detalles internos no disponibles |
| Parametros totales | 7.115.124.736 (denoiser, segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y Q6_K (este ultimo derivado de Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (uso no comercial; uso comercial requiere licencia separada) |
| Formato de pesos | GGUF (denoiser); texto en GGUF Qwen3-VL-8B; vision projector incluido |

## Arquitectura y entrenamiento

El paquete se organiza como un pipeline de generacion de imagenes por difusion: un denoiser (Qwen-Image 2.1 o su variante Turbo) que opera sobre un VAE normalizado, condicionado por un encoder de texto Qwen3-VL-8B-Instruct y un vision projector para entradas de imagen. La conversion a GGUF reorganiza las proyecciones y cuantiza tensores seleccionados, generando perfiles Q8_0 y Q6_K compatibles con llamp.cpp. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original.

La innovacion tecnica principal de esta publicacion es el empaquetado multi-perfil para llamp.cpp, que permite elegir entre el denoiser base y el Turbo segun el perfil de imagen del runtime, y entre precision Q8_0 y Q6_K segun el presupuesto de memoria disponible. El encoder de texto Qwen3-VL-8B esta cubierto por licencia Apache 2.0, independiente de la licencia del denoiser.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image).
- Generacion de imagenes a partir de imagenes (image-to-image).
- Condicionamiento por prompts de texto mediante el encoder Qwen3-VL-8B-Instruct.
- Entrada de imagenes de referencia mediante el vision projector incluido.
- Dos variantes de denoiser: base y Turbo (perfil de imagen coincidente en llamp.cpp).
- Ejecucion local con cuantizacion Q8_0 y Q6_K.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni thinking mode en la informacion disponible.

## Casos de uso

- Prototipado local de generacion de imagenes: el modelo permite generar imagenes a partir de prompts de texto en una maquina con GPU consumer usando el perfil Q6_K, sin depender de servicios en la nube.
- Edicion y variacion de imagenes (image-to-image): el vision projector y el pipeline image-to-image permiten partir de una imagen de referencia y aplicar transformaciones guiadas por texto.
- Investigacion academica en difusion: la licencia qwen-research permite uso no comercial, adecuado para experimentos de investigacion con modelos de difusion cuantizados.
- Evaluacion de cuantizacion: los perfiles Q8_0 y Q6_K permiten comparar la degradacion de calidad frente al modelo original en precision completa en un mismo entorno llamp.cpp.
- Integracion en pipelines de generacion con runtime ligero: al ser GGUF compatible con llamp.cpp, se puede embarcar en aplicaciones de escritorio o entornos sin soporte de PyTorch.
- Generacion de assets para demos y pruebas internas: util para crear imagenes de prueba en entornos de desarrollo sin coste de API, siempre dentro del ambito no comercial de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 42,3 GB e incluye multiples perfiles (Q8_0 y Q6_K de dos denoisers, mas encoder de texto y VAE), por lo que la VRAM necesaria depende del perfil cargado.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU consumer: no confirmada; el perfil Q6_K reduce el peso del denoiser respecto a Q8_0, pero no se especifica el minimo de VRAM.
- Opciones de despliegue: llamp.cpp (runtime objetivo declarado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| tarruda/qwen-image-2.1-gguf | 7.115 M (denoiser) | no disponible | qwen-research | GGUF (Q8_0, Q6_K) | Hugging Face, 15 descargas |
| Qwen/Qwen-Image-2.1 | no disponible | no disponible | qwen-research | no disponible | Hugging Face (modelo base) |
| Qwen/Qwen-Image-2.1-Turbo | no disponible | no disponible | qwen-research | no disponible | Hugging Face (modelo base) |
| Qwen/Qwen3-VL-8B-Instruct | 8B (encoder de texto) | no disponible | Apache 2.0 | no disponible | Hugging Face (dependencia) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research: uso no comercial unicamente; cualquier uso comercial requiere una licencia separada del titular.
- El encoder Qwen3-VL-8B tiene licencia Apache 2.0, distinta de la del denoiser; hay que cumplir ambas.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de idioma en la informacion disponible.
- No se especifican requisitos minimos de VRAM ni latencias, lo que dificulta planificar despliegues en produccion.
- El repositorio tiene 42,3 GB y contiene varios perfiles; es necesario seleccionar el perfil correcto (base o Turbo, Q8_0 o Q6_K) para el runtime llamp.cpp.
- La cuantizacion Q6_K deriva de Q8_0, por lo que puede introducir perdida adicional de calidad frente al modelo original.
- Solo 15 descargas y 0 likes: el paquete es reciente y poco validado por la comunidad.
- No se declaran idiomas soportados; el comportamiento multilingue del encoder de texto no esta verificado en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tarruda/qwen-image-2.1-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Variante Turbo: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Encoder de texto: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Licencia: LICENSE (en el repositorio)
- Aviso legal: Notice (en el repositorio)
- Licencia del encoder: LICENSE-QWEN3-VL (en el repositorio)
