# Sariel00/Cecilia_srv

## Resumen

Cecilia es un sistema de inferencia local orientado a placas Rockchip RK3588, desarrollado por el usuario Sariel00. No es un unico modelo, sino un paquete de modelos cuantizados y componentes de infraestructura (repo de 17,4 GB) que permite ejecutar de forma offline un asistente multimodal completo sobre una placa de desarrollo: conversacion de texto, comprension de audio, reconocimiento de voz, sintesis de voz con clonacion de timbre, OCR, deteccion de objetos, embeddings multimodales, busqueda web y un agente con memoria y base de conocimiento.

El sistema integra modelos base de terceros: Ling-3.0-tiny y Ming-3.0-audio-tiny de inclusionAI, M5-TTS-50M-VoiceClone de ASLP-lab, embeddinggemma-2 de Google, Mirage de Cactus-Compute y PP-OCRv6 de PaddlePaddle. La inferencia corre en procesos C++ que llaman a RKNPU y CPU, con una pasarela Python que despacha por IPC local; no se necesita PyTorch en la placa. Expone APIs compatibles con OpenAI bajo `/v1`, lo que permite apuntar clientes existentes con `base_url`.

Su relevancia actual reside en ser un ejemplo practico de despliegue completo en el extremo (edge) sobre hardware de bajo consumo, con cifras de latencia y precision documentadas por placa, y con todas las capacidades de procesamiento de datos sensibles (audio del microfono, historial de conversacion, timbres de voz) permaneciendo en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema compuesto por multiples modelos (transformer y "mirage" / custom format); no disponible una arquitectura unica del paquete completo |
| Parametros totales | No disponible (repo de 17,4 GB con pesos ONNX de varios modelos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos ONNX cuantizados para RKNPU (quantizado respecto de M5-TTS-50M-VoiceClone); no disponible el detalle de bits |
| Idiomas soportados | zh, en |
| Licencia | Component-specific (codigo propio Apache-2.0; backend NPU AGPL-3.0-only; Ling CC BY-NC 4.0; Ming Audio MIT) |
| Formato de pesos | ONNX (rknpu), formato custom |

## Arquitectura y entrenamiento

Cecilia no entrena modelos nuevos: empaqueta y adapta modelos entrenados por terceros. Los modelos base son Ling-3.0-tiny y Ming-3.0-audio-tiny de inclusionAI, M5-TTS-50M-VoiceClone de ASLP-lab, embeddinggemma-2 de Google, Mirage de Cactus-Compute y PP-OCRv6 (det y rec) de PaddlePaddle. Sobre esos modelos, el autor anade adaptadores propios: un LoRA sobre Ling para decision textual tipo JEV (oscila entre eleccion unica, verdadero/falso, niveles y opcion multiple), modulos de voz y un agente (`cecilia-agent`) con herramientas, memoria entre sesiones y base de conocimiento.

La arquitectura de ejecucion se divide en un proceso C++ en la placa que invoca RKNPU y CPU, y una pasarela Python que coordina los servicios por IPC local. Modulos independientes (SBF para ASR, Hojo y M5 para TTS, cecilia-vision, cecilia-embeddinggemma-2, cecilia-ardy-core8, cecilia-express4d) se cargan y descargan bajo demanda con CLI uniforme. Se documentan tres modos de planificacion de inferencia (rendimiento, equilibrado, ahorro energetico) con fijacion de nucleos y frecuencia. No se detallan datos de entrenamiento (tokens, dataset, RLHF/DPO) porque no proceden: el sistema no entrena modelos propios.

## Capacidades

- Conversacion de texto con streaming SSE o espera completa, reutilizando prefijos de prompt; gestion de sesiones compartidas o separadas por ventana (cabecera `Cecilia-Session: new`).
- Comprension de audio: preguntas sobre grabaciones en el mismo turno, o referenciando por ID varias grabaciones pre-codificadas.
- Reconocimiento de voz (ASR) offline y en tiempo real de streaming, con resultado normal o detallado y marcas de tiempo.
- Sintesis de voz con clonacion de timbre: modelos Hojo y M5-TTS, WebSocket bidireccional con retorno de PCM, y subtitulos con marcas de tiempo y puntos de activacion sincronizados por numero de muestras reales.
- Interrupcion de interaccion: el usuario puede pausar una respuesta en streaming o una sintesis, continuar despues o cancelar y liberar el slot de inferencia.
- Conversacion de voz continua sobre un unico WebSocket, con corte por deteccion de voz.
- Embeddings multimodales (texto, imagen, audio y fotogramas de video en un mismo espacio) para busqueda texto-a-imagen y audio-a-similar.
- Vision y OCR en chino e ingles, con deteccion de objetos, mascaras y descripcion de escenas.
- Busqueda web opcional, con localizacion de pasajes y contraste entre fuentes.
- Gestion de archivos: adjuntar imagenes, PDF o texto en la conversacion y citar pasajes originales.
- Base de conocimiento local, con consolidacion de un Wiki en tiempo ocioso.
- Memoria entre sesiones, con marcado manual de conflictos y sustituciones para omitir registros dudosos en la recuperacion.
- Herramientas y llamadas a funciones en el agente, ademas de integracion con MCP y Skills y modelos externos.
- Animacion esqueletica Core27 (cecilia-ardy-core8) y generacion de curvas ARKit de expresion facial mas rotacion de cabeza y ojos (cecilia-express4d) a partir de instrucciones en ingles.
- Decision textual JEV (probabilidad entre candidatos) para seleccionar herramientas en conversacion.

## Casos de uso

- Terminal de voz domotica sobre RK3588: el microfono captura la pregunta, Ming la transcribe, Hojo comienza a reproducir la primera frase mientras se sigue generando la respuesta; todo el audio y el historial residen en la placa, sin salida a internet.
- Recepcion de atencion al cliente en mostrador: con ASR en streaming y TTS con timbre registrado, el cliente puede interrumpir hablando y la pasarela cancela la sintesis en curso para reiniciar el turno.
- Accesibilidad para personas con discapacidad visual: el modulo `cecilia-vision` extrae texto chino e ingles de documentos y describe escenas, mientras el TTS lee el resultado en voz alta; la sincronizacion Synsub mantiene subtitulos alineados con el audio real emitido.
- Digitalizacion de documentos tecnicos en obra o taller: se fotografia una placa o manual, se sube una sola vez y se pregunta por el modelo o por un procedimiento; el agente consulta la base de conocimiento con citas verificables.
- Busqueda visual de inventario: se codifican imagenes de componentes con `cecilia-embeddinggemma-2` y se consulta en lenguaje natural "como esta pieza"; el mismo indice admite consultas de audio y fotogramas de video.
- Personaje animado en pantalla interactiva: el agente devuelve la respuesta, el TTS entrega subtitulos con marcas de tiempo y `cecilia-express4d` genera curvas ARKit de boca y ojos, mientras `cecilia-ardy-core8` reproduce la animacion esqueletica Core27.
- Asistente de campo sin conectividad: en entornos aislados, la placa mantiene un agente con memoria entre sesiones y consulta manuales locales; la busqueda web permanece desactivada hasta que el administrador la habilita.
- Transcripcion de reuniones con control de privacidad: `cecilia-sbf-asr` produce marcas de tiempo offline; nada del audio sale del dispositivo, y la memoria del agente permite recuperar conversaciones anteriores por temas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `benchmark.md` para latencias de primer paquete, velocidad sostenida de generacion, consumo de recursos y comparativas de precision por placa, pero esos datos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no es XVG/VRAM, es memoria compartida del SoC RK3588).
- GPU recomendadas: no aplica; el calculo corre sobre NPU RKNPU del RK3588 y sobre CPU.
- Cabe en consumer GPU: no aplica; el diseno esta pensado para placas con SoC RK3588.
- Placas soportadas: NanoPC-T6 LTS como ejemplo de arranque; la model card menciona tambien M6 y remite a `docs/SYSTEM.md`.
- Requisitos de la placa: systemd funcional, permisos DRM sobre el NPU, permisos de instalacion con sudo y rsync. En la maquina anfitriona: Git LFS, SSH y rsync.
- Opciones de despliegue: instalacion con `git lfs clone` del repositorio (17,4 GB) y `deploy/install.sh lts`; `./cecilia model init ling` y `./cecilia model loaded` para cargar el primero. La API se sirve en `http://127.0.0.1:9091/v1`; el panel de control en `http://IP:9091/panel`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible (ver `benchmark.md`).
- Planificadores seleccionables: rendimiento (cuatro nucleos grandes), equilibrado (todos los nucleos) y ahorro energetico (frecuencia dinamica).
- Almacenamiento: el repositorio ocupa 17,4 GB antes de cuantizaciones adicionales, por lo que hace falta espacio en disco o tarjeta SD/NVMe de al menos ese tamano.

