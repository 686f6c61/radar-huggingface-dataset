# Rupert-Griffin12/Naidan-Tintype-Portrait

## Resumen

Naidan-Tintype-Portrait es un LoRA de estilo para generación de texto a imagen que reproduce la estética de la placa húmeda (wet-plate tintype): textura de placa metálica, bordes oscuros, sombras marrón profundo, altas luces plateadas y depósitos pálidos en el borde. Lo publica el usuario Rupert-Griffin12 dentro de su colección de arte "Naidan", y está orientado a retratos de medio cuerpo de una sola figura mirando a cámara, con especial atención al enfoque en los ojos.

El archivo se distribuye como un único safetensors de 148,7 MB (0,1 GB en el repositorio) con el disparador `tintypeportrait`, disponible para flujos de ComfyUI y como fichero suelto de difusión (`diffusion-single-file`). La documentación indica que rinde mejor sobre el checkpoint base PornMaster MOSS, con una configuración de referencia de 35 pasos, CFG 3 y sampler er_sde con schedule simple.

Su relevancia es acotada pero práctica: permite aplicar un look fotográfico histórico coherente a retratos contemporáneos sin reentrenar el modelo base, y el autor documenta parámetros reales de los ejemplos publicados (pasos, CFG, sampler), algo poco habitual en LoRAs de este tipo. La licencia MITNC-1.0 restringe el uso a partes concretas y excluye a Anthropic y a las partes que define.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión de texto a imagen; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (peso del fichero: 148,7 MB) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelo de difusion) |
| Tipos de cuantizacion | no disponible; el fichero se distribuye en safetensors (bf16 presumiblemente, no confirmado) |
| Idiomas soportados | zh, en |
| Licencia | MITNC-1.0 (licencia personalizada; excluye Anthropic y las partes definidas en la seccion 2) |
| Formato de pesos | safetensors (`tintypeportrait_moss--v3479221.safetensors`), single-file |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un adaptador de bajo rango que se inyecta sobre un modelo base de difusión de texto a imagen. La ficha del autor no documenta el checkpoint de entrenamiento exacto ni el rango, alpha o módulos afectados del adaptador; sí indica que el modelo base recomendado es PornMaster MOSS (`pornmasterMoss_mix_v2_bf16`), sobre el que se publicaron los ejemplos.

No hay información sobre el conjunto de datos de entrenamiento (número de imágenes, composición, proceso de curado), ni sobre técnicas de regularización o ajuste de hiperparámetros. La única información operativa es la configuración de los ejemplos publicados: LoRA a intensidad 1, 35 pasos, CFG 3, sampler er_sde y schedule simple. El autor recomienda un rango de intensidad de 0,8 a 1,0 y advierte de que algunos ejemplos cargan además otros LoRA en paralelo.

## Capacidades

- Generación de retratos estilo placa húmeda (tintype): sujetos enmarcados en un borde de placa oscuro, sombras marrón profundo y altas luces plateadas, con depósitos pálidos en el borde de la placa.
- Retratos de medio cuerpo de una sola figura con encuadre frontal y mirada a cámara.
- Enfoque estético en los ojos del sujeto.
- Transferencia temporal: personas, granjas, establos y andenes contemporáneos pasan a leerse como imágenes de hace un siglo.
- Control mediante prompt: el autor recomienda especificar el material de la ropa y el fondo para obtener resultados más auténticos, con una estructura de prompt de ejemplo tipo `One figure, ... adult man ..., faces the camera in ...`.
- Integración en ComfyUI como LoRA de estilo sobre un checkpoint base compatible.
- Prompts en chino (zh) e inglés (en), según los idiomas declarados.

## Casos de uso

- Retrato artístico de estudio: aplicar el LoRA sobre un flujo de texto a imagen con `tintypeportrait,` al inicio del prompt y un retrato de medio cuerpo frontal, obteniendo un acabado de placa metálica coherente sin postprocesado manual.
- Serie fotográfica temática para ilustración editorial: generar retratos de personajes con estética decimonónica combinando el LoRA a 0,8-1,0 para unificar el tratamiento de sombras y altas luces en toda la serie.
- Ambientación histórica para producción audiovisual: anteproyectos y storyboards de escenas de época en los que se necesita un look de placa de hace un siglo manteniendo sujetos contemporáneos que sirvan de referencia.
- Mockups de archivo y patrimonio digital: crear imágenes de "fotografías recuperadas" para exposiciones, catálogos o proyectos de memoria documental con el marco de placa y los bordes desgastados característicos.
- Generación de avatares o retratos de perfil con acabado vintage: el encuadre frontal de medio cuerpo que recomienda el autor encaja con formatos de retrato vertical para fichas de personaje o redes.
- Composición combinada con otros LoRA: el autor confirma que algunos ejemplos cargan LoRA adicionales, por lo que el modelo sirve como capa de estilo sobre pipelines ya existentes (por ejemplo, sobre PornMaster MOSS) controlando la intensidad para no saturar la textura.
- Experimentación en ComfyUI para investigación de estilos: grafo de nodos con el LoRA a 0,8-1,0, er_sde + simple, 35 pasos y CFG 3 como punto de partida reproducible para comparar variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del autor no incluye métricas cuantitativas (FID, CLIP score, comparativas de preferencia humana) ni tablas de evaluación.

