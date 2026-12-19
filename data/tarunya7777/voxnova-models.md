# Tarunya7777/voxnova-models

## Resumen

VOXNOVA models (BHASHA AI 2.0) es un conjunto de modelos empaquetados en un unico repositorio de Hugging Face orientados a un prototipo de voz-a-accion para habla code-mixed en idiomas de la India. El paquete combina un modelo de comprension de lenguaje natural (NLU) conjunto de clasificacion de intenciones y relleno de slots, y varios modelos de reconocimiento automatico del habla (ASR) basados en Whisper adaptados al kannada, hindi y telugu. El autor es Tarunya7777 y el contexto declarado es el prototipo AICUXORA 2027 (PS-02: code-mixed speech-to-intent).

El componente NLU (`voxnova-nlu`) se construye a partir de `google/muril-base-cased`, un transformer multilingue preentrenado para idiomas de la India, y se exporta en ONNX con cuantizacion de 4 bits solo para pesos. Los componentes ASR derivan de variantes pequenas de Whisper de `vasista22` (Apache-2.0), ajustadas con LoRA sobre IndicVoices y FLEURS, y convertidas a CTranslate2 en int8. El repositorio ocupa 0,7 GB y se publica bajo licencia Apache-2.0.

Su relevancia radica en que aborda un nicho poco cubierto: entender comandos hablados que mezclan idiomas (kanglish, hinglish, tenglish) para extraer intencion y argumentos, algo habitual en productos de voz para usuarios indios. El modelo NLU se entrena con datos sinteticos, y los ASR incorporan aumento de ruido de calle, lo que refleja un enfoque practico orientado a despliegue en entornos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NLU: transformer encoder (Muril-base-cased); ASR: Whisper small (encoder-decoder) |
| Parametros totales | no disponible (Muril-base y Whisper small; cifras exactas no publicadas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NLU: ONNX 4-bit weight-only; ASR: CTranslate2 int8 |
| Idiomas soportados | kannada (kn), telugu (te), hindi (hi), ingles (en); habla code-mixed |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (NLU) y CTranslate2 (ASR) |

## Arquitectura y entrenamiento

El componente NLU es un modelo conjunto de intencion y slots basado en `google/muril-base-cased`, un transformer encoder multilingue para idiomas de la India. Se entrena sobre datos sinteticos de habla code-mixed (kanglish, hinglish, tenglish) y se exporta a ONNX con cuantizacion de 4 bits solo para pesos, pensado para inferencia ligera en produccion.

Los componentes ASR son variantes pequenas de Whisper (`vasista22/whisper-kannada-small`, `vasista22/whisper-hindi-small` y `whisper-telugu-small`) ajustadas mediante LoRA. El modelo de kannada se entrena sobre AI4Bharat IndicVoices con aumento de ruido de calle; el de hindi usa Google FLEURS con la misma receta. Todos se convierten a CTranslate2 en int8. Whisper es de OpenAI (MIT). No se detallan el numero de tokens de entrenamiento, la composicion exacta de los datasets sinteticos ni si hubo tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) para kannada, hindi y telugu, con soporte de habla con ruido de calle.
- Clasificacion de intenciones (intent classification) en enunciados code-mixed.
- Relleno de slots (slot filling) para extraer argumentos de los comandos.
- Procesamiento de habla code-mixed (kanglish, hinglish, tenglish).
- Pipeline de voz-a-accion: transcripcion ASR seguida de extraccion NLU de intencion y slots.
- No se declara soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de voz para comandos en movil: el pipeline transcribe una frase code-mixed (por ejemplo, "set alarm for 7 baje") con el ASR Whisper adaptado y extrae la intencion y los slots (hora) con `voxnova-nlu` para ejecutar la accion.
- Atencion al cliente en centros de llamadas indios: el ASR en kannada, hindi y telugu permite transcribir llamadas con mezcla de idiomas y el NLU clasifica la intencion para enrutar la solicitud al departamento adecuado.
- Automatizacion de tareas domesticas por voz: comandos para encender luces, fijar recordatorios o reproducir musica en entornos con ruido de fondo, gracias al aumento de ruido de calle en el entrenamiento ASR.
- Extraccion de datos estructurados de dictados: el relleno de slots convierte un enunciado hablado en campos clave-valor (fecha, lugar, contacto) para formularios o sistemas CRM.
- Prototipos de accesibilidad: interfaz de voz para usuarios que dictan en su idioma materno con prestamos del ingles, donde el modelo code-mixed evita errores de transcripcion y clasificacion.
- Investigacion en NLU multilingue: el modelo ONNX de 4 bits sirve como referencia ligera para experimentar con clasificacion conjunta de intencion y slots en idiomas de la India.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras exactas. El repositorio completo ocupa 0,7 GB, por lo que la huella en memoria es reducida; el NLU en ONNX 4-bit y los ASR en CTranslate2 int8 estan disenados para inferencia ligera.
- GPU recomendadas: no disponibles. Por el tamano de los componentes (Muril-base y Whisper small), son compatibles con GPU consumer de gama media y tambien con CPU.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con pocos GB de VRAM (no se especifica el minimo).
- Opciones de despliegue: ONNX Runtime para el NLU; CTranslate2 para los ASR. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| VOXNOVA models | NLU (intent+slots) + ASR Whisper small | kn, te, hi, en (code-mixed) | Apache-2.0 | Hugging Face (repo Tarunya7777/voxnova-models) |
| google/muril-base-cased | Transformer encoder multilingue | 17 idiomas de la India + en | Apache-2.0 | Hugging Face |
| vasista22/whisper-*-small | ASR Whisper small adaptado | kn, hi (y variantes) | Apache-2.0 | Hugging Face |
| OpenAI Whisper small | ASR generico | multilingue | MIT | OpenAI / Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El NLU se entrena exclusivamente con datos sinteticos, lo que puede provocar una brecha de dominio frente a habla real y mayor tasa de error en enunciados no vistos.
- Riesgo de alucinacion en la transcripcion ASR en entornos muy ruidosos o con acentos no representados en los datasets de entrenamiento.
- Cobertura de idiomas limitada a kannada, telugu, hindi e ingles; no se declara soporte para otras lenguas de la India.
- No se publican metricas de evaluacion (WER, exactitud de intencion, F1 de slots), lo que dificulta validar su calidad en produccion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; es un artefacto de prototipo sin validacion comunitaria.
- Aunque la licencia es Apache-2.0 (permite uso comercial), los datasets subyacentes (IndicVoices, FLEURS) tienen licencia CC-BY-4.0 y Whisper es MIT, por lo que conviene revisar las obligaciones de atribucion.
- No se especifican longitudes de contexto ni limites de duracion de audio para los componentes ASR.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tarunya7777/voxnova-models
- Modelo base NLU: https://huggingface.co/google/muril-base-cased
- Whisper kannada: https://huggingface.co/vasista22/whisper-kannada-small
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
- No se proporcionan enlaces al repositorio de codigo, paper ni demo.