## Comparativa con modelos similares

| Aspecto | Cecilia (RK3588) | Soluciones de IA edge (p. ej. paquetes ONNX/NCNN en SBC) | Ejecucion en GPU local (p. ej. modelos instruct via llama.cpp) |
|---|---|---|---|
| Tipo | Suite multimodal orquestada en placa | Depende del paquete | Modelo unico |
| Modelos base | Ling-3.0-tiny, Ming-3.0-audio-tiny, M5-TTS, embeddinggemma-2, PP-OCRv6, Mirage | Variables | Llama u otro instruct |
| Idiomas | zh, en | Depende | Depende |
| Licencia | Component-specific (Apache-2.0 + AGPL-3.0 en backend + CC BY-NC 4.0 en Ling) | Depende | MIT/Apache habituales en modelos abiertos |
| Despliegue offline | Si, por diseno | Si | Si |
| Requiere GPU dedicada | No (RKNPU/CPU) | No | Si |

No se dispone de informacion suficiente para cuantificar diferencias de latencia, precacision o parametros entre Cecilia y estos paquetes; esas cifras estan en `benchmark.md`, no aportado.

## Limitaciones y advertencias

- Idiomas: solo chino (zh) e ingles (en). No se declara soporte de castellano; las capacidades de TTS y ASR pueden requerir comprobar compatibilidad con la lengua adoptada.
- Licencia: el paquete es "component-specific". El codigo propio es Apache-2.0, pero el backend NPU es AGPL-3.0-only y los pesos de Ling son CC BY-NC 4.0; el uso comercial del sistema completo queda restringido por la parte no comercial del modelo base. Revisar `models/README.md` y `runtime/NOTICES.md`.
- Sin autenticacion en la pasarela ni en el panel: la instalacion LTS escucha por defecto en la red local, sin validar identidades. No debe exponerse a redes no confiables sin proteccion anadida.
- Memoria compartida entre ventanas: todas las ventanas bajo el mismo agente comparten memoria entre sesiones; si hay varios usuarios, pueden verse expuestos datos de otros turnos.
- Alucinacion: el agente puede sintetizar citas o pasajes; la model card introduce la base de conocimiento y las citas verificables precisamente para mitigarlo, pero conviene validar en flujos criticos.
- Sin firewall ni aislamiento de red documentados: la busqueda web debe activarse explicitamente.
- Rendimiento dependiente de placa, longitud de contexto y cuantizacion; las cifras publicadas en `benchmark.md` hay que aplicarlas segun la configuracion concreta.
- Los subtitulos y marcadores de voz se basan en muestras reales emitidas; si se altera el pipeline de reproduccion (rebuffering), la sincronizacion puede romperse.
- Documentacion y modelos son de un autor individual (`Sariel00`), con 0 descargas y 1 like en el momento de la consulta: se trata de un proyecto joven, sin soporte empresarial declarado.
- El paquete depende de la asuncion de un SoC RK3588 con acceso a RKNPU; otras plataformas equivalen a modular la parte C++ de inferencia, no disponible de serie.

