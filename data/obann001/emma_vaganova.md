# obann001/Emma_Vaganova

## Resumen

Emma Vaganova es un LoRA de tipo text-to-image entrenado sobre FLUX.1-dev, el modelo de difusion de Black Forest Labs. Lo publica el usuario obann001 en Hugging Face y su funcion es incorporar un personaje concreto, Emma Vaganova, al repertorio del modelo base mediante una palabra de activacion especifica. No es un modelo autonomo: requiere FLUX.1-dev como base y se carga como adaptador de bajo rango.

El adaptador se ha entrenado con el token `3mm@`, que debe incluirse en el prompt para activar el personaje. La version publicada en la raiz del repositorio es un LoRA de rango 32 en bf16, con un tamano de repositorio de 1,6 GB. Existe un export anterior de rango 72 conservado en la carpeta `archives/`, que el autor advierte explicitamente de no confundir con el actual.

Su relevancia es limitada y muy especifica: se trata de un adaptador de personaje para ilustracion y fotografia generada, con 25 descargas y sin likes en el momento de la consulta. Resulta util para quien necesite reproducir de forma consistente un rostro y estilo determinados dentro de FLUX.1-dev, pero no aporta capacidades nuevas de razonamiento, codigo ni comprension del lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre FLUX.1-dev, modelo de difusion text-to-image |
| Parametros totales | no disponible (el LoRA de rango 32 se distribuye como safetensors de 1,6 GB de repositorio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; la longitud de prompt no se especifica) |
| Tipos de cuantizacion | bf16 en el adaptador; el modelo base admite fp8 (mencionado `flux1-dev-fp8.safetensors`) |
| Idiomas soportados | en, fr (segun los tags de la model card) |
| Licencia | openrail |
| Formato de pesos | safetensors (`flux_file_emma_32network128_rank32_bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con dimension de red 128, entrenado sobre FLUX.1-dev y exportado en bf16. Segun el historial del repositorio, el checkpoint de la raiz corresponde a una reanudacion en el step 1500 mas 50 steps adicionales, con un objetivo global de 1550 steps, en una ejecucion del 2026-09-16. El entrenamiento se realizo con resolucion multiple (buckets), y el autor recomienda inferir a 896x1024 o resoluciones cercanas para mantenerse alineado con las condiciones de entrenamiento.

No se detalla en la informacion disponible el volumen de imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de regularizacion o captions automaticos. Tampoco se especifica si hubo etapas de refinamiento posteriores. El autor indica que los directorios de estado de entrenamiento (`*-state/`) no se publican, por lo que la reanudacion del entrenamiento solo es posible en local. Existe un export previo de rango 72 en `archives/`, sin equivalencia garantizada con el LoRA actual.

## Capacidades

- Generacion de imagenes fotorrealistas y estilo fotografia cruda a partir de prompts de texto, usando FLUX.1-dev como motor.
- Activacion de un personaje concreto (Emma Vaganova) mediante el token `3mm@`, habitualmente colocado al final del prompt como `Style of 3mm@`.
- Control de encuadre y composicion por prompt: la model card incluye ejemplos de primer plano, plano cenital, retrato en blanco y negro y escena de estudio.
- Soporte de estilos variados: fotografia raw, blanco y negro, ilustracion digital.
- Compatibilidad con FLUX.1-dev en ComfyUI y en el ecosistema diffusers.
- Capacidad multilingue de prompt limitada a ingles y frances segun los tags; el resto de idiomas no esta declarado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision de entrada ni audio: es exclusivamente generacion de imagen a partir de texto.

## Casos de uso

- Ilustracion de personaje consistente: usar `3mm@` en el prompt para mantener el mismo rostro y estilo a lo largo de una serie de imagenes, util en narrativa visual o comics.
- Creacion de avatares y retratos para prototipos de producto: generar retratos con encuadre controlado (primer plano, plano cenital) sin depender de sesiones fotograficas.
- Pruebas de concepto de direccion de arte: comparar estilos (fotografia raw, blanco y negro, ilustracion) sobre el mismo personaje para validar una linea visual antes de produccion.
- Generacion de material para moodboards y presentaciones: el adaptador permite variaciones rapidas de vestuario, iluminacion y fondo manteniendo la identidad del personaje.
- Integracion en pipelines de ComfyUI para generacion por lotes: cargar el LoRA junto a `flux1-dev-fp8.safetensors` y automatizar variaciones de prompt a 896x1024.
- Experimentacion en investigacion sobre personalizacion de modelos de difusion: sirve como caso de estudio de LoRA de personaje con token dedicado y de gestion de versiones de checkpoints.
- Contenido editorial de ficcion: ilustraciones para relatos o guiones que requieran un personaje recurrente con coherencia visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en si ocupa aproximadamente 1,6 GB de repositorio; el coste real de VRAM lo determina FLUX.1-dev, no el LoRA.
- FLUX.1-dev en bf16 requiere del orden de 24 GB o mas de VRAM para inferencia comoda; en fp8 el requisito baja y permite su uso en GPU de gama alta de consumo.
- GPU recomendadas: A100 o H100 para produccion y lotes grandes; RTX 4090 (24 GB) para fp8 y resoluciones de 896x1024.
- En GPU de consumo con menos de 16 GB la ejecucion es posible solo con cuantizaciones agresivas y offloading, con penalizacion de velocidad.
- Opciones de despliegue: ComfyUI (flujo indicado por el autor), diffusers, y runners compatibles con FLUX.1-dev.
- No se proporcionan datos de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Emma Vaganova (este) | LoRA de personaje, rango 32 | FLUX.1-dev | no disponible | no aplica | openrail | Hugging Face, 25 descargas |
| FLUX.1-dev | Modelo de difusion completo | propio | no disponible en esta ficha | no aplica | licencia FLUX.1-dev (no comercial en su variante dev) | Hugging Face, ampliamente usado |
| LoRA de personaje genericos sobre FLUX.1-dev | LoRA de personaje | FLUX.1-dev | variable | no aplica | variable | Hugging Face, comunidad |

No se dispone de datos de rendimiento comparado ni de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: sin FLUX.1-dev cargado no genera nada.
- El personaje es ficticio pero inspirado en referencias fotograficas; el autor pide uso responsable. Existe riesgo de uso para suplantacion o creacion de imagenes de personas reales.
- El token `3mm@` es obligatorio para activar el personaje; sin el, el LoRA puede introducir deriva de estilo no deseada.
- La licencia openrail del adaptador no sustituye a la licencia de FLUX.1-dev: el uso comercial queda condicionado por la licencia del modelo base, que en su variante dev restringe el uso comercial.
- Solo se declaran prompts en ingles y frances; el rendimiento con prompts en castellano no esta verificado.
- No hay benchmarks ni evaluacion de calidad publicada; el autor no documenta tasa de exito, fidelidad del personaje ni sensibilidad al prompt.
- La resolucion de entrenamiento condiciona los resultados: desviarse mucho de 896x1024 puede degradar la coherencia del personaje.
- Los checkpoints de estado no se publican, lo que impide reproducir el entrenamiento exacto desde el repositorio.
- Riesgo de alucinacion visual: el modelo puede generar rasgos, vestuario o fondos incoherentes con el personaje, especialmente en prompts largos o composiciones complejas.
- El repositorio tiene muy poca traccion (25 descargas, 0 likes), por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/obann001/Emma_Vaganova
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.1-dev
- Model card detallada referenciada por el autor: ./MODEL_CARD.md (dentro del repositorio)
- Archivo de inferencia: `flux_file_emma_32network128_rank32_bf16.safetensors` (pestana Files and versions del repositorio)
- Export anterior de rango 72: carpeta `archives/` del repositorio
