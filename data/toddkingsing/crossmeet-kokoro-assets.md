# toddkingsing/crossmeet-kokoro-assets

## Resumen

CrossMeet Kokoro assets es un repositorio de distribución de artefactos de inferencia (no un modelo entrenado de forma independiente) publicado por el usuario toddkingsing bajo el paraguas de Suzhou JISO Network Technology Co., Ltd. Contiene 23 ficheros binarios que empaquetan los pesos ONNX del modelo de síntesis de voz Kokoro-82M, junto con sus voces, dependencias de spaCy y datos de NLTK, y se utiliza como origen de descarga y respaldo para la instalación automática de la aplicación de escritorio CrossMeet.

El contenido procede de dos repositorios upstream de la comunidad ONNX: `onnx-community/Kokoro-82M-v1.0-ONNX` para el modelo en inglés y `onnx-community/Kokoro-82M-v1.1-zh-ONNX` para el modelo en chino. El repositorio no introduce pesos nuevos ni fine-tuning: replica bytes originales y añade un manifiesto (`asset-manifest.json`) y un listado de sumas SHA-256 (`SHA256SUMS`) para verificar la integridad de la descarga.

Su relevancia es acotada: no es un modelo para evaluar por capacidades, sino un espejo de activos con propósito de despliegue. Para un desarrollador que quiera usar Kokoro de forma autónoma, la referencia correcta son los repositorios upstream de onnx-community, que sí documentan arquitectura, licencia y rendimiento. Este repositorio solo aporta valor si se integra dentro de CrossMeet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (modelo TTS neuronal, pesos en formato ONNX); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 82M (segun el nombre del modelo upstream) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-speech); no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen ficheros ONNX; variantes de cuantizacion no especificadas) |
| Idiomas soportados | en, zh |
| Licencia | no disponible en la ficha de Hugging Face; la model card remite a las licencias originales de los pesos upstream y a la EULA de CrossMeet para el empaquetado |
| Formato de pesos | ONNX |
| Tamano del repo | 0,7 GB |
| Numero de artefactos | 23 ficheros |
| Integridad | SHA256SUMS y asset-manifest.json incluidos |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura interna ni sobre el proceso de entrenamiento en la documentacion proporcionada. El repositorio es un espejo de activos: los pesos corresponden a Kokoro-82M, un modelo TTS de 82 millones de parametros exportado a ONNX, distribuido en dos variantes (v1.0 para ingles y v1.1-zh para chino) por la organizacion onnx-community. No se realizo entrenamiento, ajuste fino ni RLHF en este repositorio.

El empaquetado incluye, ademas de los pesos, ficheros de voces, un wheel de dependencia, tres archivos ZIP de datos de NLTK y modelos de spaCy procedentes de `explosion/spacy-models`. La model card indica que todos los recursos conservan los bytes originales de upstream y que se verifica su integridad mediante SHA-256 tras la descarga. No se documentan innovaciones tecnicas propias ni cambios en el pipeline de inferencia.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles y chino.
- Seleccion de voz entre las incluidas en el paquete de activos (voces del modelo Kokoro upstream).
- Ejecucion local mediante runtime ONNX, sin dependencia de servicios en la nube.
- Verificacion de integridad de los artefactos descargados mediante SHA-256.
- Soporte de instalacion automatica y fallback de origen de descarga dentro de la aplicacion CrossMeet.
- No incluye servicio de inferencia independiente: el repositorio no expone API ni endpoint propio.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Aplicacion de escritorio CrossMeet: el repositorio actua como origen de descarga de los pesos TTS que la aplicacion instala automaticamente en el primer arranque o tras una actualizacion.
- Espejo de respaldo en produccion: si el origen principal (Hugging Face o ModelScope) falla, el cliente puede recurrir a este repositorio para completar la instalacion; los ficheros SHA256SUMS permiten validar que la copia no esta corrupta.
- Auditoria de cadena de suministro: un equipo de seguridad puede comparar los hashes del manifiesto con los de los repositorios upstream de onnx-community para confirmar que los pesos no han sido alterados.
- Distribucion en entornos con acceso restringido a Hugging Face: al replicar el repositorio en un espejo interno, se mantiene la estructura de ficheros y el manifiesto necesarios para que CrossMeet los reconozca.
- Pruebas de integracion del instalador: desarrolladores de CrossMeet pueden usar este repositorio para probar el flujo de descarga, verificacion y fallback sin depender de los servidores upstream.
- Referencia para integrar Kokoro en pipelines propios: aunque el repositorio no ofrece inferencia, sirve para localizar las variantes ONNX v1.0 (en) y v1.1-zh (zh) y sus voces asociadas antes de migrar a los repositorios originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Un modelo TTS de 82M parametros en ONNX suele requerir pocos cientos de MB en FP32 y menos en cuantizaciones de 8 o 4 bits, pero no se aportan cifras en la documentacion.
- GPU recomendadas: no disponible. No se especifican modelos de GPU soportados ni requisitos minimos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: ONNX Runtime es el runtime implicito por el formato de los pesos; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a TTS).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| CrossMeet Kokoro assets (este repo) | 82M (upstream) | en, zh | ONNX | no disponible (remite a upstream y EULA) | Espejo de activos, sin inferencia propia |
| onnx-community/Kokoro-82M-v1.0-ONNX | 82M | en | ONNX | no disponible en esta ficha | Repositorio upstream del modelo en ingles |
| onnx-community/Kokoro-82M-v1.1-zh-ONNX | 82M | zh | ONNX | no disponible en esta ficha | Repositorio upstream del modelo en chino |

No se dispone de datos de rendimiento ni de otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo autonomo: no ofrece inferencia ni API; su uso esta ligado a la aplicacion CrossMeet y a su EULA.
- La licencia del empaquetado no esta declarada de forma explicita en la ficha de Hugging Face; la model card indica que los pesos de terceros conservan sus licencias originales, que deben consultarse en los ficheros incluidos y en los repositorios upstream.
- Uso comercial: la model card restringe el empaquetado, el diseno de ficheros y las fijaciones de integridad al uso con una copia licenciada de CrossMeet; no se autoriza su reutilizacion fuera de ese contexto.
- Solo cubre ingles y chino; no hay soporte documentado de otros idiomas.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero la calidad de la sintesis depende del modelo Kokoro upstream y de la voz seleccionada, sin metricas publicadas en este repositorio.
- No se documentan sesgos del modelo; al ser un TTS, los sesgos relevantes serian los de las voces y datos de entrenamiento de Kokoro, no descritos aqui.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia de uso en produccion.
- La fecha de creacion indicada (2026-09-22) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos de Hugging Face; conviene verificarlo antes de confiar en las marcas temporales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/toddkingsing/crossmeet-kokoro-assets
- Espejo en ModelScope: https://modelscope.cn/models/kingsing/crossmeet-kokoro-assets
- Modelo upstream en ingles: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Modelo upstream en chino: https://huggingface.co/onnx-community/Kokoro-82M-v1.1-zh-ONNX
- Modelos de spaCy: https://github.com/explosion/spacy-models
- Datos de NLTK: https://github.com/nltk/nltk_data
- Aplicacion CrossMeet: https://www.crossmeet.com
