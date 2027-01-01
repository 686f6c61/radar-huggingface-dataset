# sk20220/easysmartinput-macbert-large-zh-tw

## Resumen

EasySmartInput MacBERT Large TW es un modelo de lenguaje en chino tradicional (Taiwán) desarrollado por el usuario sk20220, obtenido mediante ajuste fino de hfl/chinese-macbert-large. Su propósito es doble: puntuar candidatos homófonos en zhuyin según el contexto (tarea de fill-mask) y predecir la puntuación tras cada carácter en una frase sin puntuar. No realiza la conversión de zhuyin a candidatos: esa parte corresponde a la aplicación EasySmartInput, y el modelo solo selecciona la opción más probable.

Con 325.545.608 parámetros y arquitectura BERT (encoder bidireccional), el modelo está pensado para ejecutarse localmente como componente de un método de entrada (IME) en macOS y Windows. Se distribuye en safetensors para Transformers, además de paquetes exportados a Core ML con cuantización INT8 y ONNX con cuantización dinámica, ambos con un tamaño de repositorio de 2,0 GB. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

Es relevante porque cubre una necesidad muy concreta y poco atendida: la desambiguación de homófonos zhuyin con contexto en chino tradicional de Taiwán y la restauración de puntuación, con artefactos listos para desplegar en escritorio sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional tipo BERT (MacBERT) |
| Parametros totales | 325.545.608 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP32 (pesos originales), INT8 (Core ML), cuantizacion dinamica (ONNX) |
| Idiomas soportados | Chino (zh), orientado a chino tradicional de Taiwan (zh-TW) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch (.pt para la cabeza de puntuacion), Core ML, ONNX |

## Arquitectura y entrenamiento

El modelo parte de hfl/chinese-macbert-large, un encoder BERT con 325,5 millones de parámetros adaptado al chino mediante la técnica MacBERT (sustitucion de tokens por sinonimos similares en lugar de [MASK] durante el preentrenamiento). Sobre esa base se realiza un ajuste fino de una epoca con 490.000 frases de entrenamiento principal mas 10.000 frases adicionales deduplicadas.

El entrenamiento combina tres objetivos: mascara continua de 1 a 4 caracteres, una perdida contrastiva de homofonos basada en Chewing y una clasificacion de puntuacion en seis clases (vacio, coma, punto, signo de interrogacion, signo de exclamacion y pausa). Se emplea un tamano de lote efectivo de 32, una tasa de aprendizaje maxima de 4e-5 y un total de 15.625 actualizaciones. Las fuentes de datos son Wikipedia en chino, HPLT 2.0 cleaned, DRCD y MASSIVE zh-TW. La cabeza de prediccion de puntuacion se distribuye aparte en punctuation_head.pt y reutiliza la transformacion de las predicciones MLM del modelo.

## Capacidades

- Puntuacion de candidatos homofonos en zhuyin mediante fill-mask, con 1 a 4 caracteres enmascarados de forma continua.
- Restauracion de puntuacion en seis clases tras cada caracter de una frase sin puntuar.
- Comprension contextual bidireccional gracias al encoder BERT.
- Inferencia local en escritorio mediante exportaciones Core ML (macOS) y ONNX (Windows).
- Ejecucion en CPU sin necesidad de GPU, segun los formatos cuantizados publicados.
- Procesamiento de chino tradicional de Taiwán exclusivamente.
- No dispone de tool calling, modo de razonamiento, vision, audio ni capacidades de agente.

## Casos de uso

- Metodo de entrada zhuyin en macOS: integrado en EasySmartInput, el modelo recibe los candidatos homofonos generados por el IME y los reordena segun el contexto de la frase, reduciendo la necesidad de elegir manualmente entre opciones como "登入" y "登錄".
- Metodo de entrada zhuyin en Windows: el paquete ONNX con cuantizacion dinamica permite el mismo flujo de desambiguacion en aplicaciones de escritorio Windows sin dependencia de GPU.
- Restauracion automatica de puntuacion en textos dictados o transcritos: la cabeza de seis clases predice comas, puntos y signos de interrogacion o exclamacion a partir de texto sin puntuar, lo que acelera la edicion posterior.
- Herramientas de correccion de chino tradicional: el modelo puede usarse como component de ranking para detectar palabras homofonas mal escritas en documentos ya redactados.
- Procesamiento por lotes de corpus zh-TW sin puntuar: poblar puntuacion en colecciones de Wikipedia, DRCD o HPLT para tareas posteriores de analisis o busqueda.
- Aplicaciones de accesibilidad: asistencia a usuarios que escriben con zhuyin y necesitan sugerencias de palabras contextuales en tiempo real, ejecutandose en local por privacidad.
- Integracion en editores de texto o plataformas de mensajeria con soporte de ONNX Runtime para autocompletar y puntuar mientras el usuario escribe.

