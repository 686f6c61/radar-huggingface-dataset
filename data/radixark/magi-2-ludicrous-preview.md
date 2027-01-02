# RadixArk/MAGI-2-Ludicrous-Preview

## Resumen

MAGI-2-Ludicrous-Preview es un adaptador LoRA de 1,14 GiB en BF16 desarrollado por RadixArk sobre el modelo base MAGI-2 de Sand AI, un modelo MoE de 482.000 millones de parámetros para generación conjunta de audio y vídeo. El adaptador destila el esquema de denoising por defecto de 16 pasos de MAGI-2 hasta 6 pasos ODE, manteniendo intactos los pesos base y los códecs auxiliares (text_encoder, vae, ear_vae y turbo_vae).

Su relevancia radica en que ofrece una reducción sustancial del coste de inferencia (de 16 a 6 pasos de denoising) sin degradar las métricas de calidad evaluadas, y con una huella de descarga mínima: al ser un adaptador sobre capas no expertas, los usuarios con un checkpoint de MAGI-2 ya descargado solo necesitan 1,14 GiB adicionales en lugar de volver a descargar el modelo base de aproximadamente 900 GB. Es un checkpoint preliminar entrenado con solo 20 actualizaciones del estudiante (unas 6 horas en 32 H200).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base MAGI-2 (mixture-of-experts, difusión) |
| Parametros totales | no disponible para el adaptador; 482.000 millones en el modelo base MAGI-2 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (adaptador); no disponible para otros formatos |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (solo uso no comercial) |
| Formato de pesos | no disponible explícitamente; adaptador LoRA en BF16 de 1,14 GiB |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA pluggable sobre MAGI-2, el modelo base de 482.000 millones de parámetros con arquitectura de mezcla de expertos (MoE) de Sand AI para generación de audio y vídeo. El adaptador actúa únicamente sobre capas no expertas, lo que explica su tamaño reducido (1,14 GiB) y permite fusionarlo o desfusionarlo en tiempo de ejecución en SGLang Diffusion.

El entrenamiento se realizó mediante destilación sobre miles-diffusion, con solo 20 actualizaciones del estudiante (aproximadamente 6 horas en 32 GPU H200). El adaptador comprime el esquema de denoising por defecto de 16 pasos a 6 pasos ODE, y para este checkpoint preliminar se recomiendan los desplazamientos de flujo oficiales de MAGI-2 (visual = 7,0, audio = 3,0). La inferencia no está estrictamente limitada a 6 pasos, ya que num_inference_steps es ajustable por petición, aunque la generalización a otros números de pasos no se ha probado exhaustivamente.

## Capacidades

- Generacion de video a partir de texto y de audio-video sincronizado (pipeline text-to-video).
- Generacion conjunta de audio y video con alineación audiovisual.
- Generacion con referencia (reference-to-audio-video): el adaptador se evaluó sobre clips de referencia no vistos.
- Reduccion del coste de inferencia: comprime de 16 a 6 pasos de denoising ODE.
- Fusion y desfusion en tiempo de ejecucion del adaptador LoRA en SGLang Diffusion.
- Ajuste del numero de pasos de inferencia por peticion (num_inference_steps).
- Compatibilidad con los codecs auxiliares de MAGI-2 (text_encoder, vae, ear_vae, turbo_vae).
- No se documentan capacidades de tool calling ni de razonamiento multi-paso propiamente dichas; la model card no las menciona.

## Casos de uso

- Generacion de clips de audio-video a 540p y 720p de aproximadamente 5 segundos: el adaptador está pensado para el régimen nativo de MAGI-2 y permite obtener resultados con solo 6 pasos de denoising, reduciendo el tiempo de generación frente al profesor de 16 pasos.
- Evaluacion e investigacion de tecnicas de destilacion de difusion: el adaptador sirve como caso de estudio de destilación LoRA sobre modelos MoE de gran tamaño con miles-diffusion.
- Iteracion rapida de prompts en entornos de investigacion: al reducir los pasos de inferencia, baja el coste por prueba y facilita explorar variaciones de prompt y piezas de audio-video.
- Integracion en pipelines de SGLang Diffusion: el adaptador se carga con --lora-path junto a un checkpoint base ya cacheado, de modo que se puede añadir a un despliegue existente sin redescargar ~900 GB.
- Generacion de piezas audiovisuales de referencia con identidad facial y voz: las métricas de Face-ID, Speaker ECAPA y WER muestran un comportamiento comparable o ligeramente mejor que el profesor, lo que lo hace útil para prototipos con personajes recurrentes.
- Experimentacion con resolution y duracion (no nativo): aunque está pensado para 540p y 720p de ~5 s, se puede probar en 1080p o duraciones de 10 s o más, aunque el rendimiento en esos rangos no está garantizado.

