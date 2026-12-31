# Rupert-Griffin12/Naidan-Male-Stuck-in-Wall

## Resumen

Naidan-Male-Stuck-in-Wall (titulado en la model card «Malestuckinwall | Male Stuck in Wall / Kabe-shiri (Krea2)») es un LoRA de difusion para generacion de imagen texto-a-imagen publicado por el usuario Rupert-Griffin12 el 29 de diciembre de 2026. Su objetivo es un encuadre compositivo muy concreto: un hombre adulto atrapado por la cintura en un agujero circular de un muro solido, de modo que el cuerpo queda dividido por la pared en dos mitades visibles a distinto lado. Resuelve un problema de «truco» frecuente en modelos de difusion: distinguir entre el cuerpo situado detras de la pared y el cuerpo que atraviesa el hueco, evitando falsos positivos como figuras posando delante de un agujero decorativo.

El fichero se distribuye como safetensors unico de 228,6 MB (0,2 GB de repo) compatible con ComfyUI, con peso recomendado en torno a 0,85-1,0 para el modelo y 0,80-0,90 para el CLIP. La model card indica que el LoRA se entreno sobre Dark Beast 3 con Qwen3-VL y etiqueta de tipo krea2, con un conjunto de aproximadamente 99 imagenes anotadas con etiquetas cortas.

