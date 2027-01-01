# xmarva/tfs-transformer-en-ru-distilled

## Resumen

`xmarva/tfs-transformer-en-ru-distilled` es un modelo de traduccion automatica ingles-ruso de tipo transformer encoder-decoder, desarrollado por el autor xmarva como parte de la leccion 10 del curso gratuito "Transformers from scratch to production" alojado en modelsofmind.com. El modelo parte de una version previa (leccion 6) y se afina mediante destilacion de conocimiento usando como profesor al modelo opus-mt-en-ru, junto con datos adicionales de traducciones humanas.

Con 9.610.496 parametros, es un modelo muy compacto orientado a entornos con recursos limitados. Su licencia CC-BY-2.0 permite uso comercial y modificaciones con atribucion. La model card reporta una puntuacion COMET de 0,9078 sobre el conjunto de test del curso, lo que indica una calidad de traduccion razonable para su tamano, aunque no se han publicado resultados detallados por benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) |
| Parametros totales | 9.610.496 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | CC-BY-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder-decoder clasica para traduccion automatica secuencia a secuencia, con 9,6 millones de parametros. Se entreno inicialmente como parte de la leccion 6 del curso y posteriormente se sometio a una fase adicional de destilacion de conocimiento (knowledge distillation) en la leccion 10, utilizando como profesor al modelo opus-mt-en-ru y datos de traducciones humanas procedentes del dataset `xmarva/tfs-tatoeba-en-ru`, junto con el dataset de destilacion `xmarva/tfs-distillation-en-ru`.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de los datos, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el uso de destilacion de un modelo profesor (opus-mt-en-ru) sobre un modelo estudiante pequeno, lo que permite transferir calidad de traduccion a un modelo de bajo coste computacional. El codigo de entrenamiento esta publicado en el repositorio de GitHub del curso.

## Capacidades

- Traduccion automatica de ingles a ruso.
- Generacion de texto en el contexto de tareas de traduccion.
- No se documentan capacidades de razonamiento general, matematicas ni codigo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a los dos idiomas indicados (en a ru).
- No se documentan capacidades especiales como modo thinking, vision o audio.

## Casos de uso

- Traduccion de documentacion tecnica de ingles a ruso en entornos con recursos limitados: el modelo cabe en cualquier GPU moderna e incluso en CPU, lo que permite desplegarlo en pipelines de traduccion por lotes sin infraestructura especializada.
- Localizacion de interfaces de usuario: su bajo coste permite traducir cadenas de texto de aplicaciones (menus, mensajes de error, tooltips) en tiempo real o en procesos batch.
- Traduccion de contenido generado por usuarios en plataformas comunitarias: foros, comentarios o wikis que necesiten version en ruso, con la ventaja de que la licencia CC-BY-2.0 permite uso comercial.
- Integracion en pipelines de datos para investigacion: permite traducir corpus en ingles al ruso para tareas de analisis o entrenamiento de otros modelos, con atribucion al autor original.
- Servicio de traduccion interna en aplicaciones de mensajeria o correo: el tamano reducido facilita el despliegue en contenedores ligeros o funciones serverless.
- Base para experimentacion educativa: el modelo y su codigo de entrenamiento sirven como referencia para estudiar tecnicas de destilacion sobre transformers seq2seq en un caso real.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| COMET | 0,9078 | Conjunto de test del curso (no especificado) |

No se han publicado resultados de benchmarks en la informacion disponible para metricas como MMLU, HumanEval, GSM8K u otras. La unica metrica reportada es COMET sobre el test del propio curso.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 9,6 millones de parametros, el uso de memoria es minimo; con pesos en fp32 rondaria los 40 MB, y en fp16 los 20 MB, mas las activaciones.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona tambien en CPU sin problemas.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en dispositivos integrados o Raspberry Pi.
- Opciones de despliegue: al ser un transformer seq2seq con pesos safetensors, puede cargarse con PyTorch y librerias de Hugging Face; opciones adicionales como vLLM, TGI o llama.cpp no estan documentadas para este modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `xmarva/tfs-transformer-en-ru-distilled` | 9,61 M | en, ru | No disponible | COMET 0,9078 (test del curso) | CC-BY-2.0 | Hugging Face |
| opus-mt-en-ru | No disponible | en, ru | No disponible | No disponible | No disponible en la informacion | Usado como profesor |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de un habito conocido: literalidad en la traduccion de modismos, aprendido de su profesor opus-mt-en-ru.
- Tambien advierte de un uso excesivo de «ты» al dirigirse a casi cualquier interlocutor, problema que segun el autor el profesor agravo.
- Riesgo de alucinacion no documentado, pero inherente a los modelos generativos de traduccion.
- La longitud de contexto no esta documentada, por lo que no se recomienda su uso para documentos muy largos sin fragmentacion previa.
- Solo soporta ingles y ruso; no se recomienda para otros idiomas sin evaluacion previa.
- La licencia CC-BY-2.0 exige atribucion al autor original en cualquier uso, incluido comercial.
- El modelo no tiene descargas ni likes registrados en el Hub, por lo que su validacion externa es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/xmarva/tfs-transformer-en-ru-distilled
- Blog del curso (leccion 10): https://modelsofmind.com/blog/2027/transformers-from-scratch-10-distillation/
- Curso "Transformers from scratch to production": https://modelsofmind.com/teaching/transformers-from-scratch/
- Repositorio GitHub del curso: https://github.com/mlsamurai/transformers-from-scratch
