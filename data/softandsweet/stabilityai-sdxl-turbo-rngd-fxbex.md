# softandsweet/stabilityai-sdxl-turbo-rngd-fxbex

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un paquete de ejecucion empaquetado por el usuario `softandsweet` para ejecutar SDXL Turbo de Stability AI sobre aceleradores NPU Furiosa RNGD mediante la herramienta `fxbx`. El paquete envuelve el checkpoint original `stabilityai/sdxl-turbo@71153311` (un modelo de difusion texto-a-imagen) y aporta planes de ejecucion precompilados para los dos text encoders CLIP, el UNet y el VAE, de modo que la inferencia en NPU se realice sin recompilaciones en tiempo de ejecucion.

El objetivo declarado es reducir la latencia de generacion de imagenes 512x512 en una sola etapa (1 step, guidance 0, batch 1) sobre Furiosa RNGD: el autor reporta 0.524 s de mediana en peticiones repetidas frente a aproximadamente 3.01 s de la version publica anterior, es decir, unas 5.7 veces mas rapido. El paquete ocupa unos 304.5 MB y descarga los pesos originales de SDXL Turbo en el primer uso, verificando su SHA256.

Es relevante ahora porque ilustra el patron emergente de distribuir *bundles* de ejecucion especificos para NPUs (Furiosa, en este caso) en lugar de checkpoints genericos, separando el grafo compilado del peso del modelo. La licencia aplicable es la Stability AI Community License, con condiciones de registro y umbral de ingresos para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion (SDXL Turbo, UNet + doble text encoder CLIP + VAE) |
| Parametros totales | no disponible (no se reporta el recuento del checkpoint SDXL Turbo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); cada entrada CLIP limitada a 77 tokens como maximo, incluidos tokens especiales |
| Tipos de cuantizacion | BF16 (perfil verificado: BF16, 1 step, fusion 8 / Single) |
| Idiomas soportados | no disponible |
| Licencia | Stability AI Community License (pesos); el codigo adaptador incluido no lleva licencia separada indicada |
| Formato de pesos | Paquete `.fxbx` propietario de fxbx; los pesos originales se descargan aparte en revision fijada |

## Arquitectura y entrenamiento

El modelo subyacente es SDXL Turbo, un modelo de difusion latente de Stability AI derivado de SDXL y destilado adversarialmente (Adversarial Diffusion Distillation) para generar imagenes en uno o pocos pasos. Arquitectura: UNet con atencion cruzada sobre dos codificadores de texto CLIP (uno de texto y otro de texto+imagen), mas un VAE para decodificar el latente a pixeles. En esta configuracion concreta se ejecuta con 1 paso de difusion y guidance scale 0, a 512x512 y batch 1.

El paquete de `softandsweet` no entrena ni modifica pesos: aporta planes de ejecucion numericos para los dos text encoders y un programa de fusion compilado para UNet y VAE, generado con Furiosa TCC 2026.4.1 y ejecutado en un entorno TCC 2026.4.0. La tokenizacion, la concatenacion y transferencia de tensores, el ruido inicial, el scheduler de difusion y la conversion a PNG se realizan en el host (CPU). No se incluyen los pesos originales en el paquete; en la primera ejecucion se descarga el checkpoint de la revision fijada y se valida su SHA256.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512x512, batch 1, 1 paso, guidance 0.
- Inferencia sobre NPU Furiosa RNGD con planes precompilados (sin recompilacion por ejecucion).
- Ejecucion via CLI (`fxbx run ... --sample -o result.png`) y via HTTP (el README menciona "CLI·HTTP muestras").
- Soporte opcional de LoRA (hay una release etiquetada como "선택형 LoRA 지원 릴리스", es decir, release con soporte LoRA opcional).
- No soporta otras resoluciones ni perfiles multi-step dentro del alcance verificado de esta release.
- No dispone de capacidades de texto, codigo, razonamiento, tool calling ni agentes; es exclusivamente un modelo de imagen.

## Casos de uso

- Generacion rapida de miniaturas 512x512 en servicios de contenido: la latencia de ~0.52 s por peticion repetida permite servir previews en linea sin encolar trabajos largos, siempre que la resolucion objetivo sea 512x512.
- Prototipado de prompts y estilos en pipelines de diseno: al ser 1 step y guidance 0, el coste por iteracion es minimo, lo que facilita barrer variaciones de prompt con distintas semillas.
- Evaluacion de hardware NPU Furiosa RNGD: el paquete sirve como referencia de rendimiento reproducible (trazas oficiales con 28.828 tareas NPU y 0 fallbacks a CPU en la release fusionada) para comparar configuraciones.
- Investigacion sobre compilacion y fusion de grafos para difusion: los planes precompilados para CLIP, UNet y VAE permiten estudiar el impacto de la fusion (fusion 8 / Single) en latencia y fidelidad (PSNR frente a CPU).
- Generacion de imagenes en entornos con requisitos de privacidad y sin GPU: al ejecutarse en NPU con pesos descargados y verificados por SHA256, encaja en despliegues on-premise con control de artefactos.
- Pruebas de regresion de calidad en CI: el autor reporta comparaciones PSNR (32.48 / 31.01 / 28.29 dB) frente a imagenes de referencia en CPU, lo que permite montar checks automaticos de deriva numerica tras cambios de SDK o driver.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estandar (FID, CLIP score, etc.) en la informacion disponible. Los unicos datos cuantitativos reportados por el autor son de latencia y fidelidad numerica:

