# rodders81/ailish

## Resumen

Ailish es un adaptador LoRA de tipo DreamBooth para el modelo de difusion text-to-image Krea 2, desarrollado por el usuario rodders81 y publicado bajo licencia Apache 2.0. El adaptador se entrena sobre los pesos de Krea 2 RAW y se utiliza en inferencia sobre Krea 2 Turbo, la variante destilada para generacion rapida. Su proposito es inyectar un concepto visual especifico, invocado mediante el token `ailish`, en las generaciones del modelo base sin necesidad de reentrenar la red completa.

El artefacto es un LoRA de bajo rango (repo de 1,6 GB) que se carga sobre el pipeline `Krea2Pipeline` mediante `load_lora_weights` de la libreria diffusers. No se trata de un modelo fundacional autonomo, sino de un complemento que modifica el comportamiento del modelo base en el que se apoya. Por tanto, su relevancia es acotada: resulta util para quien ya trabaje con Krea 2 y quiera reproducir un concepto concreto, pero no aporta capacidades nuevas fuera de ese ecosistema.

La informacion publicada por el autor es minima: la model card describe el trigger, tres prompts de ejemplo y un fragmento de codigo de uso, sin detallar el dataset de entrenamiento, el numero de pasos ni hiperparametros. Creado y actualizado el 5 de diciembre de 2026, el repositorio no registra descargas y cuenta con un unico like en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image (Krea 2) |
| Parametros totales | no disponible (repo de 1,6 GB; el LoRA se carga sobre Krea 2) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de tokens de texto) |
| Tipos de cuantizacion | no disponible (el autor no documenta variantes; el ejemplo usa bfloat16) |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato propio de LoRA en diffusers; no se documenta GGUF) |

## Arquitectura y entrenamiento

El adaptador sigue el esquema estandar de LoRA aplicado a un modelo de difusion: se insertan matrices de bajo rango en determinadas capas del transformer de difusion de Krea 2, de modo que solo esos pesos se entrenan mientras el modelo base permanece congelado. La model card indica que el entrenamiento es de tipo DreamBooth, una tecnica de personalizacion que asocia un token raro (`ailish`) a un concepto visual concreto a partir de un conjunto reducido de imagenes de referencia.

No se especifican en la informacion disponible el numero de imagenes del dataset, el numero de pasos de entrenamiento, la tasa de aprendizaje, el rango del LoRA ni la resolucion de entrenamiento. Tampoco se documenta si se aplicaron tecnicas adicionales como regularizacion por clase previa o aumento de datos. La unica referencia tecnica concreta es que el adaptador se entrena sobre Krea 2 RAW y que las muestras publicadas se generaron sobre Krea 2 Turbo con 8 pasos de inferencia y `guidance_scale=0.0`.

## Capacidades

- Generacion de imagenes text-to-image condicionada por el token `ailish` sobre el modelo base Krea 2.
- Personalizacion de concepto: reproduce la apariencia asociada al token en distintos contextos descritos en el prompt (interior, exterior, fondo neutro).
- Compatibilidad con el pipeline `Krea2Pipeline` de diffusers mediante `load_lora_weights`.
- Inferencia rapida sobre Krea 2 Turbo (8 pasos en los ejemplos del autor).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto.
- No se documentan capacidades multilingues especificas; los ejemplos estan en ingles.

## Casos de uso

- Prototipado de personajes o productos recurrentes: cargar el LoRA sobre Krea 2 Turbo y generar variaciones del concepto `ailish` en escenas distintas para explorar direcciones visuales antes de producir assets finales.
- Generacion de imagenes de catalogo con fondo neutro: el prompt de ejemplo "close-up photo of ailish against a plain background" encaja en flujos de e-commerce que necesitan imagenes consistentes del mismo sujeto.
- Creacion de material para redes sociales: producir escenas contextuales (interior, exterior) del mismo concepto manteniendo coherencia visual entre publicaciones.
- Ilustracion de articulos o blogs: generar imagenes tematicas del concepto con prompts descriptivos, aprovechando la ventana de 8 pasos de Turbo para iterar rapido.
- Pruebas de concepto en investigacion de personalizacion: servir como ejemplo de referencia de un DreamBooth-LoRA sobre Krea 2 para estudiar como se comporta la inyeccion de conceptos en modelos de difusion recientes.
- Integracion en pipelines de generacion por lotes: al ser un LoRA ligero (repo de 1,6 GB), puede cargarse y descargarse dinamicamente en un servicio que alterne entre distintos adaptadores sobre el mismo Krea 2 base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (FID, CLIP score, similitud de concepto) ni comparaciones cuantitativas con otros LoRA o metodos de personalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Depende del modelo base Krea 2, no del LoRA; el adaptador anade una sobrecarga pequena sobre los pesos del pipeline.
- GPU recomendadas: no documentadas por el autor. El ejemplo de codigo usa `torch_dtype=torch.bfloat16` y `.to("cuda")`, lo que sugiere GPU con soporte bfloat16 (Ampere o posterior: A100, H100, RTX 30xx/40xx).
- Cabe en GPU de consumo: probablemente si el modelo base Krea 2 cabe, pero no se dispone de datos confirmados en la informacion proporcionada.
- Opciones de despliegue: diffusers con `Krea2Pipeline` y `load_lora_weights` (unico metodo documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponibles. El autor indica 8 pasos de inferencia sobre Krea 2 Turbo en los ejemplos, pero sin tiempos medidos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA o adaptadores comparables sobre Krea 2, ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, por lo que se desconocen posibles sesgos en el concepto aprendido y el riesgo de reproduccion de material protegido.
- Riesgo de sobreajuste al concepto: los LoRA de DreamBooth con datasets pequenos pueden degradar la diversidad de las generaciones o filtrar detalles del conjunto de entrenamiento.
- Dependencia estricta del modelo base Krea 2: el adaptador no funciona de forma autonoma y requiere cargar `krea/Krea-2-Turbo` (o RAW) junto con el LoRA.
- Idiomas no documentados: no hay garantia de que los prompts en castellano funcionen igual que en ingles; los ejemplos publicados estan en ingles.
- Licencia Apache 2.0 declarada para el adaptador, pero el uso comercial queda condicionado tambien por la licencia del modelo base Krea 2, que no se detalla en la informacion disponible.
- Repositorio sin descargas y con documentacion minima: no hay evidencia de validacion por parte de la comunidad ni de mantenimiento posterior.
- El token `ailish` es obligatorio para invocar el concepto; sin el, el LoRA puede introducir artefactos o no activarse correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rodders81/ailish
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Variante Turbo del modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Libreria diffusers: https://github.com/huggingface/diffusers
