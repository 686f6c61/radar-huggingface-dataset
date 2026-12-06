# speakleash/Bielik-1.5B-v3.0-Instruct-LiteRT-LM

## Resumen

Bielik-1.5B-v3.0-Instruct-LiteRT-LM es una distribucion cuantizada del modelo instructivo Bielik 1.5B v3.0 Instruct, desarrollado por el proyecto polaco SpeakLeash. El modelo base es un transformer de 1.500 millones de parametros orientado a generacion de texto en polaco, y esta version concreta lo empaqueta en formato `.litertlm` para su ejecucion en dispositivos mediante el runtime LiteRT-LM de Google AI Edge. El objetivo es permitir inferencia local en CPU sin GPU dedicada, algo relevante para aplicaciones moviles y de escritorio con requisitos estrictos de privacidad y latencia.

La relevancia de esta build radica en su caracter de prueba tecnica: es una compilacion desde una revision concreta del codigo fuente (`1907cec498b762e8223b7cffc2b8f279c417a44d`), con cuantizacion INT4 por bloques de tamano 32, un contexto limitado a 1024 tokens y una firma de prefill de 128 tokens. El bundle incluye el tokenizador de Bielik y una plantilla de chat adaptada al runtime LiteRT-LM. Esta pensado para entornos on-device, no para servidores de alta concurrencia.

Se trata de un modelo especializado en polaco, con licencia Apache 2.0, y su valor practico esta en escenarios de despliegue ligero donde el multilingue no es requisito. Al ser una build de prueba, su madurez es limitada: solo se ha verificado en Linux x86-64 con backend CPU, y ni Android ni la antigua MediaPipe LLM Inference API han sido validadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Bielik 1.5B v3.0 Instruct) |
| Parametros totales | 1.500 millones (aproximado, segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | INT4 por bloques, block size 32 |
| Idiomas soportados | Polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM con tokenizador y plantilla de chat) |
| Tamano del repo | 0.9 GB |
| Firma de prefill | 128 tokens |
| Runtime | LiteRT-LM (probado con version 0.20.1, backend CPU) |
| Plataformas verificadas | Linux x86-64 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de aproximadamente 1.500 millones de parametros, entrenado por SpeakLeash para generacion de texto en polaco. Esta version no introduce cambios arquitectonicos: es una cuantizacion del modelo instructivo original, empaquetada para el runtime LiteRT-LM. La cuantizacion es INT4 por bloques con tamano de bloque 32, una tecnica que reduce el peso a aproximadamente 0.9 GB manteniendo una precision aceptable para inferencia en CPU.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card de esta build no los documenta. La build fue compilada desde una revision concreta del codigo fuente de LiteRT-LM y se probo con generacion de un solo turno y multi-turno en polaco. La plantilla de chat esta adaptada especificamente para LiteRT-LM, lo que implica que el formato de prompt debe respetarse para obtener resultados correctos.

## Capacidades

- Generacion de texto en polaco, tanto en modo de un solo turno como multi-turno.
- Conversacion con plantilla de chat adaptada a LiteRT-LM.
- Inferencia on-device en CPU, sin necesidad de GPU.
- Cuantizacion INT4 que permite desplegar el modelo en dispositivos con recursos limitados.
- Soporte de importacion como modelo local en Google AI Edge Gallery para pruebas en dispositivo.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistentes de texto offline en polaco: el modelo puede ejecutarse en un portatil Linux x86-64 sin GPU, gestionando conversaciones de un solo turno o multi-turno dentro de la ventana de 1024 tokens, util para entornos con conectividad limitada o requisitos de privacidad.
- Prototipado de aplicaciones moviles con Google AI Edge Gallery: el bundle `.litertlm` se puede importar como modelo local y probar directamente en el dispositivo, lo que facilita la validacion temprana antes de integrar el modelo en una app.
- Generacion de respuestas cortas en polaco para interfaces de linea de comandos o herramientas de escritorio: la firma de prefill de 128 tokens y el contexto de 1024 tokens encajan en interacciones breves donde la latencia importa mas que la profundidad de contexto.
- Educacion y demostraciones de IA on-device: el modelo sirve para ilustrar como funciona la cuantizacion INT4 y el runtime LiteRT-LM en charlas o talleres, dado su tamano reducido y su licencia permisiva.
- Clasificacion o resumen de textos breves en polaco: con prompts adecuados y dentro del limite de contexto, puede emplearse para tareas de procesamiento de lenguaje natural de baja complejidad en local.
- Base para experimentacion con tecnicas de cuantizacion: al ser una build de prueba documentada con revision de codigo y parametros concretos (block size 32, prefill 128), resulta util como referencia para comparar configuraciones de cuantizacion en LiteRT-LM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el backend CPU; el modelo esta pensado para inferencia en CPU. El bundle ocupa aproximadamente 0.9 GB en disco.
- GPU recomendadas: no se documentan; la unica configuracion verificada es CPU en Linux x86-64.
- Cabe en GPU consumer: no hay datos publicados sobre ejecucion en GPU con este formato; el runtime probado es el backend CPU de LiteRT-LM.
- Opciones de despliegue: LiteRT-LM 0.20.1 (backend CPU) y Google AI Edge Gallery para pruebas en dispositivo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. Solo se indica que se probo generacion en polaco de un solo turno y multi-turno, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bielik-1.5B-v3.0-Instruct-LiteRT-LM | ~1.5B | 1024 | `.litertlm` (INT4) | Apache 2.0 | Hugging Face |
| Bielik-1.5B-v3.0-Instruct (base) | ~1.5B | No disponible en esta informacion | Pesos originales (no disponible el detalle) | Apache 2.0 | Hugging Face |
| Alternativas de ~1.5B en formato on-device | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre benchmarks ni sobre otros modelos comparables en el mismo formato `.litertlm` para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Build de prueba: la propia model card la describe como "test build", con verificacion limitada a Linux x86-64 y backend CPU.
- Sin verificar en Android ni en la antigua MediaPipe LLM Inference API, lo que limita su uso en produccion movil sin validacion previa.
- Contexto muy reducido (1024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo soporta polaco; no es adecuado para aplicaciones multilingues.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no debe asumirse su disponibilidad.
- Riesgo de alucinacion inherente a modelos de 1.5B y a la cuantizacion INT4, especialmente en tareas de precision factual.
- Licencia Apache 2.0 permisiva para uso comercial, pero al ser una build derivada conviene revisar las condiciones del modelo base y del runtime LiteRT-LM.
- El formato `.litertlm` esta atado al ecosistema LiteRT-LM; la portabilidad a otros runtimes no esta documentada.
- Sin resultados de benchmarks publicados, no es posible estimar su calidad relativa frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/speakleash/Bielik-1.5B-v3.0-Instruct-LiteRT-LM
- Modelo base: https://huggingface.co/speakleash/Bielik-1.5B-v3.0-Instruct
- Google AI Edge Gallery (importacion de modelos locales): https://github.com/google-ai-edge/gallery/wiki/6.-Importing-Local-Models-%28optional%29
