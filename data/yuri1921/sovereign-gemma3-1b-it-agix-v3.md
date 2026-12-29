# yuri1921/Sovereign-Gemma3-1B-it-AGIX-v3

## Resumen

Sovereign-Gemma3-1B-it-AGIX-v3 es un contenedor en formato AGIX v3 que empaqueta los pesos de google_gemma-3-1b-it en cuantización Q4_K_M, un modelo de lenguaje de 1.000 millones de parámetros desarrollado originalmente por Google y redistribuido como GGUF por bartowski. El contenedor lo publica el usuario yuri1921 y está orientado a la aplicación Android Nexus Architect, donde se extrae en el dispositivo y se ejecuta con llama.rn. No hay entrenamiento adicional: el bloque de pesos es byte a byte idéntico al GGUF de origen.

El modelo base Gemma 3 1B-it es un transformer decoder-only ligero con ventana de contexto de 32.000 tokens, pensado para inferencia en dispositivos con recursos limitados (móviles, portátiles sin GPU dedicada). Su relevancia radica en que permite ejecutar un asistente de chat multilingüe completamente local, sin conexión a servicios en la nube, algo especialmente útil en aplicaciones de privacidad y entornos sin conectividad.

La ficha describe tanto el modelo subyacente como el envoltorio AGIX v3, que añade un formato de contenedor de página de 4096 bytes con cabecera y bloques, pero no incorpora mecanismos de memoria persistente ni entrenamiento propio en esta versión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 3 1B-it de Google) |
| Parametros totales | Aproximadamente 1.000 millones (1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens (según el modelo base Gemma 3 1B-it) |
| Tipos de cuantizacion | Q4_K_M (GGUF) en el bloque 1 del contenedor AGIX |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Other (Gemma Terms of Use) |
| Formato de pesos | AGIX v3 (contenedor con bloque GGUF interno); el bloque 1 es un GGUF v3 Q4_K_M sin modificar |
| Tamano del contenedor | 806.064.128 bytes (aproximadamente 0,8 GB) |
| SHA-256 del contenedor | 6db8608f5dd13462a1a8454dcb2306a1b938c1c3febb1726fdbbfd2472e034b1 |
| SHA-256 del GGUF origen | 12bf0fff8815d5f73a3c9b586bd8fee8e7b248c935de70dec367679873d0f29d |
| Repositorio base | bartowski/google_gemma-3-1b-it-GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 1B-it, un transformer decoder-only de aproximadamente 1.000 millones de parámetros entrenado por Google con el pipeline estándar de la familia Gemma 3 (preentrenamiento masivo seguido de ajuste por instrucciones y alineamiento). Los detalles concretos de composición del dataset, número de tokens de preentrenamiento y técnicas de alineamiento (RLHF/DPO) no están documentados en la información proporcionada y corresponden a la model card oficial de Google, no incluida en esta ficha.

El contenedor AGIX v3 es una capa de empaquetado, no un modelo nuevo. Su estructura tiene una cabecera con la firma `AGIX`, versión 3 y página de 4096 bytes, seguida de tres bloques: el bloque 1 ocupa el offset 4096 y contiene el archivo `google_gemma-3-1b-it-Q4_K_M.gguf` sin modificar (806.058.496 bytes), y los bloques 2 y 3 están vacíos. La model card indica explícitamente que no se entrena nada durante el empaquetado y que el contenedor no incluye reserva plástica, «hippocampus» ni registros de modo trading. En tiempo de ejecución, la app Nexus Architect extrae el bloque 1 en el dispositivo y lo carga con llama.rn, que a su vez interpreta el GGUF Q4_K_M interno.

## Capacidades

- Generación de texto conversacional en modo chat con instrucciones (variante `-it` del modelo base).
- Razonamiento de propósito general y resolución de tareas sencillas de matemáticas y sentido común, limitado por el tamaño de 1B.
- Generación y asistencia de código en tareas básicas y autocompletado, sin garantías de calidad comparable a modelos de mayor tamaño.
- Capacidad multilingüe heredada de Gemma 3, aunque la lista exacta de idiomas no está documentada en la información proporcionada.
- Ejecución local completa en dispositivo (on-device) sin depender de servicios en la nube.
- Integración con `llama.rn` en Android mediante el contenedor AGIX v3, pensada para la aplicación Nexus Architect.
- Soporte de tool calling / function calling: no documentado en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no documentado en la información proporcionada.
- Capacidades de visión, audio o agentes multi-paso: no documentadas en la información proporcionada para esta variante.

## Casos de uso

- Asistente conversacional sin conexión en Android: la app extrae el bloque GGUF y ejecuta el modelo con llama.rn, permitiendo chat multilingüe local en dispositivos sin conectividad ni envío de datos a terceros.
- Aplicaciones de privacidad y datos sensibles: todas las inferencias ocurren en el dispositivo, lo que evita salida de datos personales y cumple requisitos estrictos de residencia de datos.
- Autocompletado y asistencia de redacción en editores móviles: con 1B de parámetros y cuantización Q4_K_M (aproximadamente 0,8 GB), es viable mantener el modelo cargado en memoria de un smartphone moderno.
- Resumen y reescritura de notas locales: la ventana de contexto de 32.000 tokens del modelo base permite procesar documentos y transcripciones de longitud media sin truncar.
- Asistente de estudio o documentación integrado en una app educativa offline: generación de explicaciones y respuestas sobre material cargado por el usuario, sin coste por token ni API.
- Prototipado de asistentes de voz en dispositivo: sirve como motor de generación de texto detrás de un pipeline local de ASR/TTS, con latencia controlada al evitar la red.
- Integración en aplicaciones industriales o de campo sin cobertura: operarios con terminales Android pueden consultar procedimientos o registros sin depender de conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La documentación proporcionada se limita a la estructura del contenedor AGIX v3 y a los metadatos del GGUF origen, sin métricas de MMLU, HumanEval, GSM8K ni comparaciones de calidad. Para conocer el rendimiento del modelo subyacente habría que consultar la model card oficial de `google/gemma-3-1b-it` y la del repositorio `bartowski/google_gemma-3-1b-it-GGUF`.

## Requisitos de hardware

- VRAM/RAM aproximada para inferencia: el peso en Q4_K_M ocupa unos 0,75 GB (806.058.496 bytes); con KV cache, overhead de llama.cpp/llama.rn y contexto, se recomienda reservar entre 1 GB y 1,5 GB de memoria libre.
- GPU recomendadas: no es un modelo pensado para GPU de datacenter; funciona en CPU, integrados de móvil (ARM64) y GPUs de consumo con más de 2 GB de memoria.
- Cabe en GPU de consumo: sí; por ejemplo, GTX 1650, RTX 3050, RTX 4060 o cualquier iGPU con al menos 2 GB asignados, así como en smartphones de gama media-alta con 6 GB de RAM o más.
- Opciones de despliegue: el formato nativo es AGIX v3 para Nexus Architect (Android + `llama.rn`); también puede usarse el GGUF interno directamente con llama.cpp, Ollama, LM Studio o TGI si se extrae el bloque 1.
- Latencia y throughput estimados: no se han publicado cifras. En un smartphone moderno con Q4_K_M se esperan decenas de tokens por segundo en generación, pero no hay datos verificados en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sovereign-Gemma3-1B-it-AGIX-v3 | 1B (Q4_K_M) | 32.000 tokens (heredado del modelo base) | Gemma Terms of Use | Repositorio HF yuri1921 (0 descargas, 0 likes en el momento de la consulta) |
| google/gemma-3-1b-it | 1B | 32.000 tokens | Gemma Terms of Use | Distribución oficial de Google |
| bartowski/google_gemma-3-1b-it-GGUF | 1B (múltiples cuantizaciones) | 32.000 tokens | Gemma Terms of Use | Repositorio muy descargado en Hugging Face |
| Llama 3.2 1B Instruct | 1B | 128.000 tokens | Llama 3.2 Community License | Repositorio oficial Meta y cuantizaciones GGUF de terceros |

La principal diferencia de Sovereign-Gemma3-1B-it-AGIX-v3 frente a sus alternativas no está en el modelo, sino en el formato: ofrece un único archivo AGIX v3 listo para extraer en la app Nexus Architect. Respecto a capacidad, las cuantizaciones de bartowski del mismo Gemma 3 1B son equivalentes en calidad y más versátiles para despliegue general; Llama 3.2 1B ofrece un contexto considerablemente mayor (128K) a cambio de una licencia comunitaria distinta.

## Limitaciones y advertencias

- Licencia: el contenedor se publica como `other`, pero los pesos están sujetos a los Gemma Terms of Use; se incluyen copias en `licenses/GEMMA_TERMS_OF_USE.md` y `licenses/NOTICE.txt`. Es obligatorio cumplir los términos de Gemma para cualquier uso, incluido el comercial, con las restricciones que Google establece en dichos términos.
- Modificación de formato: el autor indica que el contenedor AGIX es un formato modificado (GGUF reempaquetado); los pesos en sí no están modificados, pero conviene verificar el SHA-256 del bloque 1 antes de usar el archivo en producción.
- Riesgo de alucinación: al tratarse de un modelo de 1B, la fiabilidad factual es limitada; no debe usarse como fuente de verdad sin verificación humana, especialmente en dominios técnicos, médicos o legales.
- Ventana de contexto: aunque el modelo base soporta 32.000 tokens, en dispositivos móviles la memoria disponible acota en la práctica la longitud del contexto efectivo.
- Idiomas: la lista de idiomas soportados no está documentada en la información proporcionada; el multilingüismo se hereda del modelo base y su calidad puede variar por idioma.
- Riesgo de sesgos: los modelos pequeños reflejan los sesgos de sus datos de entrenamiento y es probable que muestren un sesgo de idioma dominante (inglés) y menor calidad en lenguas minoritarias.
- Madurez del repositorio: en el momento de la consulta figura con 0 descargas y 0 likes, sin pipeline declarado, por lo que no hay validación comunitaria del contenedor.
- Bloques 2 y 3 vacíos: si algún consumidor espera la estructura completa de AGIX v3 con memoria plástica o registros de modo trading, esta versión no los incluye.
- Funcionalidades no documentadas: no hay especificación sobre tool calling, modo thinking, visión o audio; conviene no asumir su disponibilidad en integraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yuri1921/Sovereign-Gemma3-1B-it-AGIX-v3
- Repositorio GGUF de origen: https://huggingface.co/bartowski/google_gemma-3-1b-it-GGUF
- Modelo base oficial: https://huggingface.co/google/gemma-3-1b-it
- Gemma Terms of Use: https://gemma.ai/resources/terms
- Aplicación de destino (Nexus Architect): no disponible
- Paper y blog oficial de Gemma 3: no disponibles en la información proporcionada
