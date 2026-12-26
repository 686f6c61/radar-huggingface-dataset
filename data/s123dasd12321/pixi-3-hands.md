# s123dasd12321/pixi-3-hands

## Resumen

Pixi 3.0 · Жесты рук (pixi-3-hands) es un adaptador LoRA experimental para generacion de imagenes de texto a imagen, publicado por el usuario s123dasd12321 sobre el modelo base FLUX.2 klein 4B de Black Forest Labs. El adaptador especializa la generacion en gestos de manos concretos, con la pretension de mejorar la representacion de manos en prompts que describen posturas y gestos.

El entrenamiento se realizo sobre 170 fotografias seleccionadas de ocho gestos del conjunto de datos CNGR (CN_Gesture_Recognition), con 170 pasos, resolucion de 384 x 384, rango 8 y alpha 8, lo que da 8 355 840 parametros entrenables. El repositorio no contiene los pesos base; el adaptador se distribuye como adaptador PEFT en formato safetensors y se aplica sobre FLUX.2 klein 4B.

Es relevante como ejemplo de fine-tuning ligero de eficiencia baja de parametros en modelos difusores, pero la propia model card advierte de que el efecto del adaptador es negativo en el primer grupo de evaluacion y neutro en el segundo, por lo que su utilidad practica es dudosa. Ademas, el repositorio aparece con 0 descargas, 0 likes y un tamano de 0.0 GB, lo que sugiere una publicacion muy reciente o vacia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer difusor (FLUX.2 klein 4B) |
| Parametros totales | 8 355 840 parametros entrenables en el adaptador; pesos base no incluidos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de texto a imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible (la libreria PEFT no define cuantizacion propia) |
| Idiomas soportados | en, ru |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y alpha 8 montado sobre FLUX.2 klein 4B, un transformer difusor de Black Forest Labs orientado a generacion de imagenes. El entrenamiento se hizo sobre 170 imagenes de ocho gestos de manos del dataset CNGR, con 170 pasos y resolucion 384 x 384, generando 8 355 840 parametros entrenables. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion.

La model card indica que el adaptador se aplica con peso 1 en el primer paso de los cuatro pasos de generacion; aplicarlo en todos los pasos reducia el detalle de la piel. El script de inferencia reconstruye un modo de generacion sin reintentos. Para prompts en ruso se utiliza el modelo de traduccion Helsinki-NLP/opus-mt-ru-en (CC BY 4.0), y se requieren aproximadamente 17 GB de descarga en el primer arranque para pesos base y traductor.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (text-to-image).
- Especializacion en gestos de manos: el adaptador se entreno sobre ocho gestos de CNGR.
- Interpretacion de prompts en ingles y en ruso, este ultimo mediante traduccion automatica previa.
- Soporte del modo base: el script permite desactivar el adaptador con `--base`.
- Control de formato de imagen mediante `--aspect` (por ejemplo 16:9) y de semilla con `--seed`.
- Integracion con PEFT y, segun los tags, compatible con diffusers.

## Casos de uso

- Generacion de ilustraciones con gestos de manos para articulos y material didactico: el adaptador se aplico sobre prompts que describen gestos concretos, y puede usarse para producir variaciones controladas por semilla.
- Prototipado visual en diseno grafico: util para obtener bocetos de posturas de manos antes de encargar fotografia o render definitivo.
- Investigacion sobre fine-tuning de modelos difusores: el repositorio documenta hiperparametros concretos (rango 8, alpha 8, 170 pasos, 384 x 384) que sirven como referencia reproducible en experimentos de bajo coste.
- Evaluacion comparativa de adaptadores LoRA: permite comparar la salida base y la salida con adaptador con el mismo prompt y semilla mediante `--base`.
- Generacion de imagenes para interfaces o iconografia: la capacidad de fijar semilla y formato permite iterar sobre variantes deterministas.
- Creacion de contenido multilingue en ingles y ruso: el pipeline traduce prompts en ruso antes de generar, apto para equipos de producto que trabajen con ambos idiomas.