## Benchmarks y rendimiento

Resultados publicados por el autor en su conjunto de evaluacion propio, en FP32, medidos como numero de aciertos sobre 256 preguntas de seleccion de caracter y 64 de puntuacion, con puntuacion compuesta ponderada (75% seleccion, 25% puntuacion):

| Frases entrenadas | Seleccion (256) | Puntuacion (64) | Compuesta |
|---:|---:|---:|---:|
| 100.000 | 231 | 61 | 91,50% |
| 200.000 | 236 | 60 | 92,58% |
| 300.000 | 235 | 61 | 92,68% |
| 400.000 | 238 | 61 | 93,55% |
| 500.000 | 239 | 61 | 93,85% |

El autor advierte de que estas cifras no representan necesariamente el rendimiento tras cuantizacion ni la precision en escritura real. No se publican resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Entorno de referencia del autor: Transformers 4.52.4 y PyTorch 2.7.
- En FP32, 325,5 millones de parametros requieren aproximadamente 1,3 GB de pesos, mas overhead de activaciones y del tokenizador; cabe en una GPU de consumo de 4 GB o mas y se ejecuta en CPU.
- En los paquetes cuantizados Core ML INT8 y ONNX con cuantizacion dinamica, el uso de memoria se reduce notablemente y la inferencia puede hacerse en CPU.
- Al ser un modelo BERT de clasificacion, no necesita GPU dedicada para un IME en tiempo real.
- Despliegue: Transformers (Python), Core ML en macOS, ONNX Runtime en Windows, y cualquier entorno compatible con safetensors para PyTorch.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sk20220/easysmartinput-macbert-large-zh-tw | 325,5 M | No disponible | Fill-mask zh-TW con cabeza de puntuacion | Apache-2.0 | Hugging Face; Core ML y ONNX |
| hfl/chinese-macbert-large (base) | 325,5 M | No disponible | Fill-mask en chino general | Apache-2.0 | Hugging Face |
| hfl/chinese-macbert-base | No disponible | No disponible | Fill-mask en chino general | Apache-2.0 | Hugging Face |

La ventaja frente al modelo base es que este ajuste incorpora el entrenamiento contrastivo de homofonos zhuyin y una cabeza de puntuacion especifica para zh-TW, mientras que el base solo ofrece la tarea MLM original.

## Limitaciones y advertencias

- Tags de la model card indican uso especifico de chino tradicional de Taiwán; no esta validado para chino simplificado ni para otros idiomas.
- La tarea es de clasificacion y ranking: no genera texto libre ni responde preguntas.
- El autor reconoce confusiones persistes entre palabras homofonas o similares, como "登入" y "登錄".
- Las cifras de evaluacion provienen de un conjunto propio de 256 y 64 preguntas y pueden no reflejar el rendimiento real al teclear ni tras cuantizacion.
- Los paquetes Core ML y ONNX pueden perder precision respecto a FP32; el autor lo advierte explicitamente.
- La precision del paquete exportado a Core ML con INT8 no esta cuantificada en la informacion disponible.
- Los corpus de origen tienen sus propias licencias; el modelo en si se distribuye bajo Apache-2.0.
- No hay benchmarks estandar publicados ni resultados de evaluacion externos.
- La longitud maxima de contexto no se especifica; conviene limitar las frases a entradas cortas propias de un IME.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sk20220/easysmartinput-macbert-large-zh-tw
- Repositorio EasySmartInput: https://github.com/johnnydddd/EasySmartInput
- Modelo base MacBERT Large: https://huggingface.co/hfl/chinese-macbert-large
- Datasets citados:
  - https://huggingface.co/datasets/wikimedia/wikipedia
  - https://huggingface.co/datasets/HPLT/HPLT2.0_cleaned
  - https://huggingface.co/datasets/voidful/DRCD
  - https://huggingface.co/datasets/SetFit/amazon_massive_intent_zh-TW
- Archivos de exportacion (segun la model card): exports/EasySmartInput-MacBERT-Large-TW-CoreML-v1.zip, exports/EasySmartInput-MacBERT-Large-TW-ONNX-v1.zip y punctuation_head.pt, accesibles desde el repositorio del modelo.
