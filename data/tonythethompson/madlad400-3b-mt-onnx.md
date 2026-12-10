# tonythethompson/madlad400-3b-mt-onnx

## Resumen

madlad400-3b-mt-onnx es una distribucion en formato ONNX del modelo de traduccion automatica multilingue MADLAD-400-3B-MT, desarrollado originalmente por Google Research y empaquetado por el usuario tonythethompson. El modelo subyacente es un transformer encoder-decoder de la familia T5 con aproximadamente 3.000 millones de parametros, entrenado sobre el corpus multilingue MADLAD-400, que cubre 419 idiomas. Esta version concreta proporciona grafos ONNX cuantizados a INT8 para el encoder y el decoder, pensados para inferencia optimizada en entornos de produccion.

La relevancia de este repositorio radica en que facilita el despliegue del modelo sin depender del framework PyTorch original: los grafos ONNX pueden ejecutarse con ONNX Runtime o TensorRT en CPU, GPU y otros aceleradores, lo que reduce la friccion de integracion en pipelines de traduccion. El repositorio incluye ademas variantes experimentales en FP16 y precision mixta para GPU NVIDIA RTX, aunque el autor advierte de que algunas de estas variantes fallaron en pruebas de correccion y se conservan solo como artefactos historicos.

El modelo resuelve el problema de traduccion automatica entre un gran numero de pares de idiomas con un unico modelo, evitando la necesidad de mantener sistemas separados por par linguistico. Su licencia Apache-2.0 permite uso comercial sin restricciones adicionales, lo que lo hace atractivo para productos que necesitan cobertura linguistica amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo T5 |
| Parametros totales | aproximadamente 3.000 millones (modelo base MADLAD-400-3B-MT) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 (encoder y decoder); variantes FP16 y mixta FP16/FP32 experimentales |
| Idiomas soportados | multilingue (419 idiomas en el corpus de entrenamiento MADLAD-400) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder_model_quantized.onnx, decoder_model_quantized.onnx) con sidecars externos en las variantes FP16 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5, un transformer encoder-decoder con atencion completa y mecanismo text-to-text: la tarea de traduccion se formula como generacion de texto condicionada por un prefijo de idioma destino. El modelo base fue entrenado por Google Research sobre el corpus MADLAD-400, un conjunto de datos multilingue de gran escala extraido de fuentes publicas, complementado con datos paralelos para la tarea especifica de traduccion automatica. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento ni de si se aplicaron etapas de RLHF o DPO.

La contribucion tecnica de este repositorio no es el entrenamiento sino el empaquetado: los grafos ONNX se obtuvieron mediante el pipeline de cuantizacion de ONNX Runtime (INT8 para encoder y decoder) a partir de un bundle ONNX previo de ISoloist1. El autor documenta tambien variantes FP16 generadas con NVIDIA ModelOpt y TensorRT-RTX, y una correccion posterior de precision mixta que protege en FP32 las capas RMSNorm, las sumas residuales y las proyecciones de salida; estas variantes corregidas pasaron cinco pruebas de regresion de traduccion en CPU, DirectML y TensorRT-RTX sobre una RTX 5070, aunque el propio autor califica la validacion como smoke test limitado y no como garantia de calidad general.

## Capacidades