## Benchmarks y rendimiento

La model card proporciona una evaluacion manual en tablas, no benchmarks estandar como MMLU o HumanEval (no aplicables a generacion de imagenes). Los datos son:

| Conjunto | Modelo base | Con adaptador | Modo local «Auto» |
|---|---:|---:|---:|
| 6 prompts x 2 ruidos iniciales | 8/12 | 7/12 | 9/12 |
| 12 prompts adicionales | 5/12 | 5/12 | 6/12 |

La evaluacion manual mide legibilidad del gesto, ausencia de errores anatomicos evidentes y contacto correcto con los objetos. La model card indica que el efecto de los pesos es negativo en el primer grupo y neutro en el segundo. En el modo local «Auto» algunos fotogramas se generaron sin adaptador, hubo reintentos y un resultado quedo rotado 180 grados; las reglas se ajustaron sobre esos fotogramas y la mejora no debe extrapolarse a otros prompts.

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la model card solo indica una descarga de aproximadamente 17 GB en el primer arranque para pesos base y traductor.
- GPU recomendadas: no disponibles; se exige una NVIDIA con soporte BF16 y PyTorch para CUDA.
- Si cabe en GPU de consumo: no disponible.
- Opciones de despliegue: script `pixi.py` con `requirements.txt`; integracion PEFT y diffusers segun los tags; no se documenta vLLM, llama.cpp ni Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pixi-3-hands (adaptador) | 8 355 840 entrenables sobre FLUX.2 klein 4B | no disponible | 7/12 y 5/12 en evaluacion manual | no disponible | Hugging Face |
| FLUX.2 klein 4B (base) | no disponible | no disponible | 8/12 y 5/12 en evaluacion manual | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA para gestos de manos | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo compara con su propio modelo base, que obtiene 8/12 en el primer conjunto frente a 7/12 del adaptador. No se dispone de datos de terceros comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el conjunto de entrenamiento procede de un unico dataset de gestos (CNGR) con 170 imagenes, lo que puede limitar la variedad de manos, iluminacion y contextos.
- Riesgo de alucinacion: la model card admite la posibilidad de dedos extra, dos manos en lugar de una y agarre incorrecto.
- Limitacion de idioma: prompts directamente soportados en ingles y ruso; otros idiomas no estan documentados.
- Restricciones de licencia: la licencia del adaptador no esta disponible, por lo que no puede confirmarse su uso comercial; el modelo base es Apache 2.0 y el traductor Helsinki-NLP/opus-mt-ru-en es CC BY 4.0.
- El adaptador empeora la evaluacion manual en el primer grupo (7/12 frente a 8/12 del base); la mejora reportada en modo «Auto» no es extrapolable.
- Los reintentos y reglas del modo «Auto» se ajustaron sobre el propio conjunto de evaluacion, lo que introduce riesgo de sobreajuste.
- El repositorio aparece con 0 descargas, 0 likes y 0.0 GB de tamano: conviene verificar la integridad de los archivos antes de usarlo.
- Los pesos base no se incluyen en el repositorio y son necesarios para la inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/s123dasd12321/pixi-3-hands
- Modelo base FLUX.2 klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Licencia del modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/blob/main/LICENSE.md
- Dataset CNGR: https://huggingface.co/datasets/CNGR/CN_Gesture_Recognition
- Space de comparacion: https://huggingface.co/spaces/s123dasd12321/pixi-3
- Script de inferencia: https://huggingface.co/s123dasd12321/pixi-3-hands/resolve/main/pixi.py
- Requisitos: https://huggingface.co/s123dasd12321/pixi-3-hands/resolve/main/requirements.txt
- Traductor para prompts en ruso: https://huggingface.co/Helsinki-NLP/opus-mt-ru-en
