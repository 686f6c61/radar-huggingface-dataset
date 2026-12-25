# valendra/sherryomni-1.0

## Resumen

SherryOmni 1.0 es un asistente de voz multilingue desarrollado por Valendra (Jerez de la Frontera, Espana) sobre la base del modelo Qwen4-35B-A3B. Acepta entrada de voz o texto y produce tanto texto como voz sintetizada, manteniendo el contexto de la conversacion a lo largo de multiples turnos. Su rasgo diferencial es que el audio entra directamente en el modelo de lenguaje a traves de un codificador acustico, sin transcripcion intermedia, y la voz puede empezar a generarse mientras el modelo sigue escribiendo el resto de la respuesta.

El modelo cubre el flujo completo de conversacion hablada: comprension de audio continuo, razonamiento nativo con niveles configurables, invocacion de funciones desde voz o texto y conversaciones duplex con deteccion de interrupciones en cliente. Soporta seis idiomas (espanol, ingles, portugues, frances, italiano y aleman) y ofrece seis voces predefinidas.

Su relevancia actual reside en dos frentes: integra el pipeline any-to-any (voz a voz con historial multi-turno y ventana de contexto de 32K) en un unico modelo sobre una arquitectura MoE, y viene acompanado de integraciones de servido en vLLM-Omni (BF16, FP8 y NVFP4 con streaming) y SGLang-Omni (pipeline experimental en BF16), ademas de un fork de Transformers para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SherryOmni sobre base Qwen4-35B-A3B (MoE), con codificador acustico y tokenizador de voz integrados |
| Parametros totales | No disponible (etiqueta Qwen4-35B-A3B como referencia, sin verificar) |
| Parametros activos | No disponible (etiqueta Qwen4-35B-A3B como referencia, sin verificar) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | BF16 (snapshot principal); FP8 y NVFP4 validados en vLLM-Omni; no validados en SGLang-Omni |
| Idiomas soportados | es, en, pt, fr, it, de |
| Licencia | MIT + Apache 2.0 (licencia compuesta `mit-and-apache-2.0`) |
| Formato de pesos | safetensors (snapshot completo en BF16) |

## Arquitectura y entrenamiento

SherryOmni 1.0 se construye sobre Qwen4-35B-A3B, un modelo Mixture-of-Experts, y anade un codificador acustico que envia el audio directamente al modelo de lenguaje sin pasar por una transcripcion textual. El snapshot publicado contiene las actualizaciones acusticas ya fusionadas (fused) y un tokenizador de voz separado en `speech_tokenizer/`. El modelo combina generacion de texto y sintesis de voz en streaming: puede emitir audio antes de completar la respuesta escrita.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Si se documenta un modo de razonamiento nativo con cuatro niveles (`low`, `high`, `xhigh`, `none`) y la separacion del razonamiento respecto de la salida de voz. El comportamiento duplex (escucha durante la reproduccion, deteccion de interrupciones y cancelacion de respuestas) requiere soporte en el cliente, con captura, deteccion de turnos y control de reproduccion.

## Capacidades

- Entrada de voz continua comprendida directamente por el modelo, sin transcripcion intermedia.
- Salida en texto y en voz sintetizada, con streaming de audio antes de completar la respuesta.
- Soporte multilingue en seis idiomas, con mayor cobertura de dialogo en espanol e ingles.
- Razonamiento nativo con niveles configurables y separado de la salida de voz.
- Function calling desde voz o texto: el modelo solicita la funcion y la aplicacion devuelve el resultado.
- Conversaciones duplex: escucha activa durante la reproduccion, deteccion de interrupciones y cancelacion, con soporte en cliente.
- Seis voces: Dave, Alba, Bruno, Clara, Mateo y Piper.
- Inferencia en streaming con vLLM-Omni (inferencia por fases, batching, caching y cancelacion).
- Historial de conversacion multi-turno con hasta 32K tokens de contexto.

## Casos de uso