## Enlaces

- Hugging Face: https://huggingface.co/Sariel00/Cecilia_srv
- Licencia de modelos: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/models/README.md
- Modelos base declarados:
  - https://huggingface.co/inclusionAI/Ling-3.0-tiny
  - https://huggingface.co/inclusionAI/Ming-3.0-audio-tiny
  - https://huggingface.co/ASLP-lab/M5-TTS-50M-VoiceClone
  - https://huggingface.co/google/embeddinggemma-2
  - https://huggingface.co/Cactus-Compute/mirage
  - https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
  - https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
- Documentacion del repositorio (rutas relativas citadas en la model card): `docs/SYSTEM.md`, `docs/AGENT.md`, `docs/LLM.md`, `docs/ASR.md`, `docs/LIVE.md`, `docs/TTS.md`, `docs/ANIMATION.md`, `docs/EMBEDDING.md`, `docs/FILES.md`, `docs/VISION.md`, `docs/KNOWLEDGE.md`, `docs/STORAGE.md`, `benchmark.md`
- Panel de control local (en la placa): `http://IP_BOARD:9091/panel`
- API local compatible OpenAI: `http://IP_BOARD:9091/v1`
- Repositorio del proyecto (clonado desde la URL de Hugging Face): https://huggingface.co/Sariel00/Cecilia_srv
- Otros enlaces de autores, papers o demos: no disponible en la informacion proporcionada.
