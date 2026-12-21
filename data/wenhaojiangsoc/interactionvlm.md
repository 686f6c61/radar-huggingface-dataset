# wenhaojiangsoc/interactionVLM

## Resumen

interactionVLM es un adaptador LoRA (PEFT) sobre el modelo base allenai/Molmo3-4B, desarrollado por wenhaojiangsoc. Su tarea es estimar si dos personas en una fotografia parecen estar interactuando, y en caso afirmativo clasificar el tipo de interaccion en cuatro categorias: circulo de grupo, diada cara a cara, interaccion lado a lado o mirada compartida. Esta orientado a investigacion agregada en ciencias sociales computacionales, no a aplicaciones individuales.

El adaptador se entreno exclusivamente con fotografias de conferencias, con 20.000 pares de entrenamiento y una seleccion de checkpoint en el paso 1.000. El modelo recibe dos recortes de la misma pareja: uno con el fondo enmascarado y otro con la escena circundante, ambos con la pareja objetivo delineada en rojo. La salida es una respuesta si/no seguida de la clasificacion del tipo de interaccion.

Es relevante porque demuestra un caso de uso muy especifico de adaptacion LoRA sobre un VLM de 4B parametros para una tarea de percepcion social, con evaluacion en dominios distintos al de entrenamiento (fotografias de Nueva York) para medir generalizacion. El repositorio ocupa 0,4 GB y contiene solo pesos del adaptador y ficheros de procesador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre allenai/Molmo3-4B; el modelo base es un VLM image-text-to-text |
| Parametros totales | no disponible (el adaptador LoRA tiene rango 32 y alpha 32; el modelo base es de 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el README indica BF16 en GPU) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 aplicado sobre el modelo base Molmo3-4B de AllenAI, un modelo de vision-lenguaje de 4.000 millones de parametros. La tarea es de clasificacion binaria (interaccion si/no) mas clasificacion multiclase del tipo de interaccion. El modelo consume dos vistas de la misma pareja: un recorte con fondo enmascarado y otro con la escena completa, ambos con la pareja marcada en rojo.

El entrenamiento uso 20.000 pares de fotografias de conferencias, con particion por fotografia en entrenamiento, validacion y test. Se evaluo la perdida de validacion sobre 500 pares de conferencia cada 100 pasos y se selecciono el paso 1.000. Hiperparametros: rango 32, alpha 32, tasa de aprendizaje 0,00002, tamano de lote efectivo 32 y peso de perdida cinco veces mayor sobre los tokens de si/no. No se menciona RLHF ni DPO. Las imagenes de Nueva York se excluyeron del ajuste fino y de la seleccion de checkpoint.

## Capacidades

- Clasificacion binaria de interaccion social entre dos personas en una imagen (si/no).
- Clasificacion del tipo de interaccion positiva en cuatro categorias: circulo de grupo, diada cara a cara, interaccion lado a lado y mirada compartida.
- Procesamiento de dos vistas de la misma pareja (fondo enmascarado y escena completa) con la pareja delineada en rojo.
- Agregacion de predicciones por pares en tablas de pares, personas y fotografias mediante el paquete Python asociado.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo thinking.

## Casos de uso

- Investigacion en ciencias sociales computacionales: el modelo permite medir interacciones sociales micro-nivel en corpus de fotografias de eventos, agregando predicciones por pares y por fotografia para analisis estadistico. Es adecuado porque la salida esta disenada para agregacion, no para individuos.
- Analisis de redes sociales presenciales: a partir de las predicciones por pares, el paquete construye grupos y relaciones cara a cara, util para estudiar formacion de grupos en conferencias y eventos.
- Estudio de dinamica de grupos en eventos: con 4.920 pares de conferencia retenidos, el modelo alcanza un F1 de pares de 0,837 y un F1 de grupo de 0,836, suficiente para analisis agregado en el mismo dominio.
- Evaluacion de generalizacion a otros dominios: las pruebas en 7.346 pares de fotografias de Nueva York con hasta 12 personas (F1 de pares 0,730) sirven para comparar familias de modelos en escenarios mas densos.
- Anotacion asistida para investigadores: el modelo puede pre-anotar pares en un corpus nuevo antes de una revision manual, reduciendo el coste de codificacion humana si se valida en una muestra codificada a mano.
- Comparacion de modelos de vision-lenguaje: el adaptador sirve como referencia para evaluar como distintos VLM base se adaptan a tareas de percepcion social con LoRA.

## Benchmarks y rendimiento

| Muestra de evaluacion | Pares | F1 de pares | F1 de grupo |
|---|---:|---:|---:|
| Fotografias de conferencia retenidas | 4.920 | 0,837 | 0,836 |
| Fotografias de Nueva York con hasta 12 personas | 7.346 | 0,730 | 0,727 |

Las puntuaciones usan pares y recortes precalculados. Los resultados de Nueva York no se usaron para ajuste fino ni seleccion de checkpoint.

## Requisitos de hardware

- GPU con soporte BF16, segun el README; el modelo base es de 4B parametros.
- VRAM estimada: no disponible de forma explicita; un modelo de 4B en BF16 requiere aproximadamente 8-10 GB solo para pesos, mas memoria para activaciones y procesamiento de imagen.
- GPU recomendadas: no disponible en la informacion proporcionada; cualquier GPU con BF16 y VRAM suficiente para el modelo base.
- Cabe en GPU de consumo con VRAM adecuada, aunque no se especifica un modelo concreto.
- Opciones de despliegue: paquete Python del repositorio (predict.py); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El README menciona que los resultados de Nueva York sirvieron para comparar familias de modelos, pero no se detallan los modelos comparados ni sus resultados.

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador se entreno solo con fotografias de conferencias, por lo que el rendimiento cae en otros dominios (F1 de 0,837 en conferencia frente a 0,730 en Nueva York).
- Riesgo de alucinacion: las etiquetas humanas describen solo indicios visibles; una fotografia no puede establecer intenciones ni relaciones entre personas.
- Limitaciones de contexto e idioma: solo ingles; no se documenta longitud de contexto.
- La oclusion, las multitudes y las diferencias entre entornos pueden alterar la precision.
- Restricciones de licencia: apache-2.0, lo que permite uso comercial segun la licencia, aunque el uso previsto es investigacion agregada.
- Caveat importante: no usar las predicciones para identificar, rastrear o tomar decisiones sobre personas. Validar con una muestra codificada a mano antes de extraer conclusiones.
- El release contiene solo pesos del adaptador y ficheros de procesador; excluye fotografias, recortes y predicciones individuales.

## Enlaces

- Hugging Face: https://huggingface.co/wenhaojiangsoc/interactionVLM
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
- Repositorio Python: https://github.com/wenhaojiangsoc/interactionVLM
