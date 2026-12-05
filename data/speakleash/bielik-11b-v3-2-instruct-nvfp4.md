# speakleash/Bielik-11B-v3.2-Instruct-NVFP4

## Resumen

Bielik-11B-v3.2-Instruct-NVFP4 es la version cuantizada en formato NVFP4 del modelo instructivo Bielik-11B-v3.2-Instruct, desarrollado por SpeakLeash, la comunidad polaca de IA abierta. El modelo base es un transformer decoder-only de 11.168.796.672 parametros (aproximadamente 11,17 mil millones) entrenado principalmente sobre corpus en polaco e ingles, con capacidad multilingue declarada para mas de 50 idiomas. Esta variante aplica cuantizacion NVFP4 (4 bits en pesos y activaciones) mediante la libreria compressed-tensors, lo que reduce el peso del repositorio a 6,7 GB frente a los aproximadamente 22 GB que ocuparia en BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 11B en hardware con memoria limitada manteniendo el formato nativo de aceleracion FP4 de las GPU Blackwell (serie RTX 50 y B200), sin recurrir a GGUF o a esquemas de cuantizacion de 4 bits menos eficientes en esas arquitecturas. El modelo conserva la licencia Apache 2.0 del original, lo que facilita su uso comercial.

No se dispone de informacion publicada sobre la longitud de contexto, la composicion exacta del dataset de entrenamiento ni resultados de benchmarks especificos de esta variante cuantizada en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, segun el tag `llama`); detalles internos no disponibles |
| Parametros totales | 11.168.796.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones en 4 bits, esquema FP4 de NVIDIA); tag `8-bit` en el repo, formato compressed-tensors |
| Idiomas soportados | Multilingue; polaco e ingles como principales, mas albanes, bosnio, bulgaro, croata, checo, danes, estonio, finlandes, frances, griego, espanol, islandes, lituano, neerlandes, aleman, noruego, portugues, rumano, serbio, sueco, eslovaco, esloveno, turco, ucraniano, hungaro, italiano, leton, arabe, armenio, azeri, bielorruso, catalan, montenegrino, chino, gales, euskera, feroes, gaelico escoces, gallego, hebreo, hindi, indonesio, irlandes, japones, georgiano, coreano, kazajo, latin, luxemburgues, macedonio, maltes, persa y vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cuantizacion NVFP4 (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Bielik v3 de SpeakLeash y se etiqueta como `llama` en Hugging Face, lo que indica una arquitectura transformer decoder-only con atencion causal estandar. Esta variante no modifica la arquitectura: solo sustituye los tensores de pesos y las activaciones por representaciones NVFP4 empaquetadas mediante compressed-tensors, un formato pensado para el motor TensorRT-LLM y para las unidades de computo FP4 de las GPU Blackwell.

No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus, ni si el modelo base paso por fases de RLHF o DPO. Tampoco se documenta en esta ficha el metodo exacto de calibracion aplicado durante la cuantizacion (dataset de calibracion, granularidad por canal o por grupo, tratamiento de las capas de atencion y de la cabeza de salida).

## Capacidades

- Generacion de texto instructiva: responde a instrucciones en formato chat, heredado del modelo base Instruct.
- Razonamiento y conocimiento general en polaco e ingles, con cobertura secundaria de decenas de idiomas europeas y algunas asiaticas.
- Generacion de codigo y matematicas: capacidad esperable por el tamano del modelo base, aunque no hay evaluaciones publicadas en esta variante.
- Soporte multilingue amplio: mas de 50 codigos de idioma declarados en la model card.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, modo thinking, vision ni audio.
- No se documenta comportamiento agentico ni razonamiento multi-paso especifico.

## Casos de uso

- Asistentes conversacionales en polaco: el modelo esta entrenado prioritariamente en polaco, por lo que es adecuado para atencion al cliente y soporte interno en empresas que operan en ese idioma, desplegado en GPU Blackwell con NVFP4 para reducir coste por token.
- Traduccion y localizacion multilingue: con mas de 50 idiomas declarados, sirve para pretraducir documentacion tecnica o contenido web entre polaco, ingles y lenguas europeas, con revision humana posterior.
- Generacion de codigo en entornos con VRAM limitada: al ocupar 6,7 GB en disco, cabe en una RTX 5060 Ti o RTX 5070 y permite autocompletado o generacion de tests en estaciones de trabajo sin GPU de datacenter.
- Procesamiento de documentos y resumenes: el modelo puede resumir informes, actas o articulos en polaco e ingles dentro de pipelines batch ejecutados con TensorRT-LLM.
- Chatbot de soporte para administraciones publicas polacas: la licencia Apache 2.0 permite integracion en servicios publicos sin obligacion de liberar el codigo propietario.
- Prototipado rapido en investigacion: el reducido tamano del checkpoint facilita experimentos de prompt engineering y evaluacion comparativa frente al modelo en BF16.
- Despliegue en edge o en portatiles con GPU RTX 50: la cuantizacion FP4 nativa permite inferencia local con latencia baja en equipos de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta variante solo describe el formato de cuantizacion (NVFP4 en pesos y activaciones) y no incluye comparativas con el modelo base ni con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 7-8 GB para los pesos NVFP4, mas la cache KV y el overhead del runtime; con contexto largo la demanda crece de forma proporcional al numero de tokens almacenados.
- GPU recomendadas: NVIDIA Blackwell (RTX 5060 Ti, RTX 5070, RTX 5080, RTX 5090, B200) por el soporte nativo de FP4; en arquitecturas anteriores (Ada, Hopper) el formato puede requerir emulacion o no ser compatible con el kernel optimizado.
- Cabe en GPU de consumo: si, en la gama RTX 50 con 12 GB o mas de VRAM; en RTX 40 seria necesario verificar el soporte de NVFP4 en el runtime.
- Opciones de despliegue: TensorRT-LLM es el motor de referencia para NVFP4; vLLM puede soportar compressed-tensors segun version; llama.cpp y Ollama no consumen NVFP4 de forma nativa y requeririan reconversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bielik-11B-v3.2-Instruct-NVFP4 | 11,17 B | no disponible | NVFP4 (4 bits) | Apache 2.0 | Hugging Face |
| Bielik-11B-v3.2-Instruct (base) | 11,17 B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Bielik-11B-v3.0-Instruct | ~11 B | no disponible | BF16 / GGUF | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de rendimiento de esta version cuantizada que permitan contrastarla con modelos de otros autores.

## Limitaciones y advertencias

- La cuantizacion NVFP4 puede degradar la calidad respecto al modelo en BF16, especialmente en tareas de razonamiento matematico y generacion de codigo; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El tag `8-bit` del repositorio contradice la descripcion de la model card (NVFP4, 4 bits); conviene verificar la configuracion real de compressed-tensors antes de desplegar.
- Riesgo de alucinacion inherente a los modelos de 11B, agravado por la cuantizacion agresiva.
- Cobertura desigual entre idiomas: el polaco y el ingles estan mucho mejor representados que el resto de la lista declarada.
- El modelo esta optimizado para hardware Blackwell; en GPU anteriores el rendimiento puede ser inferior al de una cuantizacion GGUF Q4_K_M equivalente.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones de los datos de entrenamiento del modelo base, no detalladas en esta ficha.
- No se documenta el filtrado de contenidos ni salvaguardas especificas; en produccion conviene anadir capas de moderacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct-NVFP4
- Modelo base: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct
- Organizacion SpeakLeash: https://huggingface.co/speakleash