- Traduccion automatica multilingue entre un amplio conjunto de pares de idiomas mediante prefijos de idioma destino.
- Generacion de texto text-to-text, heredada de la arquitectura T5.
- Cobertura linguistica amplia gracias al corpus MADLAD-400 (419 idiomas segun la documentacion del modelo base).
- Ejecucion en ONNX Runtime con distintos execution providers (CPU, CUDA, DirectML) y potencial compatibilidad con TensorRT-RTX en las variantes experimentales.
- Soporte de decodificacion con cache (decoder-with-past) en los grafos ONNX, segun las pruebas documentadas por el autor.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo puede traducir articulos, manuales y guias entre idiomas con un unico endpoint, simplificando la infraestructura frente a soluciones por par de idiomas.
- Localizacion de interfaces de producto: integrado en un pipeline de CI/CD, permite generar cadenas traducidas para aplicaciones con cobertura de decenas de idiomas usando los grafos ONNX con ONNX Runtime.
- Traduccion de atencion al cliente en tiempo real: el formato ONNX y la cuantizacion INT8 reducen los requisitos de memoria, lo que facilita desplegar el modelo en servidores con GPU modesta para traducir conversaciones multi-turno.
- Procesamiento por lotes de corpus: al ejecutarse con ONNX Runtime, puede integrarse en jobs de traduccion masiva de contenido editorial o datasets de investigacion.
- Investigacion en traduccion automatica: sirve como linea base reproducible en formato ONNX para experimentos de cuantizacion, comparacion de execution providers o evaluacion de calidad por idioma.
- Despliegue en entornos con aceleradores no NVIDIA: la variante INT8 y el soporte de DirectML permiten ejecutar el modelo en GPUs integradas o hardware Windows sin CUDA.
- Sistemas de traduccion on-premise: la licencia Apache-2.0 y el empaquetado ONNX permiten distribuirlo dentro de infraestructura propia sin dependencias del ecosistema PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio indica que el modelo base reporta evaluaciones en WMT, NTREX, FLORES-200 y Gatones en el paper de investigacion, pero este repositorio no documenta resultados de evaluacion especificos para los grafos ONNX ni pruebas de paridad respecto al modelo original. El autor senala explicitamente que la validacion realizada se limita a un smoke test de cinco prompts de regresion en las variantes de precision mixta.

## Requisitos de hardware

- VRAM estimada para inferencia: los grafos INT8 del encoder y decoder suman aproximadamente 20,8 GB de repositorio, aunque el peso efectivo del modelo en INT8 ronda los 3 GB; el consumo real depende del execution provider y de la longitud de secuencia.
- GPU recomendadas: para INT8 en produccion, GPU con soporte de CUDA o TensorRT como A100, H100, L4 o T4; las variantes FP16 estan pensadas para GPUs NVIDIA RTX (probadas en RTX 5070).
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM para la variante INT8, dependiendo del lote y la longitud de secuencia; las variantes FP16 requieren mas memoria.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML), TensorRT-RTX en las variantes experimentales; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor no publica mediciones de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| madlad400-3b-mt-onnx (este) | ~3.000 M | no disponible | multilingue (419 en corpus) | Apache-2.0 | ONNX INT8 |
| google/madlad400-3b-mt | ~3.000 M | no disponible | multilingue (419 en corpus) | Apache-2.0 | PyTorch (safetensors) |
| NLLB-200 (Meta) | 600 M a 54.000 M segun variante | no disponible | 200 idiomas | CC-BY-NC (variantes grandes) | PyTorch |
| M2M-100 (Meta) | 418 M a 12.000 M | no disponible | 100 idiomas | MIT | PyTorch |

La comparativa se limita a datos de catalogo; no se dispone de resultados de benchmarks en la informacion proporcionada para establecer diferencias de calidad entre estos modelos.

## Limitaciones y advertencias

- La calidad de traduccion varia segun el par de idiomas y el dominio; el autor recomienda validar en los pares y contenidos objetivo antes de usar en produccion.
- No se han publicado benchmarks de paridad entre los grafos ONNX y el modelo original de PyTorch, por lo que la fidelidad de la cuantizacion INT8 no esta cuantificada.
- Las variantes FP16 iniciales (trt_rtx_fp16 y trt_rtx_fp16_graphsurgeon) producian salida de encoder a cero y fallaban la traduccion en DirectML y TensorRT-RTX; se conservan solo como artefactos historicos y no deben usarse.
- Las variantes corregidas de precision mixta solo pasaron cinco prompts de regresion en una RTX 5070; no constituyen una validacion de calidad general.
- La compatibilidad con TensorRT-RTX no esta confirmada por el autor, ya que el execution provider no estaba disponible durante las pruebas.
- Riesgo de alucinacion y errores en idiomas de bajos recursos: no se documenta una evaluacion especifica por idioma en este repositorio.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las condiciones de los datos de entrenamiento del modelo base si su aplicacion lo requiere.
- El repositorio tiene un numero bajo de descargas (106) y ningun like, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tonythethompson/madlad400-3b-mt-onnx
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
- Bundle ONNX de origen: https://huggingface.co/ISoloist1/madlad400-3b-mt-onnx
- Dataset MADLAD-400: https://huggingface.co/datasets/allenai/MADLAD-400