Es relevante ahora por dos motivos: su integracion nativa en el ecosistema Krea 2/ComfyUI y su caracter legalmente restringido (licencia mitnc-1.0 con etiqueta `not-for-all-audiences`), lo que lo convierte en un caso de estudio de artefactos LoRA de nicho con licencias especificas y dependencia de checkpoints concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre checkpoint de difusion etiquetado como krea2 (base Dark Beast 3 con Qwen3-VL) |
| Parametros totales | no disponible (peso del fichero: 228,6 MB en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (es un modelo de difusion de imagen; no hay contexto de texto) |
| Tipos de cuantizacion | no disponible; el fichero se publica como safetensors de precision no especificada |
| Idiomas soportados | zh, en |
| Licencia | mitnc-1.0 (license: other), con marca `not-for-all-audiences` |
| Formato de pesos | safetensors de un solo fichero (diffusion-single-file), compatible con ComfyUI |

## Arquitectura y entrenamiento

No se proporcionan detalles tecnicos de la arquitectura interna del adaptador; se trata de un LoRA de difusion de imagen, no de un transformer autoregresivo. La model card indica como base el checkpoint «Dark Beast 3 + Qwen3-VL» con `type=krea2`, es decir, un modelo de difusion de imagen condicionado por texto. El fichero se distribuye como safetensors unico bajo la libreria `diffusion-single-file` y esta pensado para cargarse en ComfyUI.

El conjunto de entrenamiento consta de aproximadamente 99 imagenes con etiquetas cortas, con el disparador principal `malestuckinwall` y modificadores opcionales (`hypnosis`, `bdsm`, `pinned photo`, `1boy`/`2boys`). La card documenta una nomenclatura especifica de etiquetas para cada lado de la pared: `back view` con `upper body stuck` para la cara del individuo, y `front view` con `lower body protruding` para la parte baja, ademas de `both views` junto con `cross section view` para la seccion transversal. No se indica si hubo RLHF, DPO ni ajuste por refuerzo; al tratarse de un LoRA, no aplica.

La innovacion tecnica practica es la desambiguacion semantica de la composicion: la card exige fijar en el prompt la orientacion de la pared, la oclusion y el angulo de camara, y recomienda no volcar la linea completa de etiquetas de entrenamiento en el CLIP, usando una cabeza corta seguida de frases bajo `Caption:`. La configuracion de ejemplo registrada para el version publicada (Krea 2, version 3264236) usa checkpoint `darkbeast3_krea2_fp8`, fuerza de LoRA 0,95, 22 pasos, CFG 1,25 y muestreador Euler con planificador `simple`, con otros LoRA superpuestos en algunos ejemplos.

## Capacidades

- Generacion de imagen texto-a-imagen condicionada por prompt, orientada a un encuadre compositivo concreto: cuerpo dividido por una pared solida con agujero a la altura de la cintura.
- Control de encuadre mediante etiquetas de punto de vista (`back view`, `front view`, `both views`, `cross section view`) y de modificadores (`upper body stuck`, `lower body protruding`, `circular wall hole`, `wooden wall hole`).
- Soporte de variantes de un solo sujeto (`1boy`) y de dos sujetos (`2boys`), incluyendo interacciones entre ellos segun la card.
- Modificadores opcionales de contenido (`hypnosis`, `bdsm`, `pinned photo`) documentados como interruptores.
- No dispone de generacion de texto, razonamiento, codigo ni matematicas; es un adaptador de imagen.
- No dispone de tool calling, function calling, uso de agentes ni razonamiento multiturno.
- Capacidad multilingue limitada a etiquetas y prompting en chino e ingles (idiomas declarados: zh, en).
- Capacidad especial: guia compositiva de oclusion y coherencia entre las dos caras de la pared, con advertencias explicitas sobre errores frecuentes (persona de cuerpo entero delante de un agujero decorativo, agujero a la altura de la cabeza, fusionado con el muro, recorte de pared fina).

## Casos de uso

- Composicion editorial de ilustracion de genero restringido: el LoRA fija la oclusion y la separacion de mitades del cuerpo con etiquetas de vista, algo que el checkpoint base resuelve de forma poco fiable; se usa en un flujo de ComfyUI con peso 0,95, 22 pasos y CFG 1,25.
- Pruebas de composicion y angulacion de camara: sirve como banco de pruebas para validar como un modelo de difusion interpreta instrucciones de oclusion, con prompts que contrastan `back view` frente a `front view` y `both views`.
- Estudios de prompt engineering con etiquetas vagabundas: la card documenta que traducir «正面» al ingles como `front view` produce la vista equivocada, lo que lo convierte en material de analisis sobre la sensibilidad del conditioning a tokens concretos.
- Demostracion de licenciamiento restringido: util para revisar procesos de cumplimiento de licencias `mitnc-1.0` y filtros `not-for-all-audiences` en plataformas de despliegue de adaptadores.
- Evaluacion de sobreajuste en LoRA de conjuntos pequenos: con 99 imagenes de entrenamiento, se puede medir la perdida de generalizacion y la deriva hacia el vocabulario del dataset.
- Pruebas de interoperabilidad de ComfyUI: el formato `diffusion-single-file` en safetensors permite comprobar la carga de adaptadores y la compatibilidad con la familia de checkpoints `krea2` (`darkbeast3_krea2_fp8`).
- Investigacion sobre sesgos y contenido: analisis del comportamiento de modelos generativos ante prompts restringidos y del efecto de las etiquetas de seguridad y negativas sugeridas en la card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible por separado para el LoRA; el coste de memoria viene del checkpoint base (`darkbeast3_krea2_fp8` segun la card), no del adaptador de 228,6 MB.
- GPU recomendadas: no disponible. La card cita como checkpoint de pruebas `darkbeast3_krea2_fp8`, pero no especifica GPU ni VRAM.
- ¿Cabe en GPU de consumo? No disponible. No se indica si el checkpoint base se ejecuta en RTX 4090 u otras tarjetas de consumo; el adaptador en si (228,6 MB) no es la parte limitante.
- Opciones de despliegue: ComfyUI (etiqueta explicita), con muestreador Euler y planificador `simple`; el formato de fichero es `diffusion-single-file`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un LoRA de difusion.
- Latencia y throughput: no disponible. La unica referencia operativa es la configuracion de 22 pasos y CFG 1,25, sin cifras de tiempo.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia de categoria se puede mencionar el checkpoint base con el que se entreno: Dark Beast 3 + Qwen3-VL (`type=krea2`).

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Male-Stuck-in-Wall | LoRA de difusion | no disponible (228,6 MB de fichero) | no aplica | sin benchmarks publicados | mitnc-1.0 (`other`, `not-for-all-audiences`) | Hugging Face, ComfyUI, Civitai |
| Dark Beast 3 + Qwen3-VL (`krea2`) | Checkpoint de difusion (base) | no disponible | no aplica | no disponible | no disponible | checkpoint de pruebas citado en la card |
| Otras alternativas de LoRA de composicion | LoRA de difusion | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contenido para adultos con caracter privado: la card indica explicitamente «18+ solo adultos» y marca `not-for-all-audiences`; los prompt de ejemplo incluyen contenido sexual explicito y BDSM.
- Licencia restrictiva: `mitnc-1.0` (license: other, con marca no comercial en el identificador) con enlace a `LICENSE` en el repo; el uso comercial no esta garantizado y debe revisarse el termino exacto.
- Dependencia del checkpoint base: el LoRA esta entrenado para la familia `krea2` (`darkbeast3_krea2_fp8`); no se garantiza que funcione en otros checkpoints.
- Sensibilidad a tokens: la card avisa de que `front view` no produce la cara del sujeto sino la vista inferior del cuerpo, y de que no se debe copiar la linea completa de etiquetas de entrenamiento en el CLIP.
- Riesgo de composiciones incorrectas documentado por el autor: persona de cuerpo entero delante de la pared, agujero a la altura de la cabeza, fusion de roca o armadura con el muro, y `pinned photo` convertido en rostro tridimensional o poster.
- Riesgo de compromiso de seguridad: al entrenarse con etiquetas de contenido adulto y adultos ficticios, la generacion puede producir resultados no deseados si no se aplican las etiquetas negativas sugeridas (`standing in front of the wall, decorative hole, glory hole, fused into wall, female, child`).
- Tamano de dataset reducido (aproximadamente 99 imagenes): alta probabilidad de sobreajuste y de vocabulario cerrado en las etiquetas.
- Idiomas: solo se declaran zh y en; no hay soporte declarado de castellano.
- Alucinacion y consistencia en prompts largos: al ser un modelo de difusion, la fidelidad de la composicion depende por completo del prompting, y la card impone escribir la orientacion, la oclusion y el angulo en frases `Caption:`.
- Reputacion y trazabilidad: repositorio con 13 descargas y 1 like, creado el 29 de diciembre de 2026 y actualizado el 31 de diciembre de 2026; no hay papers ni evaluacion externa.
- Uso en produccion: sin benchmarks, sin latencia medida y con licencia revisable, no es apto para despliegues productivos sin validacion previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Male-Stuck-in-Wall
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Male-Stuck-in-Wall/blob/main/LICENSE
- Fichero de pesos (Stuck_in_wall_V1--v3264236.safetensors): https://huggingface.co/Rupert-Griffin12/Naidan-Male-Stuck-in-Wall/resolve/main/Stuck_in_wall_V1--v3264236.safetensors?download=true
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Male-Stuck-in-Wall/blob/main/SHA256SUMS.txt
- Portafolio del autor, serie adulta: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature
- Portafolio del autor, encuadre y composicion: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature/mature-adultframe
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2887531
- Version en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3264236
- Modelo en Civitai: https://civitai.com/models/2887531?modelVersionId=3264236
