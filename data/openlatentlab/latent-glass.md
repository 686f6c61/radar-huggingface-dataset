# OpenLatentLab/LATENT-Glass

## Resumen

LATΞNT Glass es una edicion empaquetada por OpenLatentLab (LATΞNT LABS) de un modelo de generacion de imagenes a partir de texto construido sobre los pesos de Z-Image Turbo (creado por Tongyi-MAI) y el codificador de texto Qwen3 4B. El paquete agrupa modelo de imagen, encoder y decoder en formato GGUF cuantizado Q4_K_M, junto con un fichero de decoder en safetensors, pensado para inferencia local en dispositivo.

Resuelve el problema de desplegar un pipeline text-to-image completo sin depender de servidores externos: son tres ficheros (modelo de imagen de 3,85 GB, encoder de 2,50 GB y decoder de 336 MB), 6,7 GB de repositorio y 4.022.468.096 parametros reportados por los metadatos del Hub. La configuracion de referencia es 512 x 512, seed 7 y 8 pasos.

Es relevante ahora porque demuestra un flujo reproducible y verificable (manifest, checksums SHA-256, recipe.json) para ejecutar generacion de imagenes en WebGPU o local con pesos cuantizados, reutilizando el decoder compartido entre las variantes Glass y Dusk. La edicion mantiene los bytes originales de los pesos y se distribuye bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en detalle; modelo de difusion text-to-image con encoder de texto Qwen3 4B y autoencoder (VAE) compartido, sobre base Z-Image Turbo |
| Parametros totales | 4.022.468.096 (total reportado por el Hub, incluyendo componentes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de imagen y encoder GGUF); decoder en safetensors sin cuantizar |
| Idiomas soportados | no disponible (no indicado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) para modelo y encoder; safetensors para el decoder |

## Arquitectura y entrenamiento

La edicion se compone de tres piezas: modelo de imagen derivado de Z-Image Turbo (Tongyi-MAI), codificador de texto derivado de Qwen3 4B (Qwen) y autoencoder/decoder publicado por Comfy-Org. Los dos primeros se distribuyen como conversiones GGUF Q4_K_M firmadas por Unsloth; el decoder es `ae.safetensors`. OpenLatentLab declara que los ficheros de pesos conservan los bytes originales y que su aportacion es el empaquetado, la receta de referencia (`recipe.json`) y la configuracion de la aplicacion.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de etapas de RLHF o DPO. Si se indica que Glass y Dusk comparten el mismo decoder, que LATΞNT verifica y reutiliza, y que cada modelo debe mantenerse con su propio encoder. La generacion de referencia emplea 512 x 512, seed 7 y 8 pasos, lo que apunta a un modelo destilado de pocos pasos, si bien el detalle del metodo de destilacion no se documenta.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) a 512 x 512 con 8 pasos de inferencia.
- Render de detalles finos y superficies translucidas: la model card recomienda 512 x 512 para que bordes finos y materiales transparentes tengan resolucion suficiente.
- Uso con prompt positivo unico (no se menciona pipeline de prompt negativo).
- Inferencia local y on-device, con soporte de WebGPU declarado como requisito de dispositivo.
- Reutilizacion del decoder entre las variantes Glass y Dusk para ahorrar memoria y descarga.
- Verificacion reproducible de los artefactos mediante manifest, SHA-256 y receta con seed fija.
- Tag `conversational` y `endpoints_compatible` presentes en los metadatos del Hub, aunque la model card no describe capacidad conversacional ni tool calling.

## Casos de uso