- Atencion al cliente automatizada: gestiona conversaciones multi-turno por voz con hasta 32K tokens de contexto, manteniendo el hilo entre interacciones y escalando con function calling a datos de la empresa.
- Asistente de voz con consultas a servicios externos: desde una pregunta hablada como el tiempo o una reserva, el modelo invoca una funcion, la aplicacion ejecuta la consulta y SherryOmni lee el resultado y admite seguimientos por voz o texto.
- Integracion en apps moviles o de coche: el codificador acustico elimina la necesidad de un pipeline de reconocimiento de voz intermedio, reduciendo latencia y complejidad al pasar audio directamente al modelo.
- Conversacion duplex en cliente: con el soporte de captura, deteccion de turnos y reproduccion en el cliente, puede mantener sesiones habladas con interrupciones y cancelacion de respuestas.
- Asistentes multilingues para mercados europeos: cubre espanol, ingles, portugues, frances, italiano y aleman con las mismas capacidades de voz, razonamiento y function calling.
- Servido escalable con streaming: desplegable con vLLM-Omni (FP8 y NVFP4 en parseo BF16/FP8/NVFP4) y SGLang-Omni experimental, con streaming de audio y batching para entornos de produccion.
- Agentes por voz con razonamiento configurable: permite ajustar el nivel de razonamiento (`low`, `high`, `xhigh`, `none`) y separar el razonamiento de la salida hablada para Flujo de agentes con varios pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El snapshot BF16 completo ocupa 122,7 GB en disco; se necesita un equipo con suficiente memoria de GPU/CPU para cargarlo.
- El ejemplo de inferencia local (Transformers) recomienda `single_device_map("cuda:0")` para mantener la tabla n-gram en memoria del host.
- vLLM-Omni requiere una version de NVIDIA con CUDA 13.2 (wheel vLLM 0.35.0) y compila con PyTorch y FlashInfer 0.7.4.
- SGLang-Omni fija SGLang 1.0.0, Transformers 5.19.0, PyTorch 2.14.1 y FlashInfer 0.7.4 para el pipeline experimental BF16.
- No se especifican GPU recomendadas concretas (A100, H100, RTX 4090) ni estimaciones de latencia o throughput en la informacion disponible.
- El aviso de la ficha de Hugging Face indica que el alcance del recuento de parametros no esta verificado y que no deben inferirse tamanos de VRAM a partir de el.

## Comparativa con modelos similares

No se dispone de datos comparativos (parametros, contexto, rendimiento o licencias) de modelos alternativos en la informacion proporcionada. Las unicas referencias son el modelo base Qwen4-35B-A3B sobre el que se construye SherryOmni 1.0; no se dispone de resultados de benchmarks para compararlos.

## Limitaciones y advertencias

- El comportamiento duplex no es nativo del servido: exige implementacion en cliente de captura de audio, deteccion de turnos y control de reproduccion, y es distinto de una Realtime API basada en turnos.
- FP8 y NVFP4 solo estan validados con vLLM-Omni; SGLang-Omni no los ha validado.
- SGLang-Omni es un pipeline experimental y exige versiones fijadas de SGLang, Transformers, PyTorch y FlashInfer.
- Las integraciones de Transformers (PR #52381) y vLLM-Omni (#12975) estan bajo revision; hasta que salga una version estable se requiere instalar desde checkouts fijados.
- La licencia es compuesta (`mit-and-apache-2.0`, etiqueta `license:other`); conviene revisar el archivo LICENSE del repositorio antes de uso comercial.
- El modelo requiere inicio de sesion con `hf auth login` en una cuenta con acceso para descargar todos los archivos, incluido `speech_tokenizer/`.
- La cobertura de dialogo esta probada principalmente en espanol e ingles; el resto de idiomas tienen menos validacion de dialogo.
- No se publican tanto los datos de entrenamiento como los sesgos conocidos ni la tasa de alucinacion en la informacion disponible.
- El recuento de parametros no esta verificado segun el aviso de la ficha de Hugging Face; no debe usarse para dimensionar hardware.
- La ficha del modelo se creo el 22 de diciembre de 2026 y se actualizo el 25 de diciembre de 2026, con solo 2 descargas y 2 likes en el momento de la consulta.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/valendra/sherryomni-1.0
- Valendra: https://valendra.tech
- QDivZero: https://qdiv0.com
- vLLM-Omni PR #12975: https://github.com/vllm-project/vllm-omni/pull/12975
- Transformers PR #52381: https://github.com/huggingface/transformers/pull/52381
- Fork de Transformers para inferencia local: https://github.com/valendra-tech/transformers
- SGLang-Omni PR #5989: https://github.com/sgl-project/sglang-omni/pull/5989
- Checkout de SGLang-Omni usado en el ejemplo: https://github.com/JoseCarlosGarcia95/sglang-omni
- Prerekisitos CUDA de SGLang-Omni: https://github.com/JoseCarlosGarcia95/sglang-omni/blob/12004f9ff5ce3a40652aa7d48179b736f1c1a5db/docs/get_started/installation.md
- Checkout de vLLM-Omni usado en el ejemplo: https://github.com/valendra-tech/vllm-omni
- Papers referenciados en los tags: arxiv:2509.17765 y arxiv:2612.40932 (sin contenido disponible en la informacion proporcionada)
