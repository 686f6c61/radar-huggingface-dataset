# vifhlab/distilcamembert-ha-intents-fr

## Resumen

`distilcamembert-ha-intents-fr` es un modelo de clasificación de texto en francés desarrollado por vifhlab, especializado en reconocer 53 intenciones domóticas (encendido, apagado, consultas de estado, etc.) a partir de frases cortas dirigidas a un asistente de hogar. Se trata de un ajuste fino de `cmarkea/distilcamembert-base`, un modelo CamemBERT destilado de 68 millones de parámetros y 6 capas, pensado para funcionar íntegramente en CPU sin depender de la nube ni de un modelo de lenguaje grande.

El modelo resuelve un problema concreto: la clasificación rápida y local de comandos en francés para integrarse en Home Assistant, a través del proyecto `assist-fr-offline`. Su relevancia actual radica en la combinación de tamaño reducido, latencia muy baja (entre 2 y 6 ms por frase en servidor x86) y distribución en formatos PyTorch y ONNX (fp32, fp16 e int8), lo que permite ejecutarlo en dispositivos de recursos limitados como un Raspberry Pi.

No genera texto ni localiza dispositivos: únicamente asigna una de las 53 etiquetas de intención con una puntuación de confianza. El programa que lo invoca debe encargarse de extraer el dispositivo, la habitación o el valor, y de aplicar sus propias comprobaciones de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers (CamemBERT destilado, 6 capas) |
| Parametros totales | 68.135.477 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el ejemplo de inferencia trunca a 64 tokens |
| Tipos de cuantizacion | fp32, fp16 (ONNX) e int8 (repositorio separado) |
| Idiomas soportados | fr (francés) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (fp32 y fp16) |

## Arquitectura y entrenamiento

El modelo parte de `cmarkea/distilcamembert-base`, un CamemBERT destilado con 68 millones de parámetros y 6 capas, y se ajusta para la tarea de clasificación de intenciones sobre el conjunto de datos `vifhlab/ha-intents-fr`. La salida es una capa de clasificación de 53 clases, una por intención, con una puntuación de confianza entre 0 y 1.

Los detalles concretos del proceso de entrenamiento (número de tokens, composición exacta del dataset más allá de las 5.022 frases de test en siete conjuntos, uso de RLHF o DPO, hiperparámetros) no están disponibles en la información proporcionada. Como innovación práctica, el modelo se distribuye en una variante int8 para ONNX Runtime y una variante pequeño destilada de 4 capas en repositorios separados, que reducen el tamaño hasta 69 MB y mantienen una precisión de 98,0 % frente al 98,1 % del modelo completo.

## Capacidades

- Clasificación de texto en francés: asigna una de 53 intenciones domóticas a una frase corta, con puntuación de confianza.
- Reconocimiento de comandos de hogar: encendido y apagado de dispositivos, apertura y cierre de persianas, consultas de temperatura y estado.
- Detección fuera de dominio: frases que no corresponden a ninguna intención (por ejemplo, crear un temporizador) se clasifican como `unknown`.
- Inferencia local en CPU sin servicios en la nube ni modelos de lenguaje grandes.
- Ejecución en dos formatos: PyTorch (safetensors) y ONNX Runtime (solo requiere `onnxruntime`, `tokenizers`, `numpy` y `huggingface_hub`).
- No realiza extracción de entidades: no identifica dispositivo, habitación ni valor numérico.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- **Asistente de voz domótico local en Home Assistant:** el modelo clasifica la frase transcrita en una intención (`turn_on`, `close`, `query_temperature`) y la integración `assist-fr-offline` recupera el dispositivo y la habitación para ejecutar la acción. Es adecuado por su latencia de 2 a 6 ms en CPU y su tamaño de 68 millones de parámetros.
- **Raspberry Pi como centro de control sin conexión:** desplegando la variante ONNX int8 (69 MB) se pueden procesar comandos en un dispositivo de bajo consumo sin depender de API externas ni conexión permanente.
- **Control domótico por texto en aplicaciones móviles:** integrar el modelo en una app para interpretar comandos escritos en francés y traducirlos en llamadas a la API del sistema domótico, aplicando el programa las comprobaciones de seguridad antes de actuar.
- **Enrutamiento de peticiones a acciones predefinidas:** usar la etiqueta de intención como primer eslabón de una pipeline que decide si la petición es una acción directa (`turn_on`, `turn_off`), una consulta (`query_temperature`) o queda fuera de dominio (`unknown`).
- **Sistemas de accesibilidad para personas con movilidad reducida:** transcripción a texto y clasificación de comandos breves para controlar persianas, luces o portón de forma local y con baja latencia.
- **Procesamiento por lotes de registros de comandos:** clasificar grandes conjuntos de frases históricas para analizar qué intenciones se usan con más frecuencia, aplicando un análisis de la confianza devuelta para filtrar las predicciones dudosas.

