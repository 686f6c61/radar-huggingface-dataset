# Rupert-Griffin12/Naidan-Hidden-View

## Resumen
Naidan-Hidden-View es un LoRA de concepto para generacion de imagenes texto-a-imagen que ensena una perspectiva concreta: la camara esta oculta dentro de un mueble, mampara, cortina, estanteria o taquilla y mira hacia el interior de una habitacion. Desarrollado por el usuario Rupert-Griffin12, el repositorio distribuye dos variantes en formato single file safetensors, una para el checkpoint base Krea 2 (228,6 MB) y otra para MOSS Image (148,7 MB), ambas con el disparador `hiddenviewconcept`.

El modelo resuelve un problema de composicion muy especifico: fijar la altura de camara, la presencia de un primer plano que obstruye y la posicion relativa del sujeto dentro del espacio abierto, sin dibujar una camara visible en la escena. Es relevante para creadores que trabajan con ComfyUI y pipelines de difusion que necesitan reproducir ese encuadre de forma consistente y en ambos idiomas de la model card (chines y ingles).

El repositorio esta etiquetado como contenido para adultos (`not-for-all-audiences`, `naidan-mature`), con sujetos ficticios masculinos mayores de 18 anos segun las notas del autor, y se publica bajo la licencia `mitnc-1.0` (etiquetada como `other`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusion sobre checkpoints base Krea 2 y MOSS Image (single file safetensors) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors, y la model card menciona un checkpoint de prueba en fp8 (`darkbeast3_krea2_fp8`) |
| Idiomas soportados | zh, en |
| Licencia | mitnc-1.0 (campo `other` en el repositorio) |
| Formato de pesos | safetensors (single file, 228,6 MB para Krea 2 y 148,7 MB para MOSS Image) |

## Arquitectura y entrenamiento
Se trata de un LoRA de concepto, no de un modelo base. El autor indica explicitamente que no aprende un personaje sino una vista oculta: la lente se situa dentro de un mueble o particion y apunta hacia fuera, con un objeto cercano ocupando el primer plano y presencia de distorsion gran angular suave y grano de compresion como parte del estilo. No se publica informacion sobre la arquitectura interna del checkpoint base, el numero de pasos de entrenamiento, el volumen de datos ni si hubo tecnicas de alineacion como RLHF o DPO.

El uso previsto incluye un disparador principal obligatorio (`hiddenviewconcept`), una etiqueta corta de tipo de lente (concealed camera view, hidden camera view, surveillance camera view o pinhole camera view) y una frase descriptiva en lenguaje natural. En las notas de publicacion se desaconseja introducir terminos como "camera", "CCTV" o "pinhole" dentro de la frase descriptiva, porque el modelo tiende a dibujar una camara o una luz de estudio. Las fuerzas recomendadas de LoRA parten de 0,70-0,90, bajando a 0,55-0,70 si aparecen ruido o distorsiones.

## Capacidades
- Generacion de imagenes texto-a-imagen con encuadre de vista oculta desde el interior de un mueble o particion hacia una estancia abierta.
- Control de camara: altura, obstruccion en primer plano y posicion relativa del sujeto.
- Uso con dos bases distintas: Krea 2 y MOSS Image, con archivos y pesos separados.
- Integracion en ComfyUI mediante el formato de LoRA de archivo unico.
- Indicaciones de prompt en chino e ingles segun los idiomas declarados.
- Compatibilidad con apilado de otros LoRA, segun se documenta en los parametros de ejemplo.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling ni agentes; es un modelo exclusivamente de imagen.

## Casos de uso
- Composicion de escenas con punto de vista oculto: el LoRA fija la camara dentro de un mueble o taquilla y anade un primer plano que obstruye parcialmente, util para ilustracion narrativa que requiere un punto de vista concreto.
- Produccion con ComfyUI: los pesos en safetensors de archivo unico se cargan como nodo LoRA sobre el checkpoint base, encajando en flujos ya establecidos con sampler Euler y schedule simple.
- Variantes estilisticas sobre la misma base: al subir o bajar la intensidad del LoRA entre 0,55 y 0,90 se puede pasar de un encuadre muy marcado a uno mas discreto sin cambiar de modelo.
- Prototipado con dos checkpoints: se puede comparar Krea 2 y MOSS Image sobre el mismo encuadre para elegir la base que mejor responda a un estilo visual, reutilizando el mismo disparador.
- Documentacion de parametros por version: los valores de ejemplo publicados (Krea 2: 22 pasos, CFG 1,35, intensidad 0,72; MOSS Image: 30 pasos, CFG 3, intensidad 0,6) sirven como punto de partida reproducible.
- Generacion de material para adultos con trazabilidad: el repositorio incluye sumas SHA-256 y enlaces a las galerias de origen en Civitai, lo que permite verificar la procedencia de los archivos y de las muestras.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Los archivos LoRA son pequenos (228,6 MB y 148,7 MB), por lo que la memoria adicional para cargarlos es marginal frente al checkpoint base.
- La VRAM total depende del checkpoint base (Krea 2 o MOSS Image), del que no se especifican parametros ni requisitos en la informacion disponible.
- La model card solo referencia dos configuraciones de prueba: `darkbeast3_krea2_fp8`, que sugiere un checkpoint en fp8, y `pornmasterMoss_v1`. No se indican GPU concretas.
- Despliegue documentado en ComfyUI; no se detallan opciones como vLLM, TGI, llama.cpp o Ollama, que no aplican a un LoRA de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Hidden-View | LoRA de concepto para difusion (Krea 2 y MOSS Image) | 228,6 MB y 148,7 MB | no aplica | mitnc-1.0 | Hugging Face y Civitai |
| LoRA de personaje tipico | LoRA de difusion | no disponible | no aplica | variable | no disponible |
| LoRA de estilo o textura | LoRA de difusion | no disponible | no aplica | variable | no disponible |

No hay datos de rendimiento ni de comparativas directas publicados en la informacion disponible; la comparativa se limita a categoria y licencia.

## Limitaciones y advertencias
- Contenido para adultos: el modelo esta marcado como `not-for-all-audiences` y `naidan-mature`, con sujetos ficticios declarados mayores de 18 anos. El autor prohibe generar menores.
- Riesgo de alucinacion de camara: si se incluyen terminos como "camera", "CCTV", "pinhole" o "hidden camera" en la frase descriptiva, el modelo tiende a dibujar una camara o una luz de estudio en lugar de mantener el punto de vista oculto.
- Riesgo de composicion erronea: colocar al sujeto dentro del mueble, incluir una DSLR en el suelo o anadir partes del cuerpo del espectador rompe el concepto.
- Dependencia del checkpoint base: el rendimiento final y la fidelidad del encuadre dependen de Krea 2 o MOSS Image, no del LoRA por si solo.
- Idiomas limitados a chino e ingles en la informacion declarada; el comportamiento con prompts en castellano no esta documentado.
- Licencia `mitnc-1.0` (campo `other`): conviene revisar el archivo LICENSE antes de cualquier uso comercial, ya que no es una licencia estandar conocida.
- Distribucion de baja traccion: 24 descargas y 1 like en el momento de la consulta, por lo que el soporte y la validacion comunitaria son escasos.
- No hay benchmarks ni evaluaciones objetivas del encuadre que respalden la fidelidad del concepto.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Hidden-View
- LoRA para Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Hidden-View/resolve/main/Peek_V1--v3233986.safetensors
- LoRA para MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Hidden-View/resolve/main/hiddenviewconcept--v3417063.safetensors
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Hidden-View/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Hidden-View/blob/main/SHA256SUMS.txt
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2862797
- Galeria para adultos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature
- Galeria con clasificacion de Civitai: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature/mature-rated
- Version Krea 2 en Civitai: https://civitai.com/models/2862797?modelVersionId=3233986
- Version MOSS Image en Civitai: https://civitai.com/models/2862797?modelVersionId=3417063
- Muestras: https://civitai.com/images/146214821, https://civitai.com/images/146214825, https://civitai.com/images/146214819, https://civitai.com/images/146214822, https://civitai.com/images/146214823