- Generacion de bodegones y producto en local: con 512 x 512 y 8 pasos, un disenador puede iterar sobre una imagen de referencia de un solo objeto (el ejemplo de la model card es un pajaro de cristal azul cobalto) cambiando un detalle cada vez, sin depender de API externa.
- Iteracion controlada de iluminacion y materiales: la receta con seed 7 y la instruccion de cambiar un solo parametro permiten comparar reflejos y materiales contra la imagen original de forma reproducible.
- Prototipado de assets para interfaces: generacion de material grafico de tamano pequeno (iconos, placas, ilustraciones de fondo a 512 x 512) dentro de un flujo local en navegador o escritorio con WebGPU.
- Educacion y demostraciones de difusion: el paquete con checksums, manifest y recipe.json sirve para ensenar el pipeline completo (encoder de texto, modelo de difusion, decoder) con artefactos verificables byte a byte.
- Pipeline reproducible en CI: comparar el SHA-256 de cada fichero contra `manifest.json` y `SHA256SUMS` para validar que los pesos desplegados son identicos a la revision publicada.
- Despliegue en entornos con GPU consumer o sin conexion: al ser tres ficheros GGUF/safetensors de 6,68 GB en total, se puede ejecutar en una maquina de usuario con una GPU de gama media-alta, reduciendo el lienzo a menos de 512 x 512 si falta memoria.
- Pruebas de arte generativo con material translucido: el caso de la model card (cristal, iluminacion de contorno) aprovecha la recomendacion de 512 x 512 para superficies transparentes y bordes finos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No hay datos de FID, CLIP score, MMLU, HumanEval ni de latencia o throughput medidos para esta edicion.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial; el propio autor indica 6,68 GB de descarga total antes de reutilizar el decoder compartido, y sugiere reducir el lienzo por debajo de 512 x 512 para bajar el consumo de memoria.
- GPU recomendadas: no disponible (no se especifican modelos concretos).
- GPU consumer: no se confirma ninguna; la model card solo exige un dispositivo WebGPU soportado y memoria de trabajo suficiente para el modelo y las imagenes intermedias.
- Opciones de despliegue: aplicacion LATΞNT (canal `Models -> Images -> Glass`) con descarga integrada o importacion manual de los tres ficheros; el formato GGUF Q4_K_M es compatible con runtimes de inferencia GGUF, aunque la model card solo describe la ruta de LATΞNT.
- Latencia y throughput: no disponible. La unica referencia operativa es que la generacion de ejemplo usa 8 pasos a 512 x 512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LATΞNT Glass (esta edicion) | 4.022.468.096 totales | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, repo de 6,7 GB, GGUF Q4_K_M + safetensors |
| Comfy-Org/z_image_turbo (base) | no disponible | no disponible | sin datos en la informacion disponible | no disponible | Hugging Face (referenciado como modelo base) |
| unsloth/Z-Image-Turbo-GGUF (base) | no disponible | no disponible | sin datos en la informacion disponible | no disponible | Hugging Face |
| LATΞNT Dusk (variante hermana) | no disponible | no disponible | sin datos en la informacion disponible | Apache 2.0 (declarado para las composiciones de LATΞNT LABS) | Hugging Face, comparte decoder con Glass |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Z-Image Turbo y Qwen3 4B, hereda las caracteristicas de esos modelos, que no se detallan aqui.
- Alucinacion y artefactos: el autor advierte explicitamente de que las imagenes generadas pueden contener errores o contenido inesperado.
- Determinismo: distintos navegadores y GPUs pueden producir pixeles distintos con la misma seed, por lo que la reproducibilidad valida depende del hardware y del runtime.
- Resolucion: la configuracion de referencia es 512 x 512; no se documenta calidad ni soporte a resoluciones mayores.
- Idioma: los idiomas soportados no estan disponibles; no hay datos sobre calidad multilingue de los prompts.
- Licencia: Apache 2.0 para los ficheros de modelo y la configuracion de LATΞNT LABS; las atribuciones de los creadores originales (Tongyi-MAI, Qwen, Unsloth, Comfy-Org) se recogen en NOTICE.md y conviene revisarlas antes de uso comercial.
- Acoplamiento de componentes: cada modelo debe mantenerse con su propio encoder, y Glass/Dusk comparten decoder; mezclar componentes de ediciones distintas no esta respaldado por la documentacion.
- Inferencia local: requiere un dispositivo con WebGPU soportado y memoria suficiente; en entornos con poca memoria hay que reducir el lienzo.
- Verificacion: se recomienda comprobar el SHA-256 de cada fichero contra manifest.json antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenLatentLab/LATENT-Glass
- Organizacion OpenLatentLab: https://huggingface.co/OpenLatentLab
- Modelos Open: https://openlatent.net/app/#models
- Documentacion: https://openlatent.net/docs
- Imagen de referencia: https://raw.githubusercontent.com/OpenLatentLab/latent/main/assets/glass-bird.png
- Repositorio de assets: https://github.com/OpenLatentLab/latent
