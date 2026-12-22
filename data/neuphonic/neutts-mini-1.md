# neuphonic/neutts-mini-1

## Resumen

NeuTTS-mini-1 es un modelo de conversion de texto a voz (TTS) publicado por Neuphonic, disenado para inferencia en dispositivo (on-device) con soporte de clonacion de voz y nueve idiomas. Se distribuye en formato GGUF y cuenta con aproximadamente 37 millones de parametros, lo que lo situa en la categoria de modelos ligeros capaces de ejecutarse en hardware modesto, incluidos dispositivos de borde.

El modelo aborda el problema de generar voz sintetica natural y personalizable sin depender de infraestructura en la nube, un requisito habitual en aplicaciones de privacidad, accesibilidad y asistentes embebidos. Su relevancia actual radica en la combinacion de clonacion de voz, multilingueidad (en, fr, de, es, pt, it, ko, zh, ja) y un tamano reducido que facilita el despliegue local.

El acceso al modelo esta restringido (gated): es necesario aceptar las condiciones de uso en Hugging Face antes de descargarlo. La licencia es la neutts-open-license-1.0, una licencia propia del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de text-to-speech, pesos en GGUF) |
| Parametros totales | 37.043.409 (~37 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles de cuantizacion concretos no disponibles) |
| Idiomas soportados | en, fr, de, es, pt, it, ko, zh, ja |
| Licencia | neutts-open-license-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Los metadatos indican que se trata de un modelo de text-to-speech con pesos en formato GGUF y aproximadamente 37 millones de parametros, orientado a ejecucion on-device. No se especifican el tipo de backbone (transformer, codec neuronal, difusion, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o mecanismos de atencion lineal. Cualquier detalle adicional sobre el proceso de entrenamiento debe consultarse en la model card oficial o en la documentacion de Neuphonic.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en nueve idiomas: ingles, frances, aleman, espanol, portugues, italiano, coreano, chino y japones.
- Clonacion de voz (voice-cloning), segun los tags del repositorio.
- Inferencia on-device gracias al formato GGUF y al reducido numero de parametros.
- Multilingueidad integrada en un unico modelo.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).
- No se documentan capacidades de vision, audio de entrada ni modo de razonamiento (thinking mode).

## Casos de uso

- Asistentes de voz embebidos en dispositivos: el modelo puede ejecutarse localmente en moviles, Raspberry Pi o dispositivos IoT para generar respuestas habladas sin conexion a la nube, lo que reduce la latencia y preserva la privacidad del usuario.
- Lectura de contenido en aplicaciones de accesibilidad: integracion en lectores de pantalla o aplicaciones para personas con discapacidad visual que necesiten sintetizar texto en varios idiomas con una voz personalizada.
- Clonacion de voz para contenido personalizado: generacion de audiolibros, podcast o respuestas de un asistente con la voz del propio usuario, aprovechando la capacidad de voice-cloning del modelo.
- Atencion al cliente con voz sintetica: generacion de respuestas habladas en centros de contacto multilingues, donde el modelo produce audio en el idioma del cliente (es, fr, de, pt, etc.) con baja latencia al ejecutarse en local.
- Localizacion de contenido multimedia: doblaje o narracion automatica de videos y tutoriales en los nueve idiomas soportados sin recurrir a servicios externos de TTS.
- Prototipado rapido de interfaces conversacionales: desarrolladores que necesiten anadir salida de voz a un chatbot o agente en fase de pruebas pueden desplegar el modelo en local con llama.cpp u otro runtime compatible con GGUF.
- Aplicaciones de privacidad reforzada: escenarios sanitarios o legales en los que el texto no puede salir del dispositivo y la sintesis de voz debe realizarse integramente en el entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~37 M de parametros en GGUF, la huella de memoria es muy reducida; con cuantizacion de 4 bits el peso ronda decenas de MB, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no se especifican; por su tamano es apto para GPU consumer de gama baja (por ejemplo, GTX 1650, RTX 3050) e incluso para CPU.
- Cabe en GPU consumer: si, previsiblemente en practicamente cualquier GPU consumer moderna, asi como en CPU y dispositivos de borde.
- Opciones de despliegue: al estar en formato GGUF, es compatible con runtimes como llama.cpp; no se documentan integraciones especificas con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, modelos TTS ligeros de otros proveedores (por ejemplo, variantes on-device de Piper o Kokoro) comparten la orientacion a inferencia local, pero no se dispone de datos verificados para comparar parametros, contexto, rendimiento o licencia en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo TTS con clonacion de voz, existe riesgo de uso indebido para suplantacion, por lo que debe revisarse la neutts-open-license-1.0 antes de cualquier despliegue.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos de lenguaje, pero la calidad de la sintesis puede degradarse con textos fuera de dominio o idiomas poco representados.
- Limitaciones de contexto o idioma: no se especifica longitud de contexto; el soporte multilingue cubre nueve idiomas, sin datos sobre calidad relativa entre ellos.
- Restricciones de licencia: la licencia neutts-open-license-1.0 es una licencia propia; es imprescindible revisar sus terminos para uso comercial. Ademas, el acceso al modelo esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para produccion: no se documentan latencias, throughput ni requisitos de hardware oficiales; conviene validar el rendimiento en el hardware objetivo antes de desplegar. El numero de descargas (355) y likes (0) es bajo, lo que sugiere un modelo reciente con poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neuphonic/neutts-mini-1
- Licencia: neutts-open-license-1.0 (referenciada en la model card del repositorio)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