## Benchmarks y rendimiento

Datos declarados por el autor (sin verificación independiente) sobre el conjunto de test `vifhlab/ha-intents-fr`, compuesto por siete conjuntos de test y 5.022 frases:

| Metrica | Valor |
|---|---|
| Exactitud (accuracy) | 98,15 % |
| F1 macro (53 intenciones) | 98,39 % |

Rendimiento por variante declarado en la model card:

| Variante | Tamano | Tiempo por frase | Frases correctas sobre 5.022 |
|---|---|---|---|
| Modelo completo (PyTorch y ONNX fp32) | 273 MB | 5,5 ms | 4.929 (98,1 %) |
| ONNX fp16 | 136 MB | 5,9 ms | 4.929 (98,1 %) |
| int8 (repositorio separado) | 69 MB | 2,8 ms | 4.924 (98,0 %) |
| Small, 4 capas (repositorio separado) | 216 MB (108 MB en fp16) | 3,7 ms | no disponible en la información proporcionada |

## Requisitos de hardware

- **VRAM estimada:** no aplica; el modelo está pensado para ejecutarse en CPU.
- **GPU recomendadas:** no se especifican; cualquier GPU con soporte ONNX Runtime o PyTorch sería suficiente, aunque no está documentado.
- **GPU de consumo:** el modelo cabe holgadamente en cualquier GPU de consumo, pero no es el escenario recomendado.
- **CPU:** servidor x86 con 2 a 6 ms por frase según la variante; en Raspberry Pi, decenas de milisegundos por estimación del autor.
- **Opciones de despliegue:** Transformers (`pipeline("text-classification")`), ONNX Runtime (recomendado para servidores pequeños), Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints compatibles. No se menciona soporte para llama.cpp ni Ollama.
- **Latencia y throughput:** 2,8 ms por frase con int8, 5,5 ms con fp32 y 3,7 ms con la variante small, medidos frase a frase sin relleno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Precision en ha-intents-fr | Disponibilidad |
|---|---|---|---|---|---|
| distilcamembert-ha-intents-fr | 68,1 M | no disponible (truncado a 64 tokens en el ejemplo) | MIT | 98,15 % accuracy / 98,39 % F1 | Hugging Face |
| distilcamembert-ha-intents-fr-int8 | 68,1 M (int8) | no disponible | MIT | 98,0 % | Hugging Face (repositorio aparte) |
| distilcamembert-ha-intents-fr-small | 4 capas (tamano no detallado) | no disponible | MIT | no disponible | Hugging Face (repositorio aparte) |
| cmarkea/distilcamembert-base | 68,1 M (modelo base) | no disponible | MIT | no disponible (no ajustado a esta tarea) | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de clasificación de intenciones domóticas en francés en la información proporcionada, por lo que no se incluyen comparaciones adicionales.

## Limitaciones y advertencias

- **Alucinación y confianza sobreestimada:** el propio autor advierte que el modelo puede equivocarse con una confianza elevada, incluso hacia acciones sensibles como armar la alarma. El programa anfitrión debe añadir sus propios mecanismos de seguridad.
- **Alcance estricto de la clasificación:** solo devuelve una intención entre 53 y una confianza; no identifica dispositivo, habitación ni valor, y no descompone peticiones múltiples en una misma frase.
- **Idioma único:** únicamente francés; no hay soporte para otros idiomas.
- **Fuera de dominio:** frases como crear un temporizador se mapean a `unknown`, lo que puede limitar la cobertura funcional del asistente.
- **Longitud de contexto:** no está documentada; los ejemplos truncan a 64 tokens, por lo que frases largas pueden perder información.
- **Procesamiento por lotes:** según la model card, al clasificar varias frases juntas es necesario usar una máscara de atención con 0 en el relleno, o los resultados cambian.
- **Licencia:** MIT, sin restricciones conocidas para uso comercial, si bien el modelo hereda las implicaciones de su base `cmarkea/distilcamembert-base`, también MIT.
- **Verificación de métricas:** el benchmark declarado (98,15 % accuracy) no está verificado por terceros (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr
- Modelo base: https://huggingface.co/cmarkea/distilcamembert-base
- Dataset: https://huggingface.co/datasets/vifhlab/ha-intents-fr
- Demo en navegador: https://huggingface.co/spaces/vifhlab/ha-intents-fr-demo
- Variante int8: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-int8
- Variante small: https://huggingface.co/vifhlab/distilcamembert-ha-intents-fr-small
- Integracion Assist FR offline: https://github.com/vifhlab/assist-fr-offline
- Home Assistant: https://www.home-assistant.io/
- Apoyo al autor: https://ko-fi.com/vifhlab