| Metrica | Valor | Contexto |
|---|---|---|
| Carga del paquete | ~17.81 s | Furiosa RNGD, 3.er run |
| Primera peticion de imagen | 0.531 s | Incluye primera ejecucion |
| Mediana de 5 peticiones (excluyendo la primera) | 0.524 s | Peticiones repetidas |
| Version publica anterior (repeticion) | ~3.01 s | Referencia del autor |
| Aceleracion | ~5.7x | Frente a la version publica anterior |
| PSNR vs. imagen de referencia en CPU | 32.48 / 31.01 / 28.29 dB | Tres prompts, mismo seed |
| Tareas NPU en traza oficial | 28.828 | 0 fallbacks a CPU del SDK |
| Tareas NPU (release anterior) | 10.542 | 983 reutilizaciones de ejecutable, 0 recompilaciones |

## Requisitos de hardware

- Acelerador objetivo: NPU Furiosa RNGD (la release no esta verificada en GPU ni en CPU como ruta de inferencia).
- Entorno de software verificado: Linux x86_64, Python 3.11 (tambien probado 3.10.12), Furiosa Torch/TCC 2026.4.0 (y 2026.4.1 en una combinacion), PyTorch 2.10.0+cpu, Transformers 5.20.2, Diffusers 0.41.0, fxbX 0.9.6 (revision `cc9e704` en las pruebas de compatibilidad).
- Espacio en disco: paquete de ~304.5 MB mas el espacio necesario para descargar y extraer los pesos originales de SDXL Turbo (tamano del repo listado: 21.6 GB).
- Memoria: no se indica el consumo de memoria del dispositivo; no disponible.
- Despliegue: CLI `fxbx run` y endpoint HTTP mencionado en la model card; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion en NPU propietaria).
- Latencia y throughput: ~0.524 s por imagen 512x512 en peticiones repetidas sobre RNGD, con ~17.81 s de carga inicial.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este paquete (`stabilityai-sdxl-turbo-rngd-fxbex`) | SDXL Turbo empaquetado para NPU | no disponible | 512x512, 1 step, guidance 0 | ~0.524 s/imagen en RNGD (reportado por el autor) | Stability AI Community License | Hugging Face, 0 descargas, 0 likes |
| `stabilityai/sdxl-turbo` (original) | SDXL Turbo en PyTorch/Diffusers | no disponible | 512x512 y otras resoluciones | ~3.01 s por peticion repetida segun el autor (entorno no especificado) | Stability AI Community License | Hugging Face, ampliamente usado |
| Otros paquetes `fxbx` del mismo autor (p. ej. release `2026.4.0-sdxl-turbo-fxbx1`) | SDXL Turbo empaquetado para NPU | no disponible | 512x512, BF16, 1 step, fusion 8 / Single | Traza de 10.542 tareas NPU; latencia no reportada en la informacion disponible | Stability AI Community License | Hugging Face |

No se dispone de datos para comparar con alternativas como SDXL Lightning, LCM o modelos de difusion de 1 paso de otros proveedores dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Alcance verificado muy restringido: solo 512x512, batch 1, 1 step y guidance 0; otras resoluciones o perfiles multi-step no estan validados en esta release.
- Dependencia fuerte de versiones: el paquete exige Furiosa Torch/TCC 2026.4.0 (o 2026.4.1 con validacion separada), PyTorch 2.10.0+cpu, Transformers 5.20.2, Diffusers 0.41.0 y fxbX 0.9.6; otras combinaciones requieren validacion propia.
- La validacion de calidad es una prueba de aceptacion pequena (tres prompts, PSNR 28.29-32.48 dB frente a CPU) y no constituye una evaluacion de calidad a gran escala ni garantiza coincidencia bit a bit.
- No se incluyen los pesos originales: la primera ejecucion requiere descarga de red y verificacion SHA256; sin ese paso el paquete no funciona.
- Licencia Stability AI Community License: el uso comercial esta sujeto a condiciones de registro y umbral de ingresos de la licencia original; el codigo adaptador incluido no lleva una licencia separada indicada, por lo que conviene revisar todas las licencias del paquete.
- El repositorio tiene 0 descargas y 0 likes, y la documentacion esta mayoritariamente en coreano: el soporte de la comunidad y la trazabilidad de cambios son limitados.
- Riesgo de alucinacion no aplica (no es un modelo de lenguaje), pero si existe riesgo de deriva numerica y de calidad visual al cambiar SDK, driver o firmware, como reconoce el propio autor.
- No hay informacion sobre sesgos del modelo subyacente en la model card; deben consultarse las advertencias de la ficha original de SDXL Turbo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/softandsweet/stabilityai-sdxl-turbo-rngd-fxbex
- Imagen de muestra de la release fusionada: https://huggingface.co/softandsweet/stabilityai-sdxl-turbo-rngd-fxbex/resolve/main/validation/sdxl-merged-fox.png
- Guia de uso de la nueva release: https://huggingface.co/softandsweet/stabilityai-sdxl-turbo-rngd-fxbex/resolve/a2d48ebd4e9faf4cfb08500c518b7ce9ecd88194/releases/2026.4.0-sdxl-turbo-merged-fxbx1/a15d4afe1eeb225502d1050f102e0c63039f4e87b875d780cc0b5656132dd084/USAGE.md
- Guia de uso de la release anterior: https://huggingface.co/softandsweet/stabilityai-sdxl-turbo-rngd-fxbex/releases/2026.4.0-sdxl-turbo-fxbx1/2764d996e37745e5c25991a679f3f1bbb2848547079baa4ccb9c06d5d50874f3/USAGE.md
- Modelo original SDXL Turbo: https://huggingface.co/stabilityai/sdxl-turbo
- Revision fijada del modelo original: https://huggingface.co/stabilityai/sdxl-turbo/blob/71153311d3dbb46851df1931d3ca6e939de83304/LICENSE.md
- Repositorio de la herramienta fxbX: https://github.com/smallstep-zzz/fxbX