## Benchmarks y rendimiento

Evaluación sobre 200 clips audio-video de referencia no vistos (540p, 896 × 512, ~5 s a 12,5 FPS, flow shift 7,0 / 3,0) a 6 pasos ODE, comparando con el profesor de 16 pasos:

| Metrica | Delta vs. profesor 16 pasos | Variacion |
|---|---|---|
| UVQ 1.5 (calidad perceptual de video) | +0,017 | +0,45% |
| DOVER Aesthetic | +0,0017 | +3,8% |
| Aesthetic v2.5 | +0,022 | +0,48% |
| DOVER (global) | +0,0037 | +0,64% |
| Face-ID | +0,014 | +2,2% |
| AudioBox | +0,082 | +1,3% |
| Speaker ECAPA | +0,014 | +2,6% |
| WER mediano de dialogo | -0,075 | -50,0% |
| Ref-DINO | -0,0001 | -0,02% |
| ImageBind-AV | -0,0008 | -0,3% |
| CLAP-TA | -0,16 | -0,8% |
| DeSync | -0,002 s | -0,4% |

La model card indica que no hay regresión estadísticamente significativa en las métricas de calidad, identidad o alineación audiovisual, y que en varias métricas perceptuales y de audio el adaptador es comparable o ligeramente mejor que el profesor.

## Requisitos de hardware

- El adaptador en si ocupa 1,14 GiB en BF16; el requisito real lo marca el modelo base MAGI-2 (~900 GB de checkpoint), no el adaptador.
- Entrenamiento del adaptador: 32 GPU H200 durante ~6 horas para 20 actualizaciones del estudiante.
- GPU recomendadas para inferencia: la model card menciona perfiles de servidor para B300, H200 y MI355X, y configuraciones INT4/NVFP4 y de offload documentadas en el SGLang MAGI-2 Cookbook.
- Ejemplo de despliegue en la model card: 8 GPU con --num-gpus 8 y --ulysses-degree 8.
- No se documenta explicitamente que quepa en GPU de consumo; por el tamano del modelo base, no es viable en una GPU consumer.
- Opciones de despliegue: SGLang Diffusion (sglang generate / sglang serve, endpoint /v1/videos).
- Latencia y throughput: no disponibles de forma numerica; la reduccion de 16 a 6 pasos de denoising implica una aceleracion del proceso de muestreo, pero no se publican cifras absolutas.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El unico punto de comparacion documentado es el propio profesor: MAGI-2 con 16 pasos de denoising frente a MAGI-2 con este adaptador a 6 pasos, con los deltas de la tabla de benchmarks anterior.

## Limitaciones y advertencias

- Checkpoint preliminar entrenado con solo 20 actualizaciones del estudiante; el propio autor recomienda su uso para investigacion y evaluacion, no como producto final.
- Pensado para el regimen nativo de 540p y 720p (~5 s); el rendimiento empeora o no está validado en 1080p y en duraciones de 10 s o más.
- La generalizacion a numeros de pasos distintos de 6 no se ha probado exhaustivamente.
- En sglang serve, con Cache-DiT, los presets magi2_s4/s5/s6 apuntan a 16 pasos; para este adaptador debe usarse enable_cache_dit=false.
- Licencia MAGI Model Community License Agreement v1.0: uso no comercial unicamente. El uso comercial (incluida la evaluacion interna o I+D de una organizacion con animo de lucro, el uso comercial de salidas o la inferencia alojada para terceros, incluso gratuita) requiere licencia escrita de Sand AI.
- El desarrollo de modelos derivados o que usen las salidas para entrenar o mejorar otros modelos requiere autorizacion previa por escrito, salvo excepciones no comerciales sobre derivados de MAGI-2.
- La redistribucion esta sujeta a la seccion IV de la licencia (conservar licencia, copyright y aviso).
- Es un derivado no oficial de MAGI-2; la atribucion no implica respaldo de Sand AI.
- No se detallan sesgos conocidos ni riesgos de alucinacion en la informacion disponible; al ser un modelo de generacion audiovisual, no hay datos sobre deriva semantica en prompts ambiguos.
- Idiomas soportados no disponibles; el WER de dialogo de la evaluacion sugiere generacion de habla, pero no se concretan idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/RadixArk/MAGI-2-Ludicrous-Preview
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- SGLang MAGI-2 Cookbook: https://docs.sglang.io/cookbook/diffusion/SandAI/MAGI-2
- Cookbook PR: https://github.com/sgl-project/sglang/pull/63981
- Contacto de licencias: opensource@sand.ai
- Licencia y NOTICE: archivos LICENSE y NOTICE en el repositorio de Hugging Face
