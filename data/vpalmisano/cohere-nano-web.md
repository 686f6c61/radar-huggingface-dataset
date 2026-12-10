# vpalmisano/cohere-nano-web

## Resumen

Cohere-nano-web es un paquete de pesos cuantizados del modelo de reconocimiento automatico del habla Cohere Transcribe 2.0 Nano, preparado por el usuario vpalmisano para su ejecucion en el navegador mediante WebGPU. No se trata de un modelo nuevo, sino de una redistribucion optimizada del modelo base de CohereLabs, empaquetada junto con un manifest y tokenizadores que permiten la transcripcion de audio localmente en el cliente, sin enviar datos a un servidor.

El paquete resuelve el problema de desplegar transcripcion de voz en entornos web con privacidad estricta: el audio se procesa en el propio navegador y el modelo devuelve transcripciones acompanadas de marcas temporales a nivel de palabra y de token. Esto lo hace adecuado para aplicaciones donde la latencia de red o el cumplimiento normativo impiden usar APIs en la nube.

La relevancia actual radica en la combinacion de un modelo compacto (los shards de pesos suman unos 232 MiB) con una implementacion WebGPU que aprovecha la GPU del dispositivo del usuario. La licencia Apache-2.0 del modelo base facilita su integracion comercial, aunque el repositorio tiene cero descargas y cero likes, lo que sugiere que es un artefacto reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de transcripcion; empaquetado para WebGPU) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos cuantizados en cuatro shards binarios (weights-000.bin a weights-003.bin); el tipo exacto de cuantizacion no se especifica |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | binario crudo (.bin) descrito por manifest.json, mas tokenizer.json y alignment_tokenizer.json |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Cohere Transcribe 2.0 Nano: no se especifica si es un transformer encoder-decoder, un modelo CTC o una arquitectura hibrida. Lo que si se documenta es el proceso de empaquetado: los pesos se han cuantizado y dividido en cuatro shards binarios que, junto con los tokenizadores, totalizan aproximadamente 236 MiB de activos. El manifest.json describe el modelo y la disposicion de los pesos para su carga en el navegador.

La implementacion de inferencia y alineacion esta adaptada del trabajo de Oskar Austegard (`cohere-transcribe-pack/web`), con licencia MIT. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste fino con RLHF o DPO. Tampoco se describe ninguna innovacion tecnica mas alla del propio empaquetado para WebGPU y la generacion de marcas temporales a nivel de palabra y token mediante un tokenizador de alineacion dedicado.

## Capacidades

- Transcripcion automatica del habla (ASR) a texto, ejecutada localmente en el navegador mediante WebGPU.
- Generacion de marcas temporales a nivel de palabra y de token, gracias al `alignment_tokenizer.json`.
- Procesamiento de audio en el cliente, sin envio de datos a servidores externos.
- Carga de pesos mediante manifest y shards binarios, pensada para entornos web.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales adicionales (vision, audio de entrada mas alla de ASR, modo thinking): no disponible.

## Casos de uso

- Transcripcion de reuniones en herramientas web: el modelo puede transcribir audio capturado por el microfono del navegador y devolver texto con marcas temporales, sin que el audio salga del dispositivo, lo que simplifica el cumplimiento de normativas de proteccion de datos.
- Subtitulado de videos en el cliente: las marcas temporales a nivel de palabra permiten generar subtitulos sincronizados directamente en una aplicacion web, evitando costes de infraestructura de servidor.
- Notas de voz en aplicaciones de productividad: un editor web puede transcribir dictados y anclar cada fragmento de texto a su instante de audio para facilitar la revision.
- Accesibilidad en sitios web: integracion de transcripcion en vivo para contenido de audio, con la ventaja de que el procesamiento local reduce la latencia percibida y elimina dependencias de red.
- Investigacion cualitativa con entrevistas: transcripcion por lotes en el navegador de grabaciones sensibles, manteniendo los datos en la maquina del investigador.
- Prototipado rapido de funciones de voz: al ser un paquete pequeno (unos 236 MiB) y con licencia Apache-2.0, sirve para validar flujos de ASR en demos web antes de comprometerse con una infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; los pesos ocupan unos 232 MiB, por lo que el consumo de memoria del modelo es reducido, pero el total depende del runtime WebGPU y de los buffers de audio.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador (por ejemplo, integradas modernas o dedicadas de gama media); no se especifican modelos concretos.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPU de consumo con WebGPU habilitado, dado el tamano reducido de los pesos.
- Opciones de despliegue: navegador con WebGPU mediante la implementacion del repositorio GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparacion rigurosa con alternativas de ASR.

## Limitaciones y advertencias

- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso o validacion por parte de la comunidad.
- No se declaran idiomas soportados; el rendimiento multilingue es desconocido.
- No se especifica el tipo exacto de cuantizacion, lo que impide evaluar la perdida de precision frente al modelo base.
- El formato de pesos es binario crudo con manifest propio, no safetensors ni GGUF, lo que limita su uso fuera de la implementacion WebGPU del autor.
- La dependencia de WebGPU restringe la compatibilidad a navegadores y dispositivos que la soporten.
- No hay informacion sobre sesgos, tasas de alucinacion ni robustez ante audio ruidoso.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero conviene verificar la atribucion de la implementacion adaptada (MIT) al redistribuir.
- El empaquetado es un artefacto derivado; los cambios en el modelo base CohereLabs no se reflejaran automaticamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vpalmisano/cohere-nano-web
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- GitHub del proyecto: https://github.com/vpalmisano/cohere-nano-web
- Demo: https://vpalmisano.github.io/cohere-nano-web/
- Implementacion original adaptada: https://github.com/oaustegard/experiments/tree/main/cohere-transcribe-pack/web