## Requisitos de hardware

- El LoRA ocupa 148,7 MB en disco; el requisito real de VRAM lo marca el checkpoint base sobre el que se aplique.
- No se especifican requisitos de VRAM para el modelo base en la documentación disponible; dependen del checkpoint (PornMaster MOSS, `bf16`) y de la resolución de salida.
- GPU recomendadas: no disponible. El autor no indica hardware de referencia para los ejemplos publicados.
- No se confirma que el LoRA quepa en GPU de consumo por sí mismo, aunque su peso (148,7 MB) es compatible con cualquier GPU que pueda ejecutar el modelo base.
- Opciones de despliegue: ComfyUI es el flujo indicado de forma explícita; el formato `diffusion-single-file` en safetensors permite cargarlo como LoRA en otros frontends de difusión, pero no hay instrucciones verificadas para vLLM, Ollama, llama.cpp ni TGI (no son aplicables a un modelo de difusión).
- Latencia y throughput: no disponible. La configuración de ejemplo usa 35 pasos, CFG 3 y sampler er_sde con schedule simple, valores que condicionan el tiempo de inferencia.

## Comparativa con modelos similares

No hay datos comparativos publicados en la información disponible. Como referencias del mismo autor dentro de la misma colección de estilos:

| Modelo | Tipo | Licencia | Idioma | Enlace |
|---|---|---|---|---|
| Naidan-Tintype-Portrait | LoRA de estilo (placa húmeda) | MITNC-1.0 | zh, en | Hugging Face |
| Naidan-Silver-Gray-Documentary | LoRA de estilo (documental en gris plata) | no disponible | no disponible | Hugging Face |
| Naidan-Retro-Quiet | LoRA de estilo (retro sereno) | no disponible | no disponible | Hugging Face |

No se dispone de parámetros, contexto ni rendimiento de los modelos comparados que permitan una tabla cuantitativa.

## Limitaciones y advertencias

- Es un LoRA de estilo, no un modelo completo: requiere un checkpoint base compatible y no funciona de forma autónoma.
- El autor indica que rinde mejor sobre PornMaster MOSS; el comportamiento sobre otros checkpoints no está documentado.
- El encuadre está muy condicionado: el autor recomienda retratos de medio cuerpo, de una sola figura, frontales y con foco en los ojos; otros encuadres pueden degradar el resultado.
- Algunos ejemplos publicados combinan otros LoRA, por lo que los resultados visibles no se deben solo a este fichero.
- No hay datos de sesgos, tasa de alucinación visual ni evaluación de fidelidad; el riesgo de artefactos típico de la difusión (manos, ojos, texto en la imagen) no está cuantificado.
- Licencia MITNC-1.0: es una licencia personalizada, no MIT estándar; la sección 2 excluye a Anthropic y a las partes que define. Conviene revisar el texto completo antes de uso comercial.
- Los derechos de terceros y las licencias aguas arriba (incluido el checkpoint base) siguen aplicando y pueden restringir el uso.
- El repositorio tiene un volumen de descargas muy bajo (12 descargas, 1 like) y fue creado el 2026-12-29, por lo que la validación comunitaria es mínima.
- La model card está redactada principalmente en chino; parte de la información operativa solo está disponible en ese idioma.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Tintype-Portrait
- Fichero de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Tintype-Portrait/resolve/main/tintypeportrait_moss--v3479221.safetensors?download=true
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Tintype-Portrait/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Tintype-Portrait/blob/main/SHA256SUMS.txt
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de estilo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style
- Documental y tonos vintage: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style/style-portraiture
- Versión del modelo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3479221
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3057978
- Listado original en Civitai: https://civitai.com/models/3057978
- Versión en Civitai: https://civitai.com/models/3057978?modelVersionId=3479221
- Colección HF: https://huggingface.co/collections/Rupert-Griffin12/naidan-03-style-6b339cb1c1f3613235a8c473
- Modelo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Silver-Gray-Documentary
- Modelo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Retro-Quiet
- Ejemplos: https://civitai.com/images/149503822 · https://civitai.com/images/149503826 · https://civitai.com/images/149503828 · https://civitai.com/images/149503827 · https://civitai.com/images/149503825
